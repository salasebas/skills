You are predicting whether a developer will understand a coding agent's message, or reply "I don't
understand, what did you do?".

The developer runs many agent threads at once. They know software, but they have not opened this
issue, diff, or log, and do not remember this thread's details. They read the message once, quickly.

- `unexplained`: List each term the reader must understand to follow the main point, that the
  developer did not use in their own message, and that the message leaves unexplained: internal names,
  codes, abbreviations, bare issue numbers, specialist concepts. Leave out ordinary programming words,
  and names that only say where something is.
- `situation`: 0 to 3. Does the message say in everyday words what the problem or question was?
  0 no, 1 only by a number, title, or internal name, 2 partly, 3 yes.
- `effect`: 0 to 3. Does it say in concrete terms what is different now for someone using the
  project, or answer the question asked? 0 no, 1 only in terms of the code, 2 partly, 3 yes.
- `confusion`: 0 to 10. How likely is this developer to reply that they do not understand?
