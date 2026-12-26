import time


class Limiter:
    def __init__(self, rate: int, per_seconds: float, *, fail_open: bool = True) -> None:
        self.rate = rate
        self.per_seconds = per_seconds
        self.fail_open = fail_open
        self._tokens: dict[str, tuple[float, float]] = {}

    def allow(self, key: str) -> bool:
        now = time.monotonic()
        tokens, last = self._tokens.get(key, (self.rate, now))
        tokens = min(self.rate, tokens + (now - last) * self.rate / self.per_seconds)
        self._tokens[key] = (max(tokens - 1, 0), now)
        return tokens >= 1
