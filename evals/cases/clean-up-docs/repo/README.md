# ratebox

Rate limiting for Python services.

## Install

```bash
pip install ratebox
```

## Use

```python
from ratebox import Limiter

limiter = Limiter(rate=10, per_seconds=1)
if not limiter.allow("user-1"):
    raise TooManyRequests
```

Set `RATEBOX_REDIS_URL` to share limits between processes. Without it, each process counts on its own.

## Consequences

Accepted, for #54. We chose a token bucket over a sliding window. See docs/decisions.md. Follow-up work is in #61 and #62.

## Status of this document

This README was restructured in the docs initiative (wave 3). The previous structure is kept in docs/before.md for comparison.
