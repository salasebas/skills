---
name: afk
description: Coordinate active T3 chats from a separate chat while you are away from your Mac.
disable-model-invocation: true
---

Run only when the user invokes `$afk` in a dedicated coordinator chat. Keep the Mac busy while work can make progress. Never reserve a fixed amount of free RAM or cap the sum of process CPU percentages.

## Watch the Mac

Use `t3_thread_list` with `allProjects: true` in the local environment. Follow pagination. Track the running top-level chats at invocation, or just the ones the user names. Exclude yourself, subagents, moved chats and read-only chats. Keep the pause queue in this chat.

Every 30 seconds, refresh chat status and run these read-only commands. Use the one-minute load and the second CPU sample.

```sh
sysctl hw.logicalcpu vm.loadavg kern.memorystatus_vm_pressure_level
top -l 2 -s 1 -n 0 | rg 'CPU usage'
```

- **Pause one** if memory pressure is critical (4), or after two consecutive warnings (2). Also pause one if load exceeds 1.2 times the logical CPU count with under 5% idle for two consecutive samples.
- **Resume one** after two consecutive samples with normal memory pressure (1) and either load at or below the CPU count or at least 10% idle.
- Otherwise wait. Reset the counts after each action. A chat finishing is a reason to check capacity again. If a reading fails or has an unknown value, reset the counts. After three failed checks, stop and report the missing signal.

## Coordinate the chats

When choosing a chat to pause, use `t3_thread_read` with `view: "activity"` to match heavy local work to a chat. Check `ps -axo pid,pcpu,rss,comm` when needed. Prefer the largest contributor to the resource under pressure. Leave chats that only wait on remote work alone. If you cannot identify a contributor, keep watching.

Before each send, reread the chat. Skip chats with new user instructions, pending approvals or questions. If a send fails, check delivery before trying again. Leave inaccessible chats alone. Use `t3_thread_send` in the chat's language.

1. To pause a running chat, use `mode: "steer"`. Send "AFK: Start no new heavy work. At the next safe point, end this turn with AFK_PAUSED and the next step. If done, report completion instead." Never interrupt a run or kill a process.
2. Record the run ID. A send only requests a pause. Keep sampling without repeating the request. Close the request when the run ends. Queue the chat only if that run ends with an assistant confirmation of `AFK_PAUSED` and its heavy work has stopped.
3. Resume the oldest confirmed pause first. Check that the same run is still the latest, completed, and the chat has no new messages or pending work. Use `mode: "auto"` to send "AFK: Continue from your saved step." Remove it from the queue once delivery succeeds. If the user took over or the run changed, drop the entry without sending.

Stay in this turn and wait between checks. Count only active runs and local background jobs as work. Leave chats waiting for user input to the user. Stop when the user asks or no tracked work or pause requests remain and the queue is empty. Report any chats still paused, unconfirmed requests and delivery failures with their T3 links.
