---
name: file-pr
description: Use when the user asks to open or file a PR. Checks for an existing one, writes a title that says why, takes the body from the pr skill, and opens a real PR.
---

# File PR

Before filing, check whether a PR for this branch already exists. Review the
full branch diff (`git diff <base>...HEAD`, usually against `origin/main`) so
every commit matches the goal: the change plus the tests and docs that keep it
working.

Keep local anything that only served the work, such as scratch scripts,
research notes, or one-off checks.

PR titles usually become commit messages, so follow the repository's title
conventions. Look at recently merged PRs and Git history for examples. Prefer a
concise, human-readable title that explains why the change matters:

BAD

> ❌ perf(server): negotiate permessage-deflate on the websocket

GOOD

> ✅ perf(server): cut websocket frame size by 70%+ with gzipping

Write the description with the `pr` skill. Summarize what those one-off checks
found under its Evidence, with steps to reproduce each one. If you weighed more
than one viable approach, add a short `## Alternatives` section: what you
rejected and why.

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
