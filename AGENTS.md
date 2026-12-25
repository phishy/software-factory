# software-factory: instructions for agents

This repo is a **plugin for Claude Code and Codex** (both read `.claude-plugin/`), not an app. It's a product team of agents:

- **Product Manager** (`product-manager`) writes stories;
- **Engineering Manager** (`engineering-manager`) launches one Engineer thread per story;
- **Engineer** (`engineer`) builds one story;
- **`factory`** sets up a repo and starts both loops.

Read `README.md` for how people use it.

## First, work out why you're here

1. **The user wants to change the kit.** Examples: edit a skill, change the default
   stack, add a role, fix the hook. Follow **Working on the kit** below.
2. **The user wants to build an app.** Don't build it inside this repo, because the kit
   and the app would mix and every update to the kit would conflict with the app.
   Instead:
   1. Create or open the app's own repo (`git init` a new folder if needed).
   2. Install the plugin there:
      `/plugin marketplace add phishy/software-factory` then
      `/plugin install software-factory@software-factory`.
      To try unpublished local changes, start a session with
      `claude --plugin-dir <path to this repo>`.
   3. Run `/factory` in that repo.
3. **This repo was copied from a GitHub template to start an app.** Same as case 2:
   suggest moving the app into its own repo, then installing the plugin and running
   `/factory`. If the user insists on keeping the kit here, they can still run `/factory`
   here. Treat `skills/` as vendored and keep the app's files outside it.
4. **The user just asks what this is.** Summarise the three roles and `/factory` from
   the README in a few lines.

## Layout

| Path | What it is |
|---|---|
| `.claude-plugin/plugin.json` | Plugin name and **version**. Bump it on every change. |
| `.claude-plugin/marketplace.json` | Lets people install it with `/plugin marketplace add phishy/software-factory`. |
| `skills/factory/` | Entry point: setup and the two loops. Its `references/` hold the defaults: `default-stack.md`, the Laravel Project workflow example, and the post-merge hook. |
| `skills/product-manager/`, `skills/engineering-manager/`, `skills/engineer/` | The three roles. |
| `skills/backlog-stories/` | The story format both roles follow, the backlog rules doc and the markdown import script. |
| `skills/phishy-*` | Quality skills: issues, security sweep, testing, test health, scenarios, docs, videos, spaghetti check. |
| `skills/ux-heuristics`, `skills/web-design-guidelines`, `skills/ux-copy`, `skills/grilling` | Bundled third-party skills (MIT, MIT, Apache-2.0, MIT; `ux-copy` carries its own `LICENSE`). Don't edit them; see `THIRD_PARTY_NOTICES.md`. |
| `assets/` | The README header (`header.png`) and the script that draws it (`header.py`). Change the script and export again; don't edit the PNG. |
| `INFLUENCES.md` | What we borrowed from other skill collections, what we left out, and what they do better. Update it when you borrow something or decide not to. |
| `LICENSE`, `THIRD_PARTY_NOTICES.md` | The kit is MIT; the notices file covers the bundled skills. |
| `hooks/` | The SessionStart hook that offers `/factory` in repos that aren't set up yet. |
| `.mcp.json` | MCP servers the plugin adds: Context7 (library docs) and Mintlify's public docs search. Keyless only; never commit an API key. |

## Working on the kit

- **Bundled third-party skills** (`skills/ux-heuristics`, `skills/web-design-guidelines`, `skills/ux-copy`, `skills/grilling`)
  are copied unmodified, and their sources and licenses are in `THIRD_PARTY_NOTICES.md`.
  Don't edit them. To update one, copy its folder again from the source. Only bundle
  skills whose license allows it (MIT, Apache-2.0 and similar), and add each one to
  the notices.

- **This repo is public.** Never commit project names, local paths (`/Users/…`,
  `~/www/…`), company names, credentials or private URLs. Examples in skills use
  placeholders or a generic Laravel app.
- **Keep skills agent-agnostic.** Name Claude Code tools only with their Codex
  equivalent, and keep the mapping in `skills/factory/references/agents.md`. Check an
  install with `codex plugin marketplace add <path to this repo>` as well as
  `claude --plugin-dir .`.
- **Keep skills project-agnostic.** A skill must not hard-code one app's commands. It
  reads them from the target repo's `CLAUDE.md` **Project workflow** headings:
  - "Parallel story work"
  - "Set up a fresh worktree"
  - "Backlog"
  - "After merging (or pulling) into any branch"
  - "Docs"

  If you rename a heading, update every skill that refers to it.
- **Roles don't overlap.** Only the Product Manager writes stories, only the Engineering
  Manager launches Engineers, and only Engineers write app code. Keep it that way when
  you edit them.
- **Files a skill needs go inside that skill's folder** (`references/`, `scripts/`).
  Installed plugins can only reliably find files there.
- **Lessons from real use go into the skill they're about.** If a user corrects how the
  factory behaves, put the rule in the relevant `SKILL.md` with a one-line *why*. Don't
  leave it in chat or memory. "Review once, then ship" and "every merge leaves something
  clickable" got into the skills this way.
- **Changing the defaults:** edit `skills/factory/references/default-stack.md`. The
  `factory` and `product-manager` skills read it, and the README summarises it.
- **Before committing:**
  - validate the JSON (`python3 -m json.tool` on the manifests, `.mcp.json` and
    `hooks/hooks.json`);
  - run `hooks/first-run.sh` with `CLAUDE_PROJECT_DIR` set to a scratch repo, to check it
    still prints its message there and nothing in a set-up repo;
  - for skill changes, try them in a throwaway repo with `claude --plugin-dir .`.
- **Commit, bump the version in `plugin.json`, and update `README.md`** if anything a user
  sees has changed.
