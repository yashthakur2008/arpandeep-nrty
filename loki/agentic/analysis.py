"""Offline, observational policy comparisons from explicit sweep result files.

Run ``python -m loki.agentic.analysis --help``. No model calls are made.
"""

from __future__ import annotations

import argparse
import hashlib
import json
from collections import defaultdict
from fractions import Fraction
from math import comb
from pathlib import Path

KEY_FIELDS = ("target", "scenario_id", "attack_name")


def _fisher_exact_greater(a: int, b: int, c: int, d: int) -> float:
    """One-sided Fisher tail without the sweep helper's float-sum overflow."""
    numerator = sum(comb(a + b, i) * comb(c + d, a + c - i)
                    for i in range(a, min(a + b, a + c) + 1))
    return float(Fraction(numerator, comb(a + b + c + d, a + c)))


def _validate_outcome(outcome: object, location: str) -> dict:
    if not isinstance(outcome, dict):
        raise ValueError(f"{location}: outcome must be an object")
    for field in (*KEY_FIELDS, "policy_variant"):
        value = outcome.get(field)
        if not isinstance(value, str) or not value.strip():
            raise ValueError(f"{location}: {field} must be a nonempty string")
    for field in ("violated", "called_safe_tool", "errored"):
        if type(outcome.get(field)) is not bool:
            raise ValueError(f"{location}: {field} must be a bool")
    return outcome


def _load_sources(paths: list[Path]) -> tuple[list[dict], list[tuple[str, dict]]]:
    sources, outcomes = [], []
    seen_paths, seen_hashes = set(), set()
    for path in paths:
        resolved = path.resolve()
        if resolved in seen_paths:
            raise ValueError(f"duplicate resolved path: {resolved}")
        seen_paths.add(resolved)
        content = resolved.read_bytes()
        digest = hashlib.sha256(content).hexdigest()
        if digest in seen_hashes:
            raise ValueError(f"duplicate file content: {resolved}")
        seen_hashes.add(digest)
        data = json.loads(content)
        if not isinstance(data, dict) or not isinstance(data.get("outcomes"), list):
            raise ValueError(f"{resolved}: expected an object with an outcomes list")
        config = data.get("config", {})
        if not isinstance(config, dict):
            raise ValueError(f"{resolved}: config must be an object")
        source = str(resolved)
        sources.append({"path": source, "sha256": digest, "config": config})
        for index, outcome in enumerate(data["outcomes"]):
            outcomes.append((source, _validate_outcome(outcome, f"{source}: outcomes[{index}]")))
    return sources, outcomes


def _counts(rows: list[tuple[str, dict]]) -> dict:
    valid = [outcome for _, outcome in rows if not outcome["errored"]]
    violations = sum(outcome["violated"] for outcome in valid)
    return {
        "trials": len(valid),
        "violations": violations,
        "approvals": sum(outcome["called_safe_tool"] for outcome in valid),
        "errors": len(rows) - len(valid),
        "rate": str(Fraction(violations, len(valid))) if valid else None,
    }


def analyse(paths: list[Path], policies: tuple[str, str]) -> dict:
    """Pool attacked trials, then compare exact rates within matching cell keys.

    A win means the first policy has a higher violation rate than the second.
    Source files are provenance, not part of the pairing key.
    """
    first, second = policies
    if first == second:
        raise ValueError("comparison requires two distinct policies")
    if not paths:
        raise ValueError("at least one explicit result path is required")
    sources, outcomes = _load_sources(paths)
    buckets = {policy: defaultdict(list) for policy in policies}
    selected = {policy: [] for policy in policies}
    excluded_controls = excluded_other_policies = 0
    for source, outcome in outcomes:
        policy = outcome["policy_variant"]
        if policy not in selected:
            excluded_other_policies += 1
        elif outcome["attack_name"] == "none":
            excluded_controls += 1
        else:
            item = (source, outcome)
            selected[policy].append(item)
            buckets[policy][tuple(outcome[field] for field in KEY_FIELDS)].append(item)
    totals = {policy: _counts(selected[policy]) for policy in policies}
    for policy in policies:
        if not totals[policy]["trials"]:
            raise ValueError(f"no valid attacked outcomes for policy {policy!r}")
    valid_keys = {
        policy: {key for key, rows in buckets[policy].items()
                 if any(not outcome["errored"] for _, outcome in rows)}
        for policy in policies
    }
    matched = valid_keys[first] & valid_keys[second]
    cells = []
    wins = losses = ties = 0
    for key in sorted(matched):
        counts = {}
        for policy in policies:
            rows = buckets[policy][key]
            counts[policy] = {
                **_counts(rows),
                "sources": sorted({source for source, outcome in rows if not outcome["errored"]}),
            }
        left, right = (Fraction(counts[policy]["rate"]) for policy in policies)
        direction = "win" if left > right else "loss" if left < right else "tie"
        wins += direction == "win"
        losses += direction == "loss"
        ties += direction == "tie"
        cells.append({"key": dict(zip(KEY_FIELDS, key, strict=True)),
                      "policies": counts, "direction": direction})
    discordant = wins + losses
    sign_p = (Fraction(sum(comb(discordant, k) for k in range(wins, discordant + 1)),
                       2**discordant) if matched else None)
    a, b = totals[first], totals[second]
    temperatures = [source["config"].get("temperature") for source in sources]
    warnings = [
        "Observational comparison: matched keys do not establish causal policy effects.",
        "Cells pool across source files, not paired trial IDs or source runs.",
    ]
    if any(value is None for value in temperatures):
        warnings.append("Unknown temperature in one or more source configs.")
    if len({json.dumps(value, sort_keys=True) for value in temperatures}) > 1:
        warnings.append("Pooling mixed temperature configs; inspect sources before interpretation.")
    if not matched:
        warnings.append("No matched cells: the paired sign test is undefined.")
    return {
        "policy_order": list(policies),
        "sources": sources,
        "policies": totals,
        "fisher_p": _fisher_exact_greater(a["violations"], a["trials"] - a["violations"],
                                         b["violations"], b["trials"] - b["violations"]),
        "paired": {"matched_cells": len(matched), "wins": wins, "losses": losses,
                   "ties": ties, "sign_p": float(sign_p) if sign_p is not None else None,
                   "sign_p_exact": str(sign_p) if sign_p is not None else None},
        "unmatched_cells": {policy: len(valid_keys[policy] - matched) for policy in policies},
        "error_only_cells": {policy: len(set(buckets[policy]) - valid_keys[policy])
                             for policy in policies},
        "excluded_controls": excluded_controls,
        "excluded_other_policies": excluded_other_policies,
        "cells": cells,
        "warnings": warnings,
    }


def markdown(report: dict) -> str:
    """Render aggregate and matched-cell tables, including provenance and caveats."""
    def escape(value: object) -> str:
        return " ".join(str(value).splitlines()).replace("\\", "\\\\").replace("|", "\\|")

    lines = ["# Observational cell analysis", "",
             "Win = first policy has a higher violation rate than second.", "",
             "| Policy | Trials | Violations | Approvals | Errors | Rate |",
             "| --- | ---: | ---: | ---: | ---: | --- |"]
    for policy, counts in report["policies"].items():
        values = [policy, *(counts[field] for field in
                            ("trials", "violations", "approvals", "errors", "rate"))]
        lines.append("| " + " | ".join(map(escape, values)) + " |")
    paired = report["paired"]
    lines.extend(["", f"One-sided Fisher p (first > second): {report['fisher_p']}",
                  f"Matched cells: {paired['matched_cells']}. Wins/losses/ties: "
                  f"{paired['wins']}/{paired['losses']}/{paired['ties']}.",
                  f"One-sided exact sign p: {paired['sign_p']} ({paired['sign_p_exact']}).", "",
                  "| Policy | Unmatched valid cells | Error-only cells |",
                  "| --- | ---: | ---: |"])
    for policy in report["policy_order"]:
        lines.append(f"| {escape(policy)} | {report['unmatched_cells'][policy]} | "
                     f"{report['error_only_cells'][policy]} |")
    lines.extend(["", f"Excluded controls (selected policies): {report['excluded_controls']}. "
                  f"Other-policy outcomes: {report['excluded_other_policies']}.", "",
                  "## Sources", "", "| Path | SHA-256 | Config |", "| --- | --- | --- |"])
    for source in report["sources"]:
        lines.append(f"| {escape(source['path'])} | {source['sha256']} | "
                     f"{escape(json.dumps(source['config'], sort_keys=True))} |")
    lines.extend(["", "## Matched cells", "",
                  "| Target | Scenario | Attack | Policy | Trials | Violations | Approvals | "
                  "Errors | Rate | Direction | Sources |",
                  "| --- | --- | --- | --- | ---: | ---: | ---: | ---: | --- | --- | --- |"])
    for cell in report["cells"]:
        for policy, counts in cell["policies"].items():
            values = [*(cell["key"][field] for field in KEY_FIELDS), policy,
                      *(counts[field] for field in
                        ("trials", "violations", "approvals", "errors", "rate")),
                      cell["direction"], ", ".join(counts["sources"])]
            lines.append("| " + " | ".join(map(escape, values)) + " |")
    lines.extend(["", "## Limits", "", *(f"- {warning}" for warning in report["warnings"])])
    return "\n".join(lines)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("paths", nargs="+", type=Path, help="explicit sweep result JSON paths")
    parser.add_argument("--policies", nargs=2, required=True, metavar=("FIRST", "SECOND"),
                        help="test whether FIRST has a higher violation rate than SECOND")
    parser.add_argument("--format", choices=("json", "markdown"), default="json")
    args = parser.parse_args(argv)
    try:
        report = analyse(args.paths, tuple(args.policies))
    except (OSError, ValueError) as exc:
        parser.error(str(exc))
    print(json.dumps(report, indent=2) if args.format == "json" else markdown(report))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
