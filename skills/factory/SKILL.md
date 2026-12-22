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

Parse the request: **start** (the default), **status**, **pause**, or **resume**.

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

### 2. Set up the repo (only what's missing; never overwrite)
- **Backlog:** run `backlog init "<project name>" --defaults` if there's no `backlog/`.
  Add the rules doc from the `backlog-stories` skill
  (`references/how-to-work-this-backlog.md`) as `backlog/docs/How-to-work-this-backlog.md`,
  with the spec filename filled in.
- **Spec:** find the product spec (`PRD.md`, `SPEC.md`, `docs/spec*`). If there's none,
  the Product Manager writes one: run its **Kickoff**.
- **Stack:** if the repo has no app yet, the Product Manager's kickoff proposes a stack.
  Record it as accepted decisions (`backlog decision create … -s accepted`), and scaffold
  the app as the first core story, not in this session.
- **Project workflow:** if `CLAUDE.md` (and `AGENTS.md`, if present) has no
  `# Project workflow` section, write one with these four headings, filled in for the
  detected stack. [references/project-workflow.laravel.md](references/project-workflow.laravel.md)
  is a worked Laravel example. If the stack needs installs or migrations after merges,
  also add a post-merge hook like [references/post-merge.laravel](references/post-merge.laravel)
  as `.githooks/post-merge` and run `git config core.hooksPath .githooks`.
  - **Parallel story work:** one T3 thread and worktree per story, never subagents;
    every merge leaves something clickable at <dev URL>.
  - **Set up a fresh worktree:** install dependencies, create the env file and local DB,
    migrate.
  - **Backlog:** point to the rules doc and `backlog task list --plain`.
  - **After merging (or pulling) into any branch:** one sync command (install, migrate,
    build), plus rules on lock files and migrations.
- Commit all of this on `main` (`Set up the software factory`). Worktrees branch from
  commits, so engineers can't see uncommitted files.

### 3. Fill the backlog
If there are fewer than 3 `To Do` stories, run one Product Manager tick now. The first
stories must be the **core**: the smallest app that runs and does the main thing,
sliced so the first merge already shows a screen.

### 4. Start the loops
Create two recurring `CronCreate` jobs:
- `*/20 * * * *`: `Run one tick of the product-manager skill in <main checkout>.`
- `* * * * *`: `Run one tick of the engineering-manager skill in <main checkout> (max <N> in flight).`

N defaults to 3 for a new repo and 5 once the core has merged, or whatever the user
asks for. Then run one Engineering Manager tick immediately.

### 5. Report
Tell the user:
- what was set up and committed;
- the spec (and stack decisions, if any);
- the first stories;
- the Engineer threads launched, with links;
- that the loops live only as long as this session, and expire after 30 days;
- how to steer: "pause the factory", "factory status", and editing the spec or backlog
  directly at any time.

## Status
- In flight: the `task/*` branches, and the tasks that are In Progress.
- Merged since the last status: `git log --merges`.
- Blocked tasks (notes containing `BLOCKED`).
- `To Do` count, and the next few eligible stories.
- Whether the loops are running (`CronList`).

Keep it to a short table and one or two sentences.

## Pause
- `CronDelete` both jobs.
- Running Engineer threads finish on their own: they review, merge, clean up and archive.
- List them, and say that "resume" restarts the loops.
- If the user says to stop now, interrupt nothing without asking first.

## Resume
Run Start step 4, then report.

## Rules for the factory floor
- Only the Product Manager writes the spec and stories. Only the Engineering Manager
  starts or steers Engineer threads. You never build stories yourself.
- Commit only `backlog/`, the spec and workflow docs on `main`. Never commit or discard
  other people's uncommitted files.
- When the user says they can't see progress, check what has actually merged and whether
  the dev app is synced and seeded. Answer with which running story will make which page
  usable.
