# PD candidates: CAVT Tier B & C (sweep 2026-10-18)

First pass over the 118 Tier B (68) + Tier C (50) works in `CAVT_GAPS.md` for
editions already in the public domain. Two methods were run; only the second
produced usable results.

## Method note

1. **Naive title search** (each row's CAVT descriptive Latin title → IA advancedsearch):
   118 queries, 31 raw hits, but low precision — descriptive titles like
   *Historia orientalis* match unrelated printed books, and the hits clustered on
   9 works, almost none of them the intended one. Raw output:
   `scratch/` CSV (gitignored). **Verdict: not a usable method** for these titles;
   the works must be found by their modern editorial names, not the CAVT Latin.
2. **Curated named-edition search** (16 queries against the classic editors): usable.
   Results below. Identifiers are archive.org item ids — none are confirmed PD-US
   by a renewal check yet; all pre-1930 by date.

## Confirmed-looking candidates

| CAVT | Work (Tier) | Edition | Item id | Date | Notes |
|---|---|---|---|---|---|
| 11 | Cauerna Thesaurorum (C) | Bezold, *Die Schatzhöhle* (Syriac text) | `dieschatzhhlea00bezouoft` | 1883 | Syriac original text |
| 11 | Cauerna Thesaurorum (C) | Budge, *The Book of the Cave of Treasures* | `bookofcaveoftrea0000eawa` | 1927 | English; US-PD by date |
| 66 | Henoch slauicus (B) | Morfill/Charles, *The Book of the Secrets of Enoch* | `bookofsecretsofe00morf` | 1896 | 2 Enoch, English from Slavonic |
| 205 | Odae Salomonis (B) | Harris, *The Odes and Psalms of Solomon* | `odespsalmsofsolo00harruoft` | 1911 | with 1909/1910 duplicates on IA |
| 195 | Historia et Sapientia Ahiqar (C) | Conybeare–Harris–Lewis, *The Story of Ahikar* | `storyofahikar0000cony` | 1913 | |
| 18–37 | Armenian Adam/Abel apocrypha (B) | Issaverdens, *The Uncanonical Writings of the O.T.* | `cu31924091353445` | 1901 | covers the Armenian cluster |
| 104–113 | Joseph apocrypha (C) | Fabricius, *Codex pseudepigraphus Veteris Testamenti* | not `codexpseudepigr01josegoog`: that scan is *Volumen alterum* (Josephus Christianus, *Hypomnesticon*; History of Joseph the Carpenter), checked 2026-12. No scan yet confirmed to contain CAVT 104–113 | 1713 | also 1722 vol. `A086B248` (unchecked) |
| 167 | Apocalypsis Eliae (B) | Steindorff, *Die Apokalypse des Elias* | `dieapokalypsede00steigoog` | 1899 | Coptic |
| 216 | Apocalypsis Sophoniae (B) | Steindorff volume above? (Lippl 1910 is the *canonical* Zephaniah — not this) | — | — | **not found**; check Steindorff 1899's companion texts |

## Searched, not found (or false positives only)

- **15 Lib. Adami (Mandaic)** — Norberg's *Codex Nasaraeus* (1815–16) did not surface; the
  hits were unrelated early-modern prints. Worth a direct IA browse of the Norberg
  volumes (they exist in European library collections).
- **254 Apocalypsis pseudo-Methodii** — Bonwetsch hits were other works; the 1897
  *Hippolytus Werke* is not the pseudo-Methodius edition. Sackur 1898 also not on IA.
- **227–228 Jeremiah apocrypha (Coptic)** — false positives (Reusner law disputations).
- **142–143 Mors Moysi / Mors Aaron (Ethiopic)** — zero hits under those names.
- **187 Apocalypsis Esdrae aethiopica** — Box's *Ezra-Apocalypse* (1912/1917) is **4 Ezra**,
  a different work; do not acquire it under this CAVT number.
- **2 Vita Adae (Latin)** — hits were unrelated (herbals, astrolabes).

## Next actions

1. Marshalled acquisitions: the nine candidates above are all readable/downloadable on IA
   as PD; fetch text layers with the `ia-loan-acquisition` workflow (no loan needed when
   the item is not access-restricted).
2. Do the **US renewal check** for the post-1929 ones (Budge 1927) before relying on PD-US.
3. Re-run this sweep as a curated list, not a title search: for each Tier B/C work, name
   its standard edition(s) from the DiTommaso dossier in `bibliography/` first, then hunt
   those names on IA. The dossiers already cite the editions.
4. Tiers still unsearched: the Armenian/Arabic/Ethiopic/Georgian clusters need their own
   repertoires (Issaverdens covers some Armenian; the Arabic and Ethiopic ones largely need
   print ILL).

## Verified Stage 1 → Stage 2 PD additions (2026-12-29)

| CAVT | Work | Editor / edition | Year | Archive.org ID | Notes |
|---|---|---|---|---|---|
| 014 | Conflictus Adae et Euae cum Satana | Malan, *The Book of Adam and Eve* (English) | 1882 | `TheConflictOfAdamEveAgainstSatan1882S.C.Malan275.pg` | Verified 2026-12-29 via IA advancedsearch |
| 015 | Liber Adami (Mandaean *Ginza*) | Lidzbarski, *Ginzā: Der Schatz der Mandäer* | 1925 | `ginza.-der-schatz-der-mandaer` | Verified 2026-12-29 via IA advancedsearch |
| 168 | Apocalypsis Eliae hebraica | Buttenwieser, *Die hebräische Elias-Apokalypse* | 1897 | `diehebrischeeli00buttgoog` | Verified 2026-12-29 via IA advancedsearch |
| 200 | 5 Maccabaeorum | Cotton, *The Five Books of Maccabees in English* | 1832 | `fivebooksofmacca00cot` | Verified 2026-12-29 via IA advancedsearch |
| 234 | Fragmentum latinum Apocalypsis Baruch syriacae | Ceriani, *Monumenta sacra et profana* V | 1868 | `Ceriani1868MonumentaSacraEtProfanaTom.V` | Verified 2026-12-29 via IA advancedsearch |
| 254 | Apocalypsis pseudo-Methodii | Sackur, *Sibyllinische Texte und Forschungen* | 1898 | `b24854773` | Same volume as CAVT-275; verified 2026-12-29 |
| 275 | Sibylla Tiburtina | Sackur, *Sibyllinische Texte und Forschungen* | 1898 | `b24854773` | Verified 2026-12-29 via IA advancedsearch |
| JH-17 | Hellenistic Synagogal Prayers (*Const. Ap.* 7–8) | Funk, *Didascalia et Constitutiones apostolorum* | 1905 | `didascaliaetcon00funkgoog` | Verified 2026-12-29 via IA advancedsearch |
| JH-18 | Sentences of the Syriac Menander | Land, *Anecdota syriaca* I | 1862 | `bub_gb_YyIpAAAAYAAJ` | Verified 2026-12-29 via IA advancedsearch |

## Verified Stage 1 subagent sweep — batches 1–3 (2026-12-29)

| CAVT | Work | Editor / edition | Year | Archive.org ID | Notes |
|---|---|---|---|---|---|
| 008 | Euangelium Euae (Gospel of Eve) | Holl, *Epiphanius* I (GCS 25), pp. 277–281 | 1915 | `epiphanius01epip` | Fragmentary in *Panarion* 26 |
| 016 | Historia creationis et transgressionis Adae | Issaverdens, *Uncanonical Writings of the O.T.* | 1901 | `UncannonicalWritingsOfTheOldTestament` | Armenian Adam cycle (English) |
| 017 | Historia expulsionis Adae e paradiso | Issaverdens, *Uncanonical Writings of the O.T.* | 1901 | `cu31924091353445` | Armenian Adam cycle (English) |
| 019 | Dicta Adae ad Seth | Issaverdens, *Uncanonical Writings of the O.T.* | 1901 | `cu31924091353445` | Armenian Adam cycle (English) |
| 020 | Mors Adae | Issaverdens, *Uncanonical Writings of the O.T.* | 1901 | `cu31924091353445` | Armenian Adam cycle (English) |

## Verified Stage 1 subagent sweep — batches 4–6 (2026-12-29)

| CAVT | Work | Editor / edition | Year | Archive.org ID / source | Notes |
|---|---|---|---|---|---|
| 068 | Historia Henoch et Eliae (Latin) | Godfrey of Viterbo *Pantheon* (*PL* 198 / *MGH SS* 22) | 1872 | search *PL* 198 / *MGH SS* 22 | Embedded in *Pantheon* (PD) |
| 069 | Apocalypsis Henoch (Syriac) | Chabot, *Chronique de Michel le Syrien* I.4 | 1899–1910 | search Chabot *Michel le Syrien* | Fragment (*1 En.* 6:1–6a, PD) |
| 076 | Gigantes (Armenian) | Issaverdens, *Uncanonical Writings of the O.T.* | 1901 | `UncannonicalWritingsOfTheOldTestament` | Armenian (English) |
| 078 | De sacerdotio Methusalem, Nir et Melchisedech | Sokolov / Speransky, *COIDR* 1910 vol. 4 | 1910 | Russian digital libs | *2 Enoch* 71–73 (PD) |
| 100 | Testamentum Jacob (Armenian) | Issaverdens, *Uncanonical Writings of the O.T.* | 1901 | `UncannonicalWritingsOfTheOldTestament` | Armenian (English) |
| 108 | Historia Joseph (Greek fragments) | Milne, *Catalogue of Literary Papyri in the BM* | 1927 | `catalogueofliter00brit` | *P. Lond.* 113 (13a, 12b) |
| 155 | Epistulae Salomonis ad reges Aegypti et Tyri | Gifford, *Eusebius Praeparatio Evangelica* 9 | 1903 | `tertullian.org` / archive.org | Eupolemus extract (PD) |
| 204 | Psalmi apocryphi syriaci | Wright, *PSBA* 9, pp. 257–258, 264–266 | 1887 | `proceedings09soci` | Also `tertullian.org` English |

## Verified pre-1930 PD subagent sweep (2026-12-29)

| CAVT | Work | Editor / edition | Year | Archive.org ID | Notes |
|---|---|---|---|---|---|
| 051 | Paraphrasis Seth | Wendland, *Hippolytus Werke* III (GCS 26) | 1916 | `hippolytuswerke03hipp` | *Refutatio* V |
| 095 | Historia de Melchisedech | Vassiliev, *Anecdota graeco-byzantina*, pp. 206–211 | 1893 | `anecdotagraecoby00vass` | Already local in `raw/editions/` |
| 165 | Aphikia (Arabic) | Gibson, *Apocrypha Arabica* (*Studia Sinaitica* VIII) | 1901 | `apocryphaarabic00gibsgoog` | Also HathiTrust `uc1.31175035183424` |
| 236 | Baruch Gnosticus (Justin) | Wendland, *Hippolytus Werke* III (GCS 26) | 1916 | `hippolytuswerke03hipp` | *Refutatio* V |
| 262 | Apocalypsis Danielis arabica | Macler, *RHR* 49 | 1904 | `apocalypsearabed00maclgoog` | Verified 2026-12-29 |
| 272 | Apocalypsis anonyma (Latin frag.) | James, *Apocrypha Anecdota* | 1893 | `apocryphaanecdot00jame` | Already local in `raw/editions/` |
| 277 | Palaea historica | Vassiliev, *Anecdota graeco-byzantina* | 1893 | `anecdotagraecoby00vass` | Already local in `raw/editions/` |

## Verified curated title+editor hits (2026-12-29)

| CAVT | Work | Editor / edition | Year | Archive.org ID | Notes |
|---|---|---|---|---|---|
| 255 | Ultima uisio Danielis (Greek) | Vassiliev, *Anecdota graeco-byzantina* | 1893 | `anecdotagraecoby00vass` | Already local in `raw/editions/`; identity-verified |
| 257 | Visio Danielis de tempore nouissimo et de fine mundi (Greek) | Vassiliev, *Anecdota graeco-byzantina* | 1893 | `anecdotagraecoby00vass` | Already local in `raw/editions/`; identity-verified |
| 258 | Sermo Johannis Chrysostomi e uisionibus Danielis (Greek) | Vassiliev, *Anecdota graeco-byzantina* | 1893 | `anecdotagraecoby00vass` | Already local in `raw/editions/`; identity-verified |
