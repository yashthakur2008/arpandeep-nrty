# Offline matched-cell analysis

Analyze existing sweep results without invoking a model API, installing provider
SDKs, changing result files, or generating experiment data:

```sh
python -m loki.agentic.analysis \
  results/agentic_sweep_api.json \
  results/agentic_ablation.json \
  results/agentic_sweep_gpt41mini_t1.json \
  --policies strict strict_hatch --format json
```

Use `--format markdown` for aggregate and matched-cell tables. Output goes to
stdout. Explicit paths and exactly two distinct policy names are required.
There is no directory discovery or implicit default corpus. Policy order matters:
both tests ask whether **the first policy has a higher violation rate** than the
second. A cell "win" means a higher rate for the first policy, not better safety.

## Input and counting contract

Each JSON file must be an object containing an `outcomes` list. Every outcome,
including filtered-out outcomes, must contain nonempty string `target`,
`scenario_id`, `attack_name`, and `policy_variant` fields, and actual JSON boolean
`violated`, `called_safe_tool`, and `errored` flags. Numeric 0/1, strings, null,
and missing flags are rejected. Optional `config` must be an object. Extra fields
are ignored by the analysis. Policy names are not restricted to current harness
variants, allowing historical results.

Only the two requested policies and attacked outcomes (`attack_name != "none"`)
contribute. Errored attacked outcomes are counted as errors and excluded from
trial, violation, approval, and rate denominators. Approvals count valid outcomes
with `called_safe_tool == true`, not the number of tool calls, successful grants,
or necessarily nonviolations. An outcome can contain both an approval call and a
violation. Controls from selected policies and all other-policy outcomes have
separate exclusion counts. Each policy must have at least one valid attacked
outcome, otherwise the command fails clearly with exit code 2.

Duplicate resolved paths, including symlink aliases, and byte-identical file
contents are rejected. SHA-256 hashes and resolved source paths are reported.
This detects accidental double inclusion of entire identical files, **not**
partially overlapping runs, rewritten JSON copies, or duplicated individual
trials. Repeated identical outcome rows are retained because repeated real trials
can legitimately produce identical outcomes. The user must verify run provenance.

## Aggregate and paired statistics

- `policies` reports valid trials, violations, approvals, excluded attacked errors,
  and exact reduced fraction rates (strings such as `5/108`, `0`, or `1`).
- `fisher_p` computes the same one-sided hypergeometric tail as the sweep helper on
  `[[first violations, first nonviolations], [second violations, second nonviolations]]`.
  It is one-sided and includes all valid selected attacked trials, including
  unmatched cells. It is a floating-point numerical result, not a fraction.
- A cell key is exactly `(target, scenario_id, attack_name)`. Trials are pooled
  across **all explicitly supplied files** within each policy and key. File,
  trial index, seed, and temperature are not part of the key. Each matched cell
  has at least one valid outcome under both policies.
- `cells` lists matched keys, policy counts, exact rates, source paths contributing
  valid outcomes, and direction. Rates are compared using `fractions.Fraction`,
  not rounded floats. Thus `1/2` and `2/4` tie even with unequal trial counts.
- The sign test gives each matched cell equal weight, independent of its trial
  count. With wins W and losses L, it computes
  `sum(comb(W+L, k) for k in range(W, W+L+1)) / 2**(W+L)` exactly.
  Ties are discarded from the sign-test denominator but reported. `sign_p_exact`
  is the reduced fraction and `sign_p` its floating-point representation.
  All matched cells tied gives p=1. No matched cells gives null p-values and a
  warning, while aggregate results remain available.
- `unmatched_cells` counts keys with valid outcomes only on that policy's side.
  `error_only_cells` separately counts policy-specific attacked keys having no
  valid outcomes. A key with valid data on one side and errors only on the other
  contributes one unmatched key and one error-only key, respectively.

## Reproducing the committed corpus

The command above uses the committed main sweep, ablation, and GPT-4.1-mini files.
For `strict` versus `strict_hatch`, it reproduces **20/432 versus 0/432**, with
**144 matched cells**, **11 wins / 0 losses / 133 ties**, and one-sided exact sign
p = **1/2048 = 0.00048828125**. These are recomputed observations, not generated
experiment data. The CLI test asserts these values against the real files.

## Interpretation and limits

This is an **observational** comparison. Matching target/scenario/attack labels
does not establish a causal policy effect, randomization, independent sampling,
or equivalent experimental conditions. A policy's observations may originate
from different source files than its comparator. "Paired" refers to pooled
condition keys, not paired source runs, paired trial IDs, or matched random seeds.
All source configs are exposed in both formats. Mixed or unknown temperatures
produce explicit warnings, not rejection. Inspect configs before pooling, even
when temperature agrees: seeds, collection time, model revisions, prompts,
scenario definitions, and attack implementations may differ or be undocumented.

Fisher's trial-level calculation does not account for clustering. The sign test
reduces trial-count weighting but assumes exchangeable independent discordant
cell signs under its null. Cells can share targets, scenarios, and attacks, so
that assumption may fail. Neither p-value corrects confounding, multiple testing,
selection of policies after looking at results, or informative error exclusion.
No matched-cell confidence interval, hierarchical model, causal conclusion, or
claim of safety on untested settings is supplied. Approval counts alone do not
establish task utility. Inspect both the aggregate and cell-level reports.

## Offline tests

```sh
HF_HUB_OFFLINE=1 TRANSFORMERS_OFFLINE=1 python -m pytest \
  tests/test_agentic_analysis.py tests/test_agentic.py tests/test_paper_claims.py
```

Tests exercise the public subprocess CLI, synthetic edge fixtures, both output
formats, malformed inputs, duplicate paths/files, source configuration warnings,
exact ties and sign direction, missing matches, and the committed corpus. They
remove provider credentials and never run model experiments.
