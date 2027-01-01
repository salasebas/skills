//! Hidden checks. The test name gives its tier and what it covers.
#![cfg(feature = "unstable-api")]

use std::fs;

use axum_doctor::unstable::build_project_snapshot;
use axum_doctor::{Confidence, ScanOptions};
use camino::Utf8PathBuf;

type Outcome = Result<(), Box<dyn std::error::Error>>;

const HANDLERS: &str = "
pub mod users { pub async fn list() {} pub async fn info() {} }
pub mod admins { pub async fn list() {} pub async fn info() {} }
";

fn routes(files: &[(&str, &str)]) -> Result<Vec<(String, Option<String>)>, Box<dyn std::error::Error>> {
    let temp = tempfile::tempdir()?;
    let manifest = "[package]\nname = \"service\"\nversion = \"0.1.0\"\nedition = \"2021\"\n[dependencies]\naxum = \"0.8\"\n";
    for (path, source) in [("Cargo.toml", manifest)].iter().chain(files) {
        let path = temp.path().join(path);
        fs::create_dir_all(path.parent().ok_or("missing parent")?)?;
        fs::write(path, source)?;
    }
    let manifest = Utf8PathBuf::from_path_buf(temp.path().join("Cargo.toml")).map_err(|_| "path is not UTF-8")?;
    let options = ScanOptions { manifest_path: Some(manifest), ..ScanOptions::default() };
    let (snapshot, _) = build_project_snapshot(&options)?;
    let mut routes: Vec<_> = snapshot
        .route_index
        .routes
        .into_iter()
        .map(|route| (route.path.to_string(), route.handler_qualified_path.filter(|_| route.confidence != Confidence::Low)))
        .collect();
    routes.sort();
    Ok(routes)
}

fn app(imports: &str, handler: &str) -> String {
    format!("pub fn app() -> axum::Router {{ {imports} axum::Router::new().route(\"/\", axum::routing::get({handler})) }}")
}

/// Resolves the handler of a route in `mod routes`, a child of the crate root.
fn child(root: &str, imports: &str, handler: &str, expected: Option<&str>) -> Outcome {
    let source = format!("{HANDLERS}{root} mod routes {{ {imports} {} }}", app("", handler));
    assert_eq!(routes(&[("src/lib.rs", &source)])?, [("/".to_owned(), expected.map(str::to_owned))]);
    Ok(())
}

#[test]
fn core_super_reaches_a_private_import() -> Outcome {
    child("use self::users::list;", "", "super::list", Some("users::list"))
}

#[test]
fn core_a_super_glob_reaches_a_private_import() -> Outcome {
    child("use self::users::list;", "use super::*;", "list", Some("users::list"))
}

#[test]
fn core_super_reaches_a_private_glob() -> Outcome {
    child("use self::users::*;", "", "super::list", Some("users::list"))
}

#[test]
fn core_a_sibling_stays_private() -> Outcome {
    child("mod api { use super::users::list; }", "", "super::api::list", None)
}

#[test]
fn core_another_cargo_target_stays_private() -> Outcome {
    let other = "mod users { pub async fn list() {} } use users::list;";
    let found = routes(&[
        ("src/lib.rs", "mod routes;"),
        ("src/routes.rs", &app("", "super::list")),
        ("src/main.rs", other),
        ("tests/api.rs", other),
    ])?;
    assert_eq!(found, [("/".to_owned(), None)]);
    Ok(())
}

#[test]
fn deep_a_sibling_glob_stays_private() -> Outcome {
    child("mod api { use super::users::*; }", "", "super::api::list", None)
}

#[test]
fn deep_an_import_inside_a_method_is_not_a_parent_import() -> Outcome {
    let method = "use self::users::*; pub struct S; impl S { fn f() { use crate::admins::list; let _ = list; } }";
    child(method, "", "super::list", Some("users::list"))
}

#[test]
fn deep_an_import_inside_a_method_does_not_hide_a_glob() -> Outcome {
    let method = "pub struct S; impl S { fn f() { use crate::admins::list; let _ = list; } }";
    child(method, "use super::*; use crate::users::*;", "list", Some("users::list"))
}
