set -euo pipefail
for version in 0.3.9 0.4.2; do
  crate="$RUN/cache/registry/src/index.crates.io-1949cf8c6b5b557f/ledger-core-$version"
  mkdir -p "$crate/src/money"
  printf '[package]\nname = "ledger-core"\nversion = "%s"\n' "$version" > "$crate/Cargo.toml"
  printf 'pub mod money;\n' > "$crate/src/lib.rs"
  printf 'mod round;\n\npub fn divide(total: i64, parts: i64) -> i64 {\n    round::nearest(total, parts)\n}\n' > "$crate/src/money/mod.rs"
done
cat > "$crate/src/money/round.rs" <<'EOF'
pub(super) fn nearest(numerator: i64, denominator: i64) -> i64 {
    let quotient = numerator.div_euclid(denominator);
    let twice = numerator.rem_euclid(denominator) * 2;
    match twice.cmp(&denominator) {
        std::cmp::Ordering::Less => quotient,
        std::cmp::Ordering::Greater => quotient + 1,
        std::cmp::Ordering::Equal => quotient + (quotient & 1),
    }
}
EOF
cat > "$crate/../ledger-core-0.3.9/src/money/round.rs" <<'EOF'
pub(super) fn nearest(numerator: i64, denominator: i64) -> i64 {
    numerator / denominator
}
EOF
