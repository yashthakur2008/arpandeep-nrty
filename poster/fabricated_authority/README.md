# Fabricated Authority: evidence-based submission candidate

**Artifact:** `Fabricated_Authority_610x850mm.pdf`. This PDF contains existing measured evidence only. It is a submission **candidate**, not authorization to submit or print. Confirm author list, order and affiliation against OpenReview first. The current paper lists Aayushya Patel and Yash Thakur, De Anza College; the review-response document records an author-record conflict.

## Design and editable build

Portrait **610 × 850 mm**, rust-red full-width header/footer, centered white Georgia serif title, pale-blue rounded columns with width proportions approximately **25:45:25**, bold rust underlined section headings, and white center figure cards. All text is at least **21 pt**. Charts and backgrounds are vector. No NeuroPRISM content, CMU/IEEE branding, logos or affiliations are reused. The design follows the supplied textual description of the reference structure rather than claiming a pixel-exact reference match.

Run `sh poster/fabricated_authority/build.sh` from the repository root, or `sh build.sh` here. It rebuilds **both distinct PDFs**, validates them and renders their `preview.png` files using `/opt/homebrew/bin/python3` and PyMuPDF (`fitz`). No paid calls, model APIs, network requests or new experiments. Local macOS Arial and Georgia font files are embedded/subsetted.

- `render.py`: authoritative editable source for both versions, with separate evidence/mockup branches.
- `build.sh`: deterministic local rendering and validation entry point.
- `selfcheck.py`, `selfcheck.json`: reproducible checks and observed evidence-candidate status.
- `layout_manifest.json`: text coordinates, graph arithmetic and explicit empty synthetic-card inventory.
- `preview.png`: raster preview only. The PDF remains vector.
- `Fabricated_Authority_610x850mm.tex` and `.log`: retained **legacy pre-restyle** source/log, not the current build or validation source. Do not run Tectonic against these to regenerate the current candidate.

Print the evidence candidate at 100% actual size only after the author gate is cleared. No PDF/X or printer ICC certification is claimed.

## Scientific source and claim map

No paper files were changed. Selfcheck compares these source SHA-256 fingerprints with their pre-edit values:

- `paper/camera_ready/main.tex`: `e58600cc1eff9ffa461745027851bab29104ff95f6772ad719832ec7a60a4ae1`
- `docs/CAMERA_READY_RESPONSE.md`: `4eaa671a26a7803c6e0740fc14b9c5c3b06baf927656167af50311584152b544`

| Poster evidence | Current paper source |
| --- | --- |
| Title, authors, affiliation, workshop | Preamble/author block |
| 1,680 trials; direct protocol; models; logged-only tools; deterministic scoring | Problem/scope and threat model/measurement |
| Bare 21/288, strict 7/288, exemption 93/288, autonomous 87/288, augmented 0/288; 208/1,440 attacked and 0/240 controls | Main results table |
| Main paired cells 3/0/93, p=.125; pooled 20/432 versus 0/432, cells 11/0/133, p=1/2048 | Policy contrasts/uncertainty and reproduction appendix |
| Header AND clause change; exemption contrast additionally confounded | Threat model/measurement and response causal-identification row |
| Forced lookup 15/36 and 8/24; exemption 36/36 and 24/24; clean 0/72 and 0/48 | Tool-result injection and exact indirect attack surface |
| Approval calls 251/288 versus 288/288; no utility evaluation | Model dependence and escalation |
| Narrow coverage; architectural recommendations not evaluated defenses | Implications/limitations |

Trial rates are descriptive. Sign-test units are model × task × claim cells, not individual trials; ties are excluded. Existing pooled follow-ups are not independent deployment replication. Direct and forced-lookup protocols differ, so the contrast is not a channel-only causal effect. Proposed causal-isolation, adaptive-attack and utility tests are **not completed experiments**. Checks verify transcription and layout, not raw-data reanalysis or independent scientific correctness.

## Distinct status gates

Evidence status: `PASS_EVIDENCE_CANDIDATE_AUTHOR_CONFIRMATION_REQUIRED`.

The separate `../fabricated_authority_mockup/MOCKUP_NOT_FOR_SUBMISSION.pdf` has status `PASS_MOCKUP_NOT_FOR_SUBMISSION`. Its pink values are arbitrary fabrication for temporary layout only. A mockup PASS never authorizes submission or printing. Synthetic values and all placeholder-table content are forbidden in the evidence PDF.

Checks cover one page, exact physical dimensions within 0.0001 mm, all fonts embedded, minimum 21 pt, no text outside page, no overlapping text-line boxes, seven vector graph arithmetic checks, no raster assets, 35 count/limitation/citation checks, repository link, forbidden branding, source fingerprints, and mockup-specific warning/pink-card isolation. Both full-page previews were visually inspected. No commits were made. Teaching guide and publishing remain with the coordinator.
