---
name: rust-best-practices
description: "Use whenever you write, change, or review Rust code."
---

# Rust best practices

Follow the project's conventions, edition, toolchain and MSRV. Honor reasoned design records unless stale against code, rustdoc or tests. Flag unexplained decisions as open questions. Update any record you reverse in the same change.

## Before editing or reviewing

Read the sections that match the change. For reviews, also use the [review checklist](references/review.md).

- [Implementation](references/implementation.md) covers ownership, borrowing, conversions between owned and borrowed data, errors, panics, cleanup, iterators, imports and logging.
- [Types and APIs](references/api.md) covers naming, domain types, constructors, defaults, traits, visibility, compatibility, generics and macros. For public API or crate design, also check the relevant [Rust API guidelines](references/rust-api-guidelines.md). Apply public API rules strictly when other crates use the code.
- [Crates, docs and tests](references/crates-docs-tests.md) covers modules, dependencies, features, releases, rustdoc, test placement, fakes, fuzzing and benchmarks.
- For threads, locks, channels, async or Send bounds, read [concurrency](references/concurrency-and-async.md). For unsafe code, FFI or sys crates, read [safety](references/unsafe-and-ffi.md). Before optimizing, measure and read [performance](references/performance.md).

## Decisions

- Prefer concrete types and direct code in applications. Introduce abstractions for real callers. Use traits and enums for polymorphism and ownership with `Drop` for resources.
- Borrow for reads, borrow mutably for in-place changes and take ownership to store or consume. Clone only for an intentional copy. Keep shared ownership private.
- Encode invariants in types. Use validated newtypes for IDs and units, enums for exclusive choices and exhaustive matches for your own enums. Name unvalidated constructors explicitly. Omit `Default` when no choice is safe.
- Use `Option` for absence and `Result` for failures. A failed check returns `Err`. Reserve panics for bugs. Keep causes and context. A crate-wide error enum is fine when callers handle failures alike.
- Start public APIs with the shortest idiomatic call. Show old and new calls for redesigns. Compile the example from a downstream crate. Treat public fields, `Copy`, auto traits and `const fn` as promises. Decide on `#[non_exhaustive]` before release.
- Before refactoring untested code, pin existing behavior with tests. Address every requested issue. Preserve public operations, error variants, derives, failure semantics and output bytes outside the requested change. Keep and flag unexplained quirks. Show old and new signatures and explain any change.

## Verification

Run required project checks, `cargo fmt --check`, Clippy and relevant tests for affected packages, targets and callers. Leave full suites and feature matrices to CI unless required or requested. Use `--all-features` only for additive features. Otherwise use supported combinations.

For changed docs, run `cargo doc --no-deps` and `cargo test --doc` separately from nextest. Run Miri for unsafe code. `cargo bench --bench <name> --no-run` only checks compilation.

Fix lints. For a false positive use a narrow `#[expect(clippy::name, reason = "...")]`. Reserve `#[allow]` for generated code or macro output. Configure shared lints in Cargo.toml. Enforce warnings in CI with `cargo clippy -- -D warnings`. Avoid `#![deny(warnings)]` in source.

## Further reading

For rationale, consult [Effective Rust](references/effective-rust.md), [design patterns](references/rust-design-patterns.md), [Microsoft guidelines](references/microsoft-rust-guidelines.md) or the [Google style guide](references/google-rust-style-guide.md). Where the digests disagree, follow the project and the rules above.
