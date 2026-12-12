#!/usr/bin/env python3
"""Build static/docs/LAB.xml (Grammateus) from Kisch 1949 extraction (scripts/extract_kisch_lab.py).

Base text = Kisch's Admont-based text (US public domain: no 1976-77 renewal; see LAB_PLAN.md).
DRAFT: from the scan's OCR text layer; not yet proofread against the page images.
Apparatus (scratch/lab/kisch_pdf/apparatus.txt) is not yet encoded.
"""
import json, re
from xml.sax.saxutils import escape
ch = json.load(open('scratch/lab/kisch_pdf/chapters.json'))
ORDER = list(ch)   # extraction order I..LXV
def clean(t):
    t = re.sub(r'\[[^\]]{1,3}\]', '', t)            # apparatus superscripts
    t = re.sub(r'\|\||[*°^™®¦]|<\*|<', '', t)        # folio bars, glyph noise
    t = re.sub(r'\bE t\b', 'Et', t)
    t = re.sub(r'\s+([,.;:?!])', r'\1', t)
    return ' '.join(t.split())
bib = ("Guido Kisch, Pseudo-Philo's Liber Antiquitatum Biblicarum, Publications in Mediaeval Studies 10 "
       "(Notre Dame, Ind.: University of Notre Dame, 1949), pp. 109-270. Base text: Admont, Stiftsbibliothek 359.")
L = ['<?xml version="1.0" encoding="utf-8"?>', '<!DOCTYPE book SYSTEM "grammateus.dtd">',
     '<book filename="LAB" title="Liber Antiquitatum Biblicarum (Pseudo-Philo)">',
     '  <version author="Kisch 1949" language="Latin" title="Latin">',
     '    <divisions>', '      <division delimiter="." label="Chapter"/>', '      <division label="Verse"/>', '    </divisions>',
     '    <manuscripts>', '      <ms abbrev="Adm" language="Latin" show="yes">',
     '        <name>Admont 359 (ed. Kisch 1949)</name>', f'        <bibliography>{escape(bib)}</bibliography>',
     '      </ms>', '    </manuscripts>', '    <text>']
u = 0; nv = 0
for i, c in enumerate(ORDER, 1):
    L.append(f'      <div number="{i}">')
    for v in sorted(ch[c], key=int):
        t = clean(ch[c][v])
        if not t: continue
        L += [f'        <div number="{v}">', f'          <unit id="{u}">',
              f'            <reading option="0" mss="Adm ">{escape(t)}</reading>', '          </unit>', '        </div>']
        u += 1; nv += 1
    L.append('      </div>')
L += ['    </text>', '  </version>', '</book>']
open('static/docs/LAB.xml', 'w', encoding='utf-8').write('\n'.join(L) + '\n')
print('LAB.xml:', len(ORDER), 'chapters,', nv, 'verses')
