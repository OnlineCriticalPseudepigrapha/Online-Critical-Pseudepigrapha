---
name: text-pr
description: Commit an OCP text task and open its pull request with the review lists and tool credits.
---

1. Run `python3 scripts/test_all_editions.py`. If it fails, stop.
2. Commit only the files for this task. Do not commit anything under `raw/`, `scratch/` or `cache/`.
3. Ask before you push. If the user has no write access, push to their fork.
4. Ask before you create the PR. Then run `gh pr create -R OnlineCriticalPseudepigrapha/Online-Critical-Pseudepigrapha` with a body that has these parts:
   - `Closes #N` (or `Part of #N` if only part of the task is done)
   - **Source**: the edition, its page range and scan link, and its copyright status
   - **Tools**: the harness and models used, and which steps a human checked
   - **Needs human review** and **Review notes** (from `/work-on-text`)
   - The output of `scripts/text_change_report.py`
