# Claude Code and Codex

The factory runs in T3 Code with either agent. T3's tools (`t3_thread_launch`,
`t3_thread_update`, `t3_thread_organize`, `schedule_task`) are the same in both; a few
agent tools differ.

| Need | Claude Code | Codex |
|---|---|---|
| Install the plugin | `/plugin marketplace add phishy/software-factory`, then `/plugin install software-factory@software-factory` | `codex plugin marketplace add phishy/software-factory`, then `codex plugin add software-factory@software-factory` (or `/plugins` in a session) |
| Run a skill | `/factory` | `$factory` (or just say "start the factory") |
| Recurring loop | `CronCreate` (session-only, expires after 30 days) | `mcp__t3-code__schedule_task`, `{type: "interval", everyMs}`, `bindToCurrentThread: true` |
| List / stop a loop | `CronList` / `CronDelete` | `mcp__t3-code__list_scheduled_tasks` / `mcp__t3-code__delete_scheduled_task` |
| Pause a loop without deleting it | delete it; resume recreates it | `schedule_task` with `scheduledTaskId` and `enabled: false` |
| Multiple-choice question | `AskUserQuestion` | one chat message listing the options, default first |
| Code review | the `code-review` skill | `codex review --base main` |
| First-run hook (offers the factory) | runs on session start | skipped by the CLI; desktop runs it after the user trusts it |

Either agent can be the factory floor, and Engineers can run on either: `t3_thread_launch`
inherits the floor's agent unless you pass `modelSelection`.
