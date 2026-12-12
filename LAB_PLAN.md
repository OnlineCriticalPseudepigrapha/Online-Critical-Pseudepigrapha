# LAB_PLAN — Pseudo-Philo, *Liber Antiquitatum Biblicarum* (CAVT 131)

Plan for open issues **#4, #5, #14** (Latin text and introduction). Written 2026-10-18.

## Source now on disk

| What | Where | Notes |
|---|---|---|
| IA OCR text layer, whole book | `raw/editions/Pseudo-Philo_LAB_Kisch1949_djvu.txt` | 314 leaves, `===== PAGE n =====` markers; gitignored |
| Latin text section extract | `scratch/lab/kisch_latin_text_raw.txt` | leaves 141–302 = Kisch printed pp. 108–272; gitignored |
| Chapter→page map | `scratch/lab/LAB_CHAPTER_MAP.json` | 58 of 65 chapter headings auto-detected; see caveats |

Scans: `pseudophiloslibe0000guid_l9x6` (IA, `inlibrary`/`printdisabled` pool — 1-hour loan,
no LCP license issued; text layer captured via `BookReaderGetTextWrapper`, see
`NEXT.md` 2026-10-18). Captured for research use; no republication.

## Structure of the Kisch edition (scan leaves)

- 137: PART TWO title; 138–140: sigla of manuscripts; **141–302: Latin text** (chapters I–LXV);
  303+: indexes/bibliography rear matter. Front matter: 9–14 title/copyright/preface/ToC/illustrations;
  15–136: PART ONE (Introduction, in English).

## Chapter map (detected)

Complete run **I–XXIV** (pp. 141–208), then XXVI–XXXII, XXXIV–XXXVII, XXXIX–XLII, XLIV–LI,
LIV–LXIII, LXV. Headings for **25, 33, 38, 43, 52, 53, 64** were not matched by the OCR scan
(heading strings damaged); the editor should key those off the printed page ranges in the
map's neighbourhood rather than trusting the gap list. Chapter LXV at p300 is the final chapter —
matches the standard 65-chapter LAB.

## OCR quality (measured, Latin-text pages only)

- 44,941 word-like tokens; **0.43 % garbled** tokens (character–digit mixes). Clean enough to
  work from, not clean enough to publish unverified.
- Regular defects: superscript apparatus sigla interleave into the line (`I. 1. INITIUM MUNDI.®`),
  occasional digit/letter confusions (`2r` for a MS siglum, `Tune` for `Tunc`, `Ihesus autemy`).
- **Crucial**: Kisch prints a full **apparatus criticus at the foot of each page**, and the OCR
  text runs it straight into the chapter text (`5, 4. 5 Gen. 5, 6-7. ... Adm. M; om. A; Phil...`).
  Any extraction must split text vs apparatus before markup — the two streams are interleaved,
  not separated by a marker.

## Work plan for #4 / #5 / #14

1. **Choose the base text policy.**   Kisch's edition is Admont-based with the Melk manuscript and
   the editio princeps (Sichardus 1527, already in `raw/editions/` as `ARes69403`) in the apparatus.
   OCP's existing XML editions (e.g. `Demetr.xml`, `Justus.xml`) show the house style: one `<div>` per
   chapter, `<unit>` per verse, readings attributed by witness sigla. Confirm with Ken whether
   OCP's LAB text should follow Kisch's Admont base or the OCP convention of a majority/eclectic text.
2. **Split text from apparatus** (Kisch pp. 108–272): script a rule — apparatus lines follow the
   verse-number pattern `N, M.` + `<sigla>`; text lines carry the running Latin. Verify against
   the printed page images (available in the loan session while it lasts; otherwise the leaf URIs
   in `scratch/lab/` notes).
3. **Proofread chapter by chapter** against the facsimile (the 0.43 % defect rate means roughly
   one error per ~230 tokens — every chapter needs a pass).
4. **Markup**: build `static/docs/LAB.xml` (+ `static/docs/tei/LAB.xml` twin, per repo convention),
   chapters I–LXV, verse units per Kisch's numbering; sigla from scan pp. 138–140.
5. **Introduction (#14)**: Kisch's English introduction (pp. iii–97 of the printed book) is a
   copyright source — do NOT paste it into the public repo. Draft an original OCP introduction
   citing Kisch, Harrington–Cazeaux (SC 229, ILL pending), and the DiTommaso dossier
   (`bibliography/`); add to `databases/storage.sqlite` + regenerate `static/docs/intros.json`.
6. **Register**: update `OCP_DOCUMENTS` in `static/js/reader.js`, `EDITIONS_CHECK.md`,
   and the CAVT crosswalk row for 131.

## PoC result — chapter I (2026-10-18)

`scratch/lab/ch01_text_draft.txt` + `ch01_apparatus.txt` (gitignored working files),
produced by a rule-based split of leaf 141:

- Rule: apparatus = lines with biblical refs (`Gen. 5, 6-7.`), editorial Latin
  (`om. add. corr. lac.`), or 2+ witness sigla (`Adm. M; om. A; Phil…`); everything
  else is text. Normalization is mechanical only: hyphen-join across line breaks,
  strip glyph noise (`® ™ ° | ¦`), unwrap, collapse whitespace. **No alphanumerics
  are added or deleted** — OCR errors remain visible for proofreading.
- Result: 166 words of continuous chapter I Latin (verses 1–10) + a clean apparatus
  block; split counts on leaves 141–146 were 27 text / 30 apparatus / 18 blank lines.
- Known leaks to proofread: manuscript superscripts survive inside the text stream
  (`…unam 2r filiam…`), stray sigla after punctuation (`Zarama,?`), and OCR letter
  confusions (`viwit` for `vixit`, `fiias` for `filias`, `Tune` for `Tunc`).
- Chapter I continues past leaf 141 (verses 11+ on 142), so the per-chapter extractor
  must run to the next detected chapter heading, not to a page break.

### Whole-text chapter drafts (same day)

`scratch/lab/chapters/chNN_{text,apparatus}.txt` + `chapters_summary.json`: the same
split applied to **all 58 detected chapters**, 28,695 words total.

Read them as a rough working draft, not an edition:
- Chapter leaves come from the detected-heading map; where a heading was missed
  (25, 33, 38, 43, 52, 53, 64 by number, plus boundary drift elsewhere) the neighbouring
  chapter's leaf range widens, so **thin chapters (<500 words; 31 flagged in the summary)
  mostly mean a boundary problem, not a short chapter**.
- Apparatus detection is line-based and imperfect: some apparatus sigla still sit in the
  text files, some text lines (short ones with a witness siglum) landed in the apparatus.
- The verse-number column in `chapters_summary.json` is advisory only — the regex catches
  printed page numbers and apparatus refs too (e.g. "108" for ch. 65).
- Nothing here is quotable: every line still needs facsimile/proofread verification.

## Cautions

- The IA text layer is OCR, not an e-text; every quotation that ships must be facsimile-verified.
- `raw/` and `scratch/` are gitignored by design — the committed artifacts are the XML, the
  intro JSON, and the governance docs; nothing here licenses republication of Kisch's text.
- The 1-hour IA loan is transient: page-image checks must happen during a loan session or from
  the printed copy.

## Copyright check for issue #4 (2026-12-11)

- Kisch, *Pseudo-Philo's Liber Antiquitatum Biblicarum* (Notre Dame: Publications in Mediaeval Studies 10, 1949) was first published in the US in 1949, so it stayed in copyright only if it was renewed in 1976–77.
- The Stanford Copyright Renewal Database (exhibits.stanford.edu/copyrightrenewals, renewals 1950–92) has **no renewal**. Searches for "Kisch", "antiquitatum", "Pseudo-Philo" and "Mediaeval Studies" Notre Dame found only one Kisch renewal, an unrelated book (Cecil Kisch, *The Wagon of Life*, R597760).
- The work is therefore **very probably US public domain** (not renewed). It is a US first publication, so URAA restoration does not apply. Internet Archive's lending-only status is a default access setting, not a rights determination. HathiTrust's record could not be checked (it refused automated access, 403).
- Consequence: OCP can publish a Latin text based on Kisch's Admont text (and his apparatus) with credit, without asking permission. Sichardus 1527 (`raw/editions/ARes69403`) remains a fallback that is public domain beyond doubt.
- Issue #4 ("Acquire permission for LAB eclectic text", 2018, no body) does not say whose eclectic text was meant. Most likely Harrington (SC 229, 1976) or Jacobson (1996), both still in copyright. Base-text decision pending from Ken.
- **Resolved 2026-12-11:** Ken chose Kisch's Admont-based text as the base (see below), so no permission is needed. Issue #4 closed on GitHub with this evidence. Reopen only if a renewal record surfaces.

## Draft Latin text built (2026-12-11, branch `lab-kisch`)

- Ken chose **Kisch's Admont-based text** as the base.
- Source: a searchable PDF of Kisch 1949 (`raw/editions/Kisch_Pseudo-Philo_Liber_Antiquitatum_Biblicarum_1949.pdf`, 291 pp., gitignored). The Latin text is on PDF pp. 123–284 (printed 109–270); PDF page = printed + 14.
- `scripts/extract_kisch_lab.py` reads the PDF text layer with word bounding boxes and sorts words by height: body 9.0, superscript sigla ≈3, apparatus 8.1, apparatus sigla ≈2.8. Running heads (y<78) and folio marks (outer margin) are set aside. It writes `scratch/lab/kisch_pdf/{pages.json,chapters.json,apparatus.txt}`. Chapters are found in sequence (it tolerates letter-spaced "X X X . 1 ." and "[1.]"). Verses are found as the next expected number, inline or at line start, tolerating l/I/O/S misreadings.
- Result: **65 chapters, 582 verses**. Two verse breaks were not found and are merged into the previous verse: XIX 9 (in 19.8) and LVI 5 (in 56.4).
- `scripts/build_lab_kisch.py` → `static/docs/LAB.xml` (base reading `Adm`), then `grammateus_to_tei.py` → `static/docs/tei/LAB.xml`. LAB is registered in `OCP_DOCUMENTS` in reader.js and renders in the reader.
- **Not yet done:** (1) proofreading against the page images. OCR slips remain, e.g. 1.1 "Alios" for "filios", 1.4 "Asin.s", plus stray sigla letters printed full-size. (2) Encoding the apparatus from `apparatus.txt` (sigla A = Sichardus 1527, M = Melk, etc.; see Kisch pp. 105–108). (3) The intro (#14). (4) The catalog: CAVT-131 stays `staged` until the text is proofread.
- Free OpenRouter vision models were tested on p. 111 (2026-12-11). Gemma 4 was rate-limited (429), and Nemotron 3.5 VL spent its whole token budget reasoning and returned no text. Mistral OCR (≈$4/1000 pp.) is the paid alternative for a proofreading pass.
