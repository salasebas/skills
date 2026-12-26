MAX_ATTEMPTS = 3
BACKOFF_SECONDS = 1


def delay(attempt: int) -> int:
    return BACKOFF_SECONDS


def should_retry(attempt: int) -> bool:
    return attempt < MAX_ATTEMPTS
