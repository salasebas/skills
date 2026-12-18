---
name: implement-spec
description: "Implement the result of /to-spec and /to-tickets in code."
disable-model-invocation: true
---

You have been provided a spec. This spec should have tickets associated with it, describing how to implement the spec.

The issue tracker should have been provided to you. If not, tell the user to run `/setup-matt-pocock-skills`.

The goal is the entire spec implemented on a single **integration branch**, with every ticket resolved the way the issue tracker closes work.

The tickets are not a list of steps. They are a **task graph** with blocking relationships between them. This means there is always a **frontier** of tickets which are ready to be grabbed.

Delegate all hands-on work, including debugging, to subagents, each started with a fresh context window.

Communication to and from subagents should be sparse. Communicate primarily through **context pointers**: to the spec, tickets, research notes, and previous commits. Don't duplicate information already available via pointers.

**Implementer subagents** should be run in the background where possible for maximum concurrency.

## Steps

1. Read the spec and tickets to understand the task graph.

   If the user requests test-first work, use `tdd` to confirm any outstanding test boundaries before delegation. Pass the agreed interfaces with each relevant ticket.

2. (optional) Use an **exploration subagent** to conduct any exploration required by the tickets - relevant codebase files or external documentation. Ensure the exploration subagent can save files - it should save its markdown notes in a directory outside the repo, accessible by all future subagents. This lets **implementer subagents** focus on implementation rather than exploration.

3. Create the integration branch and record its starting commit. If the issue tracker closes work through PRs, or the user asks for one, open a draft PR after the first merge in step 5 (a branch with no commits ahead of main can't open one), marked as closing the spec and tickets.

4. Use a fresh **implementer subagent** for each independent ticket or group of coupled tickets, each in its own worktree on its own branch. Each implementer subagent:
   - confirms its worktree is based on the integration branch before starting, and resets onto it if not;
   - uses `tdd` for the public interfaces the user agreed to test and otherwise follows the project and global test rules;
   - merges the integration branch tip into its own branch before reporting done

5. Once an **implementer subagent** completes, merge its work to the integration branch with a **merger subagent**.

6. If this changes the **frontier** of available tickets, kick off more **implementer subagents** to work on the new tickets. Keep tickets that share state or interfaces with one owner.

7. Run `spec-review` on the integration branch from its starting commit against the spec and tickets. Verify the findings. If fixes are needed, use one fresh **implementer subagent**, merge the fixes, and rerun affected checks.

8. If a draft PR exists, update its body, keep the closing references, and mark it ready for review. Otherwise, resolve each ticket through the tracker and report the integration branch. Post review reports only on request.

9. Clean up all **implementer subagent** worktrees.
