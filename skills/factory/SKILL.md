---
name: factory
description: Start, check, pause or resume the software factory in this repo. Sets up the repo the first time (Backlog.md, spec, workflow docs), then runs the Product Manager loop (invents ideas, writes stories) and the Engineering Manager loop (launches one Engineer thread per story). Use for "/factory", "start the factory", "start building", "factory status", "pause the factory", "resume".
---

# Factory

The factory is three roles working in one repo:

| Role | Skill | Runs as |
|---|---|---|
| Product Manager | `product-manager` | a loop every 20 minutes in this session |
| Engineering Manager | `engineering-manager` | a loop every minute in this session |
| Engineer | `engineer` | one top-level T3 thread and git worktree per story |

This session is the factory floor. It runs both loops, and you never build stories here.

**Claude Code or Codex.** The factory runs in either, inside T3 Code. Where the steps name
a Claude Code tool, use the Codex equivalent from the table in
[references/agents.md](references/agents.md): loops, the stack question, and code review
differ; T3's thread tools are the same in both.

Parse the request: **start** (the default), **status**, **pause**, **resume**, **land**
("land TASK-12", "land everything reviewed") or **landing** ("landing: review", "stop
auto-merging", "let engineers merge again").

## Start

### 1. Preflight
Stop and tell the user what's missing if any of these fail:
- A git repo with a `main` branch and at least one commit. (`git init` and an initial
  commit are fine if the folder is new and the user agrees.)
- The `mcp__t3-code__t3_thread_launch` tool is available. The factory needs T3 Code;
  never fall back to subagents.
- The `backlog` CLI exists. If not, offer `npm i -g backlog.md`.
- The working tree is clean apart from files you're about to create. If it isn't, ask
  before committing anyone else's changes.

### 2. Product (what are we building?)
Skip this step if the repo already has a spec. Otherwise:

- **If the repo already describes the product** (a README, notes, existing code), write a
  three- or four-line summary of what you think it is and ask the user to confirm or
  correct it.
- **Otherwise interview the user with the `grilling` skill**: rounds of numbered
  questions in chat, each with your recommended answer, waiting for the reply between
  rounds. These are free-text answers, so don't use `AskUserQuestion`. Round one is
  these four (no recommendation for the first two; you can't know them yet):
  1. **What are you building?** One or two sentences.
  2. **Who is it for?** The main user, and what they're trying to get done.
  3. **What must the first version do?** The one or two things that make it useful.
     This becomes the core.
  4. **Anything to know?** Things it must *not* be or do, products you like or want to
     beat, designs, deadlines, integrations. Optional.
- **Then grill only what the core depends on.** Later rounds cover decisions the spec's
  core and first stories can't be written without: who can see or change what, the
  main nouns and how they relate, what "done" looks like for the core. Work out facts
  yourself (the repo, the stack) instead of asking. Aim for two or three rounds in all.
  Everything else becomes a sensible assumption listed under *Assumptions* in the spec;
  the Product Manager can grill those later, one feature at a time.
- **The user can stop at any time** ("go", "good enough", "just build it"). Stop, and
  turn the open questions into *Assumptions*.
- **Write it down here, not where `grilling` might suggest.** Agreed words go in the
  spec's glossary, hard-to-reverse choices become accepted decisions
  (`backlog decision create … -s accepted`). Don't create a separate `GLOSSARY.md` or
  `docs/adr/`.
- **Hand the answers to the Product Manager's Kickoff** (step 4), which writes the spec
  from them. The answers can also shape the stack questions: for example, a public API
  product suggests "API only", and a mobile-first product affects the frontend.

### 3. Stack (new projects ask, existing apps detect)
- **Existing app** (there's a `composer.json`, `package.json`, etc.): detect the stack
  from the repo and ask nothing. Record what you find as accepted decisions if
  `backlog/decisions/` doesn't cover it yet.
- **New project** (no app code yet): ask the user, in **one** structured question
  (`AskUserQuestion` in Claude Code; in Codex, one chat message listing the options), using
  the defaults in [references/default-stack.md](references/default-stack.md):
  - backend;
  - frontend;
  - database;
  - tests.

  Put the default first in each question and mark it "(Recommended)". The user can pick
  "Other" to name anything. If the user said "use the defaults" or there's no one to
  ask, use the defaults without asking.
- Record each answer as an accepted decision:
  `backlog decision create "<Area>: <choice>" -s accepted --context … --decision …
  --alternatives … --consequences …`. Include the matching notes from `default-stack.md`,
  such as the Postgres/SQLite portability rules.
- Also record the docs default from `default-stack.md` (`Docs: Mintlify in docs/`) as an
  accepted decision, without asking. *Why:* the docs skill was never used because no
  project had a docs site or a rule to update it.
- Add one line to the Project workflow section: `Stack: Laravel · Inertia + React + shadcn/ui
  · Postgres (SQLite locally) · Pest · Mintlify docs → see backlog/decisions/`.
- **How finished stories land.** Ask this for every project, new or existing (in the
  same structured question as the stack for a new project, on its own otherwise):
  - **Pull requests:** each Engineer opens a PR for a person to review and merge, and
    the Product Manager's invented ideas wait as drafts until someone promotes them.
    Recommend it when the repo has a remote and more than one person commits
    (`git shortlog -sn HEAD | wc -l`). It needs `origin` and a signed-in `gh`
    (`gh auth status`); if either is missing, say so and offer the other mode.
  - **Merge automatically:** Engineers merge into `main` themselves and ideas go straight
    onto the board. Recommend it for a solo repo.
  - **Wait for review:** Engineers stop with their story in Review on its branch; a
    person tries it and says "land TASK-12" here, and the factory floor merges it
    locally. For a solo repo where someone wants to check each story first, or when
    `main` usually holds uncommitted work the merges would touch.

  Record the answer as an accepted decision (`Landing: merge`, `Landing: review` or
  `Landing: pull requests`) and put the same line, on a line of its own, under
  **Parallel story work** in the Project workflow section. Every role reads that one
  line; no line means merge. Keep exactly one: a second, different rule elsewhere (in
  the backlog rules doc, say) left Engineers merging some stories and not others.
- **Don't scaffold here.** Creating the app (`laravel new` with the chosen starter kit) is
  the first core story, built by an Engineer like any other.

### 4. Set up the repo (only what's missing; never overwrite)
- **Backlog:** run `backlog init "<project name>" --defaults` if there's no `backlog/`.
  Make sure `statuses` in `backlog/config.yml` reads `["To Do", "In Progress", "Review",
  "Done"]` (edit the file; `backlog config set` can't change statuses). Review is built
  on its branch but not yet merged.
  Add the rules doc from the `backlog-stories` skill
  (`references/how-to-work-this-backlog.md`) as `backlog/docs/How-to-work-this-backlog.md`,
  with the spec filename filled in.
- **Spec:** find the product spec (`PRD.md`, `SPEC.md`, `docs/spec*`). If there's none,
  the Product Manager writes one: run its **Kickoff** with the answers from step 2 and
  the stack from step 3.
- **Project workflow:** if `CLAUDE.md` (and `AGENTS.md`, if present) has no
  `# Project workflow` section, write one with these five headings, filled in for the
  detected stack. [references/project-workflow.laravel.md](references/project-workflow.laravel.md)
  is a worked Laravel example. If the stack needs installs or migrations after merges,
  also add a post-merge hook like [references/post-merge.laravel](references/post-merge.laravel)
  as `.githooks/post-merge` and run `git config core.hooksPath .githooks`.
  - **Parallel story work:** one T3 thread and worktree per story, never subagents;
    every merge leaves something clickable at <dev URL>; the `Landing:` line from step 3.
  - **Set up a fresh worktree:** install dependencies, create the env file and local DB,
    migrate.
  - **Backlog:** point to the rules doc and `backlog task list --plain`.
  - **After merging (or pulling) into any branch:** one sync command (install, migrate,
    build), plus rules on lock files and migrations.
  - **Docs:** where the docs live, how to preview them and retake screenshots, and the
    rule that every story users can see updates its docs page in the same branch. Until
    the docs story merges, say which story sets them up.
- Commit all of this on `main` (`Set up the software factory`). Worktrees branch from
  commits, so engineers can't see uncommitted files.

### 5. Fill the backlog
If there are fewer than 3 `To Do` stories, run one Product Manager tick now. The first
stories must be the **core**: the smallest app that runs and does the main thing,
sliced so the first merge already shows a screen.

### 6. Start the loops
Create two recurring jobs (see [references/agents.md](references/agents.md)):
- every 20 minutes: `Run one tick of the product-manager skill in <main checkout>.`
- every minute: `Run one tick of the engineering-manager skill in <main checkout> (max <N> in flight).`

In Claude Code, use `CronCreate` (`*/20 * * * *` and `* * * * *`). Elsewhere (Codex),
use T3's `mcp__t3-code__schedule_task` with `{type: "interval", everyMs: 1200000}` and
`{type: "interval", everyMs: 60000}`, `bindToCurrentThread: true`, so ticks post here.

N defaults to 3 for a new repo and 5 once the core has merged, or whatever the user
asks for. Then run one Engineering Manager tick immediately.

Rename this thread so it's easy to find in the sidebar: `mcp__t3-code__t3_thread_update`
with `action: "rename"` and title `Factory floor (PM + EM loops)` (omit `threadId`).
*Why:* the loops run here, not in threads of their own, and users looking for a
"Product Manager" or "Engineering Manager" thread otherwise find only an auto-generated
title.

### 7. Report
Tell the user:
- what was set up and committed;
- the spec and the stack decisions, including the docs default and how to change it;
- the first stories;
- the Engineer threads launched, with links;
- that the Product Manager and Engineering Manager are loops in **this** thread (now
  named "Factory floor"), not threads of their own; only Engineers get a thread, one per
  story, so closing this thread stops the loops;
- how long the loops live: `CronCreate` jobs end with this session and expire after 30
  days; T3 scheduled tasks keep running until paused or deleted;
- how to steer: "pause the factory", "factory status", and editing the spec or backlog
  directly at any time;
- skills that are always there on request: "make a launch video"
  (`phishy-marketing-videos`), "grill me on <feature>" (`grilling`, before the Product
  Manager writes its stories), "is this spaghetti?" (`phishy-spaghetti-check`), "why is
  the suite slow?" (`phishy-test-health`), "run a security sweep" (`phishy-security-sweep`,
  in its own thread on the strongest model) and "review my UI" (`web-design-guidelines`,
  `ux-heuristics`).

## Status
- In flight: the `task/*` branches, and the tasks that are In Progress or in Review
  (built, waiting to merge).
- The `Landing:` mode, and with `Landing: review` the stories waiting to be landed: in
  Review with their `task/` branch still there.
- With `Landing: pull requests`: the open story PRs waiting for review (`gh pr list`,
  heads starting `task/`), and the drafts waiting for triage (`backlog draft list
  --plain`; promote one with `backlog draft promote <id>`).
- Merged since the last status: `git log --merges`.
- Blocked tasks (notes containing `BLOCKED`).
- `To Do` count, and the next few eligible stories.
- The latest checkups: the usability score (`backlog/docs/ux-audit.md`) and the suite
  time (`backlog/docs/test-health.md`), if they exist yet.
- Whether the loops are running (`CronList`, or `mcp__t3-code__list_scheduled_tasks`).

Keep it to a short table and one or two sentences.

## Pause
- Delete both jobs (`CronDelete`, or `mcp__t3-code__delete_scheduled_task`).
- Running Engineer threads finish on their own: they review and land (merge, wait in
  Review, or open a PR), clean up, and archive once merged.
- List them, and say that "resume" restarts the loops.
- If the user says to stop now, interrupt nothing without asking first.

## Resume
Run Start step 6, then report.

## Landing (change the setting)
Find the `Landing:` line (the Project workflow section, else the backlog rules doc) and
set it to `merge`, `review` or `pull requests`; if there's none, add it under **Parallel
story work**. Remove any other wording that says how stories land, so there's one rule.
Commit it on `main` (`Landing: <mode>`) so new worktrees see it. Running Engineers read
it when they reach landing, so the change applies to them too. Pull requests need
`origin` and a signed-in `gh`: check before switching to it.

## Land
With `Landing: review`, a person asks to land one story ("land TASK-12") or all of them
("land everything reviewed"). For each, lowest number first, one at a time:
1. Check it: its task on the branch says Review with every criterion checked, and
   `git -C <main> merge-tree --write-tree main task/<slug>` reports no conflict.
2. In a worktree on the branch: `git merge main`, the "After merging" sync command,
   the test suite, then `backlog task edit <id> -s Done` and commit.
3. `git -C <main> merge --no-ff task/<slug>`, then the sync command in `<main>`, then
   `git -C <main> branch -d task/<slug>` and remove the worktree. Don't push unless the
   project says to.
4. Archive the story's Engineer thread: the `engineering-manager` skill's **Archiving a
   story's thread**. Do the same whenever a story lands some other way (a person merged
   it by hand, or asked you to): a merged story's thread never stays open.
- If the merge would touch uncommitted files in `<main>` that aren't `backlog/`, or the
  tests fail, stop with that story: leave it in Review, say why, and go on to the next.
  Never commit, stash or discard someone else's uncommitted files.
Report each story as landed or not, and why.

## Rules for the factory floor
- Only the Product Manager writes the spec and stories. Only the Engineering Manager
  starts or steers Engineer threads. You never build stories yourself.
- Commit only `backlog/`, the spec and workflow docs on `main`. Never commit or discard
  other people's uncommitted files.
- When the user says they can't see progress, check what has actually merged and whether
  the dev app is synced and seeded. Answer with which running story will make which page
  usable.
