# Types and API design

Start with the caller. For a new public API, show the shortest idiomatic call that gives the caller the requested result. Explain failure and absence separately when needed. For a redesign, compare that same task before and after. Keep required choices explicit and move repeated setup behind the API. When implementing the API, compile the example as a downstream caller.

## Naming

| Item | Case | Notes |
|---|---|---|
| Types, traits, enum variants | `UpperCamelCase` | Acronyms are one word: `Uuid`, `HttpClient` |
| Functions, methods, modules, locals | `snake_case` | |
| Constants, statics | `SCREAMING_SNAKE_CASE` | |
| Type parameters | short, from the main bound | `T`, `R: Read`, `W: Write` |
| Lifetimes | short lowercase | descriptive when on a type |

- No `get_` prefix on getters: `fn len(&self)`, `fn name(&self) -> &str`, `fn name_mut(&mut self)`. Use bare `get` only when there is one obvious thing to get (`Cell::get`). Related: `set_foo(T)`, `take_foo()`, `with_foo(|f| ..)` for closure access, and unsafe `_unchecked` siblings for checked accessors.
- Conversion prefixes signal cost and ownership: `as_` (free, borrow to borrow), `to_` (expensive, borrow to owned or borrow to borrow), `into_` (consumes `self`). Put `mut` in type order: `as_mut_slice`, not `as_slice_mut`.
- Constructors: `new` (primary), `with_capacity` / `new_with_foo` (variants), `try_new` (fallible), `from_foo` (conversion; pair important ones with a `From` impl). I/O resources use domain verbs: `File::open`, `TcpStream::connect`. An unvalidated constructor gets a name that says so, never `new`.
- `iter` / `iter_mut` / `into_iter` return types named `Iter` / `IterMut` / `IntoIter`; `keys()` returns `Keys`.
- Error types read verb-object-error: `ParseBoolError`, not `BoolParseError`.
- Name the thing a type is (`Bookings`, `Dispatcher`, `FooBuilder`) instead of a weasel suffix such as `Service`, `Manager`, `Factory`, `Helper`, or `Util`. Leave the module name out of the type (`foo::Id`, not `foo::FooId`). Avoid abbreviations an outsider wouldn't know.
- If you implement `len()`, implement `is_empty()`.
- Feature names are bare: `std`, `serde`, `alloc`, never `use-std` or `no-std`.

## Model the domain with types

- **Newtypes** for semantic distinctions: `struct Miles(f64)` and `struct Kilometers(f64)` cannot be mixed, where a type alias can. Add `#[repr(transparent)]` when layout matters, and derive or forward the traits you need. A newtype that encodes an invariant (`Month`) validates in a fallible constructor (`TryFrom`, `FromStr`, `try_new`) and never offers an infallible `From` from the raw type.
- **Enums or named methods instead of `bool` parameters in public or shared signatures.** `report(true)` is unreadable at the call site and cannot grow a third mode. Use a two-variant enum (`Verbosity::Summary`, `Verbosity::Full`) or two methods (`report()`, `report_verbose()`): `Widget::new(Size::Small, Shape::Round)`, not `Widget::new(true, false)`. A private helper whose call sites sit a few lines away may keep its `bool`.
- **Named fields over tuples**, except single-field newtypes and very local code.
- **`Option` for absence, never sentinels** such as `-1` or `""`. **Data-carrying enums** instead of "field X is only meaningful when Y is set".
- **Use the strongest std type:** `PathBuf` / `&Path` for paths, `Duration` for spans, `NonZeroU32` internally only (keep plain integers at API boundaries).
- **Independent flags** use the `bitflags` crate; an enum models exactly one choice.

## Derive and implement the standard traits eagerly

Downstream crates cannot add std traits to your types (orphan rule), so you must. Derive whenever every field supports it: `Debug` (on every public type; hand-write it to redact secrets), `Clone` (except unique resources and key material), `Copy` (only small bitwise-copyable types, because the compiler copies silently), `PartialEq` / `Eq`, `PartialOrd` / `Ord` (never ship `PartialOrd` without `Ord` when a total order exists), `Hash` (consistent with `Eq`), and `Default` when an obvious neutral value exists. Implement `Display` for anything meant to be read: error types, string-like wrappers. Add `#[must_use]` to pure functions and to types, such as errors and lazy values, whose discarding is a bug.

Implement `From` / `TryFrom`, never `Into` / `TryInto` directly (blanket impls give you those). Prefer `from` / `into` over `as`, which silently allows lossy casts. Implement `FromStr` rather than an ad-hoc `from_str` method, `FromIterator` and `Extend` on collections, and `IntoIterator` for both owned and borrowed forms. Implement `Deref` only on smart pointers and owning collections (`Vec<T>` to `[T]`), never to fake inheritance. Overload operators only for their mathematical meaning.

Put trait bounds on the `impl` blocks that need them, not on struct definitions: `#[derive(Clone)] struct Good<T>`, not `struct Bad<T: Clone + Debug>`.

If you hand-write `Ord`, hand-write `PartialEq`, `PartialOrd`, and `Hash` to agree with it (compare the same fields, ignore the same fields). A derived `PartialEq` next to a custom `Ord` breaks the std contract and misbehaves in `BTreeMap` and `sort`/`dedup`. Say in the docs which fields equality ignores.

## Constructors, builders, defaults

- Provide `new()` even when `Default` exists, and make them agree (one delegates to the other). Derive or implement `Default` so callers can write `..Default::default()`; bag-of-options structs with public fields always have it.
- When the caller must make a choice that has no safe default, such as a trust or security policy, take an enum with data-carrying variants and no `Default`, and give the unsafe variant a name that says so. A `Default` there picks the policy for every caller who never read the docs.
- Up to two optional parameters: inherent constructors (`new`, `with_a`, `with_b`). Beyond that, or when construction validates or has side effects, add a builder: `Foo::builder()` returns `FooBuilder`, setters are named after fields (`timeout(d)`, not `set_timeout`) and infallible, and `build() -> Result<Foo, Error>` does all validation including cross-field checks. Prefer non-consuming setters (`&mut self -> &mut Self`) unless `build` must move a value out.
- A constructor with four or more loose arguments groups them into semantic types: `Deposit::new(account, amount)` rather than four `&str` / `u64` parameters.

## Visibility and evolution

- Private by default. Fields stay private unless the struct is passive C-style data. Widen to `pub(crate)` or `pub(super)` before `pub`. Making an item more public later is non-breaking; the reverse is breaking, and every `pub` item is a promise. Public fields, `Copy`, auto traits, `const fn`, and every `#[doc(hidden)] pub` item are such promises too.
- Mark a new public enum or public-field struct that crosses crate boundaries `#[non_exhaustive]` when you introduce it, unless the set is a stable ontology. Adding the attribute to an existing public type, or to an options struct callers build with `..Default::default()`, is a breaking change.
- In a `match` on your own enums, list every variant. Keep a `_` arm only for a foreign `#[non_exhaustive]` enum, after the variants you handle.
- Seal traits you don't want implemented downstream, and say so in the docs:

  ```rust
  pub trait TheTrait: private::Sealed { /* ... */ }
  mod private {
      pub trait Sealed {}
      impl Sealed for usize {}
  }
  ```

- Library code returns iterators, not a `Vec` collected only to return, behind `impl Iterator<Item = T>` (internal APIs) or a newtype (public APIs you must keep stable).
- Expose each public item at exactly one path. `pub use` a foreign crate's items only in an umbrella crate. Keep third-party types out of your public API; feature-gate `serde` impls behind a feature named `serde`. If a dependency's type must appear, re-export it so callers can name the matching version.
- Mark a function `const` only if it will stay `const`. Keep `ErrorKind` enums and other internals private when they would lock in failure modes you consider private.

## Traits and generics

- Define a trait only for generic programming (`T: Trait`, `impl Trait`, `dyn Trait`) or as an extension trait (`FooExt`), never only to organize code. Put essential functionality in inherent methods and have trait impls forward to them, so callers need no import.
- Prefer, in order: concrete types; generics (`T: Trait`, `impl Trait`); `dyn Trait`, ideally wrapped in your own struct (`struct DynStore(Arc<dyn Store>)`). Generics give static dispatch and inlining; trait objects give heterogeneous collections and smaller binaries. Keep generics on service-level types one level deep (`Service<Backend>`, not `Service<Backend<Store>>`).
- Decide early whether a trait must be object-safe. Generic methods or `Self` outside the receiver break it; exclude such methods with `where Self: Sized`.
- Keep required trait methods minimal and provide defaults for everything derivable from them, as `Iterator` does from `next`.
- If a function has a clear receiver, make it a method. A computation with no receiver is a free function, not `Database::check(params)`. Associated functions are for construction.
- Closures: use the most general bound that works (`FnOnce` if called once, `FnMut` if it mutates, else `Fn`) and prefer `Fn*` bounds to bare `fn` pointers. Closure parameters go last, one per function.
- Keep parameter order consistent across a crate: call-specific first, ubiquitous context (loggers, allocators) last.
- Reach for a macro only when functions, generics, and traits cannot do the job. Prefer `macro_rules!` to proc macros, make macro input look like the output it generates, and keep a type's kind and a function's signature as written.
