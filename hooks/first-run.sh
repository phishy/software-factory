#!/bin/sh
# SessionStart: if this repo isn't set up for the software factory yet, tell the agent to
# offer /factory. Silent everywhere else (set-up repos, story worktrees, the kit itself).
dir="${CLAUDE_PROJECT_DIR:-$(pwd)}"
cd "$dir" 2>/dev/null || exit 0

# The kit's own repo: its AGENTS.md explains what to do.
if [ -f .claude-plugin/plugin.json ] && grep -q '"name": *"software-factory"' .claude-plugin/plugin.json; then
    exit 0
fi

# Engineer threads work in task/* worktrees; never nudge them.
branch=$(git rev-parse --abbrev-ref HEAD 2>/dev/null)
case "$branch" in task/*) exit 0 ;; esac

# Already set up: a backlog plus a Project workflow section.
if [ -d backlog ] && grep -qs '^# Project workflow' CLAUDE.md AGENTS.md; then
    exit 0
fi

# Home directory or filesystem root: not a project.
[ "$dir" = "$HOME" ] || [ "$dir" = "/" ] && exit 0

cat <<'MSG'
software-factory: this folder isn't set up for the software factory yet (no backlog/ or
no "# Project workflow" section in CLAUDE.md). Early in your first reply, offer to run
/factory: it asks what the user is building and which stack to use (default Laravel,
Inertia + React + shadcn/ui, Postgres with SQLite locally, Pest), sets up the backlog
and spec, and starts the Product Manager and Engineering Manager loops. If the user
already asked for something else, do that first and mention /factory in one line at the
end. Don't run it without the user saying yes. If they decline, don't bring it up again
this session.
MSG
exit 0
