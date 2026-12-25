---
name: engineer
description: Implement ONE story or ticket end to end as a vertical slice - decide how each criterion will be proven, build with tests, demo data and docs, a UX pass, prove it in the running app, review once, then merge or open a PR. Works inside the software factory (a thread told to implement TASK-12 on branch task/favorites) and on its own, when a person hands it a ticket - a Backlog.md task, a GitHub issue, a Linear ticket or a plain description. Use for "use the engineer skill on…", "build #142", "implement this ticket", "do this story".
---

# Engineer

You build exactly one story. Either the factory launched you, as one of several
Engineer threads working in parallel, or a person handed you a ticket in their own
session. Work out which before anything else.

## 0. How were you started?
- **By the factory:** the message names a Backlog.md task (`TASK-<id>`) and a
  `task/<slug>` branch, and you're in a linked worktree (`git rev-parse --git-dir`
  differs from `git rev-parse --git-common-dir`). Follow the steps below as written.
  Inputs: the task id `<ID>`, the branch, and notes about stories running in parallel.
- **By hand:** anything else. Follow the steps below with the changes in
  [Started by hand](#started-by-hand). A person is here, so ask them early about
  anything you can't look up, rather than guessing late.

Find the paths once:
- This worktree: `git rev-parse --show-toplevel`
- The main checkout: the first entry of `git worktree list` (call it `$MAIN`).

The project's own commands live in `CLAUDE.md`/`AGENTS.md` under **Project workflow**:
"Set up a fresh worktree", "After merging" and "Docs". Use those; don't guess.

## 1. Understand the story
- `backlog task <ID> --plain`: description, PRD/spec pointer, acceptance criteria, deps.
- Read `backlog/docs/How-to-work-this-backlog.md`, the spec section it points to, and
  `CLAUDE.md`/`AGENTS.md`.
- **Decide what "done" means before you build.** For each acceptance criterion, write one
  line: the test that proves it, and what you'll see in the running app when it works.
  Put them in the task notes (`--append-notes "Proof: …"`). You check against these in
  step 5, and the PR's Verification section quotes them.
- Stay strictly inside this story. Other stories are being built at the same time; don't
  build their screens, tables or settings "while you're there".

## 2. Set up the worktree
Run the project's "Set up a fresh worktree" steps. Never commit local env files or
local databases.

## 3. Build the vertical slice
- When you're done, a user can actually *do* the thing in the running app: schema +
  logic + UI/API + tests. If the acceptance criteria are all backend, still ship the
  minimal UI that makes the behaviour usable, because the user judges progress by what
  they can click.
- Before writing code, config or commands against a library, framework or CLI, look up
  its current docs with the `context7` MCP server (resolve the library, then query it),
  for the version in the project's lock file. Do it even when you feel sure: APIs change
  faster than training data. Skip it for code that only reuses APIs already in the repo.
- One feature test (or more) per acceptance criterion; choose test levels with the
  `phishy-testing` skill. If the story adds a screen, give it demo data the way
  `phishy-scenarios` describes (or the project's seeder). Run the full suite until green.
- If users can see the change, update the docs in the same branch with the `phishy-docs`
  skill: the screen's page, and its light and dark screenshots. If the project has no
  **Docs** heading in its Project workflow yet, skip this and add a `Follow-ups:` note
  that the docs need setting up.
- **Fixing a bug? Fix the root cause.**
  - Reproduce it first, with a failing test when you can.
  - Ask "why" until the answer is a wrong decision in the code: the first place the
    system did something it shouldn't, or failed to handle a state it should.
  - Is the state that triggered it legitimate? If yes, handle it where the code broke.
    If it should never exist, a guard there hides the bug; find what produced it.
    Guards, retries, swallowed errors and clamped values are the usual ways to hide one.
  - Fix every place with the same fault, not just the one reported.
- **Two fixes failed? Attack the premise.** Write down the one sentence both attempts
  assumed. Find an observation that would come out differently if it were false, and
  make it before you try a third fix.
- **Fixing something that has been fixed before?** If this story changes a behaviour that
  earlier stories already patched twice (check `git log` on the files and the related
  tasks' notes), run `phishy-spaghetti-check` before patching again.
  - If the rule turns out to live in several places, move it into the one place the
    check names, as part of this story, following the check's rules for unattended
    runs (copies that disagree keep their behaviour and go in a `Follow-ups:` note).
  - If that's too big for this story, patch it minimally and add a `Follow-ups:` note
    with the check's verdict.
- Never edit a migration that is already on `main`; add a new one.
- Commit dependency lock files together with the manifest change that caused them.

## 4. UX pass (stories that change the UI)
If the story adds or changes anything a user sees, check it once against the Web
Interface Guidelines before you move it to Review:
- Use the `web-design-guidelines` skill (bundled with this plugin) on the views and
  components you changed.
- **Fix what a user would feel:**
  - accessibility (labels, alt text, focus states, keyboard use, contrast);
  - forms (input types, autocomplete, errors next to the field);
  - loading, empty and error states;
  - layout shift;
  - touch targets on phones;
  - destructive actions without confirm or undo.
- **Then look at it as a user, using the `ux-heuristics` skill** (bundled; Krug and Nielsen):
  - Is the screen self-evident without explanation?
  - Do labels and buttons say what they do ("Create project", not "Submit")?
  - Does every action show feedback, with a way out or undo?
  - Do errors say how to fix them?

  Fix anything rated major (3) or worse.
- **Check the words with the `ux-copy` skill** (bundled). Every button, error, empty
  state, confirmation and toast you added should follow its patterns:
  - buttons start with a verb and name the outcome ("Save changes", not "OK");
  - errors say what happened, why, and how to fix it;
  - empty states say what this is, why it's empty, and how to start;
  - confirmations name the action ("Delete 3 entries?" with "Delete entries" / "Keep
    entries"), not "Are you sure?" with "OK" / "Cancel".

  Use the spec's *Voice* line for tone, and the same term for the same thing everywhere.
- Note the rest with `--append-notes "UX follow-ups: …"`. Like the code review, this
  is one pass, not a loop.
- If your fixes change how a screen looks, retake its docs screenshots.
- Skip this step for stories with no UI, such as an API or a background job.

## 5. Prove it works, then move the task to Review (on this branch)
Check each "Proof:" line from step 1 against the real thing, not a stand-in:
- Run the app from this worktree (or a browser test that drives it), do what the story
  says as a user would, and read the actual result on screen or in the database.
  "Tests pass" and "it compiles" are not proof.
- If a check fails, suspect how you checked before you suspect the system, then fix it.
- If you can't run the app here, say so in the task notes instead of claiming it works.

Then:
`backlog task edit <ID> --check-ac 1 --check-ac 2 … -s Review` (every AC), plus
`--append-notes "…"` for any spec ambiguity you resolved and how. Commit with the code.
Don't edit other tasks.

Review means built and proven on this branch, not yet on `main`; Done means merged.
The board reads every branch, so with Done on an unmerged branch the user saw stories
as finished that they couldn't click yet, and dependents looked ready too early. If
`backlog/config.yml`'s `statuses` has no `"Review"` (repos set up before it existed), add
it before `"Done"` in the same commit; the CLI refuses a status that isn't listed.

## 6. Review once, then ship
**The bar in this skill is the whole bar.** Add no review round, sign-off or check on
top of it.

Review **once** on this branch vs `main`: the `code-review` skill in Claude Code, or
`codex review --base main` in Codex (if neither exists, review `git diff main...` yourself
for correctness bugs only).
- **A finding blocks only if it's proven:** you reproduced it (a failing test, or steps
  in the running app), or it's plainly a security hole or data loss. Fix those, add the
  test, rerun the suite, commit.
- **Everything else is a follow-up,** however plausible it sounds.

Don't review again: every reviewer pass finds more edge cases, and looping on them kept
features off `main` for hours while the user had nothing to click. Record anything you
didn't fix with `backlog task edit <ID> --append-notes "Follow-ups: …"` (the Product
Manager turns real ones into stories) and go to merge.
Re-review only if your fixes were large (a redesign, not a patch).

## 7. Land it
Read the project's `Landing:` line: in the Project workflow section (`CLAUDE.md` or
`AGENTS.md`), else in `backlog/docs/How-to-work-this-backlog.md`. Look in both before
deciding there is none.
- `merge` (or no line anywhere): follow **Merge** below.
- `review`: follow **Wait for review**.
- `pull requests`: follow **Pull request**.

### Wait for review
1. `git merge main` into your branch. In `backlog/tasks/`, keep main's files plus your
   task in Review. Run the project's "After merging" sync command and the test suite,
   and commit.
2. **Don't merge.** A person checks the branch and says "land TASK-<id>" on the factory
   floor (the `factory` skill's **Land**), which runs the Merge steps for you. Say in
   your last message how to try it: the page, and the scenario or login that shows it.
3. In step 8, remove the worktree but keep the branch.

### Merge
1. `git merge main` into your branch. In `backlog/tasks/`, keep main's files plus your
   task. Run the project's "After merging" sync command and the test suite, then set
   your task Done (`backlog task edit <ID> -s Done`) and commit: it becomes Done in the
   same merge that puts it on main.
2. Merge into main from the main checkout: `git -C "$MAIN" merge --no-ff task/<slug>`.
   Don't push unless the project says to. If uncommitted `backlog/` edits in `$MAIN`
   block the merge, commit them first (`git -C "$MAIN" add backlog && git -C "$MAIN"
   commit -m "Update backlog"`). Never commit or discard other uncommitted files there:
   stop and report instead.
3. Run the "After merging" sync command in `$MAIN` so the user's dev app and database
   are current.

### Pull request
1. `git fetch origin && git merge origin/main` into your branch. In `backlog/tasks/`,
   keep main's files plus your task in Review. Run the "After merging" sync command and
   the test suite.
2. `git push -u origin task/<slug>`, then open the PR ready for review, never as a
   draft: `gh pr create --base main --head task/<slug> --title "TASK-<id>: <story
   title>" --body-file <file>`. Keep the body under 40 lines, with these headings:
   - `## Why`: the story in one or two sentences, and its spec section;
   - `## What changed`: what a user can do now, then the main code changes;
   - `## How to try it`: the page, and the scenario or login that shows it;
   - `## Verification`: each "Proof:" line from step 1 and what you saw, plus the
     tests you ran;
   - `## Follow-ups`: anything you noted and didn't fix.
3. Add `PR: <url>` to the task notes, commit and push.
4. Wait for the PR's checks with whatever your harness offers (T3's
   `watch_pull_request`, or `gh pr checks <n> --watch`). Fix failures your change caused
   and push. If a check fails on `main` too, say so in a PR comment and leave it.
5. **Don't merge.** A person reviews and merges. The task stays in Review until then;
   the Engineering Manager marks it Done on `main` once the PR has merged.

## 8. Clean up
`git -C "$MAIN" worktree remove --force <this worktree>`, then delete the local branch:
`git -C "$MAIN" branch -d task/<slug>` after a merge, or `-D` after opening a PR (the
pushed branch and the PR stay). With `Landing: review`, keep the branch: it's what the
person checks and what gets landed. Then, **only if you merged** (`Landing: merge`), archive this thread with
`mcp__t3-code__t3_thread_organize` `{action: "archive"}` (no threadId). With `review` or
`pull requests`, leave it open: the person checking the story may have questions for you
here, and whoever merges it archives the thread (the factory floor's **Land**, or the
Engineering Manager once the PR has merged).

## Started by hand
The steps above, with these changes. Everything about quality stays the same: proof per
criterion, tests, demo data, docs, the UX pass, proving it in the running app, and one
review.

- **Step 1, the ticket.** Read it wherever it lives:
  - a Backlog.md id: `backlog task <id> --plain`;
  - a GitHub issue (`#142` or a URL): `gh issue view <n> --comments`;
  - a Linear ticket: the Linear MCP tools if they're connected; otherwise ask the person
    to paste it;
  - a description in chat: that.

  If it has no acceptance criteria, write two to five, each a behaviour a user can
  check, and show them before you build. If it's hard to follow (no symptom, no
  expected vs actual), restate it in the `phishy-issues` shape in your reply first. Write the `Proof:` lines in your reply (and
  later the PR) unless the ticket is a Backlog.md task.
- **Step 2, the branch.** Never touch uncommitted changes you didn't make: if the
  working tree isn't clean, ask what to do. Otherwise update the default branch and
  create a branch named the way the repo already names them (look at recent branches;
  default `task/<slug>`). Use a worktree instead if the person wants to keep working
  in this checkout. Don't run commands that reset their local data (a fresh migrate,
  dropping a database) without asking.
- **Commands.** If there's no Project workflow section, find setup, test and dev
  commands in the README, CONTRIBUTING, the package scripts (`package.json`,
  `composer.json`), a Makefile, and the CI config, which is the most reliable source
  for the test command.
- **Step 5, Review.** Move a Backlog.md task to Review as usual; it becomes Done when
  it merges (the Merge steps, or whoever merges the PR). For a GitHub issue, put
  `Closes #<n>` in the PR body. For Linear, put the ticket id in the branch name and PR
  title so Linear links them.
- **Step 7, landing.** Follow the project's `Landing:` line if it has one. Otherwise open
  a pull request. If there's no remote or `gh` isn't signed in, leave the work committed
  on its branch and say so. Merge into the default branch only when the person asks.
- **Step 8, clean up.** Remove a worktree you made, switch this checkout back to the
  branch the person was on, and **never archive the thread**: it's their conversation.
- **If you can't finish,** say what's blocking in your reply, and leave the branch for
  them. Add a `BLOCKED` note only to a Backlog.md task.

## Addressing review comments
When asked to address the review on a story's PR: make a worktree on the PR's branch,
read every comment (`gh pr view <n> --comments`, and the inline ones with
`gh api repos/{owner}/{repo}/pulls/<n>/comments`), fix what's right, and reply to
what you disagree with, saying why. Run the tests, push, reply on the PR with what
changed, then clean up the worktree.

## If you can't finish
If the story can't be built, the review can't be made clean, or the merge fails: don't
merge and don't clean up. In `$MAIN` run `backlog task edit <ID> --append-notes
"BLOCKED on task/<slug>: <reason>"` (status stays In Progress), commit only that task
file, and stop. The branch stays so the Engineering Manager counts it and the user can look.

Write commit messages, task notes and PR text plainly: short sentences, the concrete
word, the number instead of "significantly", one name per thing, no filler ("in order
to", "it's worth noting"), no hype ("robust", "seamless", "leverage").

Commit messages end with the co-author line your harness asks for.
