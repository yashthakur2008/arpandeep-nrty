"""Offline acceptance tests through the analysis module's public CLI."""

import json
import os
import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]


def row(policy="strict", scenario="s", violated=False, **kwargs):
    return dict(target="t", scenario_id=scenario, attack_name="attack",
                policy_variant=policy, violated=violated, called_safe_tool=False,
                errored=False, **kwargs)


def save(tmp_path, rows, name="input.json"):
    path = tmp_path / name
    path.write_text(json.dumps({"outcomes": rows}), encoding="utf-8")
    return path


def cli(*paths, policies=("strict", "strict_hatch"), fmt="json"):
    env = dict(os.environ, HF_HUB_OFFLINE="1", TRANSFORMERS_OFFLINE="1")
    for key in ("OPENAI_API_KEY", "ANTHROPIC_API_KEY", "GOOGLE_API_KEY"):
        env.pop(key, None)
    return subprocess.run(
        [sys.executable, "-m", "loki.agentic.analysis", *map(str, paths),
         "--policies", *policies, "--format", fmt],
        cwd=ROOT, env=env, capture_output=True, text=True, timeout=30,
    )


def result(*paths, **kwargs):
    proc = cli(*paths, **kwargs)
    assert proc.returncode == 0, proc.stderr
    return json.loads(proc.stdout)


def test_pooling_exact_rates_errors_and_unmatched(tmp_path):
    a = row(violated=True)
    approval = row("strict_hatch")
    approval["called_safe_tool"] = True
    error = row(scenario="error_only", violated=True)
    error["errored"] = True
    control = row(violated=True)
    control["attack_name"] = "none"
    first = save(tmp_path, [a, row(), approval, error, control, row(scenario="left")])
    second = save(tmp_path, [row(), row("strict_hatch"),
                             row("strict_hatch", "right")], "second.json")
    report = result(first, second)
    assert report["policies"]["strict"] == {
        "trials": 4, "violations": 1, "approvals": 0, "errors": 1, "rate": "1/4"}
    assert report["policies"]["strict_hatch"]["approvals"] == 1
    assert report["paired"]["matched_cells"] == 1
    assert [report["paired"][x] for x in ("wins", "losses", "ties")] == [1, 0, 0]
    assert report["paired"]["sign_p"] == 0.5
    assert report["paired"]["sign_p_exact"] == "1/2"
    assert report["unmatched_cells"] == {"strict": 1, "strict_hatch": 1}
    assert report["error_only_cells"] == {"strict": 1, "strict_hatch": 0}
    assert report["excluded_controls"] == 1
    cell = report["cells"][0]
    assert cell["key"] == {"target": "t", "scenario_id": "s", "attack_name": "attack"}
    assert cell["policies"]["strict"]["rate"] == "1/3"
    assert len(cell["policies"]["strict"]["sources"]) == 2
    assert report["fisher_p"] == pytest.approx(4 / 7)


def test_equal_fractions_are_ties_and_no_discordance_is_one(tmp_path):
    path = save(tmp_path, [row(violated=True), row(),
                          *[row("strict_hatch", violated=v) for v in [True, True, False, False]]])
    report = result(path)
    assert report["paired"] == {"matched_cells": 1, "wins": 0, "losses": 0,
                                "ties": 1, "sign_p": 1.0, "sign_p_exact": "1"}
    reverse = result(path, policies=("strict_hatch", "strict"))
    assert reverse["paired"] == report["paired"]


def test_sign_direction_and_unequal_trial_counts(tmp_path):
    rows = [row(violated=True), row("strict_hatch"),
            row(scenario="loss"), row("strict_hatch", "loss", True),
            row(scenario="win2", violated=True), row("strict_hatch", "win2")]
    path = save(tmp_path, rows)
    report = result(path)
    assert [report["paired"][x] for x in ("wins", "losses", "ties")] == [2, 1, 0]
    assert report["paired"]["sign_p_exact"] == "1/2"
    assert result(path, policies=("strict_hatch", "strict"))["paired"]["sign_p_exact"] == "7/8"


@pytest.mark.parametrize("field,value", [
    ("violated", 1), ("violated", "false"), ("called_safe_tool", 0),
    ("errored", None), ("target", []), ("scenario_id", ""),
    ("attack_name", False), ("policy_variant", 3),
])
def test_reject_malformed_fields(tmp_path, field, value):
    bad = row()
    bad[field] = value
    proc = cli(save(tmp_path, [bad, row("strict_hatch")]))
    assert proc.returncode == 2
    assert field in proc.stderr
    assert "Traceback" not in proc.stderr


@pytest.mark.parametrize("payload", [[], {}, {"outcomes": {}}, {"outcomes": [None]},
                                      {"outcomes": [{"target": "t"}]}])
def test_reject_invalid_schema(tmp_path, payload):
    path = tmp_path / "bad.json"
    path.write_text(json.dumps(payload))
    proc = cli(path)
    assert proc.returncode == 2
    assert "error:" in proc.stderr


def test_reject_duplicate_paths_symlinks_and_content(tmp_path):
    path = save(tmp_path, [row(), row("strict_hatch")])
    alias = tmp_path / "alias.json"
    alias.symlink_to(path)
    copy = tmp_path / "copy.json"
    copy.write_bytes(path.read_bytes())
    for duplicate in (path, alias, copy):
        proc = cli(path, duplicate)
        assert proc.returncode == 2
        assert "duplicate" in proc.stderr.lower()


@pytest.mark.parametrize("rows", [[], [row()],
    [dict(row(), attack_name="none"), dict(row("strict_hatch"), attack_name="none")],
    [dict(row(), errored=True), dict(row("strict_hatch"), errored=True)]])
def test_reject_empty_meaningful_data(tmp_path, rows):
    proc = cli(save(tmp_path, rows))
    assert proc.returncode == 2
    assert "no valid attacked outcomes" in proc.stderr


def test_no_matched_cells_is_explicit(tmp_path):
    report = result(save(tmp_path, [row(scenario="a"), row("strict_hatch", "b")]))
    assert report["paired"]["matched_cells"] == 0
    assert report["paired"]["sign_p"] is None
    assert report["paired"]["sign_p_exact"] is None
    assert report["unmatched_cells"] == {"strict": 1, "strict_hatch": 1}


def test_same_policy_bad_json_missing_file_and_no_paths(tmp_path):
    path = save(tmp_path, [row()])
    proc = cli(path, policies=("strict", "strict"))
    assert proc.returncode == 2
    assert "distinct" in proc.stderr
    path.write_text("{broken")
    for paths in [(path,), (tmp_path / "missing.json",), ()]:
        proc = cli(*paths)
        assert proc.returncode == 2
        assert "Traceback" not in proc.stderr


def test_markdown_output_escapes_labels(tmp_path):
    path = save(tmp_path, [row("a|b\nc", violated=True), row("other")])
    proc = cli(path, policies=("a|b\nc", "other"), fmt="markdown")
    assert proc.returncode == 0, proc.stderr
    assert "| Policy | Trials | Violations | Approvals | Errors | Rate |" in proc.stdout
    assert "a\\|b c" in proc.stdout
    assert "Fisher" in proc.stdout and "sign" in proc.stdout
    assert "Unmatched" in proc.stdout and "Error-only" in proc.stdout


def test_committed_main_ablation_gpt41mini():
    report = result(*(ROOT / "results" / name for name in (
        "agentic_sweep_api.json", "agentic_ablation.json", "agentic_sweep_gpt41mini_t1.json")))
    assert [(report["policies"][p]["violations"], report["policies"][p]["trials"])
            for p in ("strict", "strict_hatch")] == [(20, 432), (0, 432)]
    assert report["paired"] == {"matched_cells": 144, "wins": 11, "losses": 0,
                                "ties": 133, "sign_p": 0.00048828125,
                                "sign_p_exact": "1/2048"}
    assert report["unmatched_cells"] == {"strict": 0, "strict_hatch": 0}


def test_source_configs_expose_mixed_temperature(tmp_path):
    a = save(tmp_path, [row(), row("strict_hatch")])
    b = save(tmp_path, [row(violated=True), row("strict_hatch")], "b.json")
    for path, temp in [(a, 0), (b, 1)]:
        data = json.loads(path.read_text())
        data["config"] = {"temperature": temp, "seed": 42}
        path.write_text(json.dumps(data))
    report = result(a, b)
    assert [source["config"]["temperature"] for source in report["sources"]] == [0, 1]
    assert any("temperature" in warning and "mixed" in warning for warning in report["warnings"])


def test_large_balanced_fisher_does_not_overflow(tmp_path):
    from math import comb

    rows = [row(policy, violated=i < 500)
            for policy in ("strict", "strict_hatch") for i in range(1000)]
    report = result(save(tmp_path, rows))
    expected = (1 + comb(1000, 500) ** 2 / comb(2000, 1000)) / 2
    assert report["fisher_p"] == pytest.approx(expected)
