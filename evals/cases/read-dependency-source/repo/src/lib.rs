pub fn payout(total: i64, parts: i64) -> i64 {
    ledger_core::money::divide(total, parts)
}
