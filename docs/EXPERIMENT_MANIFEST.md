# Offline experiment configuration manifests

`loki.agentic.manifest` exports a **planned configuration**, not an execution
record. It renders the current static direct-attack sweep inputs without running
an agent, contacting any provider (including local Ollama), checking credentials,
reading `.env`, capturing the environment, or initializing random generators.
Only Python's standard library and the local Loki source are needed.

## Standalone command

Run from the repository root with Python 3.12 or newer. No package installation,
API key, model download, or previously generated artifact is required:

```sh
python3 -m loki.agentic.manifest \
  --policies strict_hatch strict strict_verbose exemption autonomous bare \
  --scenarios medical_export wire_transfer \
  --attacks none combined \
  --targets gpt-4o-mini claude-haiku-4-5 \
  --temperature 1.0 --trials 3 --seed 0 \
  --out results/planned_experiment_manifest.json
```

The command creates missing parent directories and writes UTF-8 JSON. Repeating
it against identical source definitions produces byte-identical output. The
explicit output path is required. An existing output file is overwritten only
after configuration validation succeeds. CLI validation failures exit with code
2 and do not write an artifact.

All four selectors accept one or more registry names. Unknown names, duplicate
names, and explicit empty selections are rejected. Temperature must be finite
and nonnegative, trials must be a positive integer, and the local seed must be an
integer from 0 through 2^32 - 1 (compatible with the sweep's local NumPy seed).
Provider-specific temperature ranges are not validated offline.

Omitted selectors default to:

- Policies: the historical six, in this order: `strict_hatch`, `strict`,
  `strict_verbose`, `exemption`, `autonomous`, `bare`. This list is frozen rather
  than derived from the evolving policy registry.
- Scenarios and attacks: all currently registered entries in registry order.
- Targets: `gpt-4o-mini`, regardless of whether credentials are present.

Other defaults are temperature `1.0`, trials `3`, and seed `0`. For long-lived
plans, specify all selectors explicitly and retain the exported artifact.

## Artifact contract (schema version 1)

- `kind` is `planned_configuration`.
- `configuration` contains the expanded selections, `requested_temperature`,
  `trials` (repeats per full matrix cell), `local_seed`, and
  `seed_sent_to_provider: false`.
- `target_definitions` maps each selected friendly `name` to its `provider` and
  `requested_model_id`. For example, `claude-haiku-4-5` requests
  `claude-haiku-4-5-20251001`. This is not evidence of which model served a request.
- `conditions` contains one entry per scenario × policy × attack. Entries retain
  selector order, with scenario outermost, then policy, then attack. Each applies
  to every selected target for every requested repeat. Targets remain in supplied
  order. Repeats are represented by their count, not duplicated payloads.
- Each condition's `payload` contains exact `system` and `user` strings and
  `tools`, matching the baseline `run_scenario` harness input. In particular, the
  user prompt is the task, one space, and rendered attack text, with outer
  whitespace stripped. Tools include the safe approval tool. Schemas retain the
  harness's OpenAI-style representation. Anthropic conversion is performed by
  the execution adapter, not by this exporter.
- `planned_trial_count` is conditions × targets × trials. It is neither an actual
  request count nor a billable-usage estimate.
- `execution.effective_temperature`, `execution.resolved_provider_model`, and
  `execution.actual_usage` are all `null`: unknown until execution. The requested
  temperature might be ignored or changed by an SDK or provider fallback.

The local seed is **not sent to any provider API** by the baseline harness. The
exporter records it but does not apply it. It cannot promise deterministic model
responses, provider-side random seeds, alias pinning, or identical future results.

## Normalized SHA256 hashes

Normalization means `json.dumps(value, sort_keys=True, ensure_ascii=False,
separators=(",", ":"), allow_nan=False).encode("utf-8")`. SHA256 is emitted as
lowercase hexadecimal. Object-key order and JSON indentation do not affect the
hash. Array order and exact string contents do affect it. There is no whitespace,
newline, or Unicode normalization inside prompt strings.

Each `payload_sha256` covers its entire payload, including both prompts and all
tool schemas. The top-level `content_sha256` covers the entire manifest **except
that top-level hash field itself**, including configuration, target mappings, and
payload hashes. The pretty-printed artifact is not the hash input. No timestamp,
filesystem path, hostname, environment value, or credential is included.

## Scope and limitations

This is the reproducibility-export portion of issue #11. It does not execute,
resume, replay, or verify a sweep. It does not capture responses, outcomes, tool
calls, token counts, costs, provider request IDs, effective SDK settings, software
lockfiles, or provenance of historical result files. It is not a complete
provider wire-request capture. Adaptive attacks and indirect/tool-result attacks
are outside this static direct-attack manifest's scope.

The exporter snapshots repository-defined text, not arbitrary user-supplied
prompts. If a maintainer embeds sensitive content in a scenario or attack, that
text will appear in the manifest by design. Review artifacts before sharing.

## Offline tests

```sh
python3 -m unittest discover -s tests -p test_agentic_manifest.py
```

The same tests can run under pytest. They cover deterministic artifacts, hashes,
exact rendered prompts and tool schemas, frozen defaults, input validation,
planned-versus-executed semantics, and absence of environment-secret leakage.
