# software-factory

A starting kit for building an app with agents. You keep the backlog as user stories in
[Backlog.md](https://github.com/MrLesk/Backlog.md). A manager loop gives each story its
own T3 thread and git worktree. Each story thread builds a usable vertical slice,
reviews it once, merges it into `main` and cleans up after itself.

## Install

```
/plugin marketplace add phishy/software-factory
/plugin install software-factory@software-factory
```

## Skills

### Workflow
| Skill | What it does |
|---|---|
| `backlog-stories` | Writes the backlog as user stories: an "I can …" title, behaviour acceptance criteria, a spec pointer, labels and dependencies. Also sets up Backlog.md and imports a markdown checklist. |
| `story-loop` | The manager. Every minute it keeps up to N stories in flight, each in its own top-level T3 thread and worktree, never a subagent. Start, pause and resume it here. |
| `story-worker` | What each story thread does: builds the slice with tests, marks the task Done, reviews once, merges into `main`, syncs, removes the worktree and archives the thread. |

### Quality
| Skill | What it does |
|---|---|
| `phishy-testing` | Unit and feature tests for every change; browser tests only for a short list of critical flows. |
| `phishy-test-health` | Keeps the suite fast and worth running. |
| `phishy-scenarios` | Named, realistic app states shared by dev logins, browser tests, docs screenshots and videos. |
| `phishy-docs` | Keeps user docs current, with light and dark screenshots taken from scenarios. |
| `phishy-marketing-videos` | Product videos recorded from the real app and composed with Remotion. |
| `phishy-spaghetti-check` | Asks whether a behavior still lives in one place. It diagnoses only. |

## Principles

These are built into the skills:

- **A story is a vertical slice.** When it merges, a user can do something new in the
  running app. Never "schema now, UI later". If a story's acceptance criteria are
  backend-only, it still ships the minimal UI.
- **Progress means something you can click.** Prefer stories that end in a screen, and
  keep the dev app synced and seeded after every merge.
- **One thread and one worktree per story.** Each story is visible in the sidebar and
  can be steered or archived on its own. Never use subagents for story work.
- **Review once, then ship.** Every extra review pass finds more edge cases. Fix the
  real bugs, note the rest as follow-ups, and merge.
- **Write rules down, not in chat.** Backlog rules live in
  `backlog/docs/How-to-work-this-backlog.md`, decisions in `backlog/decisions/`, and
  project commands in `CLAUDE.md`.

## Adopting in a repo

1. Install the plugin (above), or copy `skills/` into the repo's `.claude/skills/`.
2. Add a **Project workflow** section to the repo's `CLAUDE.md` (and `AGENTS.md`, if
   used). The skills read these headings:
   - **Parallel story work**
   - **Set up a fresh worktree**
   - **Backlog**
   - **After merging (or pulling) into any branch**

   [`templates/CLAUDE.project-workflow.laravel.md`](templates/CLAUDE.project-workflow.laravel.md)
   is a filled-in Laravel example.
3. Optionally add a post-merge hook that syncs dependencies and the database:
   [`templates/githooks/post-merge.laravel`](templates/githooks/post-merge.laravel).
   Install it as `.githooks/post-merge` and run `git config core.hooksPath .githooks`.
4. Set up Backlog.md and write the stories with `backlog-stories`.
5. Say "start building", and `story-loop` takes over.

## MCP servers

The plugin adds one MCP server: `mintlify-docs` (`https://mintlify.com/docs/mcp`). It
searches Mintlify's public docs and needs no sign-in.

For a project whose docs are on Mintlify, `phishy-docs` points the agent to Mintlify's
own tooling:
- the official `mintlify` skill;
- `mint agent setup --agent claude-code`, which adds the authenticated `mintlify` MCP
  for editing pages and navigation;
- `mint instructions`, for current step-by-step guidance.

These are linked, not copied, so they stay current.

## Requirements

- T3 Code for thread and worktree orchestration (`t3_thread_launch`,
  `t3_thread_organize`).
- The `backlog` CLI: `npm i -g backlog.md`.
- A `code-review` skill (built into Claude Code).
