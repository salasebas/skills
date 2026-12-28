---
name: ui-diff
description: Capture the running UI before an edit and verify the result with matching screenshots. Use for visual changes, interactions, animations, or a visual review of an existing diff.
---

# UI diff

## Verify the change

1. Use the project's viewports. If it specifies none, use 1440 × 900 for
   desktop and 360 × 800 for mobile. Check light and dark themes when
   supported. Keep extra breakpoint captures local.
2. Use `agent-browser` on each affected route in the running app. Show the
   changed state with safe, representative data, such as a populated product
   list or an open menu. Capture each viewport and theme before editing.
   For a new screen, capture only the result. For an existing diff, use a
   separate preview of the base revision. Preserve local edits. Store files
   outside the repository, labeled by route, state, viewport, theme, and revision.
3. Repeat each capture after the edit with the same viewport, data, theme,
   and scroll position. Wait for fonts and layout to settle. For each pair,
   run `agent-browser diff screenshot --baseline <before.png> --output <diff.png>`
   while the matching result is visible. Inspect both images and explain
   unexpected differences. Verify the intended behavior in the running app.
4. For an interaction or animation change, record the changed flow with
   `agent-browser record`. Check the recording for missed input or jumps.

## Share the result

Follow the user's request first, then the project's evidence rules. For
anything they leave open, use these defaults.

- Share screenshots in dark mode when available.
- In chat, send one final screenshot. If it cannot show all changes,
  combine the distinct final views into one labeled grid image instead.
  Use a Markdown image with an absolute path.
- In an authorized PR, attach one final screenshot per distinct changed layout
  with `gh pr create --attach` or `gh pr edit --attach`. Include a comparison
  or recording only when a still alone cannot show the change.

Check for private data before sharing. Report missing baselines, blocked
states, and failed uploads.
