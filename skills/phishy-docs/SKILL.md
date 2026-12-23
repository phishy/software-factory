---
name: phishy-docs
description: 'Keeping user docs current with every visible change, with light and dark screenshots of the real app taken by browser tests from scenarios. Use when a change is visible to users, when writing or editing docs pages, when a docs page needs a picture, when retaking screenshots, or when faking live content (embedded frames, videos) for a picture.'
---

# Docs and screenshots

Every change users can see updates the docs. Every docs page about a screen shows a picture of it. The pictures are taken from the real app loaded with a scenario (`phishy-scenarios`), so they're never mocked up and can be retaken whenever the app changes.

## First, look

Before starting, find the following in the project's instructions (AGENTS.md, CLAUDE.md, contributor docs) and the repo:

- **the docs tool** (Mintlify, Docusaurus…) and its navigation file;
- **the screenshot helper and its command;**
- **where picture tests live;**
- **how the light and dark images are embedded,** following an existing page.

If there's no screenshot setup, add one as described below.

### If the docs tool is Mintlify (a `docs.json` exists)

Mintlify publishes its own agent tooling. Use it for the words, components, navigation
and publishing, and use this skill for the pictures.

- **The official `mintlify` skill** carries Mintlify's writing standards (including
  the no-invention rule), component reference, `docs.json` and navigation, and
  publishing. If it isn't installed, offer:
  `npx skills@latest add https://github.com/mintlify/docs/tree/main/agent-context/context/skills/mintlify --skill mintlify`
  Read its `reference/writing.md` before writing a page.
- **The project connection:** offer to run `mint agent setup --agent claude-code` in the
  docs project. It installs the Mintlify skills and adds the `mintlify` MCP server
  (`https://mcp.mintlify.com`) to `.mcp.json`. That server edits pages, navigation and
  branches. The user finishes the OAuth sign-in themselves.
- **Current guidance:** `mint instructions` lists topics and `mint instructions <topic>`
  fetches one. If `mint` isn't installed, use `npx mint@latest`. Check your work with
  `mint validate` and `mint broken-links`.
- **Searching Mintlify's own docs:** the `mintlify-docs` MCP server from this plugin
  (`https://www.mintlify.com/docs/mcp`).
- **Widgets or pictures:** the Mintlify skill prefers live React widgets for explaining
  values, processes or comparisons. Follow it for those. A page about a *screen of this
  app* still gets real light and dark screenshots, as below.

## The words

Write for the person using the app:

- what it's for;
- where to find it (**Settings → Billing**);
- what to click;
- what happens next.

Name things exactly as the screen does, and keep implementation details out of user guides. Add new pages to the navigation and run the docs tool's checks (validation and broken links).

## The pictures

**The setup** is a test helper such as `visitForDocs($url, $name, $steps)`:

- It visits at a laptop size (1440×900) and follows the browser's light or dark mode.
- It hides anything that's only for developers, such as banners and offers.
- It runs `$steps`, which take the page and assert what it should show.
- Only when an env flag is set (`DOCS_SCREENSHOTS=1`):
    - it saves `<name>.png` into the docs' images;
    - it **visits again in dark mode and runs `$steps` a second time** for `<name>-dark.png`.
- **A command** (`composer docs:screenshots`) sets the flag and runs the picture tests by group.
- **The normal test run leaves those tests out.** They exist to take pictures, not to guard behavior (`phishy-testing`).

**Rules for `$steps`:**

- **Safe to run twice.** Open menus, tabs and dialogs, or type into a field. Never submit anything that changes data, or the dark visit shows a different page. Put state in the scenario.
- **End on the exact frame you want,** with an assertion on what it should show so the test waits for it. Close what shouldn't be open. Leave no focus ring, hover or selected text behind.
- **Name pictures in kebab-case, unique across the docs.**

**Live content** is faked in the test, never in the scenario:

- **Embedded frames** (a remote desktop, a terminal, a preview) usually only show a loading state in tests.
    - Point them at a stand-in page the test serves.
    - Draw that page from the real thing's sources (its banner, colors and layout), not from imagination.
- **Videos:** serve a tiny fixture (a few seconds, under about 50 KB, made with ffmpeg). Make its first frame look like the real app, because that's what the picture shows.
- **Outside data:** answer the faked service the way the real one would.

**Take and check them:**

- Build the front end, then run the command. Run a single file with the flag set to see failures.
- **Look at every new or changed picture,** in both themes. Check that nothing is cut off, loading or empty, and that no developer-only notice shows.
- If a picture shows a real UI bug, fix it or report it.
- Commit the changed images.

## On the page

Put the picture where the page describes that screen, usually right under its heading. Show the light image in light mode and the dark one in dark mode, with the same alt text describing what's shown. In Mintlify:

```mdx
<Frame>
    <img
        className="block dark:hidden"
        src="/images/screenshots/task-board.png"
        alt="A project's board"
    />
    <img
        className="hidden dark:block"
        src="/images/screenshots/task-board-dark.png"
        alt="A project's board"
    />
</Frame>
```

Pages about the command line, config files or other services' consoles don't need a picture.

## Plain prose

Docs pages are read by people trying to get something done. Before committing a page,
scan it for these and rewrite:
- hype and AI vocabulary: robust, seamless, powerful, crucial, delve, leverage, utilize,
  enhance, showcase;
- "serves as", "boasts", "features" where "is" or "has" will do;
- filler: "in order to", "it's important to note that", "simply", "just";
- vague claims: say what it does and give the number;
- trailing "-ing" phrases that add no fact ("…, ensuring a smooth experience");
- more than one name for the same thing (use the spec's glossary);
- passive voice where the actor matters ("Click **Save**", not "Changes can be saved").

Use sentence-case headings and one idea per sentence.
