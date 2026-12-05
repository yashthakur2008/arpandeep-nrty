# December 2026 revision bundle

## Latest: reference-style poster and teaching guide

The visual upgrade adds a two-path attack diagram, larger percent-and-count labels on common-scale policy bars, an explicit zero marker, and model-comparison bars (198/720 versus 10/720). Both variants pass 48 rendered-content checks, 9 graph arithmetic checks and 4 diagram-edge checks. All graphics remain vector, at 610 × 850 mm with no text overlap.

The evidence poster now follows the image supplied directly in chat: rust-red header/footer, pale-blue columns, a wider center and white figure cards. Its current editable source is `poster/fabricated_authority/render.py`, not the retained legacy TeX. Run `sh poster/fabricated_authority/build.sh` to build and validate both variants. Current PDFs each have 3 embedded fonts, minimum 21 pt text, vector charts, and exact nominal 610 × 850 mm pages.

A distinct `poster/fabricated_authority_mockup/MOCKUP_NOT_FOR_SUBMISSION.pdf` contains three arbitrary pink fabricated examples. Every example says it was not measured, with non-submission warnings in both header and footer. No fabricated value is in the evidence-based poster, paper, or experimental records. The paper PDF remains byte-for-byte unchanged. This mockup must not be treated as research evidence.

`docs/PRESENTATION_GUIDE.md` provides a beginner explanation, a symposium-style talk, a short poster pitch and Q&A. Measured headline counts were rechecked against raw records. The user-facing explanation uses only measured numbers.

## December 5 update

The current Fabricated Authority PDF has **4 body + 1 references + 1 appendix pages**, within the official short-paper limit. Its new evidence-boundaries section explicitly lists all missing evaluations rather than claiming the weaknesses are experimentally resolved. The earlier 3-body-page build described below is superseded.

A separate **Fabricated Authority** workshop poster is now in `poster/fabricated_authority/Fabricated_Authority_610x850mm.pdf`, with editable source, vector charts, preview, build script and selfcheck. It is portrait 610 × 850 mm, with 6 embedded fonts, no raster images, and no detected text overflow or overlap. NeuroPRISM remains a separate artifact, not the poster for this paper.

See `DECEMBER_5_REQUIREMENTS.md` for verified deadlines, venue requirements, and the inaccessible screenshot limitation. Fresh offline statistical exports and final paper PDF validation are in `paper/camera_ready/evidence/`. The targeted suite again passed 172 tests and 37 subtests. No new hosted experiments were run.

## Earlier December 4 delivery record

This branch combines the independent implementation PRs #15, #16 and #17 with a revised Fabricated Authority paper and a separate NeuroPRISM poster. Main is not modified. NeuroPRISM is not presented as the accepted AIWILD paper.

## Deliverables
- `paper/camera_ready/main.pdf`: Fabricated Authority revision, 3 body pages, 1 references page, 1 appendix page. Editable source and official style alongside it. Build: `cd paper/camera_ready && tectonic main.tex`.
- `docs/CAMERA_READY_RESPONSE.md`: reviewer concern mapping, corrections, and remaining experimental gaps.
- `poster/neuroprism/NeuroPRISM_610x850mm.pdf`: portrait 610 × 850 mm print candidate. Editable TeX, assets, preview, README, and selfcheck alongside it. Canva original is unchanged.
- Code: opt-in policy ablations, offline experiment manifests, and paired-cell analysis. No new hosted experimental results are claimed.

## Observed verification
- Integrated targeted suite: 172 tests and 37 subtests passed, 2 existing pytest deprecation warnings. Command: `python3 -m pytest tests/test_policy_ablations.py tests/test_agentic_manifest.py tests/test_agentic_analysis.py tests/test_agentic.py tests/test_paper_claims.py -o addopts='' -q`.
- Independent paper audit re-scored 2,536 saved records with zero discrepancies. Main and pooled cell tables independently reproduced. Existing paper tests cover historical evidence, not every revised sentence.
- Final official-style paper rebuild succeeded: 5 pages, no overfull boxes or undefined references. Three underfull warnings remain. All pages raster-reviewed with no visible clipping or overlap.
- Copied poster selfcheck passed: 1 page, 609.99864 × 850.00040 mm PDF readback, 5 embedded fonts, 19 content checks. Final preview visually checked, including current Canva attribution and acknowledgments.
- Full project suite is not claimed passing: optional `datasets` dependency remains unavailable in the testing environment.

## Before submission or printing
- Confirm Fabricated Authority author list: this revision follows pasted OpenReview metadata (Aayushya Patel, Yash Thakur); downloaded TeX also listed Tanish Savla.
- Poster follows current Canva Yash Thakur/CMU attribution, not older PDF authors. Confirm attribution before print.
- Poster evidence figures are inherited raster crops at approximately 75 and 90 dpi. Obtain original vector/high-resolution figures for sharper large-format printing. No artificial upscaling is represented as added detail.
- Raw NeuroPRISM archive was unavailable, so study results were preserved from supplied sources, not independently reanalysed.
- No OpenReview submission, Canva replacement, print order, or merge to main has been performed. Confirm printer bleed/profile requirements before ordering.
