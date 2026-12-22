---
name: phishy-scenarios
description: 'Named scenarios: realistic, deterministic states of an app, loadable on a dev login and shared by local development, browser tests, docs screenshots and marketing videos. Use when a feature with a screen needs data to show, when adding or extending a scenario or fixture, when setting up data for a browser test, screenshot or video, or when a project has no scenario system yet.'
---

# Scenarios

A scenario is a named, realistic state of the app, such as "a project mid-way through a task" or "a month of usage", built on the dev login. One set of scenarios serves every place a screen has to look real:

- **local development**, so the app isn't empty when you click around;
- **browser tests**, instead of each test building its own data;
- **docs screenshots**;
- **marketing videos**.

Every feature with a screen gets a scenario, or extends one.

## First, look

Check what the project already has before writing anything:

- **Project instructions:** read AGENTS.md / CLAUDE.md and the contributor docs for the scenarios folder, the load command and the dev login.
- **An existing scenario system** (search for "scenario", "fixture", "seeder" and the dev user's email):
    - copy its nearest example;
    - extend that, never a second system.
- **No scenario system yet:** add a small one as below.

## Rules

- **Named, and found by a name.**
    - Each scenario has a short name for the load command and a key thing it builds (usually one record, such as a project with a fixed name).
    - Loading checks for that key thing first, so loading twice changes nothing.
- **Deterministic.**
    - Make times relative to now.
    - Use no random values, fakers or fresh IDs in anything the screen shows.
    - That way pictures and videos only change when the app does.
- **Realistic but invented.**
    - Use believable names, text and history, written in a user's voice.
    - Use `example.com` domains and made-up people and companies, never real brands or personal data.
- **Show an interesting state.** Choose mid-use: something failed, something waiting for review, real history. Avoid empty or just-created.
- **Database rows only.** Anything an outside system would return (an API, a container, a file store) is faked in the test that needs it, not stored in the scenario.
- **Extend before adding.** If the feature is one more thing an existing scenario's record would have, add it there.
- **Dev and test only.**
    - Loading refuses to run in production.
    - Adding to a local database never wipes it. Never reset a developer's database without asking.

## Starting a system (Laravel example)

Adapt the same pieces on other stacks:

- **A base class** with `name()`, `description()`, a key such as `projectName()`, `build(User $dev)`, and `load()` that returns the existing record or builds it.
- **A registry** (`Scenario::all()`) and `find($name)`.
- **An artisan command**, `scenario:load {names?*} --list`, limited to `local` and `testing`. The local seeder also loads every scenario.
- **One test** that every scenario loads, loads only once, and is found again.
- **A contributor docs page** with a table: name, what it builds, what it shows.

## Using one

```php
$this->seed(DatabaseSeeder::class);                  // in tests, seed only the users
$dev = User::where('email', 'dev@example.com')->sole();
$project = (new TaskBoard)->load($dev);
```

After adding a scenario, list it everywhere the project lists them (the registry, the docs table, the spec if there is one) and run the scenarios test.
