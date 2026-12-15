---
name: ui-diff
description: Capture the running UI before an edit and verify the result with matching screenshots. Use for visual changes, interactions, animations, or a visual review of an existing diff.
---

# UI diff

1. Identify the affected routes and states. Use `agent-browser` with safe
   sample data. Store artifacts outside the repository. Label each file
   with its route, state, width, theme, and revision.
2. Before editing an existing screen, capture it at 1440 and 390 pixels
   wide. Capture both light and dark themes when supported. Include the
   state that exposes the change, such as an open menu or keyboard focus.
   For a new screen, capture only the result. For an existing diff, use a
   separate preview of the base revision. Preserve local edits.
3. Repeat each capture after the edit with the same viewport, data, theme,
   and scroll position. Wait for fonts and layout to settle. For each pair,
   run `agent-browser diff screenshot --baseline <before.png> --output <diff.png>`
   while the matching result is visible. Inspect both images and explain
   unexpected differences. Verify the intended behavior in the running app.
4. For an interaction or animation change, record the changed flow with
   `agent-browser record`. Check the recording for missed input or jumps.
5. Check artifacts for private data. Show the captures and recordings
   in the reply as Markdown images with absolute paths. Include diff images
   where they clarify a change. When publishing an authorized PR, attach
   the evidence with `gh pr create --attach` or `gh pr edit --attach`.
   Report missing baselines, blocked states, and failed uploads.
