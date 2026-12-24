---
name: phishy-issues
description: "One shape for every issue, so anyone reads it at a glance: titles that name who and what (bugs by the symptom, features as '<who> can <do what>'), a plain-language Summary with fixed Who/When/Severity/Why lines for non-technical readers, Technical details (environment, evidence, reporter, duplicates checked) for whoever builds it, and present-tense acceptance criteria that decide Done. Written for an agent that researches before it files: pass along what's known, never block on what isn't. Use when filing, rewriting or reviewing a bug, feature, story, task or decision in any tracker (Backlog.md, GitHub, Linear, Jira), when turning a spec, audit, review or findings into issues, or when titles read like requirements instead of problems."
---

# Issues

Every issue has the same shape, so nobody has to work out how to read one:

1. a **title** that says who and what;
2. a **Summary** anyone can read, with the same labelled lines every time;
3. **Technical details** for whoever builds it;
4. **Acceptance criteria** that decide Done.

People who aren't engineers file issues, triage them and check they're fixed. The title
and Summary are written for them; they should never need to read further.

Most issues are filed by an agent: a teammate asks an intake agent, or an Engineer or
reviewer finds something, and the agent researches before it files. So the rule for
every field below is **pass along what you found; never block on what you couldn't**.
Leave out a line you know nothing about, or say what you tried ("Not reproduced: the
steps above gave the right result on staging"). Never fill a gap with a guess.

## Before you write: research and look for duplicates
1. **Search the tracker** for the symptom in a user's words and in the error text,
   open and recently closed. If it's already filed, add your evidence there (a comment,
   or a dated note) instead of filing again; if a closed one came back, file a new one
   that links it ("Came back after #142").
2. **Reproduce it** if you can, and note where (production, staging, local, which
   version).
3. **Gather evidence:** the error message word for word, an error-tracker link, log
   lines with their time, a screenshot or recording for anything visual, the request
   or record ids.
4. **Find who reported it** and where (a person, a support ticket, a chat thread) so
   whoever fixes it can tell them.

## Pick the kind

| Kind | What's true today | The title says |
|---|---|---|
| **Bug** | Something works wrong. Security holes are bugs. | What goes wrong, for whom, when |
| **Feature** | Someone can't do something yet | `<Who> can <do what>` |
| **Task** | Work no user sees: an upgrade, a cleanup, infrastructure | The work, verb first |
| **Decision** | A choice someone has to make before work can start | The question: `Decide whether …` |

If people can already do it and it goes wrong, it's a bug, even when the fix is big.

## One sentence, three tenses

A spec bullet, a feature's title and its acceptance criteria are the same sentence at
different moments, so a reader can map one onto the next without translating:

| Where | Tense | Example |
|---|---|---|
| Spec (before it exists) | `<Who> should be able to …` | Members should be able to save a timer as a favorite. |
| Feature title (the goal) | `<Who> can …` | Members can start their usual timers with one click |
| Acceptance criterion (a check) | Present tense, true once done | Clicking a favorite starts it and stops the running timer. |

Never put "should" in a title or a criterion. In a title it reads as a finished
requirement and hides that something is broken or missing today; in a criterion it
leaves room ("should" is a recommendation, not a check).

## Titles

- **Name the who.** "Members", "Admins", "Visitors to a published app", "Anyone with
  a ChatGPT plan": the role as the product names it. Not "I" (it hides who) and not
  "the user" when a more exact role exists.
- **Bug:** the symptom in the present tense, as the person who meets it would say it,
  plus the condition: "Saving a draft with an emoji in its title loses the draft",
  "Visitors to a published app can read its files by faking a header".
  - Not the wish: "Drafts should keep emoji".
  - Not the cause: "UTF-8 bug in DraftSerializer" is a guess until proven, and nobody
    searches for it. The next reader arrives searching for what they saw.
  - Not vague: "Drafts are broken".
- **Feature:** `<Who> can <do what>`, plus where or when if it matters: "Members can
  open a menu on any task in the sidebar". Not a technical step ("Add favorites table").
- **Task:** a verb first: "Remove the unused billing webhooks".
- **Decision:** the question: "Decide whether custom domains need proof of ownership".
- **All:** sentence case; no `Bug:`/`[Feature]`/`Finish:` prefixes (the tracker's
  type or a label says that); readable without opening the issue; under about 90
  characters; no internal names a user wouldn't know unless only engineers will ever
  read it.

## The Summary: one sentence, then labelled lines

Start with one or two plain sentences: what this is and why it matters. Then the
labelled lines for its kind, always in this order, each a few words to one sentence.
Leave a line out only when it truly doesn't apply.

| Kind | Lines |
|---|---|
| Bug | **Who:** who it affects and how many · **When:** the condition, how often · **Severity:** a level, then how bad in plain words · **Expected:** · **Actual:** |
| Feature | **Who:** who wants it · **Why:** the problem it solves for them, today's workaround · **Where:** the screen or place in the product |
| Task | **Why now:** · **What changes for people:** often "Nothing you'll see." |
| Decision | **Options:** · **Trade-off:** · **Who decides:** |

**Severity** is how bad it is when it happens, not how soon to fix it (priority is the
tracker's field, set by whoever plans the work):
- **critical:** data loss, a security hole, money taken, or the product is down for
  many people, with no workaround;
- **major:** a main feature fails for some people, or there's a painful workaround;
- **minor:** something works wrong but people get their job done;
- **trivial:** cosmetic: a typo, an alignment, a wrong colour.

Rules for the Summary:
- Would a support person, a designer or the CEO understand it? No file names, code,
  config keys or internal jargon. Name things the way the product's screens do.
- Concrete beats general: "about 1 in 20 uploads fails", "every time", "anyone with
  the link".
- **Security:** say the impact plainly ("a visitor can read the project's secret
  keys"). The steps and the hole's exact location go in Technical details. If the
  tracker is public, file unfixed holes somewhere private until they're fixed.

## Technical details

For whoever builds it. Use what applies, in this order:
- **Steps to reproduce** (bugs): numbered, one action each, from a clean state; or why
  there are none ("found by reading the code", "seen once in production logs").
- **Environment** (bugs): where it happens: production or staging, app version or
  commit, browser and OS, the install or account type, anything that changes the
  result. Only what you know.
- **Evidence:** the error word for word, error-tracker and log links (with times),
  screenshots or recordings, record ids. Link rather than paste long output.
- **Reported by:** who and where (a person, a support ticket, a chat thread), and
  **Duplicates checked:** the searches you ran, or the related issues you found.
- **Cause:** what's proven, or "Suspected:" until a failing test or a trace proves it.
- **Where:** files, functions, log lines, links.
- **Fix** or **Approach:** if one is clear. Whoever builds it may choose another.
- **Out of scope**, **Related**, and **Spec:** `<doc> §x`.

## Acceptance criteria

They decide Done. Anyone should be able to check each one and say yes or no.
- Present tense, true once it's done, starting with the actor where it reads
  naturally: "A member can rename a task from its ⋮ menu."
- Behaviour a person can observe, not implementation: "a request without the
  gateway's key never reaches the dev server", not "add a header check to isPreview()".
  Technical checks are fine when the outcome is technical ("the run's token stops
  working when the run ends").
- One check per criterion; each becomes a test. Two to seven of them.
- **For a bug,** the first criterion is its own symptom gone: the steps to reproduce
  now give the Expected result. Then the nearby cases the same cause could break.
- Process isn't a criterion: "tests pass" and "it's merged" are true of every issue
  and go without saying. A manual check in a real environment is a criterion when only
  a person can prove it ("an LM Studio server connects and runs a project").

## Example: bug

```markdown
Saving a draft with an emoji in its title loses the draft            (type: bug)

### Summary
Pressing Save on a draft whose title has an emoji throws the draft away, with no
way to get it back.

**Who:** anyone writing drafts; emoji titles are common in launch posts.
**When:** every time the title has an emoji.
**Severity:** critical: the whole draft is lost, and the only workaround is avoiding emoji.
**Expected:** the draft saves and reopens with its title and text.
**Actual:** the editor closes and the draft is gone from the list.

### Technical details
**Steps to reproduce:**
1. New draft, title "Launch 🚀".
2. Type a paragraph, press Save.
3. Open Drafts: it isn't there.

**Environment:** production, v2.14.0; reproduced on staging too. Any browser.
**Evidence:** Sentry DRAFTS-3F1 ("Incorrect string value: '\xF0\x9F\x9A\x80'"),
12 events since Tuesday; screen recording attached.
**Reported by:** Dana (support ticket #8812).
**Duplicates checked:** searched "draft lost", "emoji", "Incorrect string value";
none open. Related: #410 (emoji in comments, fixed in 2.9).
**Cause:** Suspected: the title column isn't utf8mb4; the insert fails and SaveDraft
swallows the error.
**Where:** app/Actions/SaveDraft.php, the drafts table migration.
**Spec:** SPEC.md EDIT-004

### Acceptance criteria
- [ ] A draft whose title has an emoji saves and reopens with its title and text.
- [ ] A draft that fails to save keeps its text in the editor and says why.
- [ ] Titles in other scripts (Japanese, Arabic) save too.
```

## Example: feature

```markdown
Members can start their usual timers with one click              (type: feature)

### Summary
Members can save a timer as a favorite and start it again with one click.

**Who:** members who track the same few tasks every day.
**Why:** today they retype the same timer names every morning.
**Where:** the top bar, next to the running timer.

### Technical details
**Approach:** favorites are per member, at most 10, ordered by drag; starting one
goes through StartTimer.
**Out of scope:** sharing favorites with a team (TIME-012).
**Spec:** SPEC.md TIME-007

### Acceptance criteria
- [ ] A member can save the running timer as a favorite from its ⋮ menu.
- [ ] Clicking a favorite starts it and stops any running timer.
- [ ] A member can reorder and remove favorites.
- [ ] Favorite shortcuts are ignored while typing.
```

## Small issues stay small
A trivial bug needs only its title, Expected and Actual, and where: "Typo on the
pricing page: 'recieve'" with **Expected:** receive, **Actual:** recieve, **Where:**
/pricing, second paragraph. Use as much of the shape as the issue needs, never less
than a title a stranger understands.

## Before you file
- You searched for duplicates.
- The title alone tells a stranger who is affected and what's wrong, or who gains what.
- A non-technical reader understands the Summary without reading further.
- Every Summary line for the kind is there, or obviously doesn't apply; what you
  couldn't find is left out or said, never guessed.
- A cause is marked "Suspected" unless it's proven.
- Every acceptance criterion is present tense and checkable yes or no.
- Match the tracker's own template when it has one: put its fields in this order.

## Rewriting existing issues
Keep the id, rewrite the title and body to this shape, and keep the acceptance
criteria's meaning (don't drop, reorder or reword checked ones). Once work has
started, add scope changes as a dated note instead of silently changing what Done
means.

## In the tracker
- **Backlog.md:** title as the `backlog task create` argument, `--type bug|feature|task`
  (`spike` for a decision), the body in `-d` with real newlines (`$'…'`), one `--ac`
  per criterion. The task file already uses `##` for its own sections, so use `###`
  for Summary and Technical details there.
- **GitHub:** the issue type or a label instead of a title prefix; `##` headings;
  criteria as a task list.
- **Linear, Jira:** the same headings in the description; criteria as a checklist.
