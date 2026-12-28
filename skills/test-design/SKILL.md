---
name: test-design
description: Use when writing, changing, removing, or reviewing tests or assessing coverage.
---

# Test design

Before adding coverage, name the failure, the gap and the requirement, contract or invariant that independently determines the expected result. Show how the assertion catches the failure. Extend the existing test when possible.

- Test each business rule where it lives. Other entry points cover their own responsibilities.
- Exercise user flows end to end through public entry points with real dependencies. Fake only external services at their boundaries.
- Test pure rules at boundaries. Use property tests for invariants across inputs. Compare against a trusted implementation or release only for required compatibility.
- Each table row must catch a distinct failure, even when expected results match.

Fix the code unless evidence shows the expectation was wrong or requirements changed. Keep regression tests. Before merging or deleting tests or weakening or dropping assertions, identify the surviving assertion for each failure.
