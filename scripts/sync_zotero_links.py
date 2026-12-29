#!/usr/bin/env python3
"""
sync_zotero_links.py — Build static/data/zotero_links.json from the local
Zotero SQLite database (read-only, immutable=1) for the public
'Pseudepigrapha' group library (GroupID: 14605).

Never exposes local attachment paths or copyrighted PDF binaries.
Includes only public Zotero group URLs and items that carry a public URL or DOI.
"""

import json
import os
import sqlite3
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
CATALOG_PATH = BASE_DIR / "static" / "data" / "catalog.json"
OUTPUT_PATH = BASE_DIR / "static" / "data" / "zotero_links.json"
ZOTERO_DB = Path.home() / "Zotero" / "zotero.sqlite"

GROUP_ID = 14605
GROUP_SLUG = "pseudepigrapha"
MAX_ITEMS_PER_TEXT = 10

# Curated mapping from Zotero collection name -> CAVT catalog ID.
# Checked against static/data/catalog.json (2026-12-29).
COLLECTION_TO_CAVT = {
    "1 En.": "CAVT-061",
    "2 Bar.": "CAVT-233",
    "3 Bar.": "CAVT-235",
    "3 Macc.": "CAVT-198",
    "4 Bar.": "CAVT-225",
    "4 Ezra": "CAVT-180",
    "4 Macc.": "CAVT-199",
    "AdmonFlood": "CAVT-083",
    "ApAdam": "CAVT-012",
    "ApEzra": "CAVT-184",
    "Apoc. Dan.": "CAVT-253",
    "Apoc. El.": "CAVT-167",
    "Apoc. Mos. / LAE": "CAVT-001",
    "Apoc. Sedr.": "CAVT-JH-21",
    "Apoc. Zeph.": "CAVT-216",
    "Apocr. Ezek.": "CAVT-244",
    "Aris. Ex.": "CAVT-JH-04",
    "Aristob.": "CAVT-JH-14",
    "Artap.": "CAVT-JH-03",
    "Ben Sira": "CAVT-211",
    "Book of Giants": "CAVT-062",
    "Cl. Mal.": "CAVT-JH-05",
    "Dem.": "CAVT-JH-01",
    "El. Mod.": "CAVT-133",
    "Eup.": "CAVT-JH-02",
    "Ezek. Trag.": "CAVT-JH-13",
    "Hist. Jos.": "CAVT-109",
    "Hist. Rech.": "CAVT-166",
    "Jan. Jam.": "CAVT-129",
    "Jos. Asen.": "CAVT-105",
    "Jub.": "CAVT-132",
    "Let. Aris.": "CAVT-273",
    "Liv. Pro.": "CAVT-213",
    "Mart. Asc. Isa.": "CAVT-218",
    "Odes Sol.": "CAVT-205",
    "Ph. E. Poet": "CAVT-JH-11",
    "Pr. Jac.": "CAVT-103",
    "Pr. Jos.": "CAVT-107",
    "Pr. Man.": "CAVT-178",
    "Ps-Hec": "CAVT-JH-08",
    "Ps-Orpheus": "CAVT-JH-16",
    "Ps-Phoc": "CAVT-JH-15",
    "Ps.-Eup.": "CAVT-JH-06",
    "Pss. Sol.": "CAVT-212",
    "Qahat": "CAVT-120",
    "Sib. Or.": "CAVT-274",
    "T. 12 Patr.": "CAVT-118",
    "T. Ab.": "CAVT-088",
    "T. Adam": "CAVT-003",
    "T. Job": "CAVT-207",
    "Theod.": "CAVT-JH-12",
    "Theophilus": "CAVT-JH-07",
    "TMos": "CAVT-134",
    "Tobit": "CAVT-194",
    "TSol": "CAVT-162",
}


def priority_score(item: dict) -> tuple:
    """Lower tuple sorts first: prioritize Editions, Archive.org, OA, DOIs, and recent years."""
    url = (item.get("url") or "").lower()
    sub = (item.get("subcollection") or "").lower()
    title = (item.get("title") or "").lower()
    is_edition = 0 if ("edition" in sub or "edition" in title or "text" in title) else 1
    is_archive = 0 if ("archive.org" in url or "pseudepigrapha" in url or "perseus" in url) else 1
    is_doi = 0 if ("doi.org" in url) else 1
    is_book = 0 if item.get("item_type") in ("book", "bookSection", "journalArticle") else 1
    year = item.get("year") or "0"
    try:
        ynum = -int(year[:4])
    except ValueError:
        ynum = 0
    return (is_edition, is_archive, is_doi, is_book, ynum, title)


def main():
    if not ZOTERO_DB.exists():
        raise SystemExit(f"Zotero database not found: {ZOTERO_DB}")

    with open(CATALOG_PATH, "r", encoding="utf-8") as f:
        catalog = json.load(f)
    valid_ids = {e["id"] for e in catalog}

    uri = f"file:{ZOTERO_DB}?mode=ro&immutable=1"
    conn = sqlite3.connect(uri, uri=True)
    cur = conn.cursor()

    # Resolve libraryID for group 14605
    row = cur.execute("SELECT libraryID FROM groups WHERE groupID = ?", (GROUP_ID,)).fetchone()
    if not row:
        raise SystemExit(f"Group {GROUP_ID} not found in Zotero DB")
    lib_id = row[0]

    # Load all non-deleted collections in the group
    cols = cur.execute(
        """
        SELECT c.collectionID, c.key, c.collectionName, c.parentCollectionID
        FROM collections c
        WHERE c.libraryID = ?
          AND c.collectionID NOT IN (SELECT collectionID FROM deletedCollections)
        """,
        (lib_id,),
    ).fetchall()

    col_by_id = {}
    children = {}
    for cid, key, name, parent in cols:
        col_by_id[cid] = {"id": cid, "key": key, "name": name, "parent": parent}
        children.setdefault(parent, []).append(cid)

    def subtree_ids(root_id):
        out = [root_id]
        stack = [root_id]
        while stack:
            curr = stack.pop()
            for ch in children.get(curr, []):
                out.append(ch)
                stack.append(ch)
        return out

    # Preload field IDs
    field_ids = dict(cur.execute("SELECT fieldName, fieldID FROM fields").fetchall())
    f_title = field_ids.get("title")
    f_url = field_ids.get("url")
    f_doi = field_ids.get("DOI")
    f_date = field_ids.get("date")

    # Fetch field values for an item
    def get_item_meta(item_id):
        vals = cur.execute(
            """
            SELECT id.fieldID, idv.value
            FROM itemData id
            JOIN itemDataValues idv ON id.valueID = idv.valueID
            WHERE id.itemID = ? AND id.fieldID IN (?, ?, ?, ?)
            """,
            (item_id, f_title, f_url, f_doi, f_date),
        ).fetchall()
        vm = dict(vals)
        title = (vm.get(f_title) or "").strip()
        url = (vm.get(f_url) or "").strip()
        doi = (vm.get(f_doi) or "").strip()
        date = (vm.get(f_date) or "").strip()
        year = date[:4] if len(date) >= 4 and date[:4].isdigit() else ""
        # Creators (last names)
        creators = cur.execute(
            """
            SELECT c.lastName, c.firstName
            FROM itemCreators ic
            JOIN creators c ON ic.creatorID = c.creatorID
            WHERE ic.itemID = ?
            ORDER BY ic.orderIndex
            LIMIT 3
            """,
            (item_id,),
        ).fetchall()
        names = [ln or fn for ln, fn in creators if (ln or fn)]
        if len(names) == 1:
            author = names[0]
        elif len(names) == 2:
            author = f"{names[0]} & {names[1]}"
        elif len(names) >= 3:
            author = f"{names[0]} et al."
        else:
            author = ""
        return title, url, doi, year, author

    result = {}
    missing_ids = []

    for col_name, cavt_id in sorted(COLLECTION_TO_CAVT.items(), key=lambda x: x[1]):
        if cavt_id not in valid_ids:
            missing_ids.append((col_name, cavt_id))
            continue
        # Find top-level collection matching col_name (preferring parentCollectionID IS NULL)
        matches = [c for c in col_by_id.values() if c["name"] == col_name]
        if not matches:
            continue
        matches.sort(key=lambda c: (0 if c["parent"] is None else 1, c["id"]))
        root = matches[0]
        all_col_ids = subtree_ids(root["id"])

        placeholders = ",".join("?" for _ in all_col_ids)
        rows = cur.execute(
            f"""
            SELECT DISTINCT i.itemID, i.key, it.typeName, ci.collectionID
            FROM collectionItems ci
            JOIN items i ON ci.itemID = i.itemID
            JOIN itemTypes it ON i.itemTypeID = it.itemTypeID
            WHERE ci.collectionID IN ({placeholders})
              AND i.itemID NOT IN (SELECT itemID FROM deletedItems)
              AND it.typeName NOT IN ('attachment', 'note', 'annotation')
            """,
            all_col_ids,
        ).fetchall()

        seen_keys = set()
        total_items = set()
        public_candidates = []

        for item_id, key, type_name, cid in rows:
            total_items.add(key)
            if key in seen_keys:
                continue
            title, url, doi, year, author = get_item_meta(item_id)
            if not title:
                continue
            public_url = ""
            if url.startswith(("http://", "https://")):
                public_url = url
            elif doi:
                clean_doi = doi.replace("https://doi.org/", "").replace("http://dx.doi.org/", "").strip()
                public_url = f"https://doi.org/{clean_doi}"
            if not public_url:
                continue
            seen_keys.add(key)
            cit_parts = []
            if author and year:
                cit_parts.append(f"{author} ({year}),")
            elif author:
                cit_parts.append(f"{author},")
            elif year:
                cit_parts.append(f"({year})")
            cit_parts.append(title)
            citation = " ".join(cit_parts)
            public_candidates.append({
                "key": key,
                "citation": citation,
                "title": title,
                "year": year,
                "item_type": type_name,
                "subcollection": col_by_id[cid]["name"],
                "url": public_url,
                "zotero_url": f"https://www.zotero.org/groups/{GROUP_ID}/{GROUP_SLUG}/items/{key}",
            })

        public_candidates.sort(key=priority_score)
        trimmed = [
            {
                "key": it["key"],
                "citation": it["citation"],
                "url": it["url"],
                "zotero_url": it["zotero_url"],
            }
            for it in public_candidates[:MAX_ITEMS_PER_TEXT]
        ]

        result[cavt_id] = {
            "collection_key": root["key"],
            "collection_name": root["name"],
            "collection_url": f"https://www.zotero.org/groups/{GROUP_ID}/{GROUP_SLUG}/collections/{root['key']}",
            "item_count": len(total_items),
            "public_items": trimmed,
        }

    conn.close()

    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        json.dump(result, f, ensure_ascii=False, indent=2)
        f.write("\n")

    total_pub = sum(len(v["public_items"]) for v in result.values())
    print(f"Wrote {OUTPUT_PATH}: {len(result)} CAVT entries mapped, {total_pub} public item links")
    if missing_ids:
        print(f"Skipped (not in catalog.json): {missing_ids}")


if __name__ == "__main__":
    main()
