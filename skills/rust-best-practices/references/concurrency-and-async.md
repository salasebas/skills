# Concurrency and async

- Check `Send` on the value that crosses threads. A `Send` client can return a non-`Send` future if the future holds an `Rc` across `.await`. When the executor requires `Send`, check the returned future in a compile-time test.

  ```rust
  fn assert_send<T: Send>(_: T) {}
  assert_send(client.fetch());
  ```

  Local tasks may use non-`Send` futures. Require `Sync` only when sharing references across threads.
- Prefer message passing (channels) to shared state. When sharing is necessary: keep data with linked invariants under one lock, keep lock scopes to a few lines, call user closures only after releasing the lock, and keep `MutexGuard` out of public return types.
- Write `async fn` rather than `fn -> impl Future`, except in traits or when setup must run outside the async block for a hot path.
- Long CPU-bound work inside async must yield (`tokio::task::yield_now().await` every tens of microseconds) or move to `spawn_blocking`.
- Library code takes an executor, a spawn function, or `impl AsyncRead` / `impl Read` from the caller, instead of spawning raw threads or assuming a runtime.
