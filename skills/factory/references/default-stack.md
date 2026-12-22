# Default stack

The factory recommends these when it sets up a **new** project. Edit this file to change
the defaults for everyone who uses your copy of the kit. For an existing app, the factory
detects the stack instead of asking.

| Area | Default | Other options to offer |
|---|---|---|
| Backend | **Laravel** (latest) | anything the user names |
| Frontend | **Inertia + React + TypeScript + shadcn/ui** (Laravel's React starter kit) | Inertia + Vue + shadcn-vue (Vue starter kit), Livewire + Flux (Livewire starter kit), API only |
| Database | **Postgres in production, SQLite locally and in tests** | Postgres everywhere (Docker), SQLite everywhere, MySQL |
| Tests | **Pest** | PHPUnit |
| Docs | **Mintlify in `docs/`**, with light and dark screenshots taken by browser tests (`phishy-docs`) | Docusaurus, VitePress, none |

Docs aren't one of the stack questions (a structured question holds at most four). The
factory records the default as a decision and says how to change it in its report.

## Notes the factory writes into the decisions

- **Scaffolding.** The first core story creates the app with `laravel new` and the
  matching starter kit. Run `laravel new --help` for the current non-interactive flags.
  The starter kit brings authentication, a layout, Tailwind and the component library,
  so the first merge already shows a screen. The same story replaces the kit's
  Laravel welcome page with the product's own home page (name, one-line pitch, Log in
  and Register; signed-in users are redirected to the main screen).
- **Docs.** The second core story sets up the docs site (`docs/` with `docs.json`, a
  screenshot helper and one page per screen built so far). After that, every story that
  changes something users can see updates its docs page and screenshots in the same
  branch, following `phishy-docs`. Preview locally with `npx mint@latest dev` in `docs/`.
- **Postgres in production with SQLite locally.**
  - Local setup stays zero-config: no Docker or database server needed.
  - Write portable queries through Eloquent and the query builder. Avoid
    Postgres-only or SQLite-only SQL (JSON operators, `ILIKE`, `RETURNING`
    differences, full-text search) unless the code branches on the driver.
  - CI also runs the test suite against Postgres, so differences show up before
    production does.
  - Add the Postgres CI job as part of the "Every change is checked automatically"
    story, or the first story that touches CI.
- **shadcn/ui.**
  - Components are copied into `resources/js/components/ui`, not installed as a package.
  - Add new ones with the shadcn CLI.
  - Restyle them in place rather than wrapping them.
