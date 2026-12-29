#!/usr/bin/env python3
"""
Build comprehensive scholarly stub pages for all 299 canonical texts in CANON.md.
Draws directly from:
1. data/master_crosswalk.csv (canonical numbers, 6-way concordance)
2. bibliography/*.md (DiTommaso dossiers, overviews, recensions, manuscript traditions)
3. bibliography/cavt_snippets/CAVT_*.md (Haelewyck CAVT clavis entries, witnesses, editions)
4. static/docs/intros.json (OCP editorial introductions, provenances, manuscripts)
5. static/docs/*.xml (live edition metadata, sizes, witnesses)
6. raw/cavt/denis2000_sections/*.md (Albert-Marie Denis 2000 analytical studies)

Outputs:
- texts/<ocp_id>.html (299 dedicated, standalone, SEO-optimized, beautifully styled scholarly stubs)
- texts/index.html (a clean static index linking every stub)
- static/data/catalog.json (enriched with full stub data)
"""

import os
import re
import csv
import sys
import json
import xml.etree.ElementTree as ET

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CROSSWALK_PATH = os.path.join(BASE_DIR, 'data', 'master_crosswalk.csv')
DOSSIERS_DIR = os.path.join(BASE_DIR, 'bibliography')
SNIPPETS_DIR = os.path.join(BASE_DIR, 'bibliography', 'cavt_snippets')
INTROS_PATH = os.path.join(BASE_DIR, 'static', 'docs', 'intros.json')
DOCS_DIR = os.path.join(BASE_DIR, 'static', 'docs')
OUTPUT_DIR = os.path.join(BASE_DIR, 'texts')
CATALOG_PATH = os.path.join(BASE_DIR, 'static', 'data', 'catalog.json')
OVERRIDES_DIR = os.path.join(BASE_DIR, 'static', 'data', 'overrides')


# Works whose crosswalk `dossier` is mainly about a different work (the dossier
# mentions them only in an appendix or index). Its overview, witness and edition
# sections describe that other work, so they must not appear on these pages.
# The pages fall back to the work's own Clavis entry instead.
SECONDARY_IN_DOSSIER = {
    # 1_Enoch.md
    'CAVT-060', 'CAVT-062', 'CAVT-063', 'CAVT-064', 'CAVT-065', 'CAVT-068',
    'CAVT-069', 'CAVT-071', 'CAVT-076', 'CAVT-082',
    # 4_Ezra.md
    'CAVT-184', 'CAVT-185', 'CAVT-186', 'CAVT-188', 'CAVT-189', 'CAVT-266',
    'CAVT-JH-21', 'CAVT-JH-22',
    'CAVT-200',                                      # 4_Maccabees.md
    'CAVT-168', 'CAVT-169',                          # Apocalypse_of_Elijah.md
    'CAVT-242',                                      # Apocryphon_of_Ezekiel.md
    'CAVT-109',                                      # History_of_Joseph.md
    'CAVT-079',                                      # Jubilees.md
    'CAVT-106',                                      # Prayer_of_Joseph.md
    'CAVT-011',                                      # Primary_Adam_Literature.md
    'CAVT-275',                                      # Sibylline_Oracles.md
    'CAVT-098', 'CAVT-099', 'CAVT-100',              # Testament_of_Abraham.md
    'CAVT-122', 'CAVT-123', 'CAVT-124', 'CAVT-125',  # Testament_of_Moses.md
    'CAVT-161',                                      # Testament_of_Solomon.md
    'CAVT-120', 'CAVT-153',                          # Testaments_of_the_Twelve_Patriarchs.md
}

# Supplement entries described in the Clavis under another number.
CLAVIS_ALIAS = {'CAVT-JH-21': '184'}  # Sedrach is no. 184.ii


def load_overrides():
    """Return {ID: override} from static/data/overrides/<ID>.json.

    An override may set `title`, `lang`, or any of the `details` sections
    (intro, provenance, manuscripts, bibliography). Anything it leaves out
    is generated from the crosswalk, dossiers, intros.json and XML as usual.
    """
    overrides = {}
    if not os.path.isdir(OVERRIDES_DIR):
        return overrides
    for f in sorted(os.listdir(OVERRIDES_DIR)):
        if f.endswith('.json'):
            with open(os.path.join(OVERRIDES_DIR, f), 'r', encoding='utf-8') as fh:
                overrides[f[:-5]] = json.load(fh)
    return overrides

os.makedirs(OUTPUT_DIR, exist_ok=True)

def inline_format(text):
    if not text:
        return ""
    text = re.sub(r'\*\*\*(.+?)\*\*\*', r'<strong><em>\1</em></strong>', text)
    text = re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', text)
    text = re.sub(r'\*(.+?)\*', r'<em>\1</em>', text)
    text = re.sub(r'(?<!\w)_(.+?)_(?!\w)', r'<em>\1</em>', text)
    text = re.sub(r'\[([^\]]+)\]\(([^)]+)\)', r'<a href="\2" target="_blank" rel="noopener">\1</a>', text)
    return text

def markdown_to_html(md_text):
    if not md_text:
        return ""
    if ('<p>' in md_text or '<div>' in md_text or '<table>' in md_text) and not md_text.strip().startswith(('*', '-')):
        return inline_format(md_text)

    lines = md_text.strip().split('\n')
    html_lines = []
    in_list = False

    for line in lines:
        stripped = line.strip()
        if not stripped:
            if in_list:
                html_lines.append('</ul>')
                in_list = False
            continue

        if stripped.startswith('#### '):
            if in_list:
                html_lines.append('</ul>')
                in_list = False
            html_lines.append(f'<h5 class="stub-subheading">{inline_format(stripped[5:].strip())}</h5>')
            continue
        elif stripped.startswith('### '):
            if in_list:
                html_lines.append('</ul>')
                in_list = False
            html_lines.append(f'<h4 class="stub-heading">{inline_format(stripped[4:].strip())}</h4>')
            continue

        if stripped.startswith('* ') or stripped.startswith('- '):
            if not in_list:
                html_lines.append('<ul class="stub-list">')
                in_list = True
            item_content = stripped[2:].strip()
            html_lines.append(f'<li>{inline_format(item_content)}</li>')
        else:
            if in_list:
                html_lines.append('</ul>')
                in_list = False
            html_lines.append(f'<p class="stub-paragraph">{inline_format(stripped)}</p>')

    if in_list:
        html_lines.append('</ul>')

    return '\n'.join(html_lines)

def parse_dossier(file_path):
    if not os.path.exists(file_path):
        return {}
    with open(file_path, 'r', encoding='utf-8') as f:
        content = f.read()

    sections = {}
    current_sec = None
    sec_content = []
    for line in content.split('\n'):
        m = re.match(r'^##\s+(\d+)\.\s+(.*)', line)
        if m:
            if current_sec:
                sections[current_sec] = '\n'.join(sec_content).strip()
            current_sec = m.group(2).strip()
            sec_content = []
        elif current_sec:
            if line.startswith('---'):
                continue
            sec_content.append(line)
    if current_sec:
        sections[current_sec] = '\n'.join(sec_content).strip()
    return sections

def parse_cavt_snippet(cavt_num):
    if not cavt_num or not cavt_num.isdigit():
        return {}
    num_padded = f"{int(cavt_num):03d}"
    snip_path = os.path.join(SNIPPETS_DIR, f"CAVT_{num_padded}.md")
    if not os.path.exists(snip_path):
        return {}

    with open(snip_path, 'r', encoding='utf-8') as f:
        content = f.read()

    cavt_entry_text = ""
    m = re.search(r'## 1\. CAVT Clavis Entry[^\n]*\n+```text\n(.*?)\n```', content, re.DOTALL)
    if m:
        cavt_entry_text = m.group(1).strip()

    return {
        'raw_cavt': cavt_entry_text,
        'full_content': content
    }

def main():
    if not os.path.isdir(DOSSIERS_DIR):
        # bibliography/ holds copyrighted dossiers and is gitignored, so clones
        # lack it. Running without it would strip details from every catalog entry.
        sys.exit("bibliography/ is missing (it is not in the public repository). "
                 "Skip this step: register the edition in reader.js and "
                 "data/master_crosswalk.csv, and the maintainer rebuilds the catalog after merge.")
    overrides = load_overrides()
    with open(CROSSWALK_PATH, 'r', encoding='utf-8') as f:
        crosswalk = list(csv.DictReader(f))

    intros_json = {}
    if os.path.exists(INTROS_PATH):
        with open(INTROS_PATH, 'r', encoding='utf-8') as f:
            intros_json = json.load(f).get('documents', {})

    # Load all dossiers
    dossiers = {}
    for f in os.listdir(DOSSIERS_DIR):
        if f.endswith('.md'):
            dossiers[f] = parse_dossier(os.path.join(DOSSIERS_DIR, f))

    # Hand-set values that the crosswalk does not carry are kept from the
    # existing catalog: the 'lost' and 'redirect' statuses, and extra keys such
    # as note, redirect_to and zotero_url.
    previous = {}
    if os.path.exists(CATALOG_PATH):
        with open(CATALOG_PATH, 'r', encoding='utf-8') as f:
            previous = {e['id']: e for e in json.load(f)}

    generated_stubs = []
    catalog_entries = []

    for row in crosswalk:
        ocp_id = row['ocp_canon_id']
        cavt_no = row['cavt_no']
        cant_no = row['cant_no']
        title = row['standard_title']
        section = row['section']
        lang = row['primary_language']
        xml_file = row['ocp_xml']
        dossier_file = row['dossier']
        status_raw = row['status']

        has_xml = bool(xml_file and os.path.exists(os.path.join(DOCS_DIR, xml_file)))
        if status_raw == 'In Progress / Staged':
            # Staged wins even if a file exists, until the crosswalk says Live.
            status = 'staged'
            has_xml = False
        elif has_xml:
            status = 'live'
        else:
            status = 'gap'
        prev = previous.get(ocp_id, {})
        catalog_status = prev['status'] if status == 'gap' and prev.get('status') in ('lost', 'redirect') else status

        # Gather modular data
        overview_html = ""
        provenance_html = ""
        mss_html = ""
        biblio_html = ""
        cavt_verbatim = ""

        # 1. From intros.json (highest priority for live editions)
        if xml_file and xml_file in intros_json:
            fields = intros_json[xml_file].get('fields', {})
            if fields.get('introduction'): overview_html = markdown_to_html(fields['introduction'])
            if fields.get('provenance'): provenance_html = markdown_to_html(fields['provenance'])
            if fields.get('manuscripts'): mss_html = markdown_to_html(fields['manuscripts'])
            if fields.get('bibliography'): biblio_html = markdown_to_html(fields['bibliography'])

        # 2. From Dossier (for both live and gap texts)
        if dossier_file in dossiers and ocp_id not in SECONDARY_IN_DOSSIER:
            d_sections = dossiers[dossier_file]
            if not overview_html:
                for k, v in d_sections.items():
                    if any(w in k.lower() for w in ['overview', 'compositional', 'structure', 'tradition', 'witness']):
                        overview_html = markdown_to_html(v)
                        break
            if not mss_html:
                for k, v in d_sections.items():
                    if any(w in k.lower() for w in ['witness', 'manuscript', 'tradition']):
                        mss_html = markdown_to_html(v)
                        break
            if not biblio_html:
                for k, v in d_sections.items():
                    if any(w in k.lower() for w in ['critical edition', 'edition', 'translation', 'studies', 'bibliography']):
                        biblio_html = markdown_to_html(v)
                        break

        # 3. From CAVT Snippets
        cavt_info = parse_cavt_snippet(CLAVIS_ALIAS.get(ocp_id, cavt_no))
        if cavt_info.get('raw_cavt'):
            cavt_verbatim = cavt_info['raw_cavt']
            if not biblio_html:
                cavt_entry_lines = cavt_verbatim.split('\n')
                biblio_html = f'<pre class="stub-codebox"><code>{cavt_verbatim}</code></pre>'

        # Default fallbacks if empty
        if not overview_html:
            overview_html = f"""<p class="stub-paragraph">
              <strong>{title}</strong> is indexed in the canonical master concordance as <strong>{ocp_id}</strong>
              {f'(CAVT {cavt_no})' if cavt_no else ''}.
              This text belongs to the <em>{section}</em> tradition of ancient Jewish and early Christian literature,
              predominantly preserved in {lang}.
            </p>"""

        # Hand-curated overrides win over generated values
        override = overrides.get(ocp_id, {})
        details_override = override.get('details', {})
        title = override.get('title', title)
        lang = override.get('lang', lang)
        overview_html = details_override.get('intro', overview_html)
        provenance_html = details_override.get('provenance', provenance_html)
        mss_html = details_override.get('manuscripts', mss_html)
        biblio_html = details_override.get('bibliography', biblio_html)

        # Generate the dedicated HTML Stub Page
        stub_filename = f"{ocp_id}.html"
        stub_path = os.path.join(OUTPUT_DIR, stub_filename)

        html_page = generate_stub_html(
            ocp_id=ocp_id,
            cavt_no=cavt_no,
            cant_no=cant_no,
            title=title,
            section=section,
            lang=lang,
            status=status,
            xml_file=xml_file if has_xml else "",
            concordance={
                'denis': row['denis_ref'],
                'ditommaso': row['ditommaso_ref'],
                'otp': row['otp_ref'],
                'apot': row['apot_ref'],
                'aot': row['sparks_ref']
            },
            overview_html=overview_html,
            provenance_html=provenance_html,
            mss_html=mss_html,
            biblio_html=biblio_html,
            cavt_verbatim=cavt_verbatim,
            dossier_file=dossier_file
        )

        with open(stub_path, 'w', encoding='utf-8') as f:
            f.write(html_page)

        generated_stubs.append({
            'id': ocp_id,
            'title': title,
            'cavt': cavt_no,
            'section': section,
            'lang': lang,
            'status': status,
            'url': f"texts/{stub_filename}"
        })

        catalog_entries.append({
            'id': ocp_id,
            'cavt': cavt_no,
            'cant': cant_no,
            'title': title,
            'section': section,
            'lang': lang,
            'status': catalog_status,
            'filename': xml_file if has_xml else '',
            'stub_url': f"texts/{stub_filename}",
            'dossier': dossier_file,
            'concordance': {
                'denis': row['denis_ref'],
                'ditommaso': row['ditommaso_ref'],
                'otp': row['otp_ref'],
                'apot': row['apot_ref'],
                'aot': row['sparks_ref']
            },
            'details': {
                'intro': overview_html,
                'provenance': provenance_html,
                'manuscripts': mss_html,
                'bibliography': biblio_html,
                'cavt_verbatim': cavt_verbatim
            }
        })
        for key, value in prev.items():
            catalog_entries[-1].setdefault(key, value)

    # Update static/data/catalog.json
    with open(CATALOG_PATH, 'w', encoding='utf-8') as f:
        json.dump(catalog_entries, f, indent=2, ensure_ascii=False)

    # Generate texts/index.html Directory
    generate_texts_index(generated_stubs)

    print(f"Successfully generated {len(generated_stubs)} scholarly stub pages in {OUTPUT_DIR}/")
    print(f"Updated {CATALOG_PATH}")

def generate_stub_html(ocp_id, cavt_no, cant_no, title, section, lang, status, xml_file,
                       concordance, overview_html, provenance_html, mss_html, biblio_html,
                       cavt_verbatim, dossier_file):
    is_live = (status == 'live')
    is_staged = (status == 'staged')

    status_badge = (
        '<span class="badge badge-live">&bull; Live Edition Available</span>' if is_live
        else '<span class="badge badge-staged">&bull; In Progress / Staged</span>' if is_staged
        else '<span class="badge badge-gap">Clavis Record / Gap</span>'
    )

    action_buttons = ""
    if is_live:
        action_buttons = f"""
          <div class="stub-actions">
            <a href="../reader.html?doc={xml_file}" class="btn-primary" title="Open interactive apparatus reader">
              <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5"><path d="M2 3h6a4 4 0 0 1 4 4v14a3 3 0 0 0-3-3H2z"></path><path d="M22 3h-6a4 4 0 0 0-4 4v14a3 3 0 0 1 3-3h7z"></path></svg>
              Read Critical Text Edition
            </a>
            <a href="../static/docs/{xml_file}" target="_blank" class="btn-outline">
              View TEI XML
            </a>
          </div>
        """
    else:
        action_buttons = f"""
          <div class="stub-actions">
            <span class="status-notice">
              <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="12" cy="12" r="10"></circle><line x1="12" y1="8" x2="12" y2="12"></line><line x1="12" y1="16" x2="12.01" y2="16"></line></svg>
              TEI XML full-text edition in preparation. This dossier serves as the canonical clavis authority record.
            </span>
          </div>
        """

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>{title} — {ocp_id} | Online Critical Pseudepigrapha</title>
  <meta name="description" content="Scholarly clavis dossier, manuscript witnesses, critical editions, and crosswalk concordance for {title} ({ocp_id})." />
  <link rel="icon" type="image/png" href="../static/favicon.png" />

  <link rel="preconnect" href="https://fonts.googleapis.com" />
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
  <link href="https://fonts.googleapis.com/css2?family=Cinzel:wght@600;700;800&family=Crimson+Pro:ital,wght@0,400;0,600;0,700;1,400&family=Inter:wght@400;500;600;700&family=Fira+Code:wght@400;500&display=swap" rel="stylesheet" />

  <style>
    :root {{
      --bg-primary: #fcfbfa;
      --bg-secondary: #f4f1ea;
      --bg-card: #ffffff;
      --text-primary: #1c232d;
      --text-secondary: #4a5568;
      --text-muted: #718096;
      --border-color: #e5dfd5;
      --accent-gold: #c59b27;
      --accent-gold-dark: #a07d1c;
      --font-title: 'Cinzel', serif;
      --font-serif: 'Crimson Pro', Georgia, serif;
      --font-sans: 'Inter', system-ui, -apple-system, sans-serif;
      --font-mono: 'Fira Code', monospace;
      --radius-sm: 6px;
      --radius-md: 10px;
      --radius-lg: 16px;
      --shadow-sm: 0 1px 3px rgba(0,0,0,0.05);
      --shadow-md: 0 4px 6px -1px rgba(0,0,0,0.07);
    }}
    [data-theme="dark"] {{
      --bg-primary: #0e131b;
      --bg-secondary: #161e2b;
      --bg-card: #1c2636;
      --text-primary: #f0f4f8;
      --text-secondary: #cbd5e1;
      --text-muted: #94a3b8;
      --border-color: #2b394d;
      --accent-gold: #e5b945;
      --accent-gold-dark: #c59b27;
    }}
    * {{ box-sizing: border-box; margin: 0; padding: 0; }}
    body {{
      background: var(--bg-primary);
      color: var(--text-primary);
      font-family: var(--font-sans);
      line-height: 1.6;
      min-height: 100vh;
      display: flex;
      flex-direction: column;
    }}
    header {{
      background: var(--bg-card);
      border-bottom: 1px solid var(--border-color);
      padding: 16px 24px;
      display: flex;
      align-items: center;
      justify-content: space-between;
    }}
    .brand {{
      display: flex;
      align-items: center;
      gap: 12px;
      text-decoration: none;
      color: var(--text-primary);
      font-weight: 700;
      font-family: var(--font-title);
    }}
    .brand-badge {{
      background: var(--accent-gold);
      color: #fff;
      padding: 4px 8px;
      border-radius: var(--radius-sm);
      font-size: 0.85rem;
    }}
    .nav-links a {{
      color: var(--text-secondary);
      text-decoration: none;
      font-size: 0.9rem;
      font-weight: 500;
      margin-left: 18px;
    }}
    .nav-links a:hover {{ color: var(--accent-gold); }}
    .container {{
      max-width: 1000px;
      margin: 32px auto;
      padding: 0 20px;
      flex: 1;
      width: 100%;
    }}
    .breadcrumbs {{
      font-size: 0.85rem;
      color: var(--text-muted);
      margin-bottom: 16px;
    }}
    .breadcrumbs a {{ color: var(--text-secondary); text-decoration: none; }}
    .breadcrumbs a:hover {{ text-decoration: underline; }}
    .stub-card {{
      background: var(--bg-card);
      border: 1px solid var(--border-color);
      border-radius: var(--radius-lg);
      padding: 32px;
      box-shadow: var(--shadow-sm);
      margin-bottom: 24px;
    }}
    .stub-header {{
      border-bottom: 1px solid var(--border-color);
      padding-bottom: 20px;
      margin-bottom: 24px;
    }}
    .stub-badges {{
      display: flex;
      gap: 8px;
      flex-wrap: wrap;
      margin-bottom: 12px;
    }}
    .badge {{
      display: inline-flex;
      align-items: center;
      padding: 4px 10px;
      border-radius: 999px;
      font-size: 0.76rem;
      font-weight: 600;
    }}
    .badge-live {{ background: #dcfce7; color: #15803d; border: 1px solid #bbf7d0; }}
    .badge-staged {{ background: #fef9c3; color: #854d0e; border: 1px solid #fef08a; }}
    .badge-gap {{ background: #f1f5f9; color: #475569; border: 1px solid #cbd5e1; }}
    .badge-lang {{ background: var(--bg-secondary); color: var(--text-primary); border: 1px solid var(--border-color); }}
    .badge-id {{ font-family: var(--font-mono); background: #eff6ff; color: #1e40af; border: 1px solid #bfdbfe; }}
    [data-theme="dark"] .badge-id {{ background: #1e293b; color: #93c5fd; border-color: #3b82f6; }}
    .stub-title {{
      font-family: var(--font-title);
      font-size: 2rem;
      color: var(--text-primary);
      margin-bottom: 8px;
    }}
    .stub-section-tag {{
      font-size: 0.95rem;
      color: var(--text-muted);
    }}
    .stub-actions {{
      margin-top: 18px;
      display: flex;
      gap: 12px;
      align-items: center;
      flex-wrap: wrap;
    }}
    .btn-primary {{
      background: var(--accent-gold);
      color: #fff;
      padding: 10px 18px;
      border-radius: var(--radius-sm);
      text-decoration: none;
      font-weight: 600;
      display: inline-flex;
      align-items: center;
      gap: 8px;
    }}
    .btn-primary:hover {{ background: var(--accent-gold-dark); }}
    .btn-outline {{
      background: transparent;
      color: var(--text-secondary);
      border: 1px solid var(--border-color);
      padding: 10px 18px;
      border-radius: var(--radius-sm);
      text-decoration: none;
      font-weight: 600;
    }}
    .btn-outline:hover {{ background: var(--bg-secondary); }}
    .status-notice {{
      display: inline-flex;
      align-items: center;
      gap: 8px;
      font-size: 0.88rem;
      color: var(--text-muted);
      background: var(--bg-secondary);
      padding: 8px 14px;
      border-radius: var(--radius-sm);
      border: 1px solid var(--border-color);
    }}
    .concordance-table {{
      width: 100%;
      border-collapse: collapse;
      margin: 16px 0;
      font-size: 0.9rem;
    }}
    .concordance-table th, .concordance-table td {{
      padding: 10px 14px;
      border: 1px solid var(--border-color);
      text-align: left;
    }}
    .concordance-table th {{
      background: var(--bg-secondary);
      color: var(--text-secondary);
      font-weight: 600;
      width: 220px;
    }}
    .section-block {{
      margin-top: 28px;
    }}
    .section-block h3 {{
      font-family: var(--font-title);
      font-size: 1.25rem;
      color: var(--accent-gold-dark);
      border-bottom: 1px solid var(--border-color);
      padding-bottom: 6px;
      margin-bottom: 14px;
    }}
    .stub-paragraph {{
      margin-bottom: 12px;
      line-height: 1.65;
      font-size: 0.96rem;
    }}
    .stub-list {{
      margin: 8px 0 16px 20px;
      line-height: 1.6;
      font-size: 0.94rem;
    }}
    .stub-subheading {{
      font-size: 1rem;
      margin: 14px 0 6px;
      color: var(--text-primary);
    }}
    .stub-codebox {{
      background: #0f172a;
      color: #e2e8f0;
      padding: 14px 16px;
      border-radius: var(--radius-md);
      font-family: var(--font-mono);
      font-size: 0.85rem;
      overflow-x: auto;
      margin: 12px 0;
    }}
    footer {{
      background: var(--bg-secondary);
      border-top: 1px solid var(--border-color);
      padding: 24px;
      text-align: center;
      font-size: 0.85rem;
      color: var(--text-muted);
    }}
  </style>
  <script>
    const savedTheme = localStorage.getItem('ocp-theme') || (window.matchMedia('(prefers-color-scheme: dark)').matches ? 'dark' : 'light');
    document.documentElement.setAttribute('data-theme', savedTheme);
  </script>
</head>
<body>

  <header>
    <a href="../index.html" class="brand">
      <span class="brand-badge">OCP</span>
      <span>Online Critical Pseudepigrapha</span>
    </a>
    <nav class="nav-links">
      <a href="../index.html#catalog">Catalog</a>
      <a href="../CANON.html" target="_blank">Master Canon</a>
      <a href="index.html">All Stubs (299)</a>
      <a href="https://github.com/OnlineCriticalPseudepigrapha/Online-Critical-Pseudepigrapha" target="_blank" rel="noopener">GitHub</a>
    </nav>
  </header>

  <main class="container">
    <div class="breadcrumbs">
      <a href="../index.html">Home</a> &rarr;
      <a href="index.html">Canonical Texts</a> &rarr;
      <span>{ocp_id}</span>
    </div>

    <article class="stub-card">
      <div class="stub-header">
        <div class="stub-badges">
          {status_badge}
          <span class="badge badge-id">{ocp_id}</span>
          <span class="badge badge-lang">{lang}</span>
          {f'<span class="badge badge-lang">CAVT {cavt_no}</span>' if cavt_no else ''}
          {f'<span class="badge badge-lang">{cant_no}</span>' if cant_no else ''}
        </div>
        <h1 class="stub-title">{title}</h1>
        <div class="stub-section-tag">
          <strong>Corpus Section:</strong> {section}
        </div>
        {action_buttons}
      </div>

      <!-- 6-Way Concordance Table -->
      <section class="section-block">
        <h3>1. Standard Clavis Concordance (6-Way Matrix)</h3>
        <table class="concordance-table">
          <tbody>
            <tr>
              <th>OCP Canon Identifier</th>
              <td style="font-family:var(--font-mono); font-weight:600;">{ocp_id}</td>
            </tr>
            <tr>
              <th>CAVT (Haelewyck 1998)</th>
              <td>{f'No. {cavt_no}' if cavt_no else 'Excluded from CAVT remit (Judaeo-Hellenistica / Sectarian)'}</td>
            </tr>
            <tr>
              <th>CANT Identifier</th>
              <td>{cant_no if cant_no else '—'}</td>
            </tr>
            <tr>
              <th>Denis (1970 / 2000)</th>
              <td>{concordance['denis'] if concordance['denis'] else '—'}</td>
            </tr>
            <tr>
              <th>DiTommaso (2001)</th>
              <td>{concordance['ditommaso'] if concordance['ditommaso'] else '—'}</td>
            </tr>
            <tr>
              <th>Charlesworth (OTP)</th>
              <td>{concordance['otp'] if concordance['otp'] else '—'}</td>
            </tr>
            <tr>
              <th>Charles (APOT)</th>
              <td>{concordance['apot'] if concordance['apot'] else '—'}</td>
            </tr>
            <tr>
              <th>Sparks (AOT 1984)</th>
              <td>{concordance['aot'] if concordance['aot'] else '—'}</td>
            </tr>
          </tbody>
        </table>
      </section>

      <!-- Overview Section -->
      <section class="section-block">
        <h3>2. Overview &amp; Textual Contents</h3>
        {overview_html}
      </section>

      <!-- Provenance Section -->
      {f'''<section class="section-block">
        <h3>3. Date, Language &amp; Provenance</h3>
        {provenance_html}
      </section>''' if provenance_html else ''}

      <!-- Witnesses & Manuscripts -->
      {f'''<section class="section-block">
        <h3>4. Manuscript Witnesses &amp; Shelfmarks</h3>
        {mss_html}
      </section>''' if mss_html else ''}

      <!-- Critical Editions & Bibliography -->
      {f'''<section class="section-block">
        <h3>5. Standard Critical Editions &amp; Studies</h3>
        {biblio_html}
      </section>''' if biblio_html else ''}

      <!-- CAVT Clavis Record -->
      {f'''<section class="section-block">
        <h3>6. Clavis Apocryphorum Veteris Testamenti (Verbatim Entry)</h3>
        <pre class="stub-codebox"><code>{cavt_verbatim}</code></pre>
      </section>''' if cavt_verbatim else ''}

    </article>
  </main>

  <footer>
    <p>&copy; 2006–2026 Online Critical Pseudepigrapha. Open Access Digital Humanities.</p>
  </footer>

</body>
</html>
"""

def generate_texts_index(stubs):
    stubs_by_sec = {}
    for s in stubs:
        sec = s['section']
        stubs_by_sec.setdefault(sec, []).append(s)

    items_html = []
    for sec, items in sorted(stubs_by_sec.items()):
        items_html.append(f'<h3 style="margin:24px 0 10px; color:var(--accent-gold-dark); font-family:var(--font-title);">{sec}</h3>')
        items_html.append('<ul style="list-style:none; padding-left:0; display:grid; grid-template-columns:repeat(auto-fill, minmax(300px, 1fr)); gap:10px;">')
        for it in items:
            is_live = (it['status'] == 'live')
            badge = '<span style="color:#15803d; font-weight:700;">[Live]</span> ' if is_live else '<span style="color:#64748b;">[Clavis]</span> '
            items_html.append(f"""
              <li style="background:var(--bg-card); border:1px solid var(--border-color); padding:10px 14px; border-radius:6px;">
                <a href="{it['id']}.html" style="text-decoration:none; color:var(--text-primary); font-weight:600; display:block;">
                  {badge}<code>{it['id']}</code>: {it['title']}
                </a>
                <span style="font-size:0.8rem; color:var(--text-muted);">{it['lang']}</span>
              </li>
            """)
        items_html.append('</ul>')

    index_html = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>Canonical Pseudepigrapha Directory (299 Texts) — OCP</title>
  <link rel="icon" type="image/png" href="../static/favicon.png" />
  <link href="https://fonts.googleapis.com/css2?family=Cinzel:wght@600;700;800&family=Inter:wght@400;500;600;700&family=Fira+Code:wght@400;500&display=swap" rel="stylesheet" />
  <style>
    :root {{
      --bg-primary: #fcfbfa;
      --bg-card: #ffffff;
      --text-primary: #1c232d;
      --text-muted: #718096;
      --border-color: #e5dfd5;
      --accent-gold: #c59b27;
      --accent-gold-dark: #a07d1c;
      --font-title: 'Cinzel', serif;
      --font-sans: 'Inter', sans-serif;
      --font-mono: 'Fira Code', monospace;
    }}
    body {{ background: var(--bg-primary); color: var(--text-primary); font-family: var(--font-sans); line-height: 1.6; margin: 0; padding: 20px; }}
    .container {{ max-width: 1100px; margin: 0 auto; }}
    header {{ border-bottom: 1px solid var(--border-color); padding-bottom: 20px; margin-bottom: 24px; }}
    h1 {{ font-family: var(--font-title); font-size: 2.2rem; }}
    a {{ color: var(--accent-gold-dark); text-decoration: none; }}
    a:hover {{ text-decoration: underline; }}
  </style>
</head>
<body>
  <div class="container">
    <header>
      <p><a href="../index.html">&larr; Return to OCP Main Site &amp; Interactive Reader</a></p>
      <h1>OCP Canonical Clavis Directory</h1>
      <p style="color:var(--text-muted);">
        Comprehensive authority records and scholarly dossiers for all 299 texts of the Old Testament Pseudepigrapha (CANON.md framework).
      </p>
    </header>
    <main>
      {''.join(items_html)}
    </main>
  </div>
</body>
</html>"""

    with open(os.path.join(OUTPUT_DIR, 'index.html'), 'w', encoding='utf-8') as f:
        f.write(index_html)

if __name__ == '__main__':
    main()
