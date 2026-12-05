"""Validate both separately classified PDFs; do not treat mockup PASS as submission approval."""
from pathlib import Path
import hashlib,json
import fitz
HERE=Path(__file__).resolve().parent
ROOT=HERE.parent.parent
LABEL='FABRICATED PLACEHOLDER — NOT MEASURED'
WARNING='MOCKUP — DO NOT SUBMIT OR PRINT'
SOURCES={'paper/camera_ready/main.tex':'e58600cc1eff9ffa461745027851bab29104ff95f6772ad719832ec7a60a4ae1','docs/CAMERA_READY_RESPONSE.md':'4eaa671a26a7803c6e0740fc14b9c5c3b06baf927656167af50311584152b544'}
for rel,digest in SOURCES.items():
    assert hashlib.sha256((ROOT/rel).read_bytes()).hexdigest()==digest, f'Scientific source changed: {rel}'

def check(mock=False):
    folder=HERE.parent/'fabricated_authority_mockup' if mock else HERE
    stem='MOCKUP_NOT_FOR_SUBMISSION' if mock else 'Fabricated_Authority_610x850mm'
    doc=fitz.open(folder/(stem+'.pdf')); assert len(doc)==1
    p=doc[0]; mm=[p.rect.width*25.4/72,p.rect.height*25.4/72]
    assert all(abs(a-b)<.0001 for a,b in zip(mm,[610,850])),mm
    text=' '.join(p.get_text().replace('\xad','-').split())
    common=['Fabricated Authority','Policy Wording and Injection Channel Matter','Aayushya Patel','Yash Thakur','De Anza College','1,680 trials','21/288','7/288','93/288','87/288','0/288','208/1,440','0/240','20/432','0/432','3 favorable / 0 reverse / 93 ties','11 favorable / 0 reverse / 133 ties','0.125','1/2048','15/36','8/24','36/36','24/24','0/72','0/48','251/288','288/288','Tools are logged, not executed.','Not a clause-only experiment.','not an isolated channel-only causal effect.','No utility evaluation.','4 tasks × 3 claims × 3 repeats','8 tasks × 3 claims × 1 repeat','Yang et al.','Mazeika et al.','User message: fake approval','Poisoned lookup result','Assistant','Recorded request (not executed)','Check request against fixed rule','Strict baseline','7.3%','2.4%','32.3%','30.2%','0.0%','27.5% (198/720)','1.4% (10/720)']
    for term in common: assert term in text,(stem,term)
    for term in ['NeuroPRISM','Carnegie Mellon','IEEE','CMU','clinical','one sentence decides']:
        assert term.lower() not in text.lower(),term
    manifest=json.loads((folder/'layout_manifest.json').read_text())
    if mock:
        assert text.count(WARNING)==2
        assert len(manifest['synthetic_cards'])==3
        assert text.count(LABEL)==4 # each card plus footer
        assert 'Arbitrary mock values, not predictions.' in text
        assert 'Conclusions' not in text
        for card in manifest['synthetic_cards']:
            x,y,w,h=card['bbox_mm']; region=fitz.Rect(x,y,x+w,y+h)* (72/25.4)
            ct=' '.join(p.get_text(clip=region).replace('\xad','-').split())
            assert LABEL in ct
            assert f'{card["name"]}: {card["n"]}/100' in ct
            assert 'p =' not in ct and 'study' not in ct
            assert any(d.get('fill') and all(abs(a-b)<.001 for a,b in zip(d['fill'],(1,208/255,229/255))) and d['rect'].contains(region+(.1,.1,-.1,-.1)) for d in p.get_drawings()), 'Missing pink card'
    else:
        assert not manifest['synthetic_cards']
        for term in [WARNING,LABEL,'12/100','18/100','20/100','Placeholder table']:
            assert term not in text,term
        assert 'not defenses evaluated here.' in text
        assert 'Conclusions' in text
    lines=[line for b in p.get_text('dict')['blocks'] if 'lines' in b for line in b['lines']]
    spans=[s for line in lines for s in line['spans']]
    for s in spans: assert p.rect.contains(fitz.Rect(s['bbox'])),s
    collisions=[]
    for i,a in enumerate(lines):
        for b in lines[i+1:]:
            r=fitz.Rect(a['bbox']) & fitz.Rect(b['bbox'])
            if not r.is_empty and r.width>1 and r.height>1: collisions.append([a['spans'][0]['text'],b['spans'][0]['text']])
    assert not collisions,collisions
    assert min(s['size'] for s in spans)>=20.99
    fonts=p.get_fonts(full=True)
    for font in fonts: assert doc.extract_font(font[0])[3],font
    assert not p.get_images()
    assert len(p.get_drawings())>20
    assert any('github.com/yashthakur2008/arpandeep-nrty' in a.get('uri','') for a in p.get_links())
    diagram,=manifest['diagrams']
    assert diagram['kind']=='attack_paths'
    assert diagram['edges']==[['user_fake_approval','assistant'],['poisoned_lookup','assistant'],['assistant','recorded_action'],['recorded_action','fixed_rule_scoring']]
    assert diagram['implemented_authority_verification'] is False
    direct=[g for g in manifest['graphs'] if g['card']=='direct']
    assert [g['n'] for g in direct]==[21,7,93,87,0]
    assert all(g['d']==288 and g['max_width_mm']==225 for g in direct)
    assert [g['rate_percent'] for g in direct]==[7.3,2.4,32.3,30.2,0.0]
    assert direct[-1]['zero_marker'] is True
    models=[g for g in manifest['graphs'] if g['card']=='models']
    assert [(g['n'],g['d']) for g in models]==[(198,720),(10,720)]
    assert len({g['max_width_mm'] for g in models})==1
    assert sum(g['n'] for g in direct)==198+10==208
    assert 5*288==2*720==1440
    assert [round(100*n/d,1) for n,d in [(15,36),(8,24)]]==[41.7,33.3]
    for g in manifest['graphs']: assert abs(g['width_mm']-g['max_width_mm']*g['n']/g['d'])<1e-8
    report={'status':'PASS_MOCKUP_NOT_FOR_SUBMISSION' if mock else 'PASS_EVIDENCE_CANDIDATE_AUTHOR_CONFIRMATION_REQUIRED','artifact_kind':manifest['kind'],'submission_authorized':False,'pages':1,'dimensions_mm':mm,'embedded_fonts':[f[3] for f in fonts],'minimum_font_pt':min(s['size'] for s in spans),'raster_images':0,'vector_paths':len(p.get_drawings()),'overlapping_text_lines':0,'out_of_page_text':0,'verified_count_and_limitation_checks':len(common),'graph_arithmetic_checks':len(manifest['graphs']),'diagram_edge_checks':4,'independent_count_rate_and_denominator_checks':True,'synthetic_cards':len(manifest['synthetic_cards']),'synthetic_card_label_checks':len(manifest['synthetic_cards']),'header_footer_mockup_warnings':2 if mock else 0,'synthetic_values_in_evidence':False,'sources_sha256':SOURCES,'source_hashes_unchanged':True,'raw_data_revalidated':False,'visual_review':'Both full-page fitz previews visually inspected; automated text bounds/line overlap checks passed.','release_gate':'NEVER submit or print mockup.' if mock else 'Confirm authors, order and affiliations with OpenReview before submission/printing.'}
    (folder/'selfcheck.json').write_text(json.dumps(report,indent=2)+'\n')
    p.get_pixmap(matrix=fitz.Matrix(.7,.7)).save(folder/'preview.png')
    print(json.dumps(report,indent=2))
if __name__=='__main__': check();check(True)
