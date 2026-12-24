---
name: file-pr
description: File a concise pull request. Use when the user asks to file, open, or create a PR.
---

# File PR

Before filing, check whether a PR for this branch already exists. Review the
diff locally against the base branch (usually `origin/main`) to make sure its
contents match the goal.

Follow title conventions in recent merges and Git history. Use a concise
title that explains why the change matters.

Keep scratch files local. Write the description with the `pr` skill.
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
