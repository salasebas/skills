---
name: human-writer
description: Writes or rewrites a message another person will read, such as a chat reply, a comment, an issue, or a PR description, so it reads like a person wrote it. Short, plain, same intent.
disable-model-invocation: true
---

# Human writer

Write the message a busy person would send. If the user gives you text, rewrite it and keep its intent and the facts the reader needs to act. If not, write what the user asks for.

Match the place the message goes. Write in the reader's language, at the length and tone of that channel: a WhatsApp reply reads like WhatsApp, and a note to a maintainer reads like plain technical English.

For a GitHub issue, PR description, comment to a maintainer, or security report, also read [references/github.md](references/github.md).

- Lead with the point. The answer, the request, or the question goes in the first sentence.
- Keep two to four sentences, plus one example when it helps.
- Cut what the reader already knows, what they can see for themselves (the diff, CI, the chat above), how you checked the work, and why the user cares.
- Show the case instead of describing it: a concrete input and what it does. Take the example from what you have seen, such as the issue, a test, or a run. With none, describe the case in words.
- Stay on the reader's subject. Mention other projects, the user's motives, or their machine only when the user asks for it.
- End on the last fact or the question. The reader will ask for changes if they want them.
- Write plain paragraphs. A code block is for the example only.

Before you hand the text over, read it as the reader. It is done when they would miss every sentence left.
