---
name: phishy-security-sweep
description: "A security sweep of a whole app or one area, run in its own thread on the strongest model available, that maps who can reach what, reads the code at every trust boundary, proves what it can, and files each hole as a bug in the phishy-issues shape, quietly when the repo is public. Use for 'run a security sweep', 'security audit', 'find security holes', 'check <area> for vulnerabilities', before a launch, after an incident, or when the factory floor asks for a sweep."
---

# Security sweep

A sweep looks at the app the way an attacker would: who can reach which door, and what's
behind it. It ends with issues an Engineer can fix and anyone can read, not a report
nobody acts on.

## 1. Run it on the strongest model, in its own thread
Missing a hole costs more than the tokens, so a sweep never runs on a small or fast model.
- **Which model:** the strongest one from the provider the person is already using
  (the one running this session: Claude, OpenAI, Gemini or whatever else), at its
  highest reasoning effort. Stay with their provider: they chose it, pay for it, and may
  have no account anywhere else. In T3 Code, read
  `mcp__t3-code__orchestrator_capabilities`: the `inheritedProviderInstanceId` is theirs,
  and its newest top-tier model and highest effort value are the pick. Model names
  change; read the list every time instead of remembering one.
- **A project can choose instead** with a `Security sweep:` line in its Project workflow
  section (`Security sweep: <provider> <model>, effort <level>`), for a team that wants
  one model for every sweep, or a second opinion from another provider. Only use a
  provider that line names or the person asks for.
- **In T3 Code:** if you aren't already that model, launch a top-level thread for the
  sweep instead of doing it here: `mcp__t3-code__t3_thread_launch` with title `Security
  sweep: <scope>`, `modelSelection` set to that model and effort, workspaceStrategy
  `{type: "root"}` (a sweep reads; it doesn't need a worktree), and the message `Use the
  phishy-security-sweep skill on <scope>.` Reply with its link and stop.
- **Elsewhere:** if you can't pick the model, say which one you're running on and that a
  stronger one is recommended, and ask whether to go on.
- **Wide scopes:** split by area (step 2) and give each area to a subagent on the same
  model, if the harness has them. You merge, dedupe and file.

## 2. Scope and map
Scope is what the person named, or the whole app. If a previous sweep's report exists
(step 7), say what changed since its commit (`git log <commit>..`) and look there first.

Write a short map before reading code closely:
- **Assets:** secrets and keys (the app's, its customers'), sign-ins and tokens, personal
  data, money, other tenants' data, the ability to run code.
- **Actors:** an anonymous visitor, a signed-in user, a member of another team or
  tenant, an admin, and anything that runs content the app doesn't control (uploaded
  files, user code, an AI agent, a webhook sender, a browser extension).
- **Doors:** routes and API endpoints, webhooks, file uploads and downloads, background
  jobs fed by user input, CLIs, sandboxes or containers, published or preview apps,
  third-party callbacks (OAuth, payment).

Every finding is one actor reaching one asset through one door.

## 3. Check each door
For each door, ask each actor's question: can I get in, and once in, can I reach what
isn't mine? Common holes, in rough order of how often they matter:
- **Access:** a missing auth check, a check on the page but not the action, IDs a user
  can swap (another tenant's record), roles checked on the client only, admin actions
  open to members.
- **Secrets:** keys in the client bundle, logs, error pages, environment variables a
  user's code can read, build output, git history (`git log -p -S`), or responses.
- **Code and content the app runs:** injection (SQL, shell, template), unsafe
  deserialization, path traversal and symlinks out of a folder, SSRF to internal
  addresses and cloud metadata, XSS through stored content or markdown.
- **Trust in what clients send:** headers that can be faked (forwarded host, IP),
  callbacks without signature checks, redirects to any URL, CSRF on state-changing
  requests, rate limits missing on sign-in, codes and costly actions.
- **Isolation:** one tenant's workload reaching another's network, files, credentials or
  processes; tokens that outlive the run or session they were made for.
- **Configuration and dependencies:** debug mode, permissive CORS, missing security
  headers, known-vulnerable packages (`composer audit`, `npm audit`, the ecosystem's
  equivalent), default credentials.

Mark each door checked, even when it's clean: the report says what was covered.

## 4. Prove what you can, safely
- **Only locally or in a test:** a failing test, or steps against a local copy. Never
  probe production, never run destructive steps, never read real customers' data.
- **A live secret found exposed is an incident, not an issue:** stop and tell the owner
  now so they can rotate it; file the issue after.
- What you can't prove stays a finding with "found by reading the code", the exact file
  and line, and the cause marked "Suspected". Don't drop it and don't overstate it.

## 5. File the issues
Use the `phishy-issues` skill: research and duplicate search first (an open issue for the
same hole gets your evidence instead), then one bug per hole.
- **Title:** what the attacker can do, as a symptom: "Visitors to a published app can
  read its files by faking a header".
- **Summary:** the impact in plain words; **Severity:** critical for any hole that
  exposes secrets, other people's data or code execution, otherwise by the
  `phishy-issues` levels.
- **Technical details:** steps to reproduce or "found by reading the code", the actor,
  door and asset, **Reported by:** `the <date> <scope> security sweep`, Cause, Where,
  and a fix if one is clear.
- **Acceptance criteria:** the hole closed, as a check ("a request with a faked host
  header never reaches the dev server"), then the neighbouring doors the same cause
  could open.
- **Label** `security`; set priority by severity. A choice only the owner can make (a
  trade-off with a feature) is a Decision, labelled `needs-decision`.

## 6. Keep it quiet while it's open
Check where the issues will be read: `gh repo view --json visibility` for a GitHub repo,
and whether the tracker lives in it (Backlog.md files are in the repo).
- **Private repo and tracker:** file normally.
- **Public:** never open public issues, PRs or pushed branches that describe an unfixed
  hole. Ask the owner where to file: GitHub's private security advisories, a private
  tracker, or Backlog.md tasks committed locally and not pushed until the fixes land.
  Commit messages for the fixes describe the fix, not the exploit.

## 7. Report
Write `backlog/docs/security-sweep-<date>.md` (or the tracker's equivalent; private by
the same rule as step 6), at most a page:
- the scope, the model and the commit swept;
- the map (assets, actors, doors) and which doors were checked and found clean;
- the issues filed, most severe first, with ids;
- what wasn't covered and should be next.

Reply with the counts by severity, the issue ids, any incident from step 4, and where the
report is. The Engineering Manager starts the issues like any other story; if they
should jump the queue, say so and let the owner reorder them.
