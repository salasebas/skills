---
name: file-pr
description: File a concise pull request. Use when the user asks to file, open, or create a PR.
---

# File PR

Before filing, check whether a PR for this branch already exists. Review the
diff locally against the base branch (usually `origin/main`) to make sure its
contents match the goal.

PR titles usually become commit messages, so follow the repository's title
conventions. Look at recently merged PRs and Git history for examples. Prefer a
concise, human-readable title that explains why the change matters:

BAD

> ❌ perf(server): negotiate permessage-deflate on the websocket

GOOD

> ✅ perf(server): cut websocket frame size by 70%+ with gzipping

Keep scratch files local. Write the description with the `pr` skill.
When the change resolves an issue, add `Closes #<number>`, even if you were
told to leave issues alone: GitHub closes it only when the user merges. Use
`Refs #<number>` when part of the issue remains, and say which part.
Under Evidence, include check results or before-and-after captures and
steps to reproduce one-off checks. If you weighed viable alternatives,
explain why you rejected them under `## Alternatives`.

When the PR goes to a repository the user does not own, or the user names
`human-writer`, write the whole description with `human-writer` instead: read
`~/.agents/skills/human-writer/SKILL.md`, since the skill cannot be invoked by
the model.

Before submission, check the title, description, quotes, and attachments for
secrets and private details.

Open a real PR rather than a draft so review bots run. If `gh pr create` fails
because the GraphQL rate limit is used up, open it through REST with
`gh api repos/<owner>/<repo>/pulls -f title=... -f head=... -f base=... -F body=@<file>`. If the user also asked
to babysit it, continue with the `babysit-pr` skill.

Do not post a follow-up PR comment unless it serves the user's request.
