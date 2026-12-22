---
name: phishy-testing
description: 'Practical testing: unit and feature tests for every change, and browser (e2e) tests only for a short list of critical flows. Use when writing, changing or reviewing tests, deciding which level to test at, fixing a bug (it gets a test), or when a change might seem to need a browser test.'
---

# Testing

Every change gets tests that would catch it breaking, and no more. Most tests are **feature tests**. **Browser tests are kept for critical flows.**

## First, look

Before writing tests, read the project's instructions (AGENTS.md, CLAUDE.md, contributor docs) for:

- **its critical-flow list**;
- **how to run each kind of test**;
- **test tagging** (for example spec IDs);
- **traps**, such as a shared browser server or a database that must not be reset.

Then copy the nearest existing test for setup and fakes.

## Pick the level

| Level       | Use for                                                                                                                                                 |
| ----------- | ------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Feature     | The default. A request in and a response out: permissions, what's saved, jobs, the props or JSON a page gets, what's sent to an outside service (faked) |
| Unit        | Pure logic with many cases: parsers, translators, calculations, scripts run directly                                                                    |
| Browser     | Only the critical flows, or UI behavior that can't be checked without a browser (drag and drop, keyboard, live updates)                                 |
| Integration | What only the real dependency can prove, run on demand                                                                                                  |

Before writing a browser test, ask whether a feature test on the props and the request would catch the same bug. It usually would, and it runs 50 times faster.

## What to test

- **What the spec promises,** usually one or two tests per acceptance criterion. Tag them the way the project does.
- **The failures people actually hit:** wrong permission, the dependency down or erroring, invalid input. Skip failures that can't happen.
- **Every bug fix** gets a test that failed before the fix.
- **Not:**
    - framework behavior;
    - every permutation;
    - private methods;
    - snapshot dumps;
    - copy, styling or layout-only changes;
    - something a feature test already proves, tested again in a browser.
- **Fake outside services**, and prefer the project's existing fakes and helpers. Never call real services from the suite.
- **Data:** use factories in feature tests. Browser tests load a scenario (`phishy-scenarios`).

## Critical flows

A flow is critical if, when it breaks, users can't get work done or the business loses money or trust: signing in, the core thing the product does, paying, inviting, publishing or deploying. The project keeps its own list. If it has none, propose one (10–15 flows) for the owner to edit rather than inventing coverage.

A browser test for a critical flow:

- **Is one test per flow,** walking the main path. Edge cases go in feature tests.
- **Starts from a scenario.**
- **Uses stable selectors** (`data-test` attributes, added to the component). Use text only when the label is the point.
- **Fails on JavaScript errors.**

Tests that exist to take docs pictures (`phishy-docs`) aren't critical flows. Keep them out of the normal run.

## Running

- **While working,** run the narrowest set: one file, or one filter. Build the front end first for browser tests.
- **Before calling it done,** run the project's full suite. Don't report done with failing tests.
- **Browser runs:** check whether parallel runs collide (a shared server or port, a shared database file). If they do, run one at a time.
- **Format** with the project's formatter.
