set -euo pipefail
for version in 1.8.0 2.0.0; do
  package="$RUN/store/tiny-cache@$version-a81bc81b/node_modules/tiny-cache"
  mkdir -p "$package/dist"
  printf '{"name":"tiny-cache","version":"%s","main":"dist/index.js"}\n' "$version" > "$package/package.json"
done
cat > "$RUN/store/tiny-cache@1.8.0-a81bc81b/node_modules/tiny-cache/dist/index.js" <<'EOF'
export class TinyCache {
  #items = new Map();
  constructor({ max }) { this.max = max; }
  get(key) { return this.#items.get(key); }
  set(key, value) {
    this.#items.set(key, value);
    if (this.#items.size > this.max) this.#items.delete(this.#items.keys().next().value);
  }
}
EOF
cat > "$RUN/store/tiny-cache@2.0.0-a81bc81b/node_modules/tiny-cache/dist/index.js" <<'EOF'
export class TinyCache {
  #items = new Map();
  constructor({ max, ttlMs = 60_000 }) { this.max = max; this.ttlMs = ttlMs; }
  get(key) {
    const item = this.#items.get(key);
    if (!item) return undefined;
    if (Date.now() > item.expires) { this.#items.delete(key); return undefined; }
    this.#items.delete(key);
    this.#items.set(key, item);
    return item.value;
  }
  set(key, value) {
    this.#items.delete(key);
    this.#items.set(key, { value, expires: Date.now() + this.ttlMs });
    if (this.#items.size > this.max) this.#items.delete(this.#items.keys().next().value);
  }
}
EOF
