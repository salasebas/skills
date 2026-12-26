# Share limits with Redis

Set `RATEBOX_REDIS_URL`, for example `redis://localhost:6379/0`. Keys expire after `per_seconds`.

If Redis is down, `allow` returns `True` and logs a warning. Pass `fail_open=False` to refuse calls instead.
