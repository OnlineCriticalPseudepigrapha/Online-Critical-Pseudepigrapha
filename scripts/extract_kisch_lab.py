#!/usr/bin/env python3
"""Extract Kisch 1949 LAB Latin text + apparatus from the searchable PDF's text layer.

Classifies words by bounding-box height: body 9.0, superscript sigla ~3, apparatus 8.1,
apparatus sigla ~2.8. Running heads (top) and folio marks (outer margin) are separated.
Output: scratch/lab/kisch_pdf/{pages.json, LAB_text.txt, chapters.json}
"""
import re, json, subprocess, html, sys, os
PDF = 'raw/editions/Kisch_Pseudo-Philo_Liber_Antiquitatum_Biblicarum_1949.pdf'
FIRST, LAST = 123, 284          # PDF pages of the Latin text (printed 109-270)
OUT = 'scratch/lab/kisch_pdf'
ROMAN = re.compile(r'^(?=[IVXLC])M*(C[MD]|D?C{0,3})(X[CL]|L?X{0,3})(I[XV]|V?I{0,3})\.$')

def words(p):
    h = subprocess.run(['pdftotext','-bbox','-f',str(p),'-l',str(p),PDF,'-'],capture_output=True,text=True).stdout
    for m in re.finditer(r'xMin="([\d.]+)" yMin="([\d.]+)" xMax="([\d.]+)" yMax="([\d.]+)">([^<]*)', h):
        x0,y0,x1,y1 = map(float, m.groups()[:4])
        yield dict(x=x0, y=y0, x1=x1, h=y1-y0, w=html.unescape(m.group(5)))

def lines(ws, tol=2.5):
    out=[]
    for w in sorted(ws, key=lambda w:(w['y'],w['x'])):
        if out and abs(out[-1][0]['y']-w['y'])<tol: out[-1].append(w)
        else: out.append([w])
    return [sorted(l,key=lambda w:w['x']) for l in out]

pages=[]
for p in range(FIRST, LAST+1):
    ws=list(words(p))
    if not ws: continue
    body=[w for w in ws if w['h']>=8.6]
    head=[w for w in body if w['y']<78]
    body=[w for w in body if w['y']>=78]
    folio=[w for w in body if (w['x']>365 or w['x1']<70) and re.fullmatch(r'\d+[rv]',w['w'])]
    body=[w for w in body if w not in folio]
    sup=[w for w in ws if w['h']<5 and w['y']>=78]
    app=[w for w in ws if 7.5<=w['h']<8.6]
    ybody=max([w['y'] for w in body] or [0])
    tsup=[s for s in sup if s['y']<=ybody+3]; asup=[s for s in sup if s['y']>ybody+3]
    # body lines with superscript markers inserted
    blines=[]
    for l in lines(body):
        y=l[0]['y']; ss=[s for s in tsup if abs(s['y']-y)<4]
        toks=sorted([(w['x'],w['w'],0) for w in l]+[(s['x'],s['w'],1) for s in ss])
        blines.append(dict(x=l[0]['x'],y=y,toks=[(t,s) for _,t,s in toks]))
    alines=[]
    for l in lines(app+asup,tol=3):
        toks=sorted([(w['x'],w['w'],1 if w['h']<5 else 0) for w in l])
        alines.append(' '.join(('^'+t if s else t) for _,t,s in toks))
    pages.append(dict(pdf=p, printed=p-14, head=' '.join(w['w'] for w in sorted(head,key=lambda w:w['x'])),
                      folio=[(f['w'],f['y']) for f in folio], body=blines, app=alines))

# Assemble running text. Chapter heading = expected next Roman numeral + "1." at line start
# (OCR may letter-space it: "X X X . 1 ."); verse = "N." where N is the next expected verse
# number (inline or at line start). Superscripts kept as [x].
def roman(n):
    out='';
    for v,r in ((100,'C'),(90,'XC'),(50,'L'),(40,'XL'),(10,'X'),(9,'IX'),(5,'V'),(4,'IV'),(1,'I')):
        while n>=v: out+=r; n-=v
    return out
stream=[]
for pg in pages:
    for ln in pg['body']:
        stream.append(' '.join(t if not s else '['+t+']' for t,s in ln['toks']))
text='\n'.join(stream)
text=re.sub(r'(?<=\w)[-\u00ad~]\n(?=\w)','',text)   # dehyphenate
text=text.replace('\n',' ')
chapters={}; ch=0; pos=0; v=None; buf=[]; i=0
def flush():
    if ch and v is not None: chapters.setdefault(roman(ch),{})[v]=' '.join(''.join(buf).split())
heads=[]
for n in range(1,66):
    pat=r'(?<![A-Za-z])'+r' ?'.join(roman(n))+r' ?\. ?\[?1 ?\.\]?'
    m=re.compile(pat).search(text, heads[-1][1] if heads else 0)
    if m: heads.append((n,m.end(),m.start()))
    else: print('MISSING chapter',roman(n))
for k,(n,s0,hs) in enumerate(heads):
    e=heads[k+1][2] if k+1<len(heads) else len(text)
    seg=text[s0:e]; vs={}; cur=1; last=0
    for m in re.finditer(r'(?<![\w\[])([\dlIOS](?: ?[\dlIOS])?) ?[.,](?=\s)',seg):
        g=m.group(1).replace(' ','').translate(str.maketrans('lIOS','1105'))
        if not g.isdigit(): continue
        num=int(g)
        if not re.search(r'\d',m.group(1)) and num!=cur+1: continue
        if num in (cur+1,cur+2):
            vs[cur]=seg[last:m.start()]; cur=num; last=m.end()
    vs[cur]=seg[last:]
    chapters[roman(n)]={k2:' '.join(t.split()) for k2,t in vs.items()}
os.makedirs(OUT,exist_ok=True)
json.dump(pages,open(f'{OUT}/pages.json','w'),ensure_ascii=False,indent=1)
res={ch:{str(v):t for v,t in vs.items()} for ch,vs in chapters.items()}
json.dump(res,open(f'{OUT}/chapters.json','w'),ensure_ascii=False,indent=1)
with open(f'{OUT}/apparatus.txt','w') as f:
    for pg in pages: f.write(f"=== p.{pg['printed']} (pdf {pg['pdf']}) {pg['head']}\n"+'\n'.join(pg['app'])+'\n')
print(len(pages),'pages;',len(res),'chapters;',sum(len(v) for v in res.values()),'verses')
for ch,vs in res.items():
    ns=sorted(map(int,vs)); gaps=[n for n in range(1,ns[-1]+1) if n not in ns]
    print(ch, len(ns), 'max',ns[-1], ('GAPS '+str(gaps)) if gaps else '')
