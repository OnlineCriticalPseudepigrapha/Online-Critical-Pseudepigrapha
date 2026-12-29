#!/usr/bin/env python3
"""Build the contributor task queue: one task per text, for its next step.

Reads static/data/catalog.json, the live XML in static/docs/, intros.json,
and the edition-licence notes (EDITIONS_CHECK.md, PD_CANDIDATES_B_C.md).
Writes TASK_QUEUE.md for the maintainer to review.

With --create, opens one GitHub issue per task (skips titles that already
exist). Do not run --create until the maintainer has reviewed TASK_QUEUE.md.

    python3 scripts/generate_task_queue.py            # write TASK_QUEUE.md
    python3 scripts/generate_task_queue.py --create   # also open issues (gh)
"""

import argparse
import glob
import json
import os
import re
import subprocess
import xml.etree.ElementTree as ET

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DOCS = os.path.join(ROOT, "static", "docs")

# task type -> (label, what "done" means)
TASKS = {
    "fix-metadata": (
        "task: metadata",
        "Every <version> has a language attribute and every reading's "
        "mss value names an <ms> declared in <manuscripts>, with a full "
        "bibliography entry.",
    ),
    "add-variants": (
        "task: variants",
        "Readings from at least one more witness (from the apparatus of the "
        "cited edition) are encoded as extra <reading> elements, each with mss sigla.",
    ),
    "translate-en": (
        "task: translation",
        "An English <version> aligned unit-for-unit with the base text, "
        "from a public-domain or CC BY translation, or a new translation "
        "marked as such in the version's author attribute.",
    ),
    "intro": (
        "task: introduction",
        "An entry in static/docs/intros.json for this file (title, date, "
        "provenance, witnesses, editions), with sources cited.",
    ),
    "proofread": (
        "task: proofread",
        "The base text has been checked against the page images of the cited "
        "edition; every correction is listed in the PR body with page/line.",
    ),
    "finish-staged": (
        "task: finish staged",
        "The staged material is converted to Grammateus XML in static/docs/, "
        "registered in reader.js, and passes scripts/test_all_editions.py.",
    ),
    "transcribe": (
        "task: transcribe",
        "A new Grammateus XML file in static/docs/ transcribed from the named "
        "public-domain edition, with page references, passing the validator.",
    ),
    "find-edition": (
        "task: find edition",
        "A comment (or PR to EDITIONS_CHECK.md) naming the best edition, its "
        "copyright status (pre-1930 / author died 70+ years ago / CC licence), "
        "and a scan link if public domain. No transcription yet.",
    ),
}


def load_pd_editions():
    """CAVT number -> list of table rows that name a likely-PD edition."""
    found = {}
    for name in ("EDITIONS_CHECK.md", "PD_CANDIDATES_B_C.md"):
        path = os.path.join(ROOT, name)
        if not os.path.exists(path):
            continue
        last = None
        for line in open(path, encoding="utf-8"):
            if not line.startswith("|") or "---" in line:
                continue
            cells = [c.strip() for c in line.strip().strip("|").split("|")]
            if not cells or cells[0] in ("CAVT", "#"):
                continue
            m = re.match(r"^(JH-\d+|\d+)", cells[0])
            num = m.group(1).lstrip("0") if m and not m.group(1).startswith("JH-") else (m.group(1) if m else last)
            last = num
            if not num:
                continue
            row = " | ".join(c for c in cells[1:] if c)
            low = row.lower()
            if ("copyright" in low and "PD" not in row) or "no text" in low or "lost" in low or "unedited" in low:
                continue
            found.setdefault(num, []).append(f"{row} ({name})")
    return found


def profile_xml(filename):
    root = ET.parse(os.path.join(DOCS, filename)).getroot()
    if root.tag != "book":
        return None  # TEI file stored in static/docs (e.g. DeathJos.xml)
    versions = root.findall("version") or [root]
    langs = [v.get("language") for v in versions]
    return {
        "langs": langs,
        "missing_lang": any(lang is None for lang in langs),
        "mss": len(root.findall(".//ms")),
        "variants": any(len(u.findall("reading")) > 1 for u in root.iter("unit")),
        "english": "English" in langs,
    }


def next_task(entry, intros, pd):
    status, fn = entry["status"], entry.get("filename") or ""
    if status == "live" and fn and os.path.exists(os.path.join(DOCS, fn)):
        p = profile_xml(fn)
        if p is None:
            return "proofread", f"`static/docs/{fn}` (TEI)"
        if p["missing_lang"] or p["mss"] == 0:
            return "fix-metadata", f"`static/docs/{fn}`: languages {p['langs']}, {p['mss']} witnesses declared"
        if fn not in intros:
            return "intro", f"`static/docs/{fn}` has no intros.json entry"
        if not p["variants"]:
            return "add-variants", f"`static/docs/{fn}`: {p['mss']} witness(es), no variant readings"
        if not p["english"]:
            return "translate-en", f"`static/docs/{fn}`: versions {sorted(set(filter(None, p['langs'])))}"
        return "proofread", f"`static/docs/{fn}`"
    if status == "staged":
        return "finish-staged", f"dossier `{entry.get('dossier')}`"
    if entry["cavt"] in pd:
        return "transcribe", "; ".join(pd[entry["cavt"]])
    return "find-edition", f"dossier `{entry.get('dossier')}`"


# Live XML files with no CAVT entry of their own. Alternates of a mapped text
# (2Bar-Syr, Esdr, Jubi, TAbA, TAbB, ApDan_TEI, 4Q548 within Amram) are left
# out; they are worked on through the main text's issue.
EXTRA_FILES = [
    {"id": "OCP-AndronAsaph", "title": "Andronicus and Asaph (Zodiac of the Patriarchs)", "lang": "Syriac",
     "status": "live", "filename": "AndronAsaph.xml"},
]


def build():
    catalog = json.load(open(os.path.join(ROOT, "static/data/catalog.json"), encoding="utf-8"))
    catalog += [dict(e, concordance={}) for e in EXTRA_FILES]
    intros = json.load(open(os.path.join(DOCS, "intros.json"), encoding="utf-8"))["documents"]
    pd = load_pd_editions()
    tasks = []
    for e in catalog:
        if e.get("status") in ("redirect", "lost"):
            continue
        kind, detail = next_task(e, intros, pd)
        tasks.append({
            "id": e["id"], "title": e["title"], "lang": e["lang"],
            "status": e["status"], "kind": kind, "detail": detail,
            "concordance": {k: v for k, v in e.get("concordance", {}).items() if v},
        })
    return tasks


def issue_title(t):
    return f"{t['id']}: {t['kind']} — {t['title']}"


def issue_body(t):
    label, done = TASKS[t["kind"]]
    conc = "\n".join(f"- {k}: {v}" for k, v in t["concordance"].items()) or "- (none)"
    return f"""**Text:** {t['title']} ({t['id']}, {t['lang']})
**Catalog status:** {t['status']}
**Next step:** `{t['kind']}`

### Inputs
{t['detail']}

### Concordance
{conc}

### Done when
{done}

### How to work on this
Read [CONTRIBUTING.md](../blob/master/CONTRIBUTING.md). Comment `/claim` to take
this issue; `/unclaim` to give it back. Cite the edition and page for every
reading. Do not fill gaps from memory or from a model. List anything you could
not verify under **Needs human review** in the PR.
"""


def write_queue(tasks):
    lines = ["# Contributor task queue (generated)", "",
             "Generated by `scripts/generate_task_queue.py`. Review, then run with "
             "`--create` to open one issue per row.", ""]
    by = {}
    for t in tasks:
        by.setdefault(t["kind"], []).append(t)
    for kind in TASKS:
        rows = by.get(kind, [])
        lines += [f"## {kind} ({len(rows)})", "", "| ID | Title | Lang | Inputs |", "|---|---|---|---|"]
        lines += [f"| {t['id']} | {t['title']} | {t['lang']} | {t['detail'].replace('|', '/')} |" for t in rows]
        lines.append("")
    path = os.path.join(ROOT, "TASK_QUEUE.md")
    open(path, "w", encoding="utf-8").write("\n".join(lines))
    print(f"Wrote {path}: " + ", ".join(f"{k}={len(v)}" for k, v in by.items()))


def create_issues(tasks):
    existing = set(json.loads(subprocess.check_output(
        ["gh", "issue", "list", "--state", "all", "--limit", "1000", "--json", "title", "--jq", "[.[].title]"])))
    for label, _ in list(TASKS.values()) + [("text-task", None)]:
        subprocess.run(["gh", "label", "create", label, "--force"], check=False, capture_output=True)
    for t in tasks:
        title = issue_title(t)
        if title in existing:
            continue
        subprocess.run(["gh", "issue", "create", "--title", title, "--body", issue_body(t),
                        "--label", "text-task", "--label", TASKS[t["kind"]][0]], check=True)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--create", action="store_true", help="open GitHub issues (after review)")
    args = ap.parse_args()
    tasks = build()
    write_queue(tasks)
    if args.create:
        create_issues(tasks)
