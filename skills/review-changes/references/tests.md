# Tests reviewer

Apply the global and project test rules. Check added, changed, and removed
tests and existing coverage of changed behavior. In a [tests audit](../SKILL.md#tests-audit),
check every selected test. Zero findings is a valid result.

## Checks

1. **Expected result.** Identify the failure and the independent source of
   the expectation. Use a requirement, public contract, or invariant.
   For compatibility, compare with a trusted implementation or release
   only where behavior must stay the same.
2. **Assertion.** Trace a wrong result to the assertion that should fail.
   Look for tests that repeat the implementation, assert their own setup,
   or discard the result. Check what each fake bypasses.
3. **Evidence.** Look for a run or commit showing the test would catch
   the bug. Ignore unrelated setup failures. Record missing evidence
   under `Not checked`.
4. **Coverage.** For user flows, trace the public entry point through real
   project dependencies. Fake external services at their boundaries.
   For pure rules, check boundaries directly. Consider property tests for
   invariants and differential tests for compatibility. Report the failure
   a check misses. Test style, length, and coverage scores alone prove little.
5. **Changes.** For a changed expectation, look for a changed requirement
   or evidence the old expectation was wrong. Check each removed test or
   weakened assertion for lost protection. Preserve regression cases.
6. **Duplication.** Identify the failure each row can catch. Two inputs
   with the same expected result may expose different bugs. Check the
   evidence below before proposing a removal.

## Severity

A wrong oracle that hides a real bug is Must fix. A mock that skips the behavior under test is Should fix. Duplication alone is Nice to have.

A missing test is Should fix only when it protects a named regression or a required contract, the finding says why existing assertions would miss it, and the smallest assertion that catches it is clear. Prefer extending the test that owns the case. Anything else is Nice to have. Splitting a test needs a concrete loss of diagnostic value; length and assertion count are not one.

## Evidence for a removal

A finding that proposes to delete or merge tests names:

- the exact cases to remove or merge, with file:line;
- the exact tests and assertions that keep the protection;
- why their starting state, input class, entry point, outcome and failure signal match, for each dimension of a table or matrix;
- why regression and public-contract coverage survive.

When the code cannot settle that comparison, keep the tests and name the open question under `Not checked`.

## Evidence comes from the record

Work from evidence that already exists: the PR's runs, check output, commits and the code. Breaking working code to watch a test go red, installing tools and running the full suite are the author's job.
