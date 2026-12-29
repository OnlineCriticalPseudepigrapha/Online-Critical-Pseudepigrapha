# THREAD3 Integration Plan (OCP)

**Date:** 2026-12-29
**Status:** Planned (not yet implemented)

Goals identified during the 2026-12-29 OCP queue sweep (`LibMon.xml`, `SibTib.xml`, `PsMeth.xml`, `5Macc.xml`, `SeferEliyahu.xml`, DTD cleanup, Stage 4/5/7 clearing).

## Planned OCP improvements (borrowed from THREAD3)

1. **Pilot-page & check-gated ingestion loop**
   - Adopt THREAD3's `pilot → draft → checks → stop/redraft` pattern before adding new editions to `static/docs/`.
   - Never promote raw Google Books OCR text layers (e.g. `DDB^yi`, `BißXoc`) directly into `static/docs/`; require either a VLM page-image transcription or an explicit `"draft OCR"` provenance flag.

2. **Quality-gate checks modeled on THREAD3's `AXIS_CODES`**
   - **OCR-garble ratio gate:** flag non-ASCII/Latin script-mixing and garble tokens in Greek/Hebrew/Syriac inputs before XML conversion.
   - **Page-join deduplication (`page_join_dup`):** catch repeated running heads, catchwords, and duplicated lines across PDF page boundaries.
   - **Apparatus-landing check (`decision_unlanded`):** verify that every apparatus note recorded in a scratch transcription either lands as a variant `<reading>` or is explicitly deferred.

3. **Single reusable Grammateus ↔ TEI P5 builder**
   - Replace one-off inline Python conversion heredocs with one tested script (or reuse THREAD3's `tei-io.js` bridge once implemented).
   - Automatically update `static/docs/<ID>.xml`, `static/docs/tei/<ID>.xml`, `static/js/reader.js`, `static/docs/intros.json`, and `static/data/catalog.json` together, then run `scripts/validate_dtd.py` + `scripts/test_all_editions.py`.

4. **Provenance metadata in headers & `intros.json`**
   - Record source archive.org ID / URL, PDF-to-printed-page offset, transcription method (`VLM` vs. `draft OCR` vs. `manual`), and whether the apparatus has been collated.

## Cross-repo note
See `~/projects/Research/THREAD3/PLAN_ocp_integration.md` (local-only, gitignored in THREAD3) for the counterpart THREAD3 features.

## Architectural Decision: Retiring Grammateus in favor of TEI P5 + ODD
- **Grammateus is frozen as a legacy adapter**, not the long-term primary format: everything in `grammateus.dtd` (46 lines) is a strict subset of TEI P5, while Grammateus lacks structured critical apparatus (`<supplied>`, `<gap>`, `<unclear>`, `<note>`), `<teiHeader>` provenance, and native DTS/CapiTainS interoperability.
- **Replacement:** define a **small, strict OCP TEI ODD** preserving the simplicity of `grammateus.dtd` (required `witness/@xml:id`, `xml:lang`, strict `<div/ab/app/lem/rdg>` shape, and custom `constraintSpec` validation in CI).
- **Migration path:**
  1. Keep Grammateus compatibility via THREAD3's `isGrammateus` / `readGrammateus` / `grammateusExport` bridge during transition.
  2. Switch `static/js/ocp-tei-parser.js` and the static reader to consume `static/docs/tei/*.xml` as the single source of truth.
  3. Validate all TEI editions against the OCP ODD in CI, then retire `static/docs/*.xml` and `grammateus.dtd`.
