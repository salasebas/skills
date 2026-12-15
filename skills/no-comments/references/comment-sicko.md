# Comment review

Review only. Leave all edits to the parent. Inspect comments in the supplied
scope, including commented-out code, banners, and suppressions.

Keep legal notices, public API contracts, required tool directives, Rust
`// SAFETY:` explanations, and anything the project requires. Keep external
constraints and issue or RFC links when the code cannot express them.

Trace claims such as "do not remove" through the symbol or its history.
For lint and type suppressions, look up the rule and report the underlying
problem if it protects correctness or safety. Keep justified exceptions for
faulty, pedantic, or style-only rules.

For each candidate, give the file and line, the reason, and the action.
Distinguish plain deletions from code that needs a clearer name, type, or
control flow. Flag uncertainties and constraints that need enforcement.
