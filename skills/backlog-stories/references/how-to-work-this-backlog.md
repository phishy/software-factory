[SPEC.md](../../SPEC.md) is the spec. The backlog is the Backlog.md tasks in `backlog/tasks/`: **one task = one user story**. List them with `backlog task list --plain`, read one with `backlog task <id> --plain`, or open the board with `backlog browser`.

Labels: `core` = the minimum app everything else builds on (priority high), `backlog` = feature stories, plus `phase-N` matching the spec section. Each task's description names its spec §.

## Rules (read first)

- **One task = one story = one branch.** Each story is a *vertical slice*: when it is done, a user can actually do the thing in the running app (schema + logic + UI/API + tests), and the app still works end to end. Don't split a story into "migrations now, UI later".
- **Take the lowest-numbered `To Do` task whose dependencies are all `Done`**, unless the user asks for something specific. Core tasks come before everything else, because nearly every later story builds on them.
- **Build only what the story needs.** Don't add tables, columns, services, settings or hooks for later stories "while you're there". Later stories will add their own.
- **The acceptance criteria are the contract.** They describe behaviour, not code. Turn them into feature tests. How you get there (class names, column names, component structure) is your call. Names in the spec's data sections are suggestions, not requirements; follow existing code conventions first.
- **Read the spec section for details** (edge cases, limits, wording). If the spec and a story disagree, the spec wins; if the spec is ambiguous, pick the simplest reasonable behaviour, note it in the task's notes, and move on. Don't stop to build configurability nobody asked for.
- **Cross-references** in the spec ("also shown in §x") only apply once that other feature exists. If it doesn't yet, skip that part; the later story wires it up.

## Status

- Starting: `backlog task edit <id> -s "In Progress"` and note the branch (`--append-notes "Branch: task/<slug>"`).
- Move it to `Review` when every acceptance criterion holds (check them with `--check-ac`), tests pass, and the work is committed on its branch.
- It becomes `Done` only once the branch is on main: set in the merge (by the Engineer with `Landing: merge`, by the factory floor's **Land** with `Landing: review`), or by the Engineering Manager after a PR merges. A dependency counts as met only when its task is Done on main.
- If you stop partway, set it back to `To Do` and add a short *Built so far:* note (`--append-notes`).
- New stories go in as new tasks (`backlog task create "<Who> can …" --type feature -d "### Summary …" --ac "…" -l backlog,phase-N --dep task-…`), never into a markdown checklist. Bugs are titled by their symptom (`--type bug`). Titles, descriptions and criteria follow the `phishy-issues` skill: a plain-language Summary with its labelled lines (Who, Why, Where; for a bug Who, When, Severity, Expected, Actual), then Technical details; criteria in the present tense.
