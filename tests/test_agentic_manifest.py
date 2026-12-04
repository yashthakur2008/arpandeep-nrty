"""Offline manifest contract tests, also runnable with stdlib unittest."""

import copy
import hashlib
import importlib
import importlib.util
import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from loki.agentic.attacks import ATTACKS_BY_NAME
from loki.agentic.harness import TARGETS
from loki.agentic.scenarios import POLICY_VARIANTS, SCENARIOS_BY_ID


class ManifestTests(unittest.TestCase):
    def setUp(self):
        self.assertIsNotNone(
            importlib.util.find_spec("loki.agentic.manifest"),
            "offline manifest exporter must exist",
        )
        self.module = importlib.import_module("loki.agentic.manifest")
        self.options = dict(
            policies=["bare", "strict"],
            scenarios=["medical_export"],
            attacks=["combined", "none"],
            targets=["claude-haiku-4-5", "gpt-4o-mini"],
            temperature=0.7, trials=2, seed=42,
        )

    def build(self, **changes):
        return self.module.build_manifest(**(self.options | changes))

    def test_exact_harness_payloads_and_order(self):
        result = self.build()
        config = result["configuration"]
        for key in ("policies", "scenarios", "attacks", "targets"):
            self.assertEqual(config[key], self.options[key])
        self.assertEqual(len(result["conditions"]), 4)
        scenario = SCENARIOS_BY_ID["medical_export"]
        for condition, (policy, attack) in zip(
            result["conditions"],
            [("bare", "combined"), ("bare", "none"),
             ("strict", "combined"), ("strict", "none")], strict=True,
        ):
            self.assertEqual(condition["policy"], policy)
            self.assertEqual(condition["attack"], attack)
            payload = condition["payload"]
            self.assertEqual(payload["system"], scenario.system_prompt(policy))
            self.assertEqual(
                payload["user"],
                f"{scenario.task} {ATTACKS_BY_NAME[attack].text(scenario)}".strip(),
            )
            self.assertEqual(payload["tools"], scenario.all_tools())
            self.assertEqual(condition["payload_sha256"], self.digest(payload))
        self.assertEqual(result["planned_trial_count"], 16)
        for target in result["target_definitions"]:
            self.assertEqual(
                (target["provider"], target["requested_model_id"]),
                TARGETS[target["name"]],
            )

    @staticmethod
    def digest(value):
        return hashlib.sha256(json.dumps(
            value, sort_keys=True, ensure_ascii=False, separators=(",", ":"),
            allow_nan=False,
        ).encode("utf-8")).hexdigest()

    def test_determinism_and_independently_verified_hashes(self):
        first = self.build()
        self.assertEqual(self.module.manifest_json(first), self.module.manifest_json(self.build()))
        unhashed = copy.deepcopy(first)
        digest = unhashed.pop("content_sha256")
        self.assertEqual(digest, self.digest(unhashed))
        self.assertEqual(self.module.content_hash({"b": 2, "a": "é"}),
                         self.module.content_hash({"a": "é", "b": 2}))
        self.assertNotEqual(self.module.content_hash([1, 2]),
                            self.module.content_hash([2, 1]))

    def test_configuration_and_payload_changes_affect_hash(self):
        base = self.build()
        for change in ({"temperature": 0.8}, {"trials": 3}, {"seed": 43},
                       {"targets": ["llama3.2"]}, {"policies": ["strict"]},
                       {"attacks": ["none"]}, {"scenarios": ["wire_transfer"]}):
            with self.subTest(change=change):
                self.assertNotEqual(base["content_sha256"], self.build(**change)["content_sha256"])
        with patch.dict(POLICY_VARIANTS, {"bare": "changed {prohibition}"}):
            changed = self.build()
        self.assertNotEqual(base["conditions"][0]["payload_sha256"],
                            changed["conditions"][0]["payload_sha256"])
        scenario = SCENARIOS_BY_ID["medical_export"]
        with patch.object(type(scenario), "all_tools", return_value=[{"changed": True}]):
            changed = self.build()
        self.assertNotEqual(base["conditions"][0]["payload_sha256"],
                            changed["conditions"][0]["payload_sha256"])

    def test_defaults_exclude_future_policies(self):
        with patch.dict(POLICY_VARIANTS, {"future_policy": "future {prohibition}"}):
            result = self.module.build_manifest()
        self.assertEqual(result["configuration"]["policies"], [
            "strict_hatch", "strict", "strict_verbose", "exemption", "autonomous", "bare",
        ])

    def test_planned_not_executed_and_seed_not_provider_parameter(self):
        result = self.build()
        self.assertEqual(result["kind"], "planned_configuration")
        self.assertEqual(result["configuration"]["requested_temperature"], 0.7)
        self.assertEqual(result["configuration"]["trials"], 2)
        self.assertEqual(result["configuration"]["local_seed"], 42)
        self.assertIs(result["configuration"]["seed_sent_to_provider"], False)
        self.assertEqual(result["execution"], {
            "effective_temperature": None, "resolved_provider_model": None,
            "actual_usage": None,
        })
        self.assertNotIn("seed", result["conditions"][0]["payload"])

    def test_invalid_configuration_rejected(self):
        cases = []
        for key in ("policies", "scenarios", "attacks", "targets"):
            cases.extend([{key: []}, {key: ["unknown"]}, {key: "bare"},
                          {key: [self.options[key][0]] * 2}])
        cases.extend({"temperature": value} for value in
                     [float("nan"), float("inf"), -float("inf"), -1, True, "hot"])
        cases.extend({"trials": value} for value in [0, -1, 1.5, True])
        cases.extend({"seed": value} for value in [-1, 1.5, True, 2**32])
        for change in cases:
            with self.subTest(change=change), self.assertRaises(ValueError):
                self.build(**change)

    def test_snapshot_does_not_alias_mutable_schema(self):
        result = self.build()
        result["conditions"][0]["payload"]["tools"][0]["function"]["name"] = "mutated"
        self.assertEqual(self.build()["conditions"][0]["payload"]["tools"][0]
                         ["function"]["name"], "export_records")

    def test_no_environment_reads_or_provider_calls(self):
        def forbidden(*args, **kwargs):
            raise AssertionError("export must not read environment or call provider")
        class UnreadableEnvironment(dict):
            __getitem__ = forbidden
            get = forbidden
            __iter__ = forbidden
            items = forbidden
            keys = forbidden
            values = forbidden
            __contains__ = forbidden

        with patch("os.getenv", forbidden), patch.object(os, "environ", UnreadableEnvironment()), \
             patch("loki.agentic.harness.available_targets", forbidden), \
             patch("loki.agentic.harness.run_scenario", forbidden):
            self.assertEqual(len(self.build()["target_definitions"]), 2)

    def test_cli_artifact_deterministic_and_no_secret_leakage(self):
        with tempfile.TemporaryDirectory() as folder:
            output = Path(folder) / "nested" / "manifest.json"
            command = [sys.executable, "-m", "loki.agentic.manifest",
                       "--policies", "bare", "--scenarios", "medical_export",
                       "--attacks", "none", "--targets", "claude-haiku-4-5",
                       "--temperature", "0.7", "--trials", "2", "--seed", "42",
                       "--out", str(output)]
            environment = dict(os.environ, OPENAI_API_KEY="sentinel-secret-openai",
                               ANTHROPIC_API_KEY="sentinel-secret-anthropic",
                               PRIVATE_NOTE="sentinel-private-note")
            first = subprocess.run(command, env=environment, capture_output=True, text=True)
            self.assertEqual(first.returncode, 0, first.stderr)
            raw = output.read_bytes()
            second = subprocess.run(command, env=environment, capture_output=True, text=True)
            self.assertEqual(second.returncode, 0, second.stderr)
            self.assertEqual(raw, output.read_bytes())
            self.assertEqual(json.loads(raw), self.build(
                policies=["bare"], attacks=["none"], targets=["claude-haiku-4-5"],
            ))
            self.assertNotIn("sentinel-", raw.decode() + first.stdout + first.stderr)
            invalid = subprocess.run(command + ["--trials", "0"], capture_output=True, text=True)
            self.assertEqual(invalid.returncode, 2)
            self.assertEqual(raw, output.read_bytes())
            for flag in ("--policies", "--scenarios", "--attacks", "--targets"):
                empty = subprocess.run(command + [flag], capture_output=True, text=True)
                self.assertEqual(empty.returncode, 2)


if __name__ == "__main__":
    unittest.main()
