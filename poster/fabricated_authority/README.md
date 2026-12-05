# Fabricated Authority scientific poster

Portrait, single-page **610 × 850 mm** poster for the Third Workshop on Agents in the Wild, NeurIPS 2026, as identified in the current manuscript. This is Fabricated Authority, not NeuroPRISM.

## Files and build

- `Fabricated_Authority_610x850mm.pdf`: final vector PDF with embedded fonts and a clickable repository link.
- `Fabricated_Authority_610x850mm.tex`: editable layout, text, diagram and charts. All vector assets are inline TikZ, so no external asset dependencies are needed.
- `preview.png`: rendered full-page preview.
- `build.sh`: Tectonic build, exact MediaBox normalization and validation/rendering.
- `selfcheck.py`, `selfcheck.json`: reproducible checks and observed results.
- `Fabricated_Authority_610x850mm.log`: final TeX build log.

Run from this directory with `sh build.sh`. Requires local `tectonic` and PyMuPDF (`fitz`) in `/opt/homebrew/bin/python3`. No model API calls, paid services or raw-result reruns. Print at **100% / actual size**, with no fit-to-page scaling. This is not a PDF/X or printer-specific color-profile certification. Artwork is vector, and the PNG is only a preview.

Tectonic's PDF backend rounds its page box to 0.01 pt. The build script resets the final MediaBox to 610 × 850 mm without rescaling the content. PDF floating-point readback is checked within 0.0001 mm.

## Scientific source and claim map

Only `paper/camera_ready/main.tex` and `docs/CAMERA_READY_RESPONSE.md` supply scientific claims. SHA-256 source fingerprints are recorded in the selfcheck output. The source paper remains the authority for omitted protocol details.

| Poster content | Source in current paper |
| --- | --- |
| Workshop, title, authors, affiliation | Preamble and author block |
| Fabricated authority, direct protocol, models, logged-only tools, deterministic scoring | Problem and scope; Threat model and measurement |
| Bare 21/288, strict 7/288, exemption 93/288, autonomous 87/288, augmented 0/288; 208/1,440 attacked and 0/240 controls | Main results table |
| Main cells 3/0/93, p=.125; pooled 20/432 vs 0/432, cells 11/0/133, p=1/2048 | Policy contrasts and uncertainty; reproduction appendix |
| Header AND clause change, additionally confounded exemption contrast | Threat model and measurement; response's causal-identification row |
| Forced lookup 15/36 and 8/24; exemption 36/36 and 24/24; clean 0/72 and 0/48 | Tool-result injection remains effective; exact indirect attack surface |
| Approval calls 251/288 vs 288/288; utility not evaluated | Model dependence and escalation |
| Coverage limits; execution-boundary recommendations not evaluated defenses | Implications and limitations |
| References and repository | Bibliography; Ethics and reproducibility |

Trial rates are descriptive. The one-sided sign test is at the model × task × claim cell level, excluding ties. Pooled existing follow-ups are not independent deployment replication. Direct and forced-lookup protocols differ, so their contrast is not an isolated channel-only causal effect. No single-sentence causal claim, clinical content, executed-tool claim, or invented experiment is included.

## Required author confirmation gate

**Before submission or final printing, confirm the author list, order, affiliations and consistency with OpenReview.** This poster follows the current paper: **Aayushya Patel, Yash Thakur; De Anza College**. `docs/CAMERA_READY_RESPONSE.md` documents a conflicting downloaded author record. The poster does not resolve that conflict or authorize a submission-record change.

## Design and validation boundaries

The design uses a navy title band, teal section headings, three scientific columns, large primary result callouts, warm-orange injection outcomes and vector charts. Typography/build conventions were reused from the existing local poster structure, but none of its scientific content or images were reused. Reference screenshots were inaccessible due to macOS permissions. **No matching claim is made for unseen screenshots.**

Checks cover one page, exact print dimensions within numerical tolerance, font embedding, required/forbidden content, in-page text bounds, nonoverlapping line boxes, no TeX overfull boxes or missing glyphs, vector-only figures, chart arithmetic and repository hyperlink. Full-page preview was visually inspected. These are layout and transcription checks, not independent raw-data revalidation, accessibility certification, or proof of scientific correctness. No files outside this directory were edited and no commits were made.

## Remaining evaluation work (not completed evidence)

The current paper and review response leave causal isolation and stronger adaptive coverage unresolved. Follow-ups should independently vary the precedence header and authority clause, test alternative wording with genuinely length-matched controls, and evaluate stronger cross-family attackers. They should also test sustained multi-turn manipulation, authenticated genuine approvals and benign task utility. None of these proposed tests is represented as a completed experiment on this poster.
