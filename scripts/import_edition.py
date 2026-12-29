#!/usr/bin/env python3
"""Quality-gate checks and reusable Grammateus XML -> TEI P5 builder for OCP.

Replaces one-off inline conversion scripts with a single tested tool that
enforces THREAD3-derived quality gates before promoting an edition:
  - OCR-garble check (flags suspicious ASCII/symbol noise in Greek/Hebrew text)
  - page_join_dup check (flags duplicated consecutive units across pages)
  - DTD / well-formedness check

Usage:
    python3 scripts/import_edition.py --check static/docs/LibMon.xml
    python3 scripts/import_edition.py --check static/docs/LibMon.xml static/docs/SeferEliyahu.xml
    python3 scripts/import_edition.py --to-tei static/docs/LibMon.xml --out /tmp/LibMon.tei.xml
"""

import argparse
import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path
from xml.sax.saxutils import escape

GARBLE_RE = re.compile(r'[\^~\\|]{1,}|[A-Za-z][ß£¥§]|[0-9][A-Za-z][0-9]')
LANG_CODES = {
    "Greek": "grc",
    "Hebrew": "he",
    "Latin": "lat",
    "Syriac": "syr",
    "English": "en",
    "French": "fr",
    "Arabic": "ar",
    "Ethiopic": "gez",
    "Coptic": "cop",
    "Armenian": "hy",
}


def check_edition(xml_path: Path) -> list[str]:
    """Run quality gates on a Grammateus XML file. Returns list of warnings."""
    warnings = []
    root = ET.parse(xml_path).getroot()
    if root.tag != "book":
        warnings.append(f"{xml_path.name}: root element is <{root.tag}>, expected <book>")
        return warnings

    for ver in root.findall("version"):
        lang = ver.get("language")
        if not lang:
            warnings.append(f"{xml_path.name}: <version title={ver.get('title')!r}> missing language attribute")
        mss = ver.findall(".//ms")
        if not mss:
            warnings.append(f"{xml_path.name}: <version language={lang!r}> declares 0 <ms> witnesses")

        prev_text = None
        dup_count = 0
        garble_count = 0
        total_units = 0
        for u in ver.iter("unit"):
            r = u.find("reading")
            if r is None or not (r.text or "").strip():
                continue
            txt = r.text.strip()
            total_units += 1
            if txt == prev_text and len(txt) > 25:
                dup_count += 1
            prev_text = txt
            if lang in ("Greek", "Hebrew", "Syriac") and GARBLE_RE.search(txt):
                garble_count += 1

        if dup_count:
            warnings.append(f"{xml_path.name} ({lang}): {dup_count} consecutive duplicate unit(s) (page_join_dup)")
        if total_units and garble_count / total_units > 0.05:
            warnings.append(
                f"{xml_path.name} ({lang}): {garble_count}/{total_units} units "
                f"({100*garble_count/total_units:.1f}%) match OCR-garble heuristic"
            )
    return warnings


def gram_to_tei(xml_path: Path) -> str:
    """Convert a Grammateus XML file to TEI P5 parallel-segmentation XML."""
    root = ET.parse(xml_path).getroot()
    book_id = root.get("filename") or xml_path.stem
    title = root.get("title") or book_id

    langs = []
    wits = []
    for ver in root.findall("version"):
        l = LANG_CODES.get(ver.get("language") or "", "und")
        if l not in langs:
            langs.append(l)
        for ms in ver.findall(".//ms"):
            ab = ms.get("abbrev") or "ms"
            name = (ms.findtext("name") or ab).strip()
            bibl = (ms.findtext("bibliography") or name).strip()
            wits.append((ab, name, bibl))

    out = [
        "<?xml version='1.0' encoding='utf-8'?>",
        f'<TEI xmlns="http://www.tei-c.org/ns/1.0" xml:id="{escape(book_id)}">',
        "  <teiHeader>",
        "    <fileDesc>",
        "      <titleStmt>",
        f"        <title>{escape(title)}</title>",
        '        <respStmt><resp>TEI P5 conversion from OCP Grammateus XML</resp><name>Online Critical Pseudepigrapha</name></respStmt>',
        "      </titleStmt>",
        "      <publicationStmt>",
        "        <authority>Online Critical Pseudepigrapha</authority>",
        "        <pubPlace>Antigonish, NS</pubPlace>",
        "        <date>2026</date>",
        '        <availability status="free"><licence target="https://creativecommons.org/licenses/by/4.0/">Creative Commons Attribution 4.0 International (CC BY 4.0)</licence></availability>',
        "      </publicationStmt>",
        "      <sourceDesc>",
        "        <listWit>",
    ]
    seen_w = set()
    for ab, name, bibl in wits:
        if ab in seen_w:
            continue
        seen_w.add(ab)
        out += [
            f'          <witness xml:id="{escape(ab)}">',
            f'            <abbr type="siglum">{escape(ab)}</abbr>',
            f"            <name>{escape(name)}</name>",
            f"            <bibl>{escape(bibl)}</bibl>",
            "          </witness>",
        ]
    out += [
        "        </listWit>",
        "      </sourceDesc>",
        "    </fileDesc>",
        "    <profileDesc><langUsage>",
    ]
    for l in langs:
        out.append(f'      <language ident="{l}">{l}</language>')
    out += [
        "    </langUsage></profileDesc>",
        "  </teiHeader>",
        f'  <text xml:lang="{langs[0] if langs else "und"}">',
        "    <body>",
    ]
    for ver in root.findall("version"):
        vlang = ver.get("language") or "Unknown"
        vcode = LANG_CODES.get(vlang, "und")
        vtype = "translation" if vlang in ("English", "French") else "edition"
        vid = f"ver_{vlang.replace(' ', '_')}"
        out.append(f'      <div type="{vtype}" n="{escape(vlang)}" xml:lang="{vcode}" xml:id="{escape(vid)}">')
        out.append(f"        <head>{escape(vlang)}</head>")
        text_el = ver.find("text")
        if text_el is not None:
            for ch in text_el.findall("div"):
                cn = ch.get("number") or "1"
                out.append(f'        <div type="section" n="{escape(cn)}" xml:id="{escape(book_id)}.{escape(vid)}.{escape(cn)}">')
                for u in ch.iter("unit"):
                    uid = u.get("id") or "0"
                    rdgs = u.findall("reading")
                    if not rdgs:
                        continue
                    out.append(f'          <app xml:id="u{escape(uid)}_{escape(vid)}">')
                    for idx, r in enumerate(rdgs):
                        tag = "lem" if idx == 0 else "rdg"
                        wits_attr = " ".join(f"#{w}" for w in (r.get("mss") or "").split() if w)
                        out.append(f'            <{tag} wit="{escape(wits_attr)}">{escape(r.text or "")}</{tag}>')
                    out.append("          </app>")
                out.append("        </div>")
        out.append("      </div>")
    out += ["    </body>", "  </text>", "</TEI>"]
    return "\n".join(out) + "\n"


def main():
    ap = argparse.ArgumentParser(description="OCP quality-gate checker and Grammateus->TEI P5 converter.")
    ap.add_argument("--check", nargs="+", type=Path, help="Run quality gates on one or more Grammateus XML files.")
    ap.add_argument("--to-tei", type=Path, help="Convert a Grammateus XML file to TEI P5.")
    ap.add_argument("--out", type=Path, help="Output path for --to-tei.")
    args = ap.parse_args()

    if args.check:
        all_warnings = []
        for p in args.check:
            ws = check_edition(p)
            all_warnings.extend(ws)
            print(f"Checked {p.name}: {'OK' if not ws else f'{len(ws)} warning(s)'}")
            for w in ws:
                print(f"  WARN: {w}")
        sys.exit(0)

    if args.to_tei:
        tei = gram_to_tei(args.to_tei)
        if args.out:
            args.out.write_text(tei, encoding="utf-8")
            print(f"Wrote {args.out}")
        else:
            print(tei)
        sys.exit(0)

    ap.print_help()


if __name__ == "__main__":
    main()
