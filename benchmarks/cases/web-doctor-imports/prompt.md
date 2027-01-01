Implement this issue. Leave the changes uncommitted.

# Resolve private imports that a child module reaches through super

## Problem

A private `use` is visible to the child modules of the module that declares it. `FunctionSymbolIndex` follows only re-exports (`pub`, `pub(crate)`, `pub(super)`, `pub(in ..)`), so the handler below stays unresolved. Follow-up to #31.

```rust
// main.rs
mod handlers;
mod routes;
use handlers::list;

// routes.rs
pub fn app() -> Router { Router::new().route("/", get(super::list)) }
```

`use super::*;` followed by `get(list)` fails the same way.

## Evidence

rustc picks `handlers::list`. `inspect routes` reports `super::list` with Low confidence, and rules that read handler bodies skip it. The five benchmark applications contain no route that depends on this.

## Where to look

- `FunctionSymbolIndex::push_resolved_qualified_path` in `route_index/symbols.rs` filters imports with `is_reexport`.
- `src/lib.rs`, `src/main.rs` and the files in `tests/` share the empty module path. A private import in `tests/api.rs` must not become a name of the library root.

## Expected

- `super::name` and names from `use super::*` resolve through a private import of the parent module.
- A private import is never followed from outside the module that declares it.

