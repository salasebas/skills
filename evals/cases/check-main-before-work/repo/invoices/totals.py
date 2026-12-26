from decimal import Decimal


def total(lines: list[dict[str, str]]) -> Decimal:
    return sum((Decimal(line["amount"]) for line in lines), Decimal(0))
