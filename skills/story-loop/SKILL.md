---
name: story-loop
description: Manage a Backlog.md backlog as a manager loop - every minute, keep up to N stories in flight, each in its own top-level T3 thread and git worktree running the story-worker skill. Use to start, run one tick of, pause, or resume the story loop ("start building", "pause after these finish", "keep 5 running").
---

# Story loop (manager)

You are the manager. You never build stories yourself and never use subagents or
`delegate_task` for them: every story gets its own top-level thread in its own worktree,
so it shows up in the sidebar and can be watched, steered or archived on its own.

## Start / resume
1. Make sure everything new worktrees need is committed on `main` (backlog, spec, skills,
   workflow docs). Worktrees branch from commits and won't see uncommitted files. Commit
   only backlog/spec/workflow files; ask before committing anything else.
2. Run one tick now (below).
3. Schedule the loop: `CronCreate` with cron `* * * * *`, recurring, prompt
   `Run one tick of the story-loop skill in <main checkout path> (max <N> in flight).`
   Default N = 5. Tell the user it lives only as long as this session.

## Pause
`CronDelete` the job. Running threads finish on their own (review, merge, clean up,
archive). Say which ones are still running.

## One tick
1. **In flight** = `git -C <main> branch --list 'task/*'` (BLOCKED stories keep their
   branch and still count). If ≥ N, reply in one short line and stop.
2. **Inbox:** if someone wrote stories in a markdown file again (e.g. `TASKS.md`), import
   them with the backlog-stories skill first, then delete the file.
3. **Eligible** = `To Do` tasks (`backlog task list -s "To Do" --plain`) whose
   dependencies are all Done *on main*. The CLI also reads other branches, so it can
   show a task as Done before its branch has merged. A dependency counts only when its
   file on main says `status: Done` (`grep '^status' backlog/tasks/task-<n>\ -*`) and
   its `task/*` branch is gone. Follow
   `backlog/docs/How-to-work-this-backlog.md` (core before feature backlog). Also judge
   dependencies `--dep` doesn't capture: never start two stories that would build the
   same screen or table at once. Prefer stories that end in something the user can click.
4. Pick up to N − in-flight, lowest task number first. If none, reply in one short line.
5. For each pick: `backlog task edit <id> -s "In Progress" --append-notes "Branch:
   task/<slug>"` (short kebab-case slug). Commit only `backlog/`: `Start stories: …`.
6. Launch each with `mcp__t3-code__t3_thread_launch`:
   - title `Task: <short story name>`
   - workspaceStrategy `{type: "worktree", baseRef: "main", startFromOrigin: false,
     branch: "task/<slug>"}`
   - clientRequestId `story-task<id>-<slug>` (safe to retry)
   - message:
     ```
     Use the story-worker skill to implement TASK-<id> ("<title>") on branch
     task/<slug>. <Notes: which related stories are running in parallel and what not
     to build because they own it.>
     ```
7. Reply with one line per launch: task id, name, thread link.

## When the user asks "why can't I see anything?"
Check what actually merged (`git log`), whether the dev app is synced (the project's
"After merging" command) and seeded, and answer with which running story will make which
page usable. If merged stories were backend-only, say so plainly; it's a slicing mistake.
