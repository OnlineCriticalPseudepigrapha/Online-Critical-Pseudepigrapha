# Contributing to the Online Critical Pseudepigrapha

OCP publishes critical texts of the Old Testament Pseudepigrapha at
[pseudepigrapha.org](https://pseudepigrapha.org). The catalog lists 299 works;
about 50 have live editions. Most of the remaining work can be done by
contributors using their own AI agent harness (Claude Code, Codex, Gemini CLI,
and the like), with a human checking the results.

Contributing code? Agent instructions are in [AGENTS.md](AGENTS.md).

## How work is organized

Every text has **one open issue for its next step**, labelled `text-task` and a
task type. Issue titles look like `CAVT-212: fix-metadata — Psalmi Salomonis`.
When one step is merged, the maintainer opens the next.

| Task | What you do | Output |
|---|---|---|
| `find-edition` | Find the best edition and settle its copyright status | Comment, or a PR to `EDITIONS_CHECK.md` |
| `transcribe` | Transcribe a public-domain edition into Grammateus XML | New `static/docs/<Name>.xml` |
| `finish-staged` | Turn staged material into a live edition | XML + `reader.js` entry |
| `fix-metadata` | Fill missing `language` attributes and witness (`<ms>`) declarations | Edited XML |
| `add-variants` | Encode readings from the edition's apparatus | Extra `<reading>` elements |
| `translate-en` | Add an aligned English version | New `<version language="English">` |
| `intro` | Write the introduction | Entry in `static/docs/intros.json` |
| `proofread` | Check the base text against page images | Corrections, each cited |

[Open text tasks](https://github.com/OnlineCriticalPseudepigrapha/Online-Critical-Pseudepigrapha/issues?q=is%3Aissue+state%3Aopen+label%3Atext-task+no%3Aassignee)

### Claiming

Comment `/claim` on an issue and a workflow assigns it to you. You cannot claim
an issue someone else holds, and you can hold at most 5 at once. Comment
`/unclaim` to give one back. A claim with no activity for 30 days may be
released by the maintainer.

## Rules for editions

These matter more than speed. A PR that breaks them will be closed.

1. **Sources must be public domain or openly licensed.** Use editions published
   before 1930, editions whose editor died more than 70 years ago, or editions
   under an open licence. Record the status in `EDITIONS_CHECK.md`. If you are
   not sure, open a `find-edition` discussion before you transcribe.
2. **Every reading comes from a cited page.** The `<ms>` element's
   `<bibliography>` names the edition, and the PR body gives page ranges. Never
   fill a gap, restore a damaged word, or "correct" grammar from memory or from
   a model's knowledge. If the page cannot be read, mark it and list it for review.
3. **Transcribe; do not normalize.** Keep the edition's orthography, accents,
   brackets and sigla. Models tend to over-correct. Run vision models at low
   reasoning effort and tell them to copy, not to edit.
4. **Do not rewrite text outside your task.** `add-variants`, `translate-en`,
   `intro` and `fix-metadata` should change almost none of the existing
   readings. CI reports the share of existing readings each PR changes.
5. **Script-specific OCR.** Do not use Tesseract or Docling on polytonic Greek,
   Syriac, Hebrew, Ethiopic or Coptic. Use a vision-language model (see
   `scripts/vlm_transcribe.py`) and check the output against the image.
6. **Credit the tools.** In the PR, name the models and harness you used and
   which steps a human checked.

## File format

Live editions are Grammateus XML (`static/docs/*.xml`, DTD
`static/docs/grammateus.dtd`); TEI P5 copies in `static/docs/tei/` are
generated from them by `scripts/grammateus_to_tei.py`. Use a short, clean
file as your model, for example `static/docs/PsPhoc.xml`:

```xml
<book filename="PsPhoc" title="Sentences of Pseudo-Phocylides">
  <version author="Bergk 1882" language="Greek" title="Greek">
    <divisions>
      <division delimiter="." label="Chapter"/>
      <division label="Verse"/>
    </divisions>
    <manuscripts>
      <ms abbrev="Bergk" language="Greek" show="yes">
        <name>Bergk 1882 (Poetae Lyrici Graeci)</name>
        <bibliography>Full citation, with pages.</bibliography>
      </ms>
    </manuscripts>
    <text>
      <div number="1"><div number="1">
        <unit id="0">
          <reading option="0" mss="Bergk ">…</reading>
          <!-- a variant: another <reading option="1" mss="A B "> -->
        </unit>
      </div></div>
    </text>
  </version>
</book>
```

A new edition also needs an entry in `OCP_DOCUMENTS` in `static/js/reader.js`,
and a row in `data/master_crosswalk.csv` with `ocp_xml` set. Then run
`scripts/build_scholarly_stubs.py` and then `scripts/update_index_catalog.py`.

## Checks

Before you open a PR:

```bash
python3 scripts/test_all_editions.py          # must pass
python3 scripts/text_change_report.py origin/master
```

CI runs both on every PR.

## Pull requests

- Use one PR per issue, and put `Closes #N` in the body.
- Put two lists in the PR body:
  - **Needs human review**: anything you or the model could not settle,
    such as illegible words, unclear sigla, or a doubtful verse division.
    You do not have to resolve these yourself.
  - **Review notes**: decisions made that do not need a check.
- The maintainer (or a named scholar reviewer) signs off on every text change
  before merge, even when CI passes.

## Agent skills

If you use Claude Code, the skills in `.agents/skills/` (linked from
`.claude/skills/`) take you through the steps:

1. `/find-tasks`: list open unassigned tasks, filtered by language or type, and claim them.
2. `/work-on-text <issue>`: do the task and run the checks.
3. `/text-pr`: open the PR with the review lists.

Other harnesses can read the same `SKILL.md` files as plain instructions.

## Licence

Code: GPL v3. Texts and translations: CC BY 4.0. By contributing, you agree
to release your contribution under those licences.
