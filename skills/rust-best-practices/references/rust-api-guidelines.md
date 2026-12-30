# Rust API guideline index

Use these identifiers to cite the [Rust API Guidelines](https://rust-lang.github.io/api-guidelines/checklist.html). For exceptions and examples, follow the relevant section below.

## [Naming](https://rust-lang.github.io/api-guidelines/naming.html)

- `C-CASE` Use Rust casing conventions.
- `C-CONV` Distinguish `as_`, `to_` and `into_` conversions.
- `C-GETTER` Omit `get_` on ordinary accessors.
- `C-ITER` Use `iter`, `iter_mut` and `into_iter` for collections.
- `C-ITER-TY` Match iterator type names to their methods.
- `C-FEATURE` Drop filler words from feature names.
- `C-WORD-ORDER` Follow standard library word order, as in `ParseIntError`.

## [Interoperability](https://rust-lang.github.io/api-guidelines/interoperability.html)

- `C-COMMON-TRAITS` Implement common traits where meaningful.
- `C-CONV-TRAITS` Use standard conversion traits.
- `C-COLLECT` Support `FromIterator` and `Extend` on collections.
- `C-SERDE` Implement Serde's `Serialize` and `Deserialize` for data types.
- `C-SEND-SYNC` Preserve `Send` and `Sync` where possible.
- `C-GOOD-ERR` Give callers useful errors with standard error traits.
- `C-NUM-FMT` Support `LowerHex`, `UpperHex`, `Octal` and `Binary` for bit masks.
- `C-RW-VALUE` Take generic readers and writers by value so callers can also pass mutable references.

## [Macros](https://rust-lang.github.io/api-guidelines/macros.html)

- `C-EVOCATIVE` Make input syntax resemble the expansion.
- `C-MACRO-ATTR` Forward attributes on each generated item.
- `C-ANYWHERE` Allow item macros wherever items can appear.
- `C-MACRO-VIS` Honor caller visibility and default to private.
- `C-MACRO-TY` Accept type fragments including paths and generics.

## [Documentation](https://rust-lang.github.io/api-guidelines/documentation.html)

- `C-CRATE-DOC` Explain the crate with examples.
- `C-EXAMPLE` Show how to use public items.
- `C-QUESTION-MARK` Propagate errors with `?` in examples.
- `C-FAILURE` Document errors, panics and safety obligations.
- `C-LINK` Link related items.
- `C-METADATA` Supply relevant Cargo package metadata.
- `C-RELNOTES` Record significant changes in release notes.
- `C-HIDDEN` Hide incidental implementation details from rustdoc.

## [Predictability](https://rust-lang.github.io/api-guidelines/predictability.html)

- `C-SMART-PTR` Keep inherent methods off smart pointers to avoid shadowing pointee methods.
- `C-CONV-SPECIFIC` Put conversions on the more specific type.
- `C-METHOD` Use a method when the receiver is clear.
- `C-NO-OUT` Return results directly.
- `C-OVERLOAD` Preserve familiar operator semantics.
- `C-DEREF` Reserve deref coercion for pointer-like types.
- `C-CTOR` Use inherent associated functions for construction.

## [Flexibility](https://rust-lang.github.io/api-guidelines/flexibility.html)

- `C-INTERMEDIATE` Return useful intermediate results to avoid recomputation.
- `C-CALLER-CONTROL` Let callers choose when to copy.
- `C-GENERIC` Require only the operations the function uses.
- `C-OBJECT` Keep traits intended for dynamic dispatch dyn-compatible.

## [Type safety](https://rust-lang.github.io/api-guidelines/type-safety.html)

- `C-NEWTYPE` Distinguish units and IDs at compile time.
- `C-CUSTOM-TYPE` Name ambiguous choices with domain types.
- `C-BITFLAG` Represent independent flags as a bit set.
- `C-BUILDER` Use builders for complex construction.

## [Dependability](https://rust-lang.github.io/api-guidelines/dependability.html)

- `C-VALIDATE` Validate arguments at the boundary.
- `C-DTOR-FAIL` Keep destructors infallible.
- `C-DTOR-BLOCK` Offer explicit teardown for potentially blocking work.

## [Debuggability](https://rust-lang.github.io/api-guidelines/debuggability.html)

- `C-DEBUG` Implement `Debug` on public types.
- `C-DEBUG-NONEMPTY` Produce visible output even for empty values.

## [Future proofing](https://rust-lang.github.io/api-guidelines/future-proofing.html)

- `C-SEALED` Seal traits when downstream implementations would prevent evolution.
- `C-STRUCT-PRIVATE` Keep fields private by default.
- `C-NEWTYPE-HIDE` Wrap implementation types to keep them replaceable.
- `C-STRUCT-BOUNDS` Avoid unnecessary trait bounds on type definitions.

## [Necessities](https://rust-lang.github.io/api-guidelines/necessities.html)

- `C-STABLE` Keep dependencies exposed by stable APIs stable.
- `C-PERMISSIVE` Check license compatibility with permissive use.
