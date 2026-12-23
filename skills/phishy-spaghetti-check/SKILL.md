---
name: phishy-spaghetti-check
description: "Step back from the latest change and ask whether it's one more patch on a behavior that no longer lives in one place. Finds every place that decides the behavior and its history, then gives a verdict with evidence and, if needed, where the rule should live. Use for 'is this spaghetti', 'are we patching patches', 'where does this actually live', 'step back', or after the third fix to the same thing."
---

# Spaghetti check

A change can look fine in its own diff and still be the latest layer on a behavior that's spread across the codebase, with nothing that owns it. Don't review the diff. Review the behavior it belongs to.

## Steps

1. **Name the behavior.**
    - Read what changed recently (this session's edits, `git diff`, `git log -p -n 10`).
    - Write one sentence for what a user would notice, for example "who sees the upgrade banner", not "added an `isTrial` check".
    - If the changes touch several behaviors, check each one.

2. **Find every place that decides it.**
    - Search beyond the obvious file: the names, flags and enums it reads, the text it shows, API fields, columns, config, and the tests that pin it down.
    - Read the code, not just the search hits. Copies that were rewritten don't share a name.
    - Write down each `file:line` that makes part of the decision.

3. **Dig up the history.**
    - `git log --oneline -L <start>,<end>:<file>` or `git log -S '<term>' --oneline`.
    - Look for fixes on top of fixes to the same lines ("fix", "edge case", "also", "revert").
    - Check whether later fixes reached every copy.
    - If there's no git history, say so and judge from the code.

4. **Look for the symptoms.** Count what's there; don't guess.
    - **Scattered:** the same rule is decided in more than one place.
    - **Drifted:** those copies now disagree for some input. Find that input.
    - **Piled up:** one function has gained special cases, one commit at a time.
    - **Patch chains:** the same lines were changed again and again for the same behavior.
    - **Overrides:** later code corrects what earlier code decided, instead of changing it.
    - **No owner:** there's no one function, module or table you can call "the rule".

5. **Give a verdict.**
    - **Centralized:** one owner, and the change sits in it. Say so and stop.
    - **Getting tangled:** two or three places, or one place gaining special cases. Worth pulling together before the next change.
    - **Spaghetti:** no owner, drifted copies, or fixes fixing fixes.

6. **If it's tangled or worse, say where the rule should live.**
    - Name the lowest layer every caller already reaches, with its inputs and outputs.
    - Say which places become thin callers and which get deleted.
    - List the cases where the copies disagree. Pulling them together changes behavior there, so the user decides those.
    - Give the smallest first step that helps even if nothing else happens.

**Diagnose only.** Ask before changing any code.

**When nobody is there to ask** (an unattended story thread, a loop):
- You may move the rule into its one place as part of the current work, but only where every copy agrees, so behavior doesn't change.
- Where copies disagree, keep today's behavior for each caller and add a `Follow-ups:` note to the task: the input, what each copy does, and which you'd pick. A person or the Product Manager makes that call as a story.
- If the move is too big for the current work, make the minimal patch and put the verdict in the `Follow-ups:` note.

## Report

- **Behavior:** the one sentence.
- **Where it lives:** each `file:line`, grouped by layer.
- **History:** how often it changed, and any patch chains, with commit hashes.
- **Symptoms:**
    - the ones found, each with evidence;
    - the ones checked and not found.
- **Drift:** an input where copies disagree, or "none found".
- **Verdict:** one line.
- **If not centralized:**
    - where the rule should live and what moves there;
    - what behavior would change;
    - the first step.

Cite real code and real commits only. A search that finds nothing is an answer, so report it.
