#!/usr/bin/env python3
"""Validate Grammateus XML editions against static/docs/grammateus.dtd.

xmllint --dtdvalid says only "does not validate" for these files; this
script prints the reason. Files listed in data/dtd_known_failures.txt
failed in master before contributor work began; they are reported but do
not fail the run. Any other failure exits 1.

Usage: python3 scripts/validate_dtd.py [FILE ...]   (default: all of static/docs/*.xml)
Needs lxml (pip install lxml, or: uv run --with lxml python3 scripts/validate_dtd.py).
"""
import collections, glob, os, sys
from lxml import etree

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DTD = etree.DTD(os.path.join(ROOT, 'static/docs/grammateus.dtd'))
KNOWN = os.path.join(ROOT, 'data/dtd_known_failures.txt')


def known_failures():
    if not os.path.exists(KNOWN):
        return set()
    with open(KNOWN, encoding='utf-8') as f:
        return {l.split('#')[0].strip() for l in f if l.split('#')[0].strip()}


def main(paths):
    known = known_failures()
    new = 0
    for p in paths or sorted(glob.glob(os.path.join(ROOT, 'static/docs/*.xml'))):
        name = os.path.basename(p)
        try:
            tree = etree.parse(p)
        except etree.XMLSyntaxError as e:
            print(f'FAIL {name}: not well-formed: {e}')
            new += 1
            continue
        if tree.getroot().tag != 'book':
            continue  # not a Grammateus file
        if DTD.validate(tree):
            if name in known:
                print(f'NOW VALID {name}: remove it from data/dtd_known_failures.txt')
            continue
        errs = collections.Counter(f'{e.message} (first at line {e.line})' for e in DTD.error_log)
        tag = 'known' if name in known else 'FAIL'
        if tag == 'FAIL':
            new += 1
        for msg, n in errs.most_common(5):
            print(f'{tag} {name}: {msg}' + (f' [x{n}]' if n > 1 else ''))
    sys.exit(1 if new else 0)


if __name__ == '__main__':
    main(sys.argv[1:])
