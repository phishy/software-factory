---
name: phishy-issues
description: "Writing issues anyone can read at a glance: bugs titled by the symptom, features by who can do what, a plain-language summary on top for non-technical readers, technical details below for whoever builds it, and acceptance criteria that decide Done. Use when filing, rewriting or reviewing a bug, feature, story or task in any tracker (Backlog.md, GitHub, Linear, Jira), when turning an audit, review or findings into issues, or when issue titles read like requirements instead of problems."
---

# Issues

Every issue has the same shape, so nobody has to work out how to read one: a title
that says what it is, a **Summary** anyone can read, **Technical details** for whoever
builds it, and **Acceptance criteria** that decide Done. People who aren't engineers
file issues, triage them and check they're fixed. The top half is written for them.

## Pick the kind

| Kind | What's true today | The title says |
|---|---|---|
| **Bug** | Something works wrong. Security holes are bugs. | The symptom: what goes wrong, for whom, when |
| **Feature** | Someone can't do something yet | Who can do what: "I can …", "Admins can …" |
| **Task** | Work no user sees: an upgrade, a cleanup, infrastructure | The work, as an imperative: "Upgrade Postgres to 17" |
| **Decision** | A choice someone has to make before work can start | The question: "Decide whether custom domains need proof of ownership" |

If people can already do it and it goes wrong, it's a bug, even when the fix is big.

## Titles

- **Bug:** the symptom in the present tense, as the person who meets it would say it,
  plus the condition. "Saving a draft with an emoji in its title loses the draft."
  - Not the wish: "Drafts should keep emoji" reads like a finished requirement and
    hides that it's broken today.
  - Not the cause: "UTF-8 bug in DraftSerializer" is a guess until it's proven, and
    nobody searches for it. The next reader arrives searching for what they saw.
  - Not vague: "Drafts are broken."
- **Feature:** the outcome for a person. "I can start my usual timers with one click."
  Not a technical step ("Add favorites table").
- **Task:** a verb first. "Remove the unused billing webhooks."
- **All:** sentence case; no `Bug:` or `[Feature]` prefixes (use the tracker's type or
  label); readable without opening the issue; under about 80 characters; no internal
  names a user wouldn't know, unless only engineers will ever read it (a library
  upgrade).

## The body: Summary, then Technical details

### Bug
```markdown
## Summary
What goes wrong, in the words a user would use. Who it affects and how badly
(lost data, money, security, a workaround exists). When it happens.

**Expected:** what should happen.
**Actual:** what happens instead.

## Steps to reproduce
1. One action per step, from a clean state.
2. …
(Or say why there are none: found by reading code, seen once in production logs.)

## Technical details
**Cause:** what's proven, or "Suspected:" until a failing test or a trace proves it.
**Where:** files, functions, log lines, links.
**Fix:** the approach, if one is clear. Whoever builds it may choose another.
```

### Feature
```markdown
## Summary
Who wants this, what they can do once it's built, and why it matters to them.
One to three sentences.

## Technical details
Spec: <doc> §x. Approach notes, constraints, what's out of scope, related issues.
```

### Task
**Summary:** why now, and what changes for anyone (often "nothing you'll see").
**Technical details:** what to do and where.

### Decision
**Summary:** what has to be decided, why it matters in plain words, the options, and
who decides. **Technical details:** the evidence for each option. The acceptance
criterion is the decision recorded where the project keeps its decisions.

### Writing the Summary
- Would a support person, a designer or the CEO understand it? No file names, code,
  config keys or internal jargon. Name things the way the product's screens do.
- Say the impact plainly and concretely: "a visitor can read the project's secret
  keys", "about 1 in 20 uploads fails", "you have to sign in again every hour".
- Keep it short. Anything only an engineer needs goes below.
- **Security:** state the impact plainly, but keep the steps and the hole's exact
  location in Technical details. If the tracker is public, file unfixed holes
  somewhere private until they're fixed.

## Acceptance criteria

They decide Done. A stranger should be able to check each one and say yes or no.
- One observable check per criterion; each becomes a test. Two to seven of them.
- Behaviour, not implementation: "a request without the gateway's key never reaches
  the dev server", not "add a header check to isPreview()".
- Write them as statements that are true once it's done: "Saving a draft keeps its
  emoji."
- Plain enough for a non-engineer where the behaviour allows. Technical checks are
  fine when the outcome is technical ("the run's token stops working when the run
  ends"), as long as they're observable.
- **For a bug,** the first criterion is its own symptom gone: the steps to reproduce
  now give the Expected result. Then the nearby cases the same cause could break.

## Before you file
- The title alone tells a stranger what's wrong, or who gains what.
- A non-technical reader understands the Summary.
- A bug has Expected and Actual, and steps or the reason there are none.
- A cause is marked "Suspected" unless it's proven.
- Every acceptance criterion can be checked yes or no.
- Evidence and the spec are linked, not pasted at length.
- Match the tracker's own template when it has one: put its fields in this order.

## Rewriting existing issues
Keep the id, rewrite the title and body to this shape, and keep the acceptance
criteria's meaning (don't drop or reorder checked ones). Once work has started, add
scope changes as a dated note instead of silently changing what Done means.

## In the tracker
- **Backlog.md:** title as the `backlog task create` argument, `--type bug|feature|task`
  (`spike` for a decision),
  the body in `-d` with real newlines (`$'…'`), one `--ac` per criterion. The task file
  already uses `##` for its own sections, so use `###` for Summary, Steps to reproduce
  and Technical details there.
- **GitHub:** the issue type or a label instead of a title prefix; `##` headings.
- **Linear, Jira:** the same headings in the description; criteria as a checklist.
