Fix this issue. Leave the changes uncommitted.

# Path shortening is implemented incorrectly

When parsing `https://example.com/a/c:/..`, FireFox gives `https://example.com/a/` while the URL crate gives `https://example.com/a/c:/`.

The [`shorten_path`](https://github.com/servo/rust-url/blob/main/url/src/parser.rs#L1397) method seems to be correct except that it calls [`pop_path`](https://github.com/servo/rust-url/blob/main/url/src/parser.rs#L1413), which does nothing if the path segment to be popped is a windows drive letter.

The spec states that [shortening a path](https://url.spec.whatwg.org/#shorten-a-urls-path) should only leave a windows drive letter segment alone if it's the only segment in a `file://` path, although FireFox seems to instead get *that* wrong by removing it anyway.
