from invoices.totals import total


def render(lines: list[dict[str, str]]) -> str:
    return f"Total: {total(lines):.2f}"
