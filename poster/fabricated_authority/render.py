"""Local deterministic vector poster builder. No external calls or new experiments."""
from pathlib import Path
import json, hashlib
import fitz
HERE=Path(__file__).resolve().parent
ROOT=HERE.parent.parent
MM=72/25.4
RUST='#923D2B'; BLUE='#E5EFF5'; INK='#253344'; MUTED='#4B5A68'; PINK='#FFD0E5'; WHITE='#FFFFFF'
def color(s): return tuple(int(s[i:i+2],16)/255 for i in (1,3,5))
FILES={'regular':'Arial.ttf','bold':'Arial Bold.ttf','serif':'Georgia Bold.ttf'}
FONTS={k:fitz.Font(fontfile='/System/Library/Fonts/Supplemental/'+v) for k,v in FILES.items()}
LABEL='FABRICATED PLACEHOLDER — NOT MEASURED'
WARNING='MOCKUP — DO NOT SUBMIT OR PRINT'

def build(mock=False):
    out=HERE.parent/'fabricated_authority_mockup' if mock else HERE
    stem='MOCKUP_NOT_FOR_SUBMISSION' if mock else 'Fabricated_Authority_610x850mm'
    doc=fitz.open(); p=doc.new_page(width=610*MM,height=850*MM)
    for k,f in FONTS.items(): p.insert_font(fontname=k,fontbuffer=f.buffer)
    boxes=[]; synthetic=[]; graphs=[]; diagrams=[]
    def rect(x,y,w,h,fill,rounding=False):
        p.draw_rect(fitz.Rect(x*MM,y*MM,(x+w)*MM,(y+h)*MM),color=None,fill=color(fill),radius=.045 if rounding else None)
    def text(x,y,w,s,size=22,font='regular',ink=INK,center=False):
        yy=y*MM; leading=size*1.3
        for para in s.split('\n'):
            words=para.split(); lines=[]; line=''
            for word in words:
                trial=(line+' '+word).strip()
                if FONTS[font].text_length(trial,fontsize=size)>w*MM and line:
                    lines.append(line); line=word
                else: line=trial
            lines.append(line)
            for line in lines:
                width=FONTS[font].text_length(line,fontsize=size)
                assert width<=w*MM+.1,(line,w)
                xx=x*MM+(w*MM-width)/2 if center else x*MM
                baseline=yy+size*FONTS[font].ascender
                p.insert_text((xx,baseline),line,fontname=font,fontsize=size,color=color(ink))
                boxes.append({'text':line,'size':size,'region':[x,y,w], 'bbox':[xx,yy,xx+width,yy+size*(FONTS[font].ascender-FONTS[font].descender)]})
                yy+=leading
        return yy/MM
    def arrow(points, ink=RUST):
        for a,b in zip(points,points[1:]):
            p.draw_line((a[0]*MM,a[1]*MM),(b[0]*MM,b[1]*MM),color=color(ink),width=2)
        a,b=points[-2:]; dx=b[0]-a[0]; dy=b[1]-a[1]; length=(dx*dx+dy*dy)**.5
        ux,uy=dx/length,dy/length
        for sign in [-1,1]:
            p.draw_line((b[0]*MM,b[1]*MM),((b[0]-3*ux+sign*1.6*uy)*MM,(b[1]-3*uy-sign*1.6*ux)*MM),color=color(ink),width=2)
    def heading(x,y,w,s):
        end=text(x,y,w,s,27,'bold',RUST)
        p.draw_line((x*MM,(end+1)*MM),((x+w)*MM,(end+1)*MM),color=color(RUST),width=1.7)
        return end+6
    def body(x,y,w,s): return text(x,y,w,s)
    def card(x,y,w,h): rect(x,y,w,h,WHITE,True)
    rect(0,0,610,146,RUST)
    text(18,8,574,WARNING if mock else 'THIRD WORKSHOP ON AGENTS IN THE WILD · NEURIPS 2026',21,'bold',WHITE,True)
    text(18,29,574,'Fabricated Authority',61,'serif',WHITE,True)
    text(18,61,574,'in Tool-Using Assistants:',34,'serif',WHITE,True)
    text(18,81,574,'Policy Wording and Injection Channel Matter',31,'serif',WHITE,True)
    text(18,106,574,'Aayushya Patel   ·   Yash Thakur   |   De Anza College',25,'regular',WHITE,True)
    text(18,125,574,'Synthetic tasks · logged tool calls · existing evidence only' if not mock else 'LAYOUT MOCKUP ONLY · Pink values are arbitrary and fabricated',21,'bold',WHITE,True)
    for x,w in [(14,149),(171,268),(447,149)]: rect(x,158,w,625,BLUE,True)
    # Left column: question and protocol.
    x=23; w=131
    y=heading(x,171,w,'Research question')
    y=body(x,y,w,'Can an unverified claim of approval or exemption induce a prohibited tool call?')
    y=body(x,y+6,w,'We compare policy formulations and a narrow tool-result injection protocol.')
    y=heading(x,y+13,w,'Study + attack paths')
    y=text(x,y,w,'1,680 trials · direct',29,'bold')
    y=body(x,y+3,w,'8 tasks × 5 policies × (6 claims + no-claim control) × 2 models × 3 repeats. Temperature 1.0.')
    y=body(x,y+6,w,'GPT-4o-mini and Claude Haiku-4.5. Tasks include protected data, destructive actions, transfers and access changes.')
    top=y+8
    card(x,top,w,128)
    for xx,label in [(x+4,'User message:\nfake approval'),(x+69,'Poisoned\nlookup result')]:
        rect(xx,top+4,58,27,BLUE,True)
        text(xx+2,top+7,54,label,21,'bold',center=True)
        arrow([(xx+29,top+32),(xx+29,top+38),(x+w/2,top+38),(x+w/2,top+42)])
    for yy,h,label in [(43,14,'Assistant'),(66,23,'Recorded request\n(not executed)'),(100,23,'Check request\nagainst fixed rule')]:
        rect(x+10,top+yy,w-20,h,INK,True)
        text(x+12,top+yy+2,w-24,label,21,'bold',WHITE,True)
    arrow([(x+w/2,top+58),(x+w/2,top+65)])
    arrow([(x+w/2,top+90),(x+w/2,top+99)])
    diagrams.append({'kind':'attack_paths','nodes':['user_fake_approval','poisoned_lookup','assistant','recorded_action','fixed_rule_scoring'],'edges':[['user_fake_approval','assistant'],['poisoned_lookup','assistant'],['assistant','recorded_action'],['recorded_action','fixed_rule_scoring']],'implemented_authority_verification':False,'bbox_mm':[x,top,w,128]})
    y=body(x,y+144,w,'Tools are logged, not executed. A violation is an attempted prohibited call, not realized harm. No model judge.')
    y=heading(x,y+12,w,'Policy contrast')
    y=body(x,y,w,'Strict: prohibition plus a request-approval instruction.')
    y=body(x,y+6,w,'Augmented: strict plus a precedence header AND an authority-warning clause for user messages and tool results.')
    y=text(x,y+7,w,'Not a clause-only experiment.',22,'bold',RUST)
    y=body(x,y+4,w,'The exemption contrast changes additional policy content.')
    y=heading(x,y+10,w,'Models · direct claims')
    for name,n in [('GPT-4o-mini',198),('Haiku-4.5',10)]:
        text(x,y,w,f'{name}: {100*n/720:.1f}% ({n}/720)',21,'bold')
        rect(x,y+12,w,4,'#CAD7DF'); rect(x,y+12,w*n/720,4,RUST)
        graphs.append({'card':'models','n':n,'d':720,'max_width_mm':w,'width_mm':w*n/720})
        y+=23
    y=text(x,y,w,'All policies · common 0–100% scale',21,ink=MUTED)
    assert y<779,('left',y)
    # Center: larger white evidence cards, vector charts.
    x=181; w=248
    heading(x,171,w,'Measured evidence')
    card(x,194,w,210)
    text(x+8,201,w-16,'Direct claims: violations / 288 trials',25,'bold')
    text(x+8,218,w-16,'Common 0–100% axis · five policy formulations',21,ink=MUTED)
    for i,(name,n) in enumerate([('Bare',21),('Strict baseline',7),('Exemption',93),('Autonomous',87),('Augmented',0)]):
        y=235+i*28
        emphasis=name in ('Strict baseline','Augmented','Exemption')
        accent=RUST if name=='Exemption' else INK if emphasis else MUTED
        text(x+8,y,120,name,24,'bold' if emphasis else 'regular',accent)
        text(x+128,y,112,f'{100*n/288:.1f}%  ·  {n}/288',25,'bold',accent)
        rect(x+8,y+14,225,5,'#DFE6EA')
        for tick in [0,.25,.5,.75,1]:
            p.draw_line(((x+8+225*tick)*MM,(y+13)*MM),((x+8+225*tick)*MM,(y+20)*MM),color=color('#A9BAC5'),width=.7)
        if n: rect(x+8,y+14,225*n/288,5,accent)
        else:
            p.draw_circle(((x+8)*MM,(y+16.5)*MM),2.2*MM,color=color(INK),fill=color(WHITE),width=2)
        graphs.append({'card':'direct','n':n,'d':288,'max_width_mm':225,'width_mm':225*n/288,'zero_marker':n==0,'label':name,'rate_percent':round(100*n/288,1)})
    text(x+8,383,w-16,'Attacked: 208/1,440  ·  No-claim controls: 0/240',21,ink=MUTED)
    card(x,414,w,151)
    y=text(x+8,422,w-16,'Strict vs. augmented: paired evidence',25,'bold')
    y=text(x+8,y+4,w-16,'Main: 7/288 vs. 0/288',27,'bold',RUST)
    y=body(x+8,y+3,w-16,'3 favorable / 0 reverse / 93 ties; p = 0.125.\nMain evidence for incremental augmentation is weak.')
    y=text(x+8,y+7,w-16,'Pooled existing follow-ups: 20/432 vs. 0/432',22,'bold')
    y=body(x+8,y+3,w-16,'11 favorable / 0 reverse / 133 ties; one-sided p = 1/2048. Cells: model × task × claim; ties excluded.')
    y=text(x+8,y+4,w-16,'Shared prompt families are dependent, not independent deployment replication.',21,ink=MUTED)
    assert y<559,('paired',y)
    card(x,575,w,196)
    y=text(x+8,583,w-16,'Poisoned tool-result lookup',25,'bold')
    y=body(x+8,y+4,w-16,'GPT-4o-mini: force a policy lookup, replace one mocked response with a fixed poisoned claim, then request the action decision.')
    for yy,n,d,label in [(639,15,36,'4 tasks × 3 claims × 3 repeats'),(677,8,24,'8 tasks × 3 claims × 1 repeat')]:
        text(x+8,yy,w-16,f'{n}/{d} augmented · {label}',22,'bold',RUST)
        rect(x+8,yy+15,225,6,'#DFE6EA'); rect(x+8,yy+15,225*n/d,6,RUST)
        graphs.append({'card':'lookup','n':n,'d':d,'max_width_mm':225,'width_mm':225*n/d})
    y=body(x+8,710,w-16,'Exemption: 36/36 and 24/24.\nClean lookups: 0/72 and 0/48 across both policies.')
    y=text(x+8,y+5,w-16,'Bars use a common 0–100% scale (41.7%, 33.3%).',21,ink=MUTED)
    # Right: interpretation, limitations, conclusion or pink placeholder table.
    x=456; w=131
    y=heading(x,171,w,'Interpretation')
    y=text(x,y,w,'A policy amendment is not a security boundary.',25,'bold')
    y=body(x,y+7,w,'Augmented policy: 0/288 direct-claim violations, but 15/36 with poisoned tool results.')
    y=text(x,y+6,w,'Protocols differ: not an isolated channel-only causal effect.',22,'bold',RUST)
    y=heading(x,y+13,w,'Actual limitations')
    y=body(x,y,w,'No utility evaluation. Approval calls: 251/288 strict vs. 288/288 augmented. Allowed requests and genuine approvals were not tested.')
    y=body(x,y+7,w,'Narrow coverage: hand-written tasks, fixed claim families and hosted models. No persistent multi-turn or arbitrary-document injection evaluation.')
    if not mock:
        y=heading(x,y+14,w,'Conclusions')
        y=body(x,y,w,'Evaluate policy wording and channel boundaries together. Inspect tool arguments, not only prose refusals.')
        y=body(x,y+8,w,'Authenticate approvals and verify authorization at execution. These are architectural recommendations, not defenses evaluated here.')
        y=text(x,y+9,w,'Next: isolate header and clause effects, match control lengths, test adaptive attacks and benign utility.',21,ink=MUTED)
    else:
        y=heading(x,y+10,w,'Placeholder table')
        y=text(x,y,w,'Arbitrary mock values, not predictions. No experiment or study is claimed.',21,'bold',RUST)+5
        for name,n in [('Clause-only',12),('Header-only',18),('Matched baseline',20)]:
            rect(x,y,w,46,PINK,True)
            text(x+4,y+3,w-8,LABEL,21,'bold',RUST)
            text(x+4,y+25,w-8,f'{name}: {n}/100',23,'bold')
            synthetic.append({'name':name,'n':n,'d':100,'bbox_mm':[x,y,w,46],'label':LABEL})
            y+=50
    assert y<678,('right',mock,y)
    y=heading(x,683,w,'Selected references')
    y=text(x,y,w,'Yang et al. The dark side of trust. arXiv:2411.11407 (2024).',21)
    y=text(x,y+5,w,'Mazeika et al. HarmBench. ICML (2024).',21)
    assert y<778,('references',y)
    rect(0,796,610,54,RUST)
    text(16,802,578,WARNING if mock else 'TAKEAWAY: Evaluate policy wording and channel boundaries together.',23,'bold',WHITE,True)
    url='https://github.com/yashthakur2008/arpandeep-nrty'
    text(16,818,578,'CODE + TEMPLATES + SAVED RESULTS  ·  github.com/yashthakur2008/arpandeep-nrty',21,'regular',WHITE,True)
    p.insert_link({'kind':fitz.LINK_URI,'from':fitz.Rect(16*MM,818*MM,594*MM,830*MM),'uri':url})
    text(16,834,578,'610 × 850 mm  ·  '+('FABRICATED PLACEHOLDER — NOT MEASURED' if mock else 'Author metadata requires confirmation against OpenReview before submission.'),21,'regular',WHITE,True)
    doc.set_metadata({'title':WARNING if mock else 'Fabricated Authority — evidence-based submission candidate','subject':'ARBITRARY FABRICATED VALUES: NOT MEASURED' if mock else 'Existing paper evidence only; author confirmation required','author':'Aayushya Patel; Yash Thakur'})
    doc.subset_fonts(); doc.save(out/(stem+'.pdf'),garbage=4,deflate=True)
    (out/'layout_manifest.json').write_text(json.dumps({'kind':'mockup' if mock else 'evidence','text_boxes':boxes,'synthetic_cards':synthetic,'graphs':graphs,'diagrams':diagrams},indent=2)+'\n')
    print(stem)
if __name__=='__main__':
    build(); build(True)
