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
Titles, descriptions and acceptance criteria follow the `phishy-issues` skill, so
people who don't read code can follow the backlog too. In short:
- **Type:** `--type feature` for a story, `--type bug` for something that works wrong
  today (security holes included), `--type task` for work no user sees, `--type spike`
  for a decision.
- **Title:** a story is `<Who> can <do what>`, the spec's "should be able to" bullet
  as a goal ("Members can start their usual timers with one click"), never a technical
  step ("Migration: add X"). A bug is the symptom, present tense, with who and when:
  "Saving a draft with an emoji in its title loses the draft", never what it should do.
- **Description:** `### Summary` (a plain sentence, then the labelled lines: **Who**,
  **Why**, **Where** for a story; **Who**, **When**, **Severity**, **Expected**, **Actual**
  for a bug), then `### Technical details` (steps to reproduce, environment, evidence, cause marked
  "Suspected" until proven, where, approach, `Spec: <doc> §x.y`).
- **Acceptance criteria:** present tense, true once done, behaviour not code. One
  `--ac` per check; each becomes a feature test. 2–7 of them. A bug's first one is its
  symptom gone. "Tests pass" and "merged" aren't criteria.
- **Labels:** `core` (the minimum app everything else builds on) or `backlog`, plus
  `phase-N` matching the spec section.
- **Dependencies:** `--dep` only on stories whose feature this one truly needs.
- **Slice vertically:** each story ends with something usable in the running app. If a
  story would only add schema or a service, merge it into the story that uses it.

```sh
backlog task create "Members can start their usual timers with one click" --type feature \
  -d $'### Summary\nMembers can save a timer as a favorite and start it again with one click.\n\n**Who:** members who track the same few tasks every day.\n**Why:** today they retype the same timer names every morning.\n**Where:** the top bar, next to the running timer.\n\n### Technical details\n**Approach:** per member, at most 10, ordered by drag.\n**Spec:** PRD.md §6.7' \
  --ac "Clicking a favorite starts it and stops any running timer." \
  --ac "Favorite shortcuts are ignored while typing." \
  -l backlog,phase-8 --dep task-5,task-6

backlog task create "Saving a draft with an emoji in its title loses the draft" --type bug \
  -d $'### Summary\nPressing Save on a draft whose title has an emoji throws the draft away.\n\n**Who:** anyone writing drafts.\n**When:** every time the title has an emoji.\n**Severity:** critical: the whole draft is lost.\n**Expected:** the draft saves with its title.\n**Actual:** the editor closes and the draft is gone.\n\n### Technical details\n**Steps to reproduce:**\n1. New draft, title "Launch 🚀".\n2. Type a paragraph, press Save.\n\n**Cause:** Suspected: the title column isn\'t utf8mb4.' \
  --ac "A draft whose title has an emoji saves and reopens with its title and text." \
  --ac "A draft that fails to save keeps its text in the editor and says why." \
  -l backlog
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
