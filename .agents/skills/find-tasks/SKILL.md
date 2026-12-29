---
name: find-tasks
description: List open, unassigned OCP text tasks (optionally by language or task type) and claim the ones the user picks.
---

1. Ask which languages the user reads and which task types they want (see the table in CONTRIBUTING.md). Ask how many tasks (at most 5).
2. List candidates:
   `gh issue list -R OnlineCriticalPseudepigrapha/Online-Critical-Pseudepigrapha --label text-task --state open --search "no:assignee" --limit 100 --json number,title,labels`
   Filter by task label (e.g. `task: variants`) and by the language in the issue body.
3. Show the list. After the user agrees, comment `/claim` on each chosen issue:
   `gh issue comment <N> -R OnlineCriticalPseudepigrapha/Online-Critical-Pseudepigrapha --body "/claim"`
4. Wait about 30 seconds, then report which issues are now assigned to the user and which were already taken.
5. Offer to run `/work-on-text <N>` on the first one.
