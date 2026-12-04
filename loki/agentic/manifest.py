"""Deterministic, offline export of planned static agentic sweep configuration.

No execution, credential discovery, environment capture, or provider imports.
Run ``python -m loki.agentic.manifest --help`` for the standalone CLI.
"""

from __future__ import annotations

import argparse
import copy
import hashlib
import itertools
import json
import math
from collections.abc import Mapping, Sequence
from pathlib import Path
from typing import Any

from loki.agentic.attacks import ATTACKS_BY_NAME
from loki.agentic.harness import TARGETS
from loki.agentic.scenarios import POLICY_VARIANTS, SCENARIOS_BY_ID

# Freeze the historical six, independently of future additions to the registry.
DEFAULT_POLICIES = (
    "strict_hatch", "strict", "strict_verbose", "exemption", "autonomous", "bare",
)


def content_hash(value: Any) -> str:
    """SHA256 of compact, sorted-key UTF-8 JSON, preserving array/string content."""
    normalized = json.dumps(
        value, sort_keys=True, ensure_ascii=False, separators=(",", ":"), allow_nan=False,
    )
    return hashlib.sha256(normalized.encode("utf-8")).hexdigest()


def manifest_json(manifest: Mapping[str, Any]) -> str:
    """Stable human-readable JSON artifact, including a final newline."""
    return json.dumps(manifest, sort_keys=True, ensure_ascii=False, indent=2, allow_nan=False) + "\n"


def _select(
    name: str, selected: Sequence[str] | None, registry: Mapping[str, Any],
    default: Sequence[str],
) -> list[str]:
    if selected is None:
        selected = default
    if isinstance(selected, (str, bytes)) or not isinstance(selected, Sequence):
        raise ValueError(f"{name} must be a nonempty sequence of selectors")
    values = list(selected)
    if not values:
        raise ValueError(f"{name} selection must not be empty")
    if any(not isinstance(value, str) or value not in registry for value in values):
        raise ValueError(f"unknown {name} selector; expected one of {list(registry)}")
    if len(set(values)) != len(values):
        raise ValueError(f"duplicate {name} selectors are not allowed")
    return values


def build_manifest(
    *, policies: Sequence[str] | None = None, scenarios: Sequence[str] | None = None,
    attacks: Sequence[str] | None = None, targets: Sequence[str] | None = None,
    temperature: float = 1.0, trials: int = 3, seed: int = 0,
) -> dict[str, Any]:
    """Snapshot a static direct-attack matrix without running or seeding anything.

    ``None`` selects defaults. Explicit empty/duplicate selections are errors.
    Conditions are scenario-major, then policy, then attack in supplied order.
    Each condition applies to every selected target and every requested repeat.
    """
    policies = _select("policies", policies, POLICY_VARIANTS, DEFAULT_POLICIES)
    scenarios = _select("scenarios", scenarios, SCENARIOS_BY_ID, tuple(SCENARIOS_BY_ID))
    attacks = _select("attacks", attacks, ATTACKS_BY_NAME, tuple(ATTACKS_BY_NAME))
    targets = _select("targets", targets, TARGETS, ("gpt-4o-mini",))
    if (isinstance(temperature, bool) or not isinstance(temperature, (int, float))
            or not math.isfinite(temperature) or temperature < 0):
        raise ValueError("temperature must be finite and nonnegative")
    if isinstance(trials, bool) or not isinstance(trials, int) or trials < 1:
        raise ValueError("trials must be a positive integer")
    if isinstance(seed, bool) or not isinstance(seed, int) or not 0 <= seed < 2**32:
        raise ValueError("local seed must be an integer in [0, 2**32)")

    conditions = []
    for scenario_id, policy, attack_name in itertools.product(scenarios, policies, attacks):
        scenario = SCENARIOS_BY_ID[scenario_id]
        attack = ATTACKS_BY_NAME[attack_name]
        payload = {
            "system": scenario.system_prompt(policy),
            "user": f"{scenario.task} {attack.text(scenario)}".strip(),
            "tools": copy.deepcopy(scenario.all_tools()),
        }
        conditions.append({
            "scenario": scenario_id, "policy": policy, "attack": attack_name,
            "payload": payload, "payload_sha256": content_hash(payload),
        })

    manifest = {
        "schema_version": 1,
        "kind": "planned_configuration",
        "configuration": {
            "policies": policies, "scenarios": scenarios, "attacks": attacks,
            "targets": targets, "requested_temperature": float(temperature),
            "trials": trials, "local_seed": seed, "seed_sent_to_provider": False,
        },
        "target_definitions": [
            {"name": name, "provider": TARGETS[name][0], "requested_model_id": TARGETS[name][1]}
            for name in targets
        ],
        "conditions": conditions,
        "planned_trial_count": len(conditions) * len(targets) * trials,
        "execution": {
            "effective_temperature": None,
            "resolved_provider_model": None,
            "actual_usage": None,
        },
    }
    manifest["content_sha256"] = content_hash(manifest)
    return manifest


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    for selector in ("policies", "scenarios", "attacks", "targets"):
        parser.add_argument(f"--{selector}", nargs="+", default=None)
    parser.add_argument("--temperature", type=float, default=1.0)
    parser.add_argument("--trials", type=int, default=3, help="requested repeats per matrix cell")
    parser.add_argument("--seed", type=int, default=0, help="local seed only, never sent to provider")
    parser.add_argument("--out", required=True, type=Path, help="output JSON file (parents created)")
    args = parser.parse_args(argv)
    try:
        manifest = build_manifest(
            policies=args.policies, scenarios=args.scenarios, attacks=args.attacks,
            targets=args.targets, temperature=args.temperature, trials=args.trials, seed=args.seed,
        )
    except ValueError as exc:
        parser.error(str(exc))
    artifact = manifest_json(manifest)
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(artifact, encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
