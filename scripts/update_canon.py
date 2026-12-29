#!/usr/bin/env python3
"""Refresh the tables and statistics of CANON.md from data/master_crosswalk.csv.

Prose is left alone. Titles link to the dossier pages in texts/. A hand-written
remark in the status column (anything other than a file name) is kept.
"""
import csv
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CANON = ROOT / "CANON.md"
ROW = re.compile(r"^\| \*\*(CAVT-[\w-]+)\*\* \|.*\*\* \(([^)]*)\) \|$")

rows = list(csv.DictReader(open(ROOT / "data" / "master_crosswalk.csv", encoding="utf-8")))
lines = CANON.read_text(encoding="utf-8").split("\n")
remarks = {m[1]: m[2] for m in map(ROW.match, lines) if m and m[2] != "—" and not m[2].startswith("`")}


def render(r, with_cavt):
    cid = r["ocp_canon_id"]
    ref = f"`{r['ocp_xml']}`" if r["ocp_xml"] else remarks.get(cid, "—")
    cells = [f"**{cid}**"] + ([r["cavt_no"]] if with_cavt else [])
    cells += [f"[{r['standard_title']}](texts/{cid}.html)", r["primary_language"]]
    cells += [r[k] or "—" for k in ("denis_ref", "ditommaso_ref", "otp_ref", "apot_ref", "sparks_ref")]
    return "| " + " | ".join(cells + [f"**{r['status']}** ({ref})"]) + " |"


live = [r for r in rows if r["status"] == "Live Edition"]
supplement = [render(r, False) for r in rows if r["category"] != "CAVT Backbone"]
backbone = [render(r, True) for r in rows if r["category"] == "CAVT Backbone"
            and (r["otp_ref"] or r["apot_ref"] or r["sparks_ref"] or r["status"] == "Live Edition")]

out, tables = [], [supplement, backbone]
for line in lines:
    if ROW.match(line):
        continue
    out.append(line)
    if re.match(r"^\|(---\|)+$", line):
        out.extend(tables.pop(0))
text = "\n".join(out)
counts = {
    "Active Live Editions in OCP XML": len(live),
    "Works with DiTommaso Research Dossiers": sum(bool(r["dossier"]) for r in rows),
    "Works Covered in Charlesworth OTP 1 & 2": sum(bool(r["otp_ref"]) for r in rows),
    "Works Covered in Charles APOT 1 & 2": sum(bool(r["apot_ref"]) for r in rows),
    "Works Covered in Sparks AOT": sum(bool(r["sparks_ref"]) for r in rows),
    "Works Covered in Denis (2000 Tome II Sections Allocated)": sum(bool(r["denis_ref"]) for r in rows),
}
for label, n in counts.items():
    text, hits = re.subn(rf"({re.escape(label)}\*\*: )\d+", rf"\g<1>{n}", text)
    assert hits == 1, label
text = text.replace("raw/cavt/master_crosswalk.csv", "data/master_crosswalk.csv")
CANON.write_text(text, encoding="utf-8")
print(f"CANON.md: {len(supplement)} supplement rows, {len(backbone)} CAVT rows, {len(live)} live")
