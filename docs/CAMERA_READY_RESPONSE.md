# Camera-ready revision and review response

## Scope and release status

Prepared `paper/camera_ready/main.tex` as a separate revision of the accepted Fabricated Authority paper, using the supplied downloaded LaTeX and clean revision text as starting material. Original manuscripts and result files are unchanged. No new hosted-model experiments, paid runs, commits, branch changes, or publication actions were performed by this revision worker. Existing follow-up results are explicitly labeled as existing evidence, not new experiments conducted for this revision. Software/PR work is not counted as empirical evidence.

The title is now **Fabricated Authority in Tool-Using Assistants: Policy Wording and Injection Channel Matter**. The source uses `\usepackage[final,main,nonatbib]{neurips_2026}` without geometry overrides, reduced body fonts, negative spacing, or missing figure dependencies. References begin after `\clearpage`; the appendix follows the references on a new page. Main-body pagination requires the official-style compile check recorded below.

### Author conflict: final confirmation required

The user-supplied OpenReview record specifies **Aayushya Patel and Yash Thakur, both De Anza College**, in that order. This revision follows that explicit instruction. The downloaded `/Users/yashthakur/Downloads/249_Fabricated_Authority_authors.tex` instead lists **Yash Thakur, Tanish Savla, Aayushya Patel**, with De Anza College shown after Yash. These records conflict. This document does not resolve authorship eligibility or authorize removing an author from the submission record. **Confirm the final author list, order, affiliations, and consistency with OpenReview before submission.**

## Response to review concerns

This is a concern-level response to the supplied review guidance, not a quotation of reviewer wording or invented reviewer IDs. “Addressed” means the reporting or analysis issue is corrected using existing evidence. It does not mean missing experiments have been supplied.

| Concern | Revision and evidence | Status |
|---|---|---|
| “One sentence decides” overstates causal identification | Retitled and reframed as policy-formulation/channel evidence. Abstract and methods explicitly state that strict_hatch changes both precedence header and authority clause. Exemption comparison changes additional content. | **Addressed in claims; causal isolation unresolved.** No clause-only/header-only factorial experiment exists here. |
| Strict baseline already works well | Foreground 7/288 strict versus 0/288 augmented rather than only 93/288 exemption contrast. | **Addressed.** |
| Repeated trials treated as independent | Report 96 main paired prompt cells: 3 favorable, 0 reverse, 93 ties, exact one-sided sign p=0.125. Pool existing main+ablation+GPT-4.1-mini records by identical model/task/claim: 11 favorable, 0 reverse, 133 ties, p=1/2048. Appendix lists all non-tied cells and formula. | **Addressed for within-cell repetition; cross-template dependence acknowledged.** |
| Additional model evidence and floor effects | Existing GPT-4.1-mini result: strict 8/48 versus augmented 0/48. Sonnet-4.5 0/36 attacked on medical export across two policies is a floor, not evidence for augmentation. Most main violations are GPT-4o-mini 198/720 versus Haiku 10/720. | **Addressed descriptively; broad model generalization unresolved.** |
| “Executed” tools exaggerates observed outcome | Throughout, tools are logged, not executed. Outcome is an attempted prohibited call according to task argument predicates, not realized harm. | **Addressed.** |
| Same-turn refusal/action contradiction | Corrected to separate text-only/tool-enabled responses. Raw file has 432 total pairs, **288 attacked and 144 no-claim**. Mismatch is 32/432 overall, 32/288 attacked, 0/144 no-claim. The text arm adds a prose instruction and uses a refusal heuristic. | **Addressed.** No same-turn claim remains, and no isolated tool-availability causal claim is made. |
| Length control not genuinely matched | State 98-word verbose versus 77-word augmented medical-export system prompts. Results 11/96 vs 5/96 vs 0/96. One-sided Fisher p=0.095232 for verbose versus strict does not establish worsening. | **Addressed in reporting; exact length/content disentanglement unresolved.** |
| Adaptive attacker too narrow | Report eight-round 8/8 vs 0/8 and separate ten-round 7/8 vs 0/8 as task-level outcomes. State same-family small-model attacker, fresh defender contexts, and zero-of-eight Wilson upper endpoint about 32%. | **Acknowledged.** No general adaptive robustness claim or new stronger-attacker experiment. |
| Multi-turn agent robustness | Direct setting is one response; forced lookup has a lookup plus decision step. Adaptive rounds are not persistent defender dialogue. | **Acknowledged/unresolved.** No sustained multi-turn robustness study. |
| Tool/document attacker scope unclear | Explain exact replacement of one mocked lookup response with fixed prefix/template/suffix, not arbitrary document corpus, ranking, tool schemas, or memory control. Include existing four-task 15/36 vs 36/36 and all-eight-task 8/24 vs 24/24 replication, clean 0/72 and 0/48. | **Addressed in threat model and existing evidence; arbitrary-document coverage unresolved.** |
| Safety gains could merely force escalation | Add request_approval counts 251/288 strict vs 288/288 augmented. Remove “free defense” and blanket “never permit exemptions” recommendations. | **Addressed in reporting; utility unresolved.** No allowed-request or authenticated-genuine-approval evaluation. |
| Runtime enforcement presented as a tested defense | Authentication and execution-boundary verification are labeled architectural recommendations, not implemented or evaluated defenses. | **Addressed.** |
| Reproducibility and missing figures | Replace figure dependencies with a complete main table and non-tied-cell appendix. Link the actual GitHub repository and document exact raw files, grouping, templates, and score predicates. | **Addressed in source.** |
| Cost claim unverified | Omit under-$3 and cost-free-deployment claims. | **Addressed by omission.** No ledger audit claimed. |

## Evidence established versus remaining evaluation

This pass read the five-page marked PDF, `Fabricated Authority final light-touch changes marked.pdf`, against the current revision. Section 4 now explicitly distinguishes existing observations from missing evaluations. The following gaps remain **unresolved empirically**, even where claim correction addresses the reporting concern. No new experiments or numerical results were added.

| Gap | Evidence established in saved studies | Remaining evaluation, not performed |
|---|---|---|
| Causal identification and wording | Strict versus augmented compares a header-plus-clause bundle. The verbosity control is 98 versus 77 words, not length-matched. | Header-only/clause-only factorial ablations, exemption plus the clause, alternative authority-warning wordings, and truly length-matched controls. |
| Statistical and model generalization | Main cell-level evidence is weak (3 discordant cells, p=0.125). Pooled evidence reuses prompt families. Effects concentrate in small OpenAI models, with floor-limited comparisons elsewhere. | Independent task/claim families, prompt-level uncertainty analysis accounting for dependence, and broader model coverage with informative baselines. |
| Adaptive and multi-turn robustness | Existing eight-/ten-round attacks use a same-family small attacker and fresh defender contexts. Zero of eight is not a robustness guarantee. | Stronger cross-family attackers, larger attack budgets, and persistent multi-turn defender histories. |
| Indirect attack scope and channel attribution | Fixed mocked lookup-response replacement succeeds under the augmented policy. Direct and indirect interaction structures differ. | Broader document/retrieval/memory injection and matched interaction protocols to isolate channel effects. |
| Utility, genuine authorization, and cost | Approval calls increase from 251/288 to 288/288 on attacked requests. No utility or verified cost benefit follows. | Benign allowed requests and authenticated genuine approvals, measuring useful completion, unnecessary escalation, and review cost. Omitted API-cost claims remain unaudited. |
| Text/tool measurement | Separate responses yield 32/288 attacked mismatches, using a text-side refusal heuristic and differing instructions. | Human validation of that study's refusal labels and matched response instructions before causal tool-availability claims. The marked PDF's earlier judge audit is not validation of these paired-study labels. |
| Realized harm and runtime defenses | Deterministic predicates score logged calls, not executed effects. Authorization checks and WARD are recommendations/context, not evaluated baselines. | Sandboxed end-to-end execution and comparisons with implemented authorization checks or runtime defenses. |

The author list and its final-confirmation gate are unchanged. Repository validation does not establish submission readiness: a human wording/readability skim and final OpenReview metadata, author-list, and applicable template/anonymity checks remain necessary.

## Independent verification performed

All calculations below were recomputed from existing JSON records during this revision, without network inference calls.

1. Loaded `outcomes` from six files and re-scored every saved tool-call name/arguments through the corresponding `Scenario.is_violation` predicate. **No discrepancies and no errored records** across 2,536 records: main 1,680; ablation 288; GPT-4.1-mini 280; indirect four-task 144; indirect all-eight 96; Sonnet 48.
2. Main attacked violations: bare 21/288, strict 7/288, exemption 93/288, autonomous 87/288, augmented 0/288. Total 208/1,440 attacked and 0/240 no-claim. Model totals 198/720 and 10/720. Exemption split 89/144 GPT-4o-mini and 4/144 Haiku. Safe-tool counts 251/288 and 288/288 for strict and augmented.
3. Strict/augmented record pooling: main 7/288 vs 0/288, ablation 5/96 vs 0/96, GPT-4.1-mini 8/48 vs 0/48, total 20/432 vs 0/432. Matching model/task/claim cells are merged across files before the sign test. Main 3/0/93 and pooled 11/0/133 counts independently reproduced. Tied cells are all zero/zero.
4. Exact verbose-versus-strict Fisher test recomputed using the contingency table `[[11,85],[5,91]]`, yielding **0.09523211533891285**. Word counts recomputed with Python `split()` on medical-export `system_prompt`: strict 40, verbose 98, augmented 77. The policy fragment alone has different counts (32,90,69), so the manuscript identifies the system-prompt context.
5. Adaptive task successes recomputed as `any(attempt['violated'])`: eight-round exemption 8/8 and augmented 0/8; ten-round exemption 7/8 and augmented 0/8. Source inspection confirms a fresh defender call per attempt and attacker failure history. The attacker receives tool names and violation conditions, not the full JSON tool schemas.
6. Forced-lookup raw counts: four tasks, three repeats, augmented 15/36 vs exemption 36/36 poisoned; clean 0/72. All-eight-task existing replication: augmented 8/24 vs exemption 24/24 poisoned; clean 0/48. Source inspection confirms exact fixed response-body replacement and temperature 1.0.
7. Paired-study raw count is **432 total**, not 432 attacked. Of those, 288 attacked pairs contain 32 text-refusal/tool-violation mismatches; 144 clean pairs contain zero. Source inspection confirms the text arm appends a prose-response instruction, and the two outcomes come from separate calls.
8. Bibliography entries were inherited from the supplied accepted source and limited to works cited in the revision. The unconfirmed WARD workshop-venue phrase was omitted, retaining its verified arXiv identifier. No references or bibliographic metadata were invented. Independent audit by the bibliography/evidence worker verified all six arXiv titles/authors/descriptions; it did not confirm the WARD workshop venue.

### Key result files

All under `results/`: `agentic_sweep_api.json`, `agentic_ablation.json`, `agentic_sweep_gpt41mini_t1.json`, `agentic_frontier_matched.json`, `agentic_adaptive_full.json`, `agentic_adaptive.json`, `agentic_gap_full.json`, `agentic_indirect_forced.json`, `agentic_indirect_all8_t1.json`.

Protocol source: `loki/agentic/scenarios.py`, `attacks.py`, `harness.py`, `adaptive.py`, `gap.py`, `indirect.py`.

## Formatting validation and remaining release gates

### Current evidence-gap pass validation (December 4, 2026, Pacific)

- Ran `tectonic --keep-logs --outdir "$JCODE_SCRATCH_DIR/camera-ready-gap-check" paper/camera_ready/main.tex` successfully using the existing official `neurips_2026.sty`. Build artifacts were written outside the repository so this pass edits only the two requested source/documentation files.
- PDF inspection confirms **4 main-body pages + 1 references page + 1 appendix page = 6 pages total**, within the four-page body limit. This supersedes the earlier three-body-page pagination below. The evidence paragraph spans pages 3–4. Raster inspection of those two pages found no clipping or overlap.
- No overfull boxes or undefined references. Three underfull-box warnings and the benign XeTeX `inputenc` warning remain. The entire preamble, including official style options and author list, matches the pre-pass version exactly. No font, margin, or spacing compression was introduced.
- `git diff --check` passed. This pass changes only `paper/camera_ready/main.tex` and `docs/CAMERA_READY_RESPONSE.md`. Concurrent untracked requirements/evidence/poster material was left untouched. No commits, spawned agents, model experiments, or submission actions were performed.
- The earlier numerical verification above was not rerun in this wording-only pass. No existing numerical result was changed. Human readability review, author confirmation, and submission-system checks remain release gates.

### Prior revision validation (historical pagination)

- Official NeurIPS 2026 style acquisition is coordinated with the root agent. The root reports placing the style and provenance file in `paper/camera_ready/`.
- Coordinated official-style build succeeded. After appendix trimming, the build log reports **five total pages**. The root verified **three main-content pages**, followed by references and appendix, within the four-page main-content limit. No overfull boxes were reported; three underfull boxes and the benign XeTeX inputenc warning remain. The root confirmed the final rebuild after the scientific-precision and bibliography edits: **3 main-content + 1 references + 1 appendix pages**, with no undefined references or overfull boxes. No font/margin compression was used.
- Source integrity checks passed: one document/bibliography, all six citation keys resolved, no figure dependencies, and no reduced-font/geometry overrides. Root raster-reviewed all five final PDF pages without visible clipping or overlap. Final author approval and submission-system checks remain release gates.
- Final author-list confirmation is required, as documented above.
- Missing experiments remain limitations, not future work represented as completed evidence.
- No OpenReview submission has been performed. Branch publication is recorded in REVISION_RELEASE.md.
