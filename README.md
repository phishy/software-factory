<p align="center">
  <img src="assets/header.png" alt="Software Factory: a poster of a factory at sunrise. Ideas ride in on a conveyor belt, robot arms turn them into stories and code, and finished apps roll out." width="100%">
</p>

# software-factory

Install the plugin in a repo and run `/factory`. It sets up a backlog of user stories,
then runs a small product team of agents that keeps shipping a working app to `main`.

## TL;DR: what happens when you add it to a repo

1. **It offers to start.** Open a session in a repo that isn't set up and the agent asks
   whether to run `/factory`. Say yes, or type `/factory`.
2. **It interviews you** in short rounds, each question with a suggested answer: what
   you're building, who it's for, what v1 must do, what to avoid. Say "go" when you've
   said enough.
3. **It asks about the stack and how work lands.** Defaults: Laravel, Inertia + React +
   shadcn/ui, Postgres (SQLite locally), Pest, Mintlify docs. Finished work lands as
   **pull requests** (teams), **auto-merges** (solo), or **waits for review** (solo, you
   check each story first).
4. **It sets up the repo:** a spec (`PRD.md`), a Backlog.md backlog of user stories,
   recorded decisions, and workflow rules in `CLAUDE.md`, all committed.
5. **It starts the team:**
   - the **Product Manager** (every 20 min) writes stories. The first one creates the
     app. Later it invents ideas, which wait for your OK in PR mode, and runs UX and
     test-health checkups.
   - the **Engineering Manager** (every minute) launches one **Engineer** thread per
     story, each in its own worktree, 3 to 5 at a time. Watch them in the sidebar.
6. **Each Engineer builds one clickable slice:** it decides how to prove each
   requirement, builds it with tests, demo data and docs, does a UX pass, checks it in
   the running app, reviews once, then merges or opens a PR.
7. **You** click around the growing app, review PRs, and steer by editing the spec or
   backlog. `/factory status`, `/factory pause` and `/factory resume` control it.

**No factory needed for the Engineer.** In any repo, say "use the engineer skill on
#142" and you get the same steps, ending in a PR. See
[Use the Engineer without the factory](#use-the-engineer-without-the-factory).

## The team

| Role | Skill | What it does | Runs as |
|---|---|---|---|
| **Product Manager** | `product-manager` | Decides what to build: writes the spec, invents ideas once the spec runs out, turns them into stories, and files follow-ups from merged work. | A loop every 20 minutes |
| **Engineering Manager** | `engineering-manager` | Decides who builds what, when: keeps N stories in flight and launches one Engineer thread and git worktree per story. | A loop every minute |
| **Engineer** | `engineer` | Builds one story as a vertical slice with tests, reviews once, then merges into `main`, waits for your review, or opens a PR (your choice), syncs, then removes its worktree. Its thread is archived once the story merges, by whoever merges it. | One T3 thread per story, or [your own session](#use-the-engineer-without-the-factory) |

Your session is the factory floor: it runs both loops, so the Product Manager and
Engineering Manager don't get threads of their own. `/factory` renames it
"Factory floor (PM + EM loops)", and you can watch each Engineer in the sidebar.

```mermaid
flowchart LR
    you(["You"]) -->|"/factory"| pm
    subgraph floor["Factory floor: your session"]
        pm["Product Manager<br/>loop every 20 min"]
        em["Engineering Manager<br/>loop every minute"]
    end
    pm -->|"writes"| spec[("PRD.md / SPEC.md")]
    pm -->|"writes stories"| backlog[("backlog/tasks")]
    backlog -->|"To Do, dependencies met"| em
    em -->|"launches one thread and worktree per story"| eng["Engineer threads<br/>task/a, task/b, task/c"]
    eng -->|"merge, or a PR a person merges"| main[("main")]
    main -->|"sync"| app(["Running app"])
    eng -.->|"Follow-ups"| backlog
```

## Install

It works with **Claude Code** or **Codex**, running inside T3 Code.

Claude Code:

```
/plugin marketplace add phishy/software-factory
/plugin install software-factory@software-factory
```

Codex:

```
codex plugin marketplace add phishy/software-factory
codex plugin add software-factory@software-factory
```

Then, in the repo, run `/factory` (Claude Code) or `$factory` (Codex), or just say
"start the factory".

You don't have to remember the command. When you open a repo that isn't set up yet, the
plugin's session-start hook has the agent offer `/factory` (Claude Code; the Codex CLI
skips plugin hooks). It stays quiet in repos that
are already set up and in Engineer worktrees.

## What `/factory` does

1. **Preflight.** Checks for git, T3 Code's thread tools and the `backlog` CLI.
2. **Product.** It interviews you in rounds with the bundled `grilling` skill: numbered
   questions, each with a suggested answer, so "yes" accepts it. Round one asks what
   you're building, who it's for, what the first version must do, and anything it must
   not be. Later rounds (two or three in all) cover only what the core depends on. Say
   "go" at any time; open questions become *Assumptions* in the spec. If the repo
   already describes the product, it shows you a short summary to confirm or correct
   instead.
3. **Stack.** For a new project it asks four questions:
   - backend: **Laravel** by default;
   - frontend: **Inertia + React + shadcn/ui** by default (Laravel's React starter kit);
   - database: **Postgres in production, SQLite locally** by default;
   - tests: **Pest** by default.

   Docs default to **Mintlify in `docs/`** without a question; the report says how to
   change that.

   It also asks **how finished stories land**:
   - **Pull requests**, for teams: each Engineer opens a PR for a person to review and
     merge, and invented ideas wait as drafts until someone promotes them.
   - **Merge automatically**, for solo work: Engineers merge into `main` themselves.
   - **Wait for review**, for solo work you want to check first: Engineers stop with the
     story in Review on its branch, and `/factory land TASK-12` merges it locally.

   It's one line in the Project workflow section (`Landing: merge`, `review` or
   `pull requests`); `/factory landing review` switches it at any time.

   It records each answer as a decision. For an existing app it detects the stack
   instead. To change the defaults, edit
   [`skills/factory/references/default-stack.md`](skills/factory/references/default-stack.md).
4. **Setup.** Adds only what's missing, and never overwrites anything:
   - Backlog.md and its rules doc;
   - a spec, which the Product Manager writes from your answers;
   - a **Project workflow** section in `CLAUDE.md`, including how docs are kept current.

   It commits all of this on `main`.
5. **Core stories.** The Product Manager writes the core stories: the smallest app that
   does the main thing. The first one scaffolds the app with the chosen
   starter kit, so the very first merge already shows the product's own home page, a
   login and a layout (not the framework's welcome page).
6. **Loops.** Starts both loops and launches the first Engineers.

Other commands:
- **`/factory status`:** what's in flight, merged, blocked and next.
- **`/factory pause`:** stops new work; running Engineers finish and merge.
- **`/factory resume`:** starts the loops again.
- **`/factory landing <merge|review|pull requests>`:** changes how stories land.
- **`/factory land TASK-12`** (or `land everything reviewed`): with `Landing: review`,
  merges stories you've checked.

You can steer at any time by editing the spec or the backlog (`backlog browser`). To
veto an invented idea, delete its spec section or tasks.

## Use the Engineer without the factory

You don't need `/factory` to get the Engineer's way of working. In any repo with the
plugin installed, hand it a ticket:

```
use the engineer skill on #142
build this Linear ticket: <link>
implement: people can export their entries as CSV
```

It reads the ticket (Backlog.md, GitHub issue, Linear, or plain text), writes acceptance
criteria if there are none and shows them to you, works on its own branch, and goes
through the same steps as in the factory: tests, demo data, docs, the UX pass, proving
it in the running app, and one review. It ends with a pull request, and it never
touches your `main` or uncommitted changes.

This is the easiest way for a team to start: try the Engineer on real tickets, and turn
on the loops once you trust it.

## How a story moves

```mermaid
stateDiagram-v2
    direction LR
    state "To Do" as todo
    state "In Progress" as wip
    state "Review" as review
    state "PR open" as pr
    state "Draft" as draft
    state "Blocked" as blocked
    state "Done on main" as done
    [*] --> todo: Product Manager writes a story
    [*] --> draft: invented idea, PR mode
    draft --> todo: a person promotes it
    todo --> wip: Engineering Manager launches an Engineer
    wip --> review: built and proven on its branch
    review --> done: merge mode, merged with it
    review --> done: review mode, a person says land it
    review --> pr: PR mode
    pr --> done: a person merges
    wip --> blocked: can't finish
    blocked --> wip: someone unblocks it
    done --> [*]
```

Inside each Engineer thread:

```mermaid
flowchart TD
    a["1. Understand the story<br/>write how each criterion will be proven"] --> b["2. Set up the worktree"]
    b --> c["3. Build the vertical slice<br/>tests, demo data, docs"]
    c --> d{"Changes the UI?"}
    d -->|"yes"| e["4. UX pass<br/>guidelines, heuristics, copy"]
    d -->|"no"| f
    e --> f["5. Prove it works in the running app<br/>move the task to Review"]
    f --> g["6. Review once<br/>only proven findings block"]
    g --> h{"7. Land it"}
    h -->|"merge"| i["Merge into main and sync"]
    h -->|"pull requests"| j["Open a PR and wait for checks"]
    h -->|"review"| l["Stay in Review on the branch<br/>until a person says land it"]
    i --> k["8. Remove the worktree, archive the thread"]
    j --> k
    l --> k
```

## Principles

- **A story is a vertical slice.** When it merges, a user can do something new in the
  running app. Never "schema now, UI later".
- **Progress means something you can click.** Prefer stories that end in a screen, and
  keep the dev app synced and seeded after every merge.
- **One thread and one worktree per Engineer.** Never use subagents for story work.
- **Something pays attention to UX.** Every story that changes the UI gets one pass
  against Vercel's
  [Web Interface Guidelines](https://github.com/vercel-labs/web-interface-guidelines),
  covering accessibility, forms, loading, empty and error states, layout shift and touch
  targets. It also gets a usability check with
  [`ux-heuristics`](https://www.skills.sh/wondelai/skills/ux-heuristics): is it
  self-evident, are labels clear, is there feedback and undo? New copy is checked with
  `ux-copy` (verb-first buttons, errors that say how to fix them, useful empty states). The Engineer fixes what
  users would feel and notes the rest. The Product Manager turns those notes into polish
  stories. It also runs a scored usability audit of the whole app once the core merges,
  and again every 10 stories.
- **Prove it works.** Before a story goes to Review, the Engineer does what the story says in
  the running app and reads the real result. Passing tests alone don't count.
- **Review once, then ship.** Every extra review pass finds more edge cases. A finding
  blocks only if it's proven by a failing test or a reproduction, or it's plainly a
  security hole or data loss. The rest become follow-ups.
- **Roles don't overlap.** Only the Product Manager writes stories, only the Engineering
  Manager launches Engineers, and only Engineers write app code.
- **Write rules down, not in chat.** Backlog rules live in
  `backlog/docs/How-to-work-this-backlog.md`, decisions in `backlog/decisions/`, and
  project commands in `CLAUDE.md`.

## Supporting skills

Every skill has a role that reaches for it. You can also ask for any of them directly.

| Skill | What it does | Who uses it, and when |
|---|---|---|
| `backlog-stories` | The story format, the Backlog.md setup, and importing a markdown checklist such as `TASKS.md`. | `factory`, the Product Manager and the Engineering Manager |
| `phishy-issues` | One shape for every bug, story and task in any tracker: bugs titled by the symptom, stories by who can do what, a plain-language Summary above the Technical details, and acceptance criteria that decide Done. | The Product Manager, writing stories and filing bugs; the Engineer, when a ticket is hard to follow |
| `phishy-testing` | Unit and feature tests for every change; browser tests only for a short list of critical flows. | The Engineer, on every story |
| `phishy-scenarios` | Named, realistic app states shared by dev logins, browser tests, docs screenshots and videos. | The Engineer, when a story adds a screen |
| `phishy-docs` | Keeps user docs current, with light and dark screenshots. On Mintlify, it uses Mintlify's own skill, MCP and CLI. | The Engineer, on every change users can see |
| `web-design-guidelines` (by Vercel, bundled) | Code-level UX checklist: accessibility, forms, page states, layout shift. Fetches the latest Web Interface Guidelines each time. | The Engineer's UX pass, on every UI story |
| `ux-heuristics` (by Wondel.ai, bundled) | Usability: Krug's laws, Nielsen's 10 heuristics, severity ratings, dark patterns. | The Engineer's UX pass, and the Product Manager's usability audit |
| `ux-copy` (by Anthropic, bundled, Apache-2.0) | Words in the UI: buttons, errors, empty states, confirmations, onboarding, following the spec's *Voice* line. | The Engineer's UX pass |
| `grilling` (by Matt Pocock, bundled) | Interviews you in rounds of numbered questions, each with a recommended answer, until nothing is left assumed. It looks facts up itself and only asks you for decisions. | `/factory`'s product questions; on request, "grill me on <feature>" before the Product Manager writes its stories |
| `phishy-spaghetti-check` | Asks whether a behavior still lives in one place. It diagnoses only. | The Engineer before patching something already fixed twice; the Product Manager before filing a third bug about the same behavior |
| `phishy-test-health` | Keeps the test suite fast and worth running. | The Product Manager's checkups: after the core merges, then every 10 stories |
| `phishy-security-sweep` | Sweeps the app for security holes in its own thread on the strongest model from your own provider (Claude, OpenAI or any other), proves what it can, and files each hole as a bug (quietly when the repo is public). | On request: "run a security sweep" |
| `phishy-marketing-videos` | Product videos recorded from the real app and composed with Remotion. | On request. The Product Manager offers it once after the core ships. |

The checkups record their results in `backlog/docs/ux-audit.md` and
`backlog/docs/test-health.md`, and `/factory status` shows the latest of each.

## MCP servers

The plugin adds two, and neither needs a sign-in:

| Server | What it's for |
|---|---|
| `context7` (`https://mcp.context7.com/mcp`) | Current, version-specific docs for libraries and frameworks. The Engineer looks APIs up here before writing code against them. |
| `mintlify-docs` (`https://www.mintlify.com/docs/mcp`) | Searches Mintlify's public docs, for writing the project's docs. |

Context7 works without a key at a lower rate limit. If you hit the limit, get a free
key at [context7.com/dashboard](https://context7.com/dashboard) and add it to your own
config (`claude mcp add --scope user --transport http --header "Authorization: Bearer <key>" context7 https://mcp.context7.com/mcp`).
Keys never go in this repo.

## Templates

Both live in the `factory` skill so they work when the plugin is installed.


- [`skills/factory/references/project-workflow.laravel.md`](skills/factory/references/project-workflow.laravel.md)
  is a filled-in **Project workflow** section for a Laravel app. `/factory` writes one
  like it for whatever stack it detects.
- [`skills/factory/references/post-merge.laravel`](skills/factory/references/post-merge.laravel) is an
  optional hook that syncs dependencies and the database after each merge. Install it as
  `.githooks/post-merge` and run `git config core.hooksPath .githooks`.

## Working on the kit

`AGENTS.md` (which `CLAUDE.md` imports) tells agents how to change this repo safely: it's
public, skills stay project-agnostic, and every change bumps the version. It also tells
them to build apps in their own repo, not here. Test local changes with
`claude --plugin-dir <this repo>`.

## Requirements

- **T3 Code**, for threads and worktrees (`t3_thread_launch`, `t3_thread_organize`).
- **The `backlog` CLI:** `npm i -g backlog.md`.
- **Claude Code or Codex.** Differences (loops, review, questions) are in
  [`skills/factory/references/agents.md`](skills/factory/references/agents.md).
- **Code review:** Claude Code's built-in `code-review` skill, or `codex review`.
- **The loops:** in Claude Code they're session cron jobs, so keep the factory session
  open (they expire after 30 days). In Codex they're T3 scheduled tasks, which keep
  running until you pause the factory.

## Credits

This kit borrows from Matt Pocock's [skills](https://github.com/mattpocock/skills)
(the bundled `grilling` interview) and from
[pstack](https://github.com/cursor/plugins/tree/main/pstack) by Lauren Tan (prove it
works, fix root causes, attack the premise, plain prose, "the bar in your brief is the
whole bar"). [INFLUENCES.md](INFLUENCES.md) records what we took, what we left out,
what they do better, and what we plan to borrow next.

## License

MIT; see [LICENSE](LICENSE). The bundled `ux-heuristics`, `web-design-guidelines`, `grilling` (MIT) and
`ux-copy` (Apache-2.0) skills come from other projects under their own licenses: see
[THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md).
