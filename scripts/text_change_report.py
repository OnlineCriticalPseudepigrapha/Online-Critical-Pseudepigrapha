#!/usr/bin/env python3
"""Report how much existing text a branch changed, as Markdown.

For each edition file in static/docs/ (Grammateus or TEI) that differs from BASE, count the
readings (version, unit id, option) that existed in BASE and whose text is now
different or gone. New readings are counted separately. A large share of
changed existing readings on a task that should only add material (variants,
translation, metadata) is a sign that an agent rewrote the text; reviewers
should look at it first.

    python3 scripts/text_change_report.py origin/master
"""

import difflib
import subprocess
import sys
import xml.etree.ElementTree as ET


TEI = "{http://www.tei-c.org/ns/1.0}"
XMLID = "{http://www.w3.org/XML/1998/namespace}id"


def tei_readings(root):
    """TEI files: text of every element with an xml:id, plus each <lem>/<rdg>
    keyed by its nearest id'd ancestor and its @wit."""
    out = {}

    def walk(el, anchor, n):
        if el.get(XMLID):
            anchor = el.get(XMLID)
            out[("id", anchor)] = " ".join("".join(el.itertext()).split())
        if el.tag in (TEI + "lem", TEI + "rdg"):
            key = ("app", anchor, el.tag[len(TEI):], el.get("wit", ""), n)
            out[key] = " ".join("".join(el.itertext()).split())
        counts = {}
        for child in el:
            k = (child.tag, child.get("wit", ""))
            counts[k] = counts.get(k, 0) + 1
            walk(child, anchor, counts[k])

    body = root.find(TEI + "text")
    walk(body if body is not None else root, None, 1)
    return out


def readings(xml_bytes):
    out = {}
    root = ET.fromstring(xml_bytes)
    if root.tag == TEI + "TEI":
        return tei_readings(root)
    if root.tag != "book":
        return out
    for vi, v in enumerate(root.findall("version") or [root]):
        vkey = f"{vi}:{v.get('title', '')}"
        for u in v.iter("unit"):
            for r in u.findall("reading"):
                key = (vkey, u.get("id"), r.get("option"), r.get("mss", "").strip())
                out[key] = "".join(r.itertext()).strip()
    return out


def words_changed(old, new):
    """Share of the old text's words that are not kept, in reading order.
    Unlike the keyed counts, this ignores renumbered ids and sigla."""
    a = " ".join(old.values()).split()
    b = " ".join(new.values()).split()
    if not a:
        return 0.0
    kept = sum(m.size for m in difflib.SequenceMatcher(None, a, b, autojunk=False).get_matching_blocks())
    return 1 - kept / len(a)


def show(ref, path):
    try:
        return subprocess.check_output(["git", "show", f"{ref}:{path}"], stderr=subprocess.DEVNULL)
    except subprocess.CalledProcessError:
        return None


def main(base):
    files = subprocess.check_output(
        ["git", "diff", "--name-only", f"{base}...HEAD", "--", "static/docs/*.xml", "static/docs/tei/*.xml"], text=True
    ).split()
    # TEI copies of Grammateus files are generated; measure the source only.
    files = [f for f in files if not (f.startswith("static/docs/tei/")
             and show("HEAD", "static/docs/" + f.rsplit("/", 1)[1]))]
    print("## Text change report\n")
    if not files:
        print("No edition files changed.")
        return
    print("| File | Existing readings | Changed | Removed | Added | Words changed % |")
    print("|---|---|---|---|---|---|")
    for f in files:
        old_b, new_b = show(base, f), show("HEAD", f)
        old = readings(old_b) if old_b else {}
        new = readings(new_b) if new_b else {}
        changed = sum(1 for k in old if k in new and new[k] != old[k])
        removed = sum(1 for k in old if k not in new)
        added = sum(1 for k in new if k not in old)
        w = words_changed(old, new)
        pct = f"{100 * w:.1f}" if old else "new file"
        flag = " ⚠️" if old and w > 0.02 else ""
        print(f"| `{f}` | {len(old)} | {changed} | {removed} | {added} | {pct}{flag} |")
    print("\n⚠️ = more than 2% of the existing words changed or removed. "
          "Check that every change is backed by the cited edition.")


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "origin/master")
