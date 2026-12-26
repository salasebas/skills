import json
from html import escape
from pathlib import Path


def orders_page() -> str:
    orders = json.loads(Path("orders.json").read_text())
    rows = "".join(
        f"<li>{escape(order['customer'])}, {escape(order['address']['city'])}</li>" for order in orders
    )
    return f"<h1>Orders</h1><ul>{rows}</ul>"
