---
name: backlog-stories
description: Write and maintain a product backlog as Backlog.md user stories (one vertical slice per task, behaviour acceptance criteria, spec pointer, phase labels, dependencies). Use when adding features to the backlog, turning a PRD/spec section into stories, setting up Backlog.md in a repo, or importing a markdown checklist (e.g. TASKS.md) into Backlog.md.
---

# Backlog stories

The backlog is [Backlog.md](https://github.com/MrLesk/Backlog.md) tasks in
`backlog/tasks/` (CLI `backlog`, board via `backlog browser`). The spec (e.g. `PRD.md`)
holds the details; tasks hold *what a user can do* and *how we know it works*.
Never keep the backlog as a markdown checklist.

## Story format (one task = one story = one branch)
- **Title:** a user outcome, "I can …" (or "<role> can …"). Never a technical step
  ("Migration: add X", "Create FooService").
- **Description:** 1–2 sentences of what the user does, then `Spec: <doc> §x.y`.
- **Acceptance criteria:** behaviour, not code. One `--ac` per check; each becomes a
  feature test. 2–7 of them.
- **Labels:** `core` (the minimum app everything else builds on) or `backlog`, plus
  `phase-N` matching the spec section.
- **Dependencies:** `--dep` only on stories whose feature this one truly needs.
- **Slice vertically:** each story ends with something usable in the running app. If a
  story would only add schema or a service, merge it into the story that uses it.

```sh
backlog task create "I can start my usual tasks with one click" \
  -d $'Save the current timer as a favorite; click a chip to start it.\n\nSpec: PRD.md §6.7' \
  --ac "starting a favorite stops any running timer" \
  --ac "shortcuts are ignored while typing" \
  -l backlog,phase-8 --dep task-5,task-6
```
Use real newlines in `-d` (`$'…'`); commas inside one `--ac` are fine.

## Set up a repo
1. `npm i -g backlog.md` (or check `which backlog`), then `backlog init "<Project>"
   --defaults` in the main checkout, and set `statuses: ["To Do", "In Progress",
   "Review", "Done"]` in `backlog/config.yml` (Review: built on its branch, not merged).
2. Copy [references/how-to-work-this-backlog.md](references/how-to-work-this-backlog.md)
   into the repo with `backlog doc create "How to work this backlog" -l guide -c "$(cat …)"`
   and adjust the core/backlog split to the project.
3. Add a short **Backlog** section to `CLAUDE.md`/`AGENTS.md` pointing at that doc and
   `backlog task list --plain`.
4. Commit `backlog/`.

## Import a markdown checklist
`scripts/import_markdown_stories.py <file.md> [--core-max-phase 7] [--dry-run]` reads
`## Phase N: Name (PRD §x)` headings and `- [ ] **Title.** text` items with a
`- Done when: a; b; c` sub-bullet, and creates one task per item, in order:
- `[x]` → Done (ACs checked); `[ ]` → To Do; `[~]` → To Do with its *Built so far* note;
  items marked `*(in progress: \`branch\`)*` → In Progress.
- "Done when" clauses (split on `;`) → acceptance criteria.

It doesn't set dependencies; add them afterwards with `backlog task edit <id> --dep …`.
Check the counts with `backlog task list --count` against the file. If the file is
still being written to, re-run with `--skip-existing` to add only new titles. Then
delete the file and commit.
