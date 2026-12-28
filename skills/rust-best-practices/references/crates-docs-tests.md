# Crates, modules, dependencies

- **Prefer small, single-purpose crates** split along real component boundaries, in a flat `crates/` workspace; keep each crate out of another crate's `src/`. Split when a crate grows a second purpose. Share versions and lints through `[workspace.dependencies]` and `[workspace.lints]`.
- **Modules:** name a leaf module after its primary item (`Foo` lives in `foo.rs`). Non-leaf modules contain only `mod` declarations and re-exports. Put the essential items at the crate root and group the rest by use case (`account`, `network`), not by kind (`traits`, `errors`). Don't define a prelude.
- **Re-export individually** (`pub use foo::{A, B};`), never with a glob.
- **Dependencies:** every one costs compile time, binary size, and supply-chain exposure, including `build.rs` and proc macros. Enable only the dependency features the project needs. Use ranges (`"1"`, `"1.4"`), never `"*"` or a needless `"="`. Commit `Cargo.lock` for binaries. Audit with `cargo tree --duplicates`, `cargo deny`, `cargo udeps`, and `cargo audit`.
- **Features are additive and bare-named:** `std`, `serde`, `alloc`, `test-util`. A feature adds public items; it never removes or changes one, and it never gates a struct field or a trait method. Put mocks and fakes behind `test-util`.
- **Semver:** breaking changes include removing or renaming public items, adding a variant to an enum that isn't `#[non_exhaustive]`, adding a field to a publicly constructible struct, adding a trait bound, or making a trait non-object-safe. Deprecate in a minor release before removing in a major one. Use the latest stable edition for new crates and set an MSRV deliberately. The [Cargo SemVer reference](https://doc.rust-lang.org/cargo/reference/semver.html) lists every case.
- Run code only from `main()` onward (no `ctor`-style crates). Use unstable features only on a nightly toolchain.

# Documentation

- `///` on every public item; `//!` at the top of every public module and the crate root. The first sentence is a single line of about fifteen words, because it becomes the summary in listings.
- Sections, in this order, as applicable: `# Examples`, `# Errors`, `# Panics`, `# Safety`. Examples use `?` with the `fn main` hidden behind `# ` lines, never `unwrap()`, because users copy them verbatim. Describe parameters in prose, not a table.
- Document what the signature can't say: preconditions, side effects, ownership transfer, and complexity. `/// Removes an element.` on `remove_element` restates the name and adds nothing.
- Link items with `` [`Type`] ``. Hide impls users never trigger (`From<PrivateError> for PublicError`) with `#[doc(hidden)]`.

# Tests

- Unit tests in `#[cfg(test)] mod tests { use super::*; .. }` for private internals. Integration tests in `tests/` for anything reachable through the public API, and prefer that location when either would do. Doc examples are tests too.
- Cover each feature combination and each platform-specific path.
- Anything doing I/O, time, randomness, or network must be mockable: `new_mocked() -> (Self, MockCtrl)` behind `test-util`, not a `Default` that performs I/O.
- Fuzz parsers of untrusted input with `cargo fuzz`. Benchmark with `criterion` or `divan` and `std::hint::black_box`. Run Miri over `unsafe`.
- Assertions get context so failures read well: `assert_eq!(got, want, "input {input:?}")`.
