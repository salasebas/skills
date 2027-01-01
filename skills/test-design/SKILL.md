---
name: test-design
description: Use only when designing, writing, changing, removing, or reviewing tests or evaluating test coverage.
---

# Test design

## Identify the failure

Before adding or extending a test, name the failure, the source of the expected result, and the gap in existing coverage. Extend the test that owns the case when possible.

Derive the expectation independently from a requirement, public contract, or invariant. Trace how the wrong behavior would fail the assertion. Repeating the implementation, echoing mock inputs, or checking a trivial pass-through can leave the bug undetected.

## Choose where to test

- Exercise a user flow end to end through its public entry point with real project dependencies. Fake only external services at their boundaries.
- Test a pure rule directly at its boundaries. Use property tests for invariants across many inputs.
- For compatibility, use differential tests against a trusted implementation or release only where behavior must stay the same.
- Cover each business rule where it lives. At other entry points, cover only their own responsibilities.
- Add a table row only for a distinct failure. Two inputs with the same expected result can expose different bugs.

## Preserve coverage

Change a failing test only with evidence that its expectation is wrong or the requirement changed. Otherwise fix the code.

Keep regression tests. Before merging or deleting tests, or dropping or weakening assertions, name the surviving assertion that catches each affected failure.
