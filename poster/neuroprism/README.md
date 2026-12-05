# NeuroPRISM portrait print layout

## Deliverables and build

- `NeuroPRISM_610x850mm.pdf`: one-page **610 × 850 mm** portrait PDF.
- `NeuroPRISM_610x850mm.tex`: editable LaTeX/TikZ source with relative asset paths.
- `assets/`: local copies of original evidence/hardware images plus two derived crops.
- `preview.png`: raster overview for visual review, not the print master.
- `selfcheck.py` / `selfcheck.json`: reproducible technical/content checks and results.

From this directory:

```sh
/opt/homebrew/bin/tectonic --keep-logs NeuroPRISM_610x850mm.tex
python3 selfcheck.py
```

Tectonic resolves the standard TeX packages and Latin Modern fonts through its bundle/cache. Internet access may be needed for an uncached first build. Font names reference bundled font files, not machine-specific macOS fonts. The optional self-check uses the already-installed PyMuPDF package. No new Python dependency was installed. No PPTX is included; the TeX source is the editable master.

## Print specifications

- Exact nominal paper size: 610 mm wide × 850 mm high (24.016 × 33.465 inches).
- Single page, PDF 1.7 with embedded fonts. Standard RGB PDF, **not certified PDF/X**.
- No printer-specific bleed, crop marks, CMYK profile, or finishing requirements were assumed. The top burgundy band reaches the page edge. Ask the printer whether it needs bleed for that edge, and do not scale to A1 or another stock size.
- Main body type: 23–26 TeX points, section headings 30 pt, captions/footer 18–19 pt. Title 73 pt. Superscript affiliation markers are intentionally smaller. PDF typographic points differ slightly from TeX points (factor 72/72.27).
- Original raster plots were cropped and enlarged rather than redrawn from unavailable data. Labels remain legible, but their effective resolution is approximately 75–90 dpi. Hardware imagery is higher resolution. See `selfcheck.json` for exact placed resolutions. Do not mistake interpolation/upscaling for additional scientific detail. Vector originals or high-resolution exports are preferable before large-format printing.

## Provenance and claim handling

The title block follows the **current linked Canva design as visually inspected by the coordinating agent**, which reported: **Yash Thakur; Computer Science Department and Neuroscience Institute, Carnegie Mellon University; mentors Dr. Tai-Sing Lee and Dr. Yuvraj Agarwal**. This builder did not independently inspect that browser view. Final author approval of that exact affiliation and mentor wording is needed. No logos or endorsements were added.

**Attribution conflict:** the separately inspected local `/Users/yashthakur/Downloads/NeuroPRISM_URTC_Poster_Final.pdf` is an older export, not a snapshot of the current Canva design. It names Aayushya Patel, Yash Thakur, and Pranav Burra at Cupertino High School, with mentor Sohail H. Zaidi. The repository build script lists IntelliScience Institute instead. Those older header attributions were superseded by the current Canva attribution supplied by the coordinator. The coordinator confirmed that the current Canva design acknowledges all four: Dr. Tai-Sing Lee, Dr. Yuvraj Agarwal, Dr. Sohail H. Zaidi, and Tarkeshwar Thakur. All four are retained.

Scientific numbers were cross-checked for consistency against the older local PDF, the existing figure assets, and the current `build_poster.py` / `verify_claims.py` source. The requested raw archive `/Users/yashthakur/Downloads/LUMEN_Project_Archive 2` **does not exist on this host**. The original verification script cannot therefore be rerun against its underlying reports and protocol. This is an adaptation of inherited evidence, not an independent reanalysis or raw-data validation.

Preserved: 127 trials, 3 healthy adults, win/loss/neutral counts 57/12/58; early/late correlation r = .78; 2.7–4.2× reduction in late-window SEM; omnibus p = .48; residual 95% bootstrap intervals including zero. The SEM table retains the displayed original rounded values and ratios. The values are not independently recomputed from raw trials. CI narrowing is not described as established power, clinical validation, or proof of absence of reward effects.

The older named local PDF and build script both state a **66% target-hit rate**. The supplied handoff mentioned a possible **60%** alternative. Without the raw protocol, the correct experimental target cannot be resolved independently, so no hit-rate percentage appears on this poster. Resolve this before reintroducing that number.

The supplied `headset_front.png` appears to be a rendered headset view, not a verified photograph. It is used as the real supplied headset asset, not the `cad_placeholder.png` placeholder. The caption deliberately says “Headset view.” `eye_tracking.png` is the original tracking image. No placeholder, fabricated CAD, fabricated logo, or new data plot was generated.

Evidence crops preserve all points, axes and tick labels in the selected panels:
- `early_late_panel.png`: `fig_confound.png`, crop `(1342, 188, 2058, 815)`.
- `residual_panel.png`: `fig_correction.png`, crop `(1403, 188, 2057, 930)`.

The original multi-panel titles and panel headings were removed because some state stronger conclusions than the pilot supports. New captions distinguish lack of established reward effects from proof that no effect exists. No clinical prevalence claim is included, so the condensed poster does not reproduce the original background bibliography. Full background references remain in the older local poster PDF.

## Outstanding approvals / needs

1. Author confirmation of affiliation, exact intended hit-rate protocol, and use of the supplied headset render.
2. Restore/access the raw archive for independent scientific verification. No patient validation has been shown.
3. Obtain vector or higher-resolution original evidence plots where possible.
4. Final human visual proof at print scale and printer confirmation of bleed, stock, colour profile, and output requirements.

Only the physical format is adapted. No AIWILD presentation/acceptance, URTC presentation, or unrelated Fabricated Authority research is claimed. All generated files are confined to `print_ready/`; no originals were overwritten, and no commits, branch changes, or publishing were performed.
