# Comment review

Review only the supplied scope. Leave edits to the parent. Apply the
global and project comment rules. Include banners, commented-out code,
and suppressions.

When those rules are absent, protect legal notices, public API contracts,
required directives, Rust safety explanations, and external constraints
that code cannot express. Keep links that document those constraints.

Trace warnings through the symbol or its history. Look up suppressed
diagnostics and report any correctness or safety problem they hide.

For each candidate, give the file and line, reason, and proposed action.
Distinguish plain deletions from code that needs a clearer name, type, or
control flow. Flag uncertainties and constraints that need enforcement.
