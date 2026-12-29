#!/usr/bin/env python3
"""
inject_zotero_links.py — Non-destructively inject Zotero Pseudepigrapha group
links from static/data/zotero_links.json into:
  1. texts/<CAVT-ID>.html (idempotent <!-- zotero:start -->...<!-- zotero:end --> block)
  2. static/data/catalog.json (adds zotero_url without touching other fields/statuses)
"""

import html
import json
import re
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
ZOTERO_JSON = BASE_DIR / "static" / "data" / "zotero_links.json"
CATALOG_JSON = BASE_DIR / "static" / "data" / "catalog.json"
TEXTS_DIR = BASE_DIR / "texts"

START_MARK = "<!-- zotero:start -->"
END_MARK = "<!-- zotero:end -->"
BLOCK_RE = re.compile(re.escape(START_MARK) + r".*?" + re.escape(END_MARK), re.DOTALL)


def render_block(entry: dict) -> str:
    col_url = html.escape(entry["collection_url"], quote=True)
    count = entry["item_count"]
    pub_items = entry.get("public_items", [])

    parts = [
        START_MARK,
        '      <section class="section-block">',
        "        <h3>Bibliography &amp; Online Resources (Zotero)</h3>",
        f'        <p><a href="{col_url}" target="_blank" rel="noopener" style="display:inline-block;padding:0.45rem 0.9rem;border:1px solid #cbd5e1;border-radius:6px;text-decoration:none;font-weight:600;">Browse {count} items in Zotero (Pseudepigrapha Group) &nearr;</a></p>',
    ]
    if pub_items:
        parts.append("        <ul>")
        for it in pub_items:
            cit = html.escape(it["citation"])
            url = html.escape(it["url"], quote=True)
            zurl = html.escape(it["zotero_url"], quote=True)
            parts.append(
                f'          <li><a href="{url}" target="_blank" rel="noopener">{cit}</a> '
                f'<a href="{zurl}" target="_blank" rel="noopener" style="font-size:0.85em;color:#64748b;">[Zotero]</a></li>'
            )
        parts.append("        </ul>")
    parts.append("      </section>")
    parts.append(f"      {END_MARK}")
    return "\n".join(parts)


def main():
    with open(ZOTERO_JSON, "r", encoding="utf-8") as f:
        zotero = json.load(f)

    # 1. Inject into texts/<ID>.html
    updated_html = 0
    missing_html = []
    no_article = []
    for cavt_id, entry in sorted(zotero.items()):
        stub_path = TEXTS_DIR / f"{cavt_id}.html"
        if not stub_path.exists():
            missing_html.append(cavt_id)
            continue
        text = stub_path.read_text(encoding="utf-8")
        block = render_block(entry)
        if START_MARK in text and END_MARK in text:
            new_text = BLOCK_RE.sub(lambda _m: block, text, count=1)
        elif "</article>" in text:
            new_text = text.replace("</article>", f"{block}\n\n    </article>", 1)
        else:
            no_article.append(cavt_id)
            continue
        if new_text != text:
            stub_path.write_text(new_text, encoding="utf-8")
            updated_html += 1

    # 2. Add zotero_url to static/data/catalog.json in place
    with open(CATALOG_JSON, "r", encoding="utf-8") as f:
        catalog = json.load(f)
    updated_cat = 0
    for item in catalog:
        cid = item.get("id")
        if cid in zotero:
            url = zotero[cid]["collection_url"]
            if item.get("zotero_url") != url:
                item["zotero_url"] = url
                updated_cat += 1
    if updated_cat:
        with open(CATALOG_JSON, "w", encoding="utf-8") as f:
            json.dump(catalog, f, indent=2, ensure_ascii=False)

    print(f"Updated {updated_html} stub HTML files, {updated_cat} catalog.json entries")
    if missing_html:
        print(f"Missing stub HTML ({len(missing_html)}): {missing_html}")
    if no_article:
        print(f"No </article> tag ({len(no_article)}): {no_article}")


if __name__ == "__main__":
    main()
