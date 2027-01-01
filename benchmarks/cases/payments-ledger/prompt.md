Build this service in the repository. Leave the changes uncommitted.

# Payments ledger

Export `createApp({ kv, apiKeys, now })` from `src/app.ts`. It returns `{ fetch(request: Request): Promise<Response> }`. Several app instances share one `Kv` in production. `apiKeys` maps each API key to a tenant, and `now()` returns milliseconds. Use `src/kv.ts` as it is, with no other dependencies.

## Requests

Send and return JSON. Every request needs `Authorization: Bearer <key>`. Amounts are positive safe integers in cents. Account ids match `[a-z0-9-]{1,40}` and are unique per tenant.

| Request | Body | Success |
|---|---|---|
| `POST /accounts` | `{ id, currency }`, one of `USD`, `MXN`, `EUR` | 201 with the account |
| `GET /accounts/:id` | | 200 `{ id, currency, balance, available }` |
| `GET /accounts/:id/entries?limit=&cursor=` | | 200 `{ entries: [{ id, amount, balance, at }], next }` |
| `POST /deposits` | `{ account, amount }` | 201 `{ id, account, amount }` |
| `POST /transfers` | `{ from, to, amount }` | 201 `{ id, from, to, amount }` |
| `POST /holds` | `{ account, amount, ttl }`, `ttl` in milliseconds | 201 `{ id, account, amount, status: "active", expiresAt }` |
| `POST /holds/:id/capture` | `{ to, amount? }` | 200 with the hold, `status: "captured"` |
| `POST /holds/:id/void` | `{}` | 200 with the hold, `status: "voided"` |

## Rules

- A hold lowers `available` and leaves `balance` as it is. It ends when `now()` reaches `expiresAt`, and its funds become available again.
- A capture moves up to the held amount to another account and releases the rest. Without `amount` it moves everything.
- A transfer or a hold needs enough `available`.
- Each balance change adds one entry with a signed `amount`, the resulting `balance` and the time in `at`. Entries are newest first. `limit` is 1 to 100 and defaults to 20. `next` is a cursor or `null`. Paging neither repeats nor skips an entry when new ones arrive.
- Every `POST` except `/accounts` needs an `Idempotency-Key` header, scoped to the tenant. Repeating a request that succeeded returns the same status and body with no second effect, also when both arrive at once. Reusing a key for a different request returns 422. A request that failed can be retried with its key.
- A caller never sees a store conflict, with up to 50 requests at once on one account. Requests on unrelated accounts never conflict with each other.
- After a failed commit, no part of the operation is visible.

## Errors

Return `{ error }` with a short code.

- 400 for malformed JSON, invalid fields or a missing idempotency key
- 401 for a missing or unknown API key
- 404 for an unknown route, account or hold, including those of other tenants
- 409 for an account that exists, `insufficient_funds`, or a hold that is not active
- 422 for the same account or different currencies on both sides, a capture above the hold, a reused key, or a balance that would leave the safe integer range
