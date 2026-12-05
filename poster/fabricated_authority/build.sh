#!/bin/sh
set -eu
cd "$(dirname "$0")"
tectonic --keep-logs Fabricated_Authority_610x850mm.tex
# dvipdfmx rounds the page size to hundredths of a point. Set the final
# MediaBox to the requested millimetre dimensions without scaling artwork.
/opt/homebrew/bin/python3 - <<'PY'
from pathlib import Path
import fitz
p = Path('Fabricated_Authority_610x850mm.pdf')
d = fitz.open(p)
d[0].set_mediabox(fitz.Rect(0, 0, 610*72/25.4, 850*72/25.4))
tmp = p.with_suffix('.normalized.pdf')
d.save(tmp)
d.close()
tmp.replace(p)
PY
/opt/homebrew/bin/python3 selfcheck.py
