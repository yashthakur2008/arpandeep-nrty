"""Layout/content checks, not raw-data validation. Requires installed PyMuPDF."""
from pathlib import Path
import json
import fitz

HERE = Path(__file__).resolve().parent
pdf = fitz.open(HERE / 'NeuroPRISM_610x850mm.pdf')
assert len(pdf) == 1, 'Poster must be a single page'
p = pdf[0]
mm = [p.rect.width * 25.4 / 72, p.rect.height * 25.4 / 72]
assert abs(mm[0] - 610) < .01 and abs(mm[1] - 850) < .01
text = ' '.join(p.get_text().split())
required = ['NeuroPRISM', 'Yash Thakur', 'Carnegie Mellon University',
            'Computer Science Department and Neuroscience Institute',
            'Tai-Sing Lee', 'Yuvraj Agarwal',
            'Tarkeshwar Thakur', '127 trials', '3 healthy adults', 'p = .48',
            'r = .78', '2.7–4.2', '57', '12', '58', 'No patient validation',
            'Reward effects were not established', '95%', 'Pilot measurement-method study']
for phrase in required:
    assert phrase in text, f'Missing required content: {phrase}'
for phrase in ['AIWILD', 'Presented at', 'URTC', 'Fabricated Authority', 'IntelliScience', '60%', '66%', 'Aayushya Patel', 'Pranav Burra', 'Cupertino High School']:
    assert phrase not in text, f'Unexpected claim/attribution: {phrase}'
spans = [s for b in p.get_text('dict')['blocks'] if 'lines' in b for l in b['lines'] for s in l['spans']]
for s in spans:
    assert p.rect.contains(fitz.Rect(s['bbox'])), f'Text outside page: {s["text"]}'
for f in p.get_fonts(full=True):
    assert len(pdf.extract_font(f[0])[3]) > 0, f'Unembedded font: {f[3]}'
images = []
for im in p.get_image_info():
    box = fitz.Rect(im['bbox'])
    assert p.rect.contains(box), 'Image outside page'
    images.append({'pixels': [im['width'], im['height']],
                   'effective_dpi': round(im['width'] / (box.width / 72), 1)})
log = (HERE / 'NeuroPRISM_610x850mm.log').read_text()
assert 'Overfull' not in log and 'Missing character' not in log
report = {'status': 'PASS', 'pages': len(pdf), 'dimensions_mm': mm,
          'pdf_version': pdf.metadata['format'], 'embedded_fonts': len(p.get_fonts()),
          'required_content_checks': len(required), 'images': images,
          'raw_data_revalidated': False,
          'note': 'Inherited scientific claims only; source archive absent. Raster evidence resolution is limited.'}
(HERE / 'selfcheck.json').write_text(json.dumps(report, indent=2) + '\n')
print(json.dumps(report, indent=2))
p.get_pixmap(matrix=fitz.Matrix(.65, .65)).save(HERE / 'preview.png')
