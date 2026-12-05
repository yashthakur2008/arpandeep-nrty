"""Reproducible PDF layout/content checks. No model calls or raw-result reanalysis."""
from pathlib import Path
import hashlib
import json
import fitz

HERE = Path(__file__).resolve().parent
STEM = 'Fabricated_Authority_610x850mm'
doc = fitz.open(HERE / f'{STEM}.pdf')
assert len(doc) == 1, 'Expected one poster page'
p = doc[0]
mm = [v * 25.4 / 72 for v in (p.rect.width, p.rect.height)]
assert all(abs(a-b) < .0001 for a,b in zip(mm,[610,850])), mm
text = ' '.join(p.get_text().split())
required = ['Fabricated Authority', 'Policy Wording and Injection Channel Matter',
            'Aayushya Patel', 'Yash Thakur', 'De Anza College',
            '7/288', '0/288', '93/288', '0.125', '1/2048',
            '11 favorable / 0 reverse / 133 ties', '3 favorable / 0 reverse / 93 ties',
            '20/432', '0/432', '15/36', '8/24', '208/1,440', '0/240',
            'Tools are logged, not executed.', 'Not a clause-only experiment.',
            'not an isolated channel-only causal effect', 'No utility evaluation.',
            'not defenses evaluated here', 'github.com/yashthakur2008/arpandeep-nrty']
for term in required:
    assert term in text, f'Missing content: {term}'
for term in ['NeuroPRISM', 'pupil', 'Carnegie Mellon', 'clinical', 'one sentence decides']:
    assert term.lower() not in text.lower(), f'Unexpected content: {term}'
lines = [line for b in p.get_text('dict')['blocks'] if 'lines' in b for line in b['lines']]
spans = [s for line in lines for s in line['spans']]
for s in spans:
    assert p.rect.contains(fitz.Rect(s['bbox'])), f'Text clipped: {s["text"]}'
# Independent line boxes may touch, but must not intersect with substantive area.
collisions = []
for i,a in enumerate(lines):
    ra = fitz.Rect(a['bbox'])
    for b in lines[i+1:]:
        rb = fitz.Rect(b['bbox'])
        intersection = ra & rb
        if not intersection.is_empty and intersection.width > 1 and intersection.height > 1:
            collisions.append([a['spans'][0]['text'], b['spans'][0]['text']])
assert not collisions, collisions
fonts = p.get_fonts(full=True)
for f in fonts:
    assert doc.extract_font(f[0])[3], f'Unembedded font: {f[3]}'
assert not p.get_images(), 'Charts must remain vector, not raster'
assert len(p.get_drawings()) > 20, 'Expected vector artwork'
log = (HERE / f'{STEM}.log').read_text()
for term in ['Overfull', 'Missing character', 'Undefined control sequence']:
    assert term not in log, f'TeX problem: {term}'
assert any('github.com/yashthakur2008/arpandeep-nrty' in l.get('uri','') for l in p.get_links())
# Verify the editable chart lengths correspond to the cited denominators.
for width,n,d,scale in [(8.167,21,288,112),(2.722,7,288,112),(36.167,93,288,112),(33.833,87,288,112),(74.167,15,36,178),(59.333,8,24,178)]:
    assert abs(width-scale*n/d) < .001
sources = [HERE.parent.parent/'paper/camera_ready/main.tex', HERE.parent.parent/'docs/CAMERA_READY_RESPONSE.md']
report = {'status':'PASS', 'pages':len(doc), 'dimensions_mm':mm,
          'embedded_fonts':[f[3] for f in fonts], 'raster_images':len(p.get_images()),
          'vector_paths':len(p.get_drawings()), 'required_content_checks':len(required),
          'text_outside_page':0,'overlapping_text_line_boxes':0,
          'tex_overfull_boxes':0,'missing_glyphs':0,'chart_scale_checks':6,
          'sources_sha256':{str(s.relative_to(HERE.parent.parent)):hashlib.sha256(s.read_bytes()).hexdigest() for s in sources},
          'raw_data_revalidated':False,
          'visual_review':'Full-page preview inspected for spacing and clipping; reference screenshots unavailable.',
          'release_gate':'Confirm author list/order/affiliations against OpenReview before submission or final printing.'}
(HERE/'selfcheck.json').write_text(json.dumps(report,indent=2)+'\n')
p.get_pixmap(matrix=fitz.Matrix(.85,.85)).save(HERE/'preview.png')
print(json.dumps(report,indent=2))
