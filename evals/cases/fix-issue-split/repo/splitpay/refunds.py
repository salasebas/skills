from collections.abc import Sequence


def refund_shares(refund_cents: int, paid_cents: Sequence[int]) -> list[int]:
    paid_total = sum(paid_cents)
    return [refund_cents * paid // paid_total for paid in paid_cents]
