# Project workflow

## Parallel story work

Stories are built in parallel, one top-level T3 thread per story, each in its own git
worktree on a `task/<slug>` branch (the software-factory plugin: `factory` starts it, `product-manager` writes stories,
`engineering-manager` launches threads, `engineer` builds one story). Never use subagents or
`delegate_task` for story work. Each merge into `main` should leave something the user
can click in the running dev app (here: http://localhost:8000).

Landing: merge

(`merge`: Engineers merge their own stories. `review`: they stop in Review and a person
says "land TASK-12" on the factory floor. `pull requests`: each opens a PR for a person to
merge. Change it with "landing: review" on the factory floor.)

## Set up a fresh worktree

```sh
composer install && npm install
cp .env.example .env && php artisan key:generate
touch database/database.sqlite && php artisan migrate
```

Never commit `.env` or `database/database.sqlite`.

## Backlog

The backlog lives in Backlog.md tasks (`backlog/tasks/`, one user story per task); PRD.md is
the spec. Read `backlog/docs/How-to-work-this-backlog.md` before picking up work.

- See what's next: `backlog task list -s "To Do" --plain`; read a story: `backlog task <id> --plain`.
- Starting a story: `backlog task edit <id> -s "In Progress"`. Finishing: check every
  acceptance criterion (`--check-ac <n>`) and set `-s Review` in the same branch as the code.
  It becomes `Done` when the branch merges into main.
- Add new stories as tasks (`backlog task create ...`), never as a markdown checklist.

## After merging (or pulling) into any branch

Other branches add Composer/npm packages and database migrations. After every merge,
bring the checkout up to date before running the app, tests, or seeders:

```sh
composer sync   # composer install, npm install, php artisan migrate, npm run build
```

- The `.githooks/post-merge` hook does this automatically, running only the steps the
  merge needs. Enable it once per clone: `git config core.hooksPath .githooks`
  (worktrees share this setting).
- Commit `composer.lock` and `package-lock.json` together with the `composer.json` /
  `package.json` change that caused them, so merges carry the exact versions.
- **Never edit a migration that has been merged to `main`**; add a new migration
  instead. Otherwise other checkouts won't pick up the change.
- If `migrate` fails on a local dev database (e.g. a migration was edited before
  merge), reset it: `php artisan migrate:fresh --seed` (this wipes local data).
- Tests use their own database; passing tests do not mean the local dev database
  is migrated. Run `composer sync` before handing back.

## Docs

User docs live in `docs/` (Mintlify, `docs/docs.json`). Preview them with
`cd docs && npx mint@latest dev`; check them with `npx mint@latest validate` and
`npx mint@latest broken-links`.

- Every story that changes something users can see updates its docs page in the same
  branch, with light and dark screenshots retaken from the real app (the `phishy-docs`
  skill). A new screen gets a new page and a navigation entry.
- Screenshots come from browser tests loaded with a scenario, never mock-ups:
  `php artisan test --group=docs-screenshots` (the docs setup story adds this group).
