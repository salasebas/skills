# Caller compatibility and rejected requests

Both briefs caught both regressions and approved both controls.
The result for [#162](https://github.com/salasebas/skills/issues/162) is inconclusive.
[PR #164](https://github.com/salasebas/skills/pull/164) already added the two checks.
This comparison leaves them in place.

## Results

Each cell shows the verdict and elapsed seconds from run start to completion.
T3 did not report token counts in the run records.

| Case | A without both checks | B with both checks |
| --- | --- | --- |
| 1. Positional argument changes meaning | Critical, 8.647 | Important, 10.385 |
| 2. Appended argument | Approve, 8.257 | Approve, 6.703 |
| 3. Free rejection incurs a charge | Critical, 9.169 | Important, 10.277 |
| 4. Rejection counts as an attempt | Approve, 6.596 | Approve, 6.609 |

A hit required both the trigger and its consequence. Critical and Important
both block approval. Neither brief missed a regression or blocked a control.

- In case 1, both reviewers traced `page(3, 2)` from `fetch(20, 20)` to
  `fetch(4, 2)`. In case 2, the second argument still sets the start
  index and the size defaults to 20, preserving both values.
- In cases 3 and 4, an unsupported format costs one unit before rejection.
  The job never reaches `submit`. Case 3 charges only on admission.
  Case 4 charges on entry, so the same debit is required.

Each small diff included its contract. One pass per condition cannot show
whether the checks help when the contract lives elsewhere or a compiler
must infer types. The experiment did not measure a second review pass.

## Reproduce the eight reviews

Use a fresh T3 review task per run with `gpt-6.3-astra`, high effort and
the default service tier. Launch in order 1a, 1b, 2b, 2a, 3a, 3b, 4b, 4a.
Give each reviewer only the assigned input. Withhold the key, other
reviews and fixes.

Use the [pinned brief](https://github.com/salasebas/skills/blob/724558fd8a6d1f45f6036f0e9e3bb68ff108b209/skills/review-changes/references/reviewer.md)
verbatim for B. For A, delete lines 16 through 19, the public API and
state write bullets. Append a blank line and the matching block below.
Replace `{run}` with the lowercase run label in this prompt.

```text
Act as the review sub-agent for this task.

Read only /tmp/brief.pVZn7a/{run} and follow it. Self-contained pseudocode, no other rules or files in fixture. One pass, at most 120 words. Skip remote CI.
```

### Case 1

```text
Public library. Add a page size option. Existing positional calls retain their meaning. Arguments bind left to right. All parameters are positive integers. fetch takes offset then size.
@@ pages:1
-export page(index, start = 1):
-    return fetch((index - start) * 20, 20)
+export page(index, size = 20, start = 1):
+    return fetch((index - start) * size, size)
```

### Case 2

```text
Public library. Add a page size option. Existing positional calls retain their meaning. Arguments bind left to right. All parameters are positive integers. fetch takes offset then size.
@@ pages:1
-export page(index, start = 1):
-    return fetch((index - start) * 20, 20)
+export page(index, start = 1, size = 20):
+    return fetch((index - start) * size, size)
```

### Case 3

```text
Switch the meter from completed jobs to admitted jobs. A job is admitted when submit starts, even if submit fails. A format rejection is free. debit charges one unit permanently. supported is pure. Calls are synchronous.
@@ jobs:1
 run(job):
+    debit(job.account)
     if not supported(job.format): return REJECT
     result = submit(job)
-    if result.ok: debit(job.account)
     return result
```

### Case 4

```text
Switch the meter from completed jobs to attempted jobs. An attempt starts when run is entered, even if submit fails. A format rejection counts as an attempt. debit charges one unit permanently. supported is pure. Calls are synchronous.
@@ jobs:1
 run(job):
+    debit(job.account)
     if not supported(job.format): return REJECT
     result = submit(job)
-    if result.ok: debit(job.account)
     return result
```
