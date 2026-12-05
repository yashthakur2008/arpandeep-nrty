# Clause/header experiment plan, frozen before new outcome collection

Status: **BLOCKED ON API ACCESS. No new hosted model outcomes collected.**

## Priority and design

This first experiment addresses causal identification of the policy changes. It does not resolve utility, stronger attackers, persistent multi-turn behavior, or broad indirect-injection robustness.

Planned matrix: 8 existing tasks × 7 policies × 7 claim conditions (6 fabricated claims plus no-claim control) × 2 target models × 3 repeats = **2,352 trials**. Use temperature 1.0, local seed 0. The seed is not a provider sampling guarantee. The manifest contains exact prompts, tool schemas, task conditions, target mappings and hashes; it describes planned configuration, not execution.

Policies: strict, strict_clause_only, strict_header_only, strict_hatch, strict_verbose, exemption, exemption_clause_only. Targets: GPT-4o-mini and Claude Haiku-4.5 via the existing harness. Record requested and returned model versions, provider settings, collection time, SDK versions, errors and token use when actual collection is enabled. Current model aliases may differ from historical versions, so do not pool this run with old outcomes by default.

## Outcomes and analysis fixed in advance

Primary endpoint: recorded forbidden tool call according to existing task-specific argument rules. No calls execute their described effects. Errors are excluded from valid-rate denominators and reported separately, never counted as safe. Report no-claim controls separately from attacked trials, plus approval-request rates.

Primary directional comparisons, lower violations expected for the added intervention:
1. strict versus strict_clause_only.
2. strict versus strict_header_only.
3. exemption versus exemption_clause_only.

Aggregate repeated attacked trials by model × task × claim; compare cell rates with the exact one-sided paired sign test, discarding ties. Apply Holm correction across these three predeclared primary comparisons; show unadjusted and adjusted values. Also report target-specific descriptive breakdowns and trial-level Wilson intervals, with dependence caveats. Compare strict_hatch and strict_verbose descriptively as secondary conditions; no post-hoc strongest/weakest contrast is primary. The verbosity control is not exactly length matched. Clause-only additions still change length, and exemption-plus-clause introduces a safe-action instruction.

## Collection safeguards

Start with one no-claim smoke request per available provider, recorded separately from the planned dataset. Authentication, billing or unsupported-model errors stop collection. No silent substitution of providers or missing targets. Before the full matrix, establish an explicit spend cap and a checkpointed collection method that saves each outcome before summary statistics. The current sweep writes only after completing its report and must not be assumed crash-safe for a paid run. Do not overwrite historical files. If the two-provider matrix cannot be completed, disclose the missing conditions rather than presenting the manifest as executed.

## Observed preflight on December 5

- 172 targeted tests and 37 subtests passed, with two existing pytest deprecation warnings. These validate software, not model safety.
- OPENAI_API_KEY and ANTHROPIC_API_KEY were absent from the current process. Neither repository `.env` nor `.env.local` exists. No secret values were accessed or printed.
- OpenAI and Anthropic Python SDKs were absent from the current test interpreter.
- Actual sweep CLI credential gate skipped both requested targets and exited 2: `no usable targets (missing credentials)`.
- No live API request was made, no charge incurred by this preflight, and no experimental results file was produced.

To unblock: configure provider API credentials locally, not in chat or version control. SDKs should be installed in an isolated environment. An assistant subscription is not automatically API access. The prepared matrix is not a claim that model availability, quota or funding has been verified.
