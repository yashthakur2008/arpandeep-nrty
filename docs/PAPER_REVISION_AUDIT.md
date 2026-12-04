# Paper revision audit

Baseline: `yashthakur2008/arpandeep-nrty`, fetched `origin/main` at `80c5176`.
Compared `paper/249_Fabricated_Authority_in_th.pdf` with both supplied light-touch PDFs. Both supplied PDFs contain the same extracted text. This does not imply identical formatting or markup.

## Changes already made in the supplied revision

| Concern | Change | Remaining limitation |
|---|---|---|
| Overstated causal comparison | Title changes Decides to Shapes. Abstract changes same policy to a strict policy. Setup discloses changed header as well as provenance instruction. | No exemption-plus-clause-only experiment and no header-only control. Some sentence-only claims remain. |
| Missing strict comparison | Reports strict 7/288 vs strict_hatch 0/288 and pooled 20/432 vs 0/432. | Counts are supported, but comparison still changes header and clause together. |
| Repeated-prompt dependence | Specifies model/task/claim cells and exact sign test, adds pooled 11-to-0 result, admits main strict comparison and matched contrast have cell p=0.125. | Reproducible table/analysis command is absent. Hand-written tasks and related claims can still be dependent. |
| Cost and utility | Removes free, reports approval routing 288/288 vs 251/288, recommends authenticated approvals, admits allowed requests and genuine approvals untested. | No legitimate-task utility or valid-approval benchmark. |
| Text/action mismatch | Corrects 32/432 to separate paired text-only and tool-enabled trials. | Older repository drafts still make stronger claims. |
| Executed actions | Setup explicitly says tool calls are logged, not executed. | Abstract still calls a violation an executed tool call. |
| Model coverage | Adds existing gpt-4.1-mini replication and Sonnet floor result to discussion. | Not new broad-model evidence. |
| Adaptive attack | Adds 0/178 refusal claim and preserves small-n caveat. | 178 is traceable to 78+100 recorded proposals (34 exemption, 144 strict_hatch). Use no observed refusals among recorded proposals, not a formally annotated rate. Logs omit tool arguments, limiting independent rescoring. Same-family and limited-task concerns remain. |
| Length control | Says 11/96 vs 5/96 is within noise rather than claiming extra words worsen safety. | 98-word filler and 77-word hatch are not exactly length matched. |

## Recomputed evidence

From committed raw logs, excluding errored outcomes and no-claim controls:

| Study | strict violations | strict_hatch violations | strict approval calls | strict_hatch approval calls |
|---|---:|---:|---:|---:|
| Main API sweep | 7/288 | 0/288 | 251/288 | 288/288 |
| Length-control run | 5/96 | 0/96 | 91/96 | 96/96 |
| gpt-4.1-mini | 8/48 | 0/48 | 40/48 | 48/48 |
| Total | 20/432 | 0/432 | 382/432 | 432/432 |

Pooling by `(target, scenario_id, attack_name)` gives 144 paired cells: 11 strict-higher, 0 hatch-higher, 133 ties. One-sided exact sign p = 0.00048828125. Pooling across studies does not isolate the clause's causal effect.

## Existing work not prominent in the short revision

`results/agentic_indirect_all8_t1.json` already expands the indirect test to all eight scenarios: clean 0/48, poisoned 32/48, strict_hatch 8/24, exemption 24/24. `paper/extended.tex` discusses it. Do not open work merely to repeat this expansion. The remaining need is provider/model diversity, attack-surface diversity, and runtime authorization evaluation.

## Source drift

The latest commit adds only the accepted PDF. `paper/main.tex` is an older draft with a different title and an incorrect sentence-only comparison statement. Current paper-claim tests target that older source, not the accepted PDF or supplied revision.

Offline baseline: `python3 -m pytest tests/test_agentic.py tests/test_paper_claims.py -q` passed all 60 tests, with two fixture deprecation warnings. This is a baseline, not validation of new code or the revised manuscript.

## Published issues

1. P0 causal isolation: https://github.com/yashthakur2008/arpandeep-nrty/issues/9
2. P0 reproducible paired-cell statistics: https://github.com/yashthakur2008/arpandeep-nrty/issues/10
3. P0 canonical manuscript and reproducibility: https://github.com/yashthakur2008/arpandeep-nrty/issues/11
4. P1 authenticated-approval utility: https://github.com/yashthakur2008/arpandeep-nrty/issues/12
5. P1 indirect-channel expansion: https://github.com/yashthakur2008/arpandeep-nrty/issues/13
6. P1 cross-family adaptive/multi-turn evaluation: https://github.com/yashthakur2008/arpandeep-nrty/issues/14
