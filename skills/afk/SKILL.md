---
name: afk
description: Pause and resume busy T3 chats from a separate chat while you are away from your Mac.
disable-model-invocation: true
---

On `$afk`, page through `t3_thread_list` with `allProjects: true`. Track local top-level chats running now, limited to those named if specified. Exclude yourself, moved and read-only chats.

Every 30 seconds, refresh chat status and sample the Mac. Use the one-minute load and second CPU reading. Use memory pressure, never a free RAM target.

```sh
sysctl hw.logicalcpu vm.loadavg kern.memorystatus_vm_pressure_level
top -l 2 -s 1 -n 0 | rg 'CPU usage'
```

Act once per two consecutive matching samples. Reset counts after acting or missing a reading. Stop after three consecutive invalid samples.

- **Pause one** for memory warning (2) or load above 1.2 times the CPU count with under 5% idle. Critical memory pressure (4) warrants immediate action.
- **Resume one** with normal memory pressure (1) and either load at or below the CPU count or at least 10% idle.

Before each `t3_thread_send`, check `t3_thread_read` activity. Use the chat's language and a unique tag per request pair. Stop tracking chats that need user input, receive user instructions or become inaccessible. Expect `steered` with the requested `runId` on pause and `started` on resume. Report any other or unknown outcome and retire that chat.

1. Pick the largest identifiable local contributor still running. Use `mode: "steer"` once per run. "Only pause in the current turn for <latest instruction excerpt>, with no newer instructions. Pause at a safe point. If unfinished, end with AFK_PAUSED <tag> and the next step." Never kill processes or interrupt runs.
2. Close each request when its run ends. Queue only the requested run ID with a final assistant confirmation of `AFK_PAUSED <tag>`. Keep it queued while background jobs finish. Drop stale entries on every refresh if the run changes or a new message arrives.
3. Resume the oldest eligible chat with `mode: "auto"`. "Resume only if your last reply ends with AFK_PAUSED <tag> and its next step, with no intervening instructions. Otherwise ignore." Require the same completed run, no later messages and no pending work. Dequeue on delivery.

Stay in this turn until the user stops you or no active work, requests or queued chats remain. Report unresolved pauses and failures with T3 links.
