# Editions not acquired (2026-10-17)

This lists only the editions I looked for and couldn't get. Most of the 211 gap works in CAVT_GAPS.md (tiers A, B and C) have not been searched for at all; see "Not yet searched" below.

## Not available (copyright, loan-only, or waiting)
| Edition | CAVT | Reason |
|---|---|---|
| Kisch, *Pseudo-Philo's Liber Antiquitatum Biblicarum*, Notre Dame 1949 | 131 | archive.org lending only; all copies (`pseudophiloslibe0000phil/guid/unse/guid_l9x6/guid_q5o1`) are `printdisabled`+`inlibrary` — restricted pool. Oct 17: a 1-hour in-library borrow **does** succeed on `guid_l9x6` for a regular account (button flips to "Return now", auto-renewing) and the 16.5 MB `.lcpdf` downloads but no `license.lcpl` is issued for that loan type (`.lcpl` URL 404s; download menu empty; only loan-length option is 1-hour) → undecryptable. The 14-day LCP fulfillment that issues the `.lcpl` exists only for normal lendable-pool items or print-disability accounts. US renewal not yet confirmed |
| Harrington & Cazeaux, *Pseudo-Philon: Les Antiquités bibliques* (SC 229), 1976 | 131 | copyright |
| Wahl, *Apocalypsis Esdrae, Apocalypsis Sedrach, Visio Beati Esdrae* (PsVTGr 4), 1977 | 184 | copyright |
| Pietersma, *The Apocryphon of Jannes and Jambres the Magicians*, Brill 1994 | 129 (Greek) | copyright |
| Denis, *Introduction à la littérature religieuse judéo-hellénistique*, Brepols 2000 | crosswalk | inter-library loan not yet arrived |

## Acquired since (2026-10-17)
- Preuschen, *Origenes Werke* IV (GCS 10), 1903 -> raw/editions/origenes-werke.-bd-4-1903.pdf. Precatio Josephi at p. 88, ll. 18-19 (per the index).
- Cockayne, *Narratiunculae*, 1861 -> raw/editions/narratiunculaean00cockuoft.pdf. Contains the Latin fragment ("Mambres Magicus").

## Restricted
| Edition | CAVT | Status |
|---|---|---|
| Delatte, *Anecdota Atheniensia*, 1927 | 161 | in raw/; PD in the US only (Canada 2035) |

## Not yet searched
- The tier A works with only "modern" editions (after 1929) are likely under copyright. In CAVT_GAPS.md, look for rows in section 3.1 whose Editions column says "modern".
- The tier A works marked "PD?" have not been searched for, apart from the Greek/Syriac and Latin batches recorded in EDITIONS_CHECK.md.
- Tiers B and C have not been searched for at all.
- The M variants for 5–6 Ezra are in Bensly 1895, which we already have; they just haven't been extracted.


## Acquired 2026-12-29 (acquisition run, IA loans + PD scans)

- **`CAVT-012`** (*Apocalypsis Adae*, NHC V,5): *Facsimile Edition … Codex V* (Leiden, 1975) located on IA as `facsimileedition0005unse` (inlibrary/printdisabled). Borrowed in scholar Chrome; BookReader text layer captured to `raw/editions/facsimileedition0005unse_djvu.txt` (128 leaves; plates are image-only Coptic, OCR sparse). Relevant printed pp. 74–95 = plates 74–95 = ms. pp. [64]–[85] (leafNum 98–119). The `.lcpdf` + `.lcpl` (LCP profile-1.0, loan window 2026-12-29T14:56Z–15:52Z) are in `raw/editions/`; plain PDF pending decryption with the IA account passphrase (runner: `scratch/acq_2026-12-29/decrypt_one.py`, dummy-passphrase pipeline test passed). MacRae (*NHS* 11) and Morard (*BCNH Textes* 15) not on IA — ILL/publisher route still needed.
- **`CAVT-062`** (*Liber gigantum*): Milik, *The Books of Enoch* (Oxford, 1976) located as `booksofenocharam0000mili` (inlibrary/printdisabled). Borrowed; full text layer captured to `raw/editions/booksofenocharam0000mili_djvu.txt` (496 leaves, 468 non-empty). Book of Giants section is printed pp. 298–341 (leaves ~318–341). `.lcpdf` + `.lcpl` in `raw/editions/` (loan window 14:56Z–15:54Z); plain PDF pending passphrase decryption as above. Stuckenbruck (*TSAJ* 63, 1997) not on IA.
- **`CAVT-109`** (*Historia Joseph*, Syriac): **Acquired.** Bedjan, *Histoire complète de Joseph* (2nd ed., 1891), IA `BedjanHistoireCompleteDeJoseph` (PD). `raw/editions/Bedjan1891_HistoireJoseph_text.pdf` (390 pp., verified `%PDF-`) + `_djvu.txt`. (The 1.85 GB image PDF on IA was passed over for the 57 MB text PDF.)
- **`CAVT-234`** (*Versio Latina Apocalypsis Baruch*): **Acquired.** Ceriani, *Monumenta sacra et profana* Tom. I (IA `monumentasacrae01monugoog`, PD), Fasc. II contains "Versio Latina Apocalypsis Baruch ex versione Syra inedita…". `raw/editions/monumentasacrae01monugoog.pdf` (454 pp., verified `%PDF-`) + `_djvu.txt`.
- **`CAVT-013`** (van Lantschoot, *Le Muséon* 60, 1947), **`CAVT-070`** (Pearson in *Studies on the Testament of Abraham*, SBL SCS 6, 1976): no IA/JSTOR copy found; Brill DOI and SBL stock 060406P identified respectively — ILL/Novanet route. See `scratch/acq_2026-12-29/articles.md`.
- **`CAVT-071`** (Hagen in *New Perspectives on 2 Enoch*, Brill 2012): chapter DOI `10.1163/9789004230149_003`; Brill chapter access paywalled per entitlement check pattern — ILL needed. See `scratch/acq_2026-12-29/articles.md`.
- **`CAVT-153`** (*Dicta Gad uidentis*): Bar-Ilan, *Words of Gad the Seer* (Rehovot: Shorashim, 2015; ISBN 9789655558272) is a print monograph, not on IA; the related JJS 1993 article (DOI 10.1177/095182079300001103) is the accessible piece — ILL/purchase route. See `scratch/acq_2026-12-29/articles.md`.
- **`CAVT-104`** (*Apocryphon de Jacob et Joseph*, Greek): resolved 2026-12-29 — the Clavis cites the same papyrus as `CAVT-108` (P. Lond. 113 (13a) and (12b); Milne 226–227; Denis 1970 pp. 235–236), live as `HistJosGr.xml`. Not included: the Oxford fragments and the unedited Louvre E 7738a.
- **Stage 1 Armenian (Stone corpus)**: **Acquired.** Stone, *Armenian Apocrypha Relating to the Patriarchs and Prophets* (1982), IA `armenianapocryph0000unse` (inlibrary/printdisabled): text layer `raw/editions/armenianapocryph0000unse_djvu.txt` (220 leaves) + `.lcpdf`/`.lcpl` (byte-exact 11,741,765; PDF pending passphrase decrypt). Contains CAVT-021 (*Adam. Fragmentum I* — "Texts Relating to Adam I: Two Fragments Relating to Adam and the Words of Adam to Seth", MS years 1529/1623/1648 match the CAVT yrs) and CAVT-084's Stone-1982 reference corpus. Also acquired: Stone, *Texts and Concordances of the Armenian Adam Literature* (1996), IA `textsconcordance0000ston`: text layer (344 leaves) + `.lcpdf`/`.lcpl` (byte-exact 20,386,450; PDF pending decrypt). Contents are Genesis 1–4, *Penitence of Adam*, and *Book of Adam* with concordances — **not** the other `yrs:1996` docs (CAVT-024/026/027/028/033/036 are Lipscomb 1990 / Stone 1982 collections discussed in the introduction, not printed here).
- **Stage 1 screen corrections (2026-12-29)**: the subagent screen (`scratch/acq_2026-12-29/stage1_screen.md`) claimed IA evidence for CAVT-047, CAVT-070, CAVT-090, CAVT-112, CAVT-260; archive.org API verification found **no exact edition** for any of these (and its CAVT-047 title was wrong — CAVT-047 is *Historia occisionis Abel*). Treat only CAVT-021/084 (Stone 1982) and the Stone 1996 volume as verified.

## Acquired via Z-Lib 2026-12-29 (Ken authorized; Tier 2 Chrome session, all `%PDF-`-verified)

- **`CAVT-012`**: Morard, *L'Apocalypse d'Adam (NH V,5)* (*BCNH Textes* 15, Québec: Laval, 1985) → `raw/editions/Morard1985_LApocalypse_dAdam_BCNH15.pdf` (170 pp.). MacRae in *NHS* 11 (1979) **not** acquired: logged-out mirror HTML search showed EPUB/FB2 entries for *Nag Hammadi Codices V,2-5 and VI*, but downloads timed out and the signed-in z-lib.gd Tier 1 API index does not carry NHS 11 (only reviews on LibGen). Retry path: sign in on the mirror domain that indexes it (1lib.sk/z-library.sk eapi denies logged-out access), or ILL.
- **`CAVT-062`**: Stuckenbruck, *The Book of Giants from Qumran* (*TSAJ* 63, 1997) → `raw/editions/Stuckenbruck1997_Book_of_Giants_from_Qumran_TSAJ63.pdf` (309 pp.).
- **`CAVT-070`**: Nickelsburg (ed.), *Studies on the Testament of Abraham* (*SBL SCS* 6, 1976) → `raw/editions/Nickelsburg1976_Studies_on_the_Testament_of_Abraham_SCS6.pdf` (360 pp.); Pearson chapter at printed pp. 227–283 verified in text layer.
- **`CAVT-071`**: Orlov & Boccaccini (eds.), *New Perspectives on 2 Enoch* (Brill, 2012) → `raw/editions/OrlovBoccaccini2012_New_Perspectives_on_2_Enoch.pdf` (492 pp.); Hagen chapter verified present.
- **`CAVT-153`**: Bar-Ilan, *Words of Gad the Seer* (Rehovot, 2015) **not** acquired. Diagnosis refined 2026-12-29 after Ken signed in to z-lib.gd (remix cookies confirmed; Tier 1 API then works): the z-lib.gd personal index does **not** contain the monograph or NHS 11 — Tier 1 searches return only Burtzloff/Johnson Gad ephemera. Logged-out mirror HTML search had shown a Bar-Ilan PDF/AZW3/TXT, but those `/dl/` short links bounce to the homepage and Tier 2 downloads time out; Tier 3/LibGen surfaces only his JBL 1990 article (DOI 10.2307/3267053) and its CDN download failed. Earlier "daily quota" speculation was wrong — it was the missing login on the gd index, and the gd index lacks both titles anyway. Retry path: per-mirror sign-in (1lib.sk) or ILL.
- **`CAVT-013`** (van Lantschoot, *Le Muséon* 60, 1947): **not** on Z-Lib/LibGen (Tier 2 + Tier 3 searches: only query-titled MOBI spam entries, zero Tier 3 hits). ILL remains the route.
- LCP plain PDFs decrypted by Ken and verified 2026-12-29: `facsimileedition0005unse.pdf` (128 pp.), `booksofenocharam0000mili.pdf` (496 pp.), `armenianapocryph0000unse.pdf` (220 pp.), `textsconcordance0000ston.pdf` (344 pp.), all unencrypted. The `.pkg.lcpdf` repackaging intermediates were deleted.

## Needed from Ken / ILL (2026-12-29)

- **`CAVT-104`** (*Apocryphon de Jacob et Joseph*, Greek): confirmed absent from Fabricius 1713 vol. 1 (`codexpseudepigr00josegoog`, contains *Testament of Joseph* and *Joseph and Aseneth*) and Fabricius 1722 (`A086B248`, 3 mentions of `Joseph`, 0 of `Oratio Joseph`). Resolved 2026-12-29: see above.
- **`CAVT-109`** (*Historia Joseph*, Syriac): RESOLVED 2026-12-29 — Bedjan 1891 acquired from IA (see above). Earlier note: archive.org returned no scholarly edition scan (Oppenheim 1886 is `CAVT-105`, *Joseph and Aseneth*).
- **`CAVT-234`** (*Fragmentum latinum Apocalypsis Baruch syriacae*): RESOLVED 2026-12-29 — Ceriani Tom. I Fasc. II acquired from IA (see above). Earlier note: downloaded Ceriani 1868 *Monumenta sacra et profana* Tom. V (`Ceriani1868MonumentaSacraEtProfanaTom.V`), which contains *Apocalypsis Moysi* and preface discussion of Syriac *2 Baruch*, **not** the Latin fragment.
- **Stage 1 (`find-edition`, 200 remaining):** copyrighted / post-1964 / unedited works (e.g., DJD Qumran volumes) require StFX Primo / ILL requests and/or copyright sign-off before transcription.
- **LCP loans:** any Readium-encrypted `.lcpdf` loan requires the user's passphrase and `license.lcpl`.
