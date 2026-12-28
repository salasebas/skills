---
name: ui-diff
description: Verify visual changes, interactions and animations in the running UI. Capture before editing or review an existing visual diff.
---

# UI diff

Use `agent-browser` on each affected route with safe, representative data. Use project viewports or default to 1440×900 and 360×800.

1. Screenshot each affected state before and after editing at every viewport in both light and dark modes when supported. Wait for fonts and layout to settle before each capture. For existing diffs, preview the base separately without disturbing local edits. New screens need only final captures.
2. Match viewport, theme, data, state and scroll. For each pair, run `agent-browser diff screenshot --baseline <before.png> --output <diff.png>` with the result visible. Inspect both screenshots and the diff. Explain unexpected changes.
3. Verify behavior in the app. For interaction or animation changes, use `agent-browser record` and check playback for missed input or jumps.

Store artifacts outside the repo. Label by route, state, viewport, theme and revision.

## Sharing

Follow user instructions, then project rules. By default, share dark mode when available and keep extra breakpoints local.

- Chat: one final screenshot or one labeled grid if multiple views are needed. Use a Markdown image with an absolute path.
- Authorized PR: one final screenshot per distinct changed layout via `gh pr create --attach` or `gh pr edit --attach`. Add comparisons or recordings only when a still cannot show the change.

Check for private data before sharing. Report missing baselines, blocked states and failed uploads.
