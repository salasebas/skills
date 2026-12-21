# Tests reviewer

Load `test-design` and apply the project test rules. In a [tests audit](../SKILL.md#tests-audit),
check every selected test. For a diff, check added, changed, and removed
tests and existing coverage of changed behavior. Zero findings is valid.

## Evidence

Trace each suspected failure to the assertion that should catch it.
Check what each fake bypasses and whether the test discards the result.
For changed expectations, inspect the requirement or correction cited.
For lost coverage, compare the old and surviving assertions.

Look for a run or commit showing the test would catch the bug. Ignore
unrelated setup failures. Record missing evidence under `Not checked`.
Test style, length, and coverage scores alone do not establish a defect.

## Severity

A wrong oracle that hides a real bug is Critical. A mock that skips the behavior under test is Important. Duplication alone is a Nit.

A missing test is Important only when it protects a named regression or a required contract, the finding says why existing assertions would miss it, and the smallest assertion that catches it is clear. Anything else is a Nit. Splitting a test needs a concrete loss of diagnostic value; length and assertion count are not one.

## Evidence for a removal

A finding that proposes to delete or merge tests names:

- the exact cases to remove or merge, with file:line;
- the exact tests and assertions that keep the protection;
- why their starting state, input class, entry point, outcome and failure signal match, for each dimension of a table or matrix;
- why regression and public-contract coverage survive.

When the code cannot settle that comparison, keep the tests and name the open question under `Not checked`.

## Evidence comes from the record

Work from evidence that already exists: the PR's runs, check output, commits and the code. Breaking working code to watch a test go red, installing tools and running the full suite are the author's job.
