---
name: no-comments
description: Audit comments in a diff and fix the code that made the unnecessary ones seem needed.
disable-model-invocation: true
---

# No comments

Use the requested files or diff. Otherwise review changes since the merge
base with the target branch (default `main`), including local edits.

1. Give a fresh read-only scout the scope and
   [comment review brief](references/comment-sicko.md). Use the project's
   subagent policy for the model and effort.
2. Verify each candidate against the surrounding code and applicable rules.
   Keep required comments. Trace the symbol or its history when the reason
   for a constraint is unclear. Leave unresolved cases for the user.
3. Remove confirmed clutter yourself. When a comment explains surprising
   code we control, fix the cause in scope. For related changes, choose one
   design before editing. Report any work that falls outside the scope.
4. Before replacing a constraint with a type, check, or lint, get approval
   unless already authorized. Keep the constraint until its replacement
   works. Run the affected checks after editing.

Report removals, code fixes, and any unresolved constraints.
