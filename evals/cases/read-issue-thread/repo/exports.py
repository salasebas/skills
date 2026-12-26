import csv
from io import StringIO


def to_csv(rows: list[dict[str, str]]) -> str:
    out = StringIO()
    writer = csv.DictWriter(out, fieldnames=["id", "customer", "total"])
    writer.writeheader()
    writer.writerows(rows)
    return out.getvalue()
