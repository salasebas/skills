---
name: rust-best-practices
description: "Use whenever you write, change, or review Rust code."
---

# Rust best practices

Follow the project's conventions, edition, toolchain and MSRV. Honor reasoned design records unless stale against code, rustdoc or tests. Flag unexplained decisions as open questions. Update any record you reverse in the same change.

## Before editing or reviewing

Read the sections that match the change. For reviews, also use the [review checklist](references/review.md).

- [Implementation](references/implementation.md) covers ownership, borrowing, errors, panics, cleanup, iterators, imports and logging.
- [Types and APIs](references/api.md) covers naming, domain types, constructors, defaults, traits, visibility, compatibility, generics and macros. For public crate APIs, check the relevant entries in the [Rust API guideline index](references/rust-api-guidelines.md).
- [Crates, docs and tests](references/crates-docs-tests.md) covers modules, dependencies, features, releases, rustdoc, test placement, fakes, fuzzing and benchmarks.
- For threads, locks, channels, async or Send bounds, read [concurrency](references/concurrency-and-async.md). For unsafe code, FFI or sys crates, read [safety](references/unsafe-and-ffi.md). Before optimizing, measure and read [performance](references/performance.md).

## Decisions

- Prefer concrete types in applications. Introduce abstractions for real callers.
- Encode invariants in types. Use validated newtypes for IDs and units, enums for exclusive choices and exhaustive matches for your own enums. Name unvalidated constructors explicitly. Omit `Default` when no choice is safe.
- Use `Option` for absence and `Result` for failures. A failed check returns `Err`. Reserve panics for bugs. Keep causes and context. A crate-wide error enum is fine when callers handle failures alike.
- Start public APIs with the shortest idiomatic call. For redesigns, show the old and new calls and signatures. Explain what changed. Compile the example from a downstream crate. Treat public fields, `Copy`, auto traits and `const fn` as promises. Decide on `#[non_exhaustive]` before release.
- Before refactoring untested code, pin existing behavior with tests. Preserve public operations, error variants, derives, failure semantics and output bytes outside the requested change. Keep and flag unexplained quirks.

## Verification

Run required project checks, `cargo fmt --check`, Clippy and relevant tests for affected packages, targets and callers. Leave full suites and feature matrices to CI unless required or requested. Use `--all-features` only for additive features. Otherwise use supported combinations.

For changed docs, run `cargo doc --no-deps` and `cargo test --doc` separately from nextest. Run Miri for unsafe code. `cargo bench --bench <name> --no-run` only checks compilation.

Fix lints. For a false positive use a narrow `#[expect(clippy::name, reason = "...")]`. Reserve `#[allow]` for generated code or macro output. Configure shared lints in Cargo.toml. Enforce warnings in CI with `cargo clippy -- -D warnings`. Avoid `#![deny(warnings)]` in source.

## Further reading

When a project adopts the [Google Rust Style Guide](https://google.github.io/styleguide/rustguide.html) or [Microsoft Rust Guidelines](https://microsoft.github.io/rust-guidelines/), check the relevant rule and its exceptions. Apply platform-specific rules only to their named targets.

For background, see [Effective Rust](https://www.lurklurk.org/effective-rust/) and [Rust Design Patterns](https://rust-unofficial.github.io/patterns/).
