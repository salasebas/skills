---
name: golang-development
description: "Use whenever you write or change Go code: conventions and testing."
---

# Go

- Use latest Go version (verify, don't assume). Build with `-ldflags="-s -w"`
- When the installed toolchain supports it, preview modernization suggestions with `go fix -diff` on affected packages. Apply only fixes within scope.
- Idiomatic Go: explicit error handling, early returns, small interfaces, composition, defer for cleanup, table-driven tests

## Go Testing

- When working with tests in Go, read in `references/go-testing.md` for actionable testing guidelines.
