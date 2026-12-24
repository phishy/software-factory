# Influences

This kit borrows mostly from two popular skill collections, and from a few single skills. This page records what we took,
what we left out and why, and what they do better than we do. Update it whenever we
borrow something, decide not to, or find that one of them got there first.

- **Matt Pocock's skills**: <https://github.com/mattpocock/skills> (MIT). Small,
  composable engineering skills that a person invokes. Read at `6634aff` (2026-12-19).
- **pstack by Lauren Tan** (poteto): <https://github.com/cursor/plugins/tree/main/pstack>
  (MIT). One agent's working style: about 50 principles, playbooks and review skills,
  entered through `/poteto-mode`. Read at `48669ee` (2026-12-22).
- **Issue-writing skills** found on skills.sh: tldraw's `write-issue`
  (<https://github.com/tldraw/tldraw/tree/main/skills/write-issue>) and riekelt's
  `writing-issues` (<https://github.com/riekelt/technical-writer>, MIT). Read 2026-12-24.

## What we took

| Idea | From | Where it lives here | How we use it |
|---|---|---|---|
| Interview in rounds of numbered questions, each with a recommended answer; look facts up, ask only for decisions | Pocock, `grilling` | `skills/grilling` (bundled unchanged); `factory` step 2; the Product Manager's "grill me on…" | The product interview at `/factory`, capped at a few rounds, with the rest written down as *Assumptions* |
| Decide how "done" will be proven before building, then prove it on the real thing | pstack, *Prove It Works* and the exit condition in its autonomous runs | `engineer` steps 1 and 5 | A `Proof:` line per acceptance criterion, checked in the running app before Done |
| Fix the first wrong decision, not the symptom; don't hide bugs behind guards | pstack, *Fix Root Causes* | `engineer` step 3 | Bug-fix stories |
| After two failed fixes, test the assumption they share | pstack, *Attack the Premise* | `engineer` step 3 | Before a third fix |
| The brief is the whole bar: agents add no extra review rounds or sign-offs | pstack, `poteto-mode/worker.md` | `engineer` step 6 | Fixed our six-round review loops |
| Only findings proven by a run block a change | pstack, `interrogate` | `engineer` step 6 | One review; the rest are follow-ups |
| Plain prose rules | pstack, `unslop` | `engineer` (commits, notes, PRs), `phishy-docs` | Docs pages and PR text |
| A short PR body with fixed headings | pstack, `poteto-mode/worker.md` | `engineer` step 7 (PR mode) | Why, What changed, How to try it, Verification, Follow-ups |
| Bug titles name the symptom, not the wish or the diagnosis; Expected vs Actual; steps from a clean state | tldraw's `write-issue` (no license, not bundled), riekelt's `writing-issues` (MIT), and long-standing bug-writing guides such as Mozilla's | `phishy-issues` | Every bug the Product Manager files. Our own addition: a plain-language Summary above the Technical details, for readers who don't write code |

## What we left out, and why

| Skill | From | Why not |
|---|---|---|
| `writing-issues` | riekelt/technical-writer | Needs three companion skills and its own vocabulary (epics, spikes, owners for open items), which would fight `backlog-stories`. We took its two best rules instead. |
| `grill-with-docs`, `domain-modeling` | Pocock | They write a root `GLOSSARY.md` and `docs/adr/`. We keep the glossary in the spec and decisions in `backlog/decisions/`, and two of each would drift. |
| `poteto-mode` itself | pstack | Built for Cursor (its model names, `Task` subagents, other Cursor plugins), and it is a whole working style with its own playbooks, which would compete with our roles. People who like it can run it alongside this kit. |
| pstack's principle skills as files | pstack | They can only be started by a person, so our roles couldn't call them. We adapted the rules into our skills instead. |

## What they do better than we do

Be honest here; this list is the roadmap.

- **They stay out of the way.** Pocock's README argues against frameworks that own
  the process (GSD, BMAD, Spec-Kit) because they take control away and make the
  process's own bugs hard to fix. This kit owns the process. That's the point of it, but
  every rule we add costs control, so each one has to earn its place.
- **They're small and composable.** Each of their skills works alone. Ours lean on one
  another. The Engineer now works on its own (0.18.0); the others still assume
  `/factory` has run.
- **They work anywhere.** Theirs run in any agent; ours need T3 Code for threads.
- **Their trackers are pluggable.** Pocock's `to-tickets`, `triage` and
  `setup-matt-pocock-skills` write to GitHub Issues, Linear or a local file. We only
  know Backlog.md.
- **They improve themselves.** Pocock's `retro` and pstack's `reflect` turn a finished
  session into edits to the skills. We say "lessons go into skills" and nothing makes
  that happen.
- **Pocock's factory design is further along for teams.** His in-progress
  `software-factory` skill (same name, different thing: a vocabulary for designing
  one, not a running one) gets several things right that we don't yet:
  - *A run never waits for a human.* It ends, and the human's later change to a ticket
    or PR starts a new run. Our loops live in one session and stop when it closes.
  - *Runners are disposable.* A run's only memory is the tracker, the git host and the
    orchestrator. Ours depends on a particular laptop and session.
  - *Start slow, with brakes.* Automated checks, automated review, then human review on
    every PR, with one throttled trigger at a time and a cap on retries before a human
    steps in. Our team mode is the first step toward this.
  - *Fill every slot with a product.* Tracker, git host, orchestrator, runner and
    observability are slots (for example Linear, GitHub, GitHub Actions). We hard-code
    Backlog.md, T3 Code and the local machine.
  - *Ask five questions of every task:* what triggers it, what it reads and writes,
    what it triggers next, where a human re-enters, and what stops two runs doing the
    same work.

## What we do that they don't

- **From an idea to an app you can click.** A Product Manager writes the spec and stories,
  an Engineering Manager runs them in parallel, and every merge leaves something usable.
  Neither collection has a product role.
- **Visible parallel work.** Each story is its own thread and worktree that a person can
  watch, steer or stop, rather than a subagent hidden inside another session.
- **UX and docs built into every story.** A UX pass (guidelines, heuristics, copy),
  docs pages with light and dark screenshots, demo data from scenarios, and usability
  and test-health checkups.

## Next

The gaps above, in the order we'd take them:

1. ~~The Engineer works on a ticket a person hands it, with no `/factory` run first.~~
   Done in 0.18.0: see "Started by hand" in `skills/engineer`.
2. A tracker slot: Backlog.md by default, with GitHub Issues or Linear as options.
3. A retro step that turns finished stories' notes into proposed skill edits.
4. Loops that survive the session: triggered by tracker and PR changes, on a runner
   such as GitHub Actions.
