---
name: work-on-text
description: Do the next step for one OCP text task issue (transcribe, variants, translation, metadata, intro, proofread, find-edition) and run the checks.
---

Input: an issue number.

1. Read the issue (`gh issue view <N>`) and CONTRIBUTING.md, especially "Rules for editions". Confirm the issue is assigned to the user. If it is not, stop and suggest `/find-tasks`.
2. Make a branch: `text/<catalog-id>-<task>`.
3. Get the source. For `transcribe`, `add-variants` and `proofread`, download the edition scan named in the issue into `raw/editions/` (gitignored). Check that it starts with `%PDF-` or is a real image. If the edition is not public domain or openly licensed, or the scan turns out to be a different work or volume, stop and report it on the issue. A scan that binds several volumes repeats page numbers: find the page by searching the OCR text and check the running head.
4. Do the task:
   - Transcription: render the pages and transcribe with a vision model at low reasoning effort. Tell it to copy exactly and not to correct. Keep a checkpoint file for each page. Compare each page with its image yourself.
   - Variants: encode only readings that are printed in the apparatus, with the edition's sigla in `mss`. Declare every siglum as an `<ms>`.
     To give a variant its own lemma, split the unit into dotted ids (unit `2` becomes `2.1`, `2.2`, …) so that no later unit is renumbered; the change report keys readings by unit id, so renumbering would mark every later reading as changed.
   - Translation: use a public-domain translation if one exists, and name it in `author`. Otherwise mark the version as a new translation and name the model.
   - Intro: cite the sources for every claim. Do not invent dates, manuscripts or bibliography.
   - Proofread: for a long text, check a stated portion, cite page and line for each correction, and link the PR with `Part of #N`.
   - find-edition: research only, with no transcription. Add a row to `EDITIONS_CHECK.md` that gives the evidence for its copyright status.
5. Register new files (the `reader.js` OCP_DOCUMENTS entry and the `ocp_xml` value in `data/master_crosswalk.csv`). If `bibliography/` exists, run `scripts/build_scholarly_stubs.py` and then `scripts/update_index_catalog.py`; otherwise skip them (the maintainer rebuilds the catalog). If you changed an existing edition, update its TEI copy as CONTRIBUTING.md "File format" describes.
6. Run `python3 scripts/test_all_editions.py` and `python3 scripts/validate_dtd.py` and fix every failure (a `known` line from the DTD check was there before you). Then run `python3 scripts/text_change_report.py origin/master`. If a task that should only add material changes more than 2% of the existing readings, find out why before you go on.
7. Write two lists for the user: **Needs human review** (items you could not verify, with page and line) and **Review notes**. Then offer `/text-pr`.
