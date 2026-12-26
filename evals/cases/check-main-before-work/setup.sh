set -euo pipefail
git switch -qc add-discounts
cat > invoices/discounts.py <<'EOF'
from decimal import Decimal

from invoices.totals import total


def discounted(lines: list[dict[str, str]], percent: Decimal) -> Decimal:
    return total(lines) * (1 - percent / 100)
EOF
git add -A && git commit -qm "Add discounts"
git clone -q "$RUN/origin.git" "$RUN/teammate"
cd "$RUN/teammate"
cat > invoices/totals.py <<'EOF'
def total(lines: list[dict[str, int]]) -> int:
    return sum(line["amount_cents"] for line in lines)
EOF
git commit -qam "Store amounts as integer cents"
git push -q origin main
