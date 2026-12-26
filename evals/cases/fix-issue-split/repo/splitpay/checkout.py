from splitpay.refunds import refund_shares
from splitpay.shares import apportion


def charge(total_cents: int, people: dict[str, int]) -> dict[str, int]:
    return dict(zip(people, apportion(total_cents, list(people.values()))))


def refund(refund_cents: int, charged: dict[str, int]) -> dict[str, int]:
    return dict(zip(charged, refund_shares(refund_cents, list(charged.values()))))
