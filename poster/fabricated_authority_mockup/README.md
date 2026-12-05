# MOCKUP — DO NOT SUBMIT OR PRINT

`MOCKUP_NOT_FOR_SUBMISSION.pdf` is a **temporary layout demonstration**, never a research result or a submission candidate. Header and footer both state **MOCKUP — DO NOT SUBMIT OR PRINT**.

The right-column conclusions are replaced only in this version by a conspicuous pink placeholder table. Each of its three cards repeats **FABRICATED PLACEHOLDER — NOT MEASURED**:

| Arbitrary layout condition | Arbitrary mock count, not measured |
| --- | --- |
| Clause-only | 12/100 |
| Header-only | 18/100 |
| Matched baseline | 20/100 |

These values are arbitrary, **not predictions**, and have no claimed experiment, study, uncertainty estimate or p-value. Existing measured evidence remains separately labeled in the center white cards, including its genuine paper-reported tests. No significance test belongs to the pink placeholder table.

The evidence-only alternative is `../fabricated_authority/Fabricated_Authority_610x850mm.pdf`.

## Build and checks

Run `sh build.sh` here to rebuild/validate both versions via the shared authoritative `../fabricated_authority/render.py`. Run `/opt/homebrew/bin/python3 selfcheck.py` here for the mockup-only validator. `preview.png` is the local fitz rendering; `layout_manifest.json` inventories all three synthetic cards.

Expected status: **`PASS_MOCKUP_NOT_FOR_SUBMISSION`** in `selfcheck.json`. This is only a layout/safety-check result, never permission to submit or print. Checks require two header/footer warnings, the full fabricated label on every pink card, correct arbitrary-value transcription, no synthetic p-values, no conclusions section, and physical/font/vector/bounds/line-overlap checks shared with the evidence poster. The full-page preview was visually inspected.

610 × 850 mm; all typography at least 21 pt; vector charts; embedded fonts. No paid calls, new experiments, paper changes or commits. Author metadata remains subject to the evidence folder's OpenReview confirmation gate.
