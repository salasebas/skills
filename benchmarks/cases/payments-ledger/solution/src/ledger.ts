import { ConflictError, type Kv, type Versioned } from "./kv";

export class LedgerError extends Error {
  constructor(readonly status: number, readonly code: string) {
    super(code);
  }
}

type Account = { id: string; currency: string; balance: number; entries: number; holds: Record<string, { amount: number; expiresAt: number }> };
type Hold = { id: string; account: string; amount: number; status: "active" | "captured" | "voided"; expiresAt: number };
type Entry = { id: string; amount: number; balance: number; at: number };
export type Reply = { status: number; body: unknown };
type Request = { key: string; fingerprint: string };

const MAX_ATTEMPTS = 1_000;
const fail = (status: number, code: string): never => {
  throw new LedgerError(status, code);
};

/** One attempt at an operation. It tracks each row it reads and writes them all in one commit. */
class Transaction {
  private readonly rows = new Map<string, Versioned<unknown>>();
  private readonly changed = new Set<string>();

  constructor(private readonly kv: Kv, private readonly prefix: string, readonly now: number) {}

  async read<T>(key: string): Promise<T | undefined> {
    const path = this.prefix + key;
    if (!this.rows.has(path)) this.rows.set(path, (await this.kv.get(path)) ?? { value: undefined, version: 0 });
    return this.rows.get(path)!.value as T | undefined;
  }

  write(key: string, value: unknown): void {
    const path = this.prefix + key;
    this.rows.set(path, { value, version: this.rows.get(path)?.version ?? 0 });
    this.changed.add(path);
  }

  async commit(): Promise<void> {
    if (!this.changed.size) return;
    await this.kv.commit([...this.changed].map((key) => {
      const { value, version } = this.rows.get(key)!;
      return { key, expected: version, value };
    }));
  }

  async account(id: string): Promise<Account> {
    return (await this.read<Account>(`account/${id}`)) ?? fail(404, "account_not_found");
  }

  available(account: Account): number {
    return Object.values(account.holds).reduce((rest, hold) => rest - (hold.expiresAt > this.now ? hold.amount : 0), account.balance);
  }

  move(account: Account, amount: number): void {
    account.balance += amount;
    if (!Number.isSafeInteger(account.balance)) fail(422, "balance_out_of_range");
    const sequence = String(account.entries++).padStart(16, "0");
    this.write(`entry/${account.id}/${sequence}`, { id: sequence, amount, balance: account.balance, at: this.now } satisfies Entry);
    this.write(`account/${account.id}`, account);
  }

  async transfer(from: Account, to: string, amount: number): Promise<void> {
    if (from.id === to) fail(422, "same_account");
    const target = await this.account(to);
    if (target.currency !== from.currency) fail(422, "currency_mismatch");
    if (this.available(from) < amount) fail(409, "insufficient_funds");
    this.move(from, -amount);
    this.move(target, amount);
  }
}

export class Ledger {
  private readonly prefix: string;

  constructor(private readonly kv: Kv, tenant: string, private readonly now: () => number) {
    this.prefix = `tenant/${encodeURIComponent(tenant)}/`;
  }

  private async run<T>(operation: (transaction: Transaction) => Promise<T>): Promise<T> {
    for (let attempt = 0; attempt < MAX_ATTEMPTS; attempt++) {
      const transaction = new Transaction(this.kv, this.prefix, this.now());
      const result = await operation(transaction);
      try {
        await transaction.commit();
        return result;
      } catch (error) {
        if (!(error instanceof ConflictError)) throw error;
      }
    }
    return fail(503, "busy");
  }

  private once({ key, fingerprint }: Request, operation: (transaction: Transaction) => Promise<Reply>): Promise<Reply> {
    return this.run(async (transaction) => {
      const row = `request/${encodeURIComponent(key)}`;
      const known = await transaction.read<{ fingerprint: string; reply: Reply }>(row);
      if (known) return known.fingerprint === fingerprint ? known.reply : fail(422, "idempotency_mismatch");
      const reply = await operation(transaction);
      transaction.write(row, { fingerprint, reply });
      return reply;
    });
  }

  open(id: string, currency: string): Promise<Reply> {
    return this.run(async (transaction) => {
      if (await transaction.read(`account/${id}`)) fail(409, "account_exists");
      transaction.write(`account/${id}`, { id, currency, balance: 0, entries: 0, holds: {} } satisfies Account);
      return { status: 201, body: { id, currency, balance: 0, available: 0 } };
    });
  }

  view(id: string): Promise<Reply> {
    return this.run(async (transaction) => {
      const account = await transaction.account(id);
      const { currency, balance } = account;
      return { status: 200, body: { id, currency, balance, available: transaction.available(account) } };
    });
  }

  async entries(id: string, limit: number, cursor: string | null): Promise<Reply> {
    await this.view(id);
    const rows = await this.kv.list<Entry>(`${this.prefix}entry/${id}/`);
    const older = rows.map((row) => row.value).filter((entry) => cursor === null || entry.id < cursor).reverse();
    const entries = older.slice(0, limit);
    return { status: 200, body: { entries, next: older.length > limit ? entries.at(-1)!.id : null } };
  }

  deposit(request: Request, account: string, amount: number): Promise<Reply> {
    return this.once(request, async (transaction) => {
      transaction.move(await transaction.account(account), amount);
      return { status: 201, body: { id: crypto.randomUUID(), account, amount } };
    });
  }

  transfer(request: Request, from: string, to: string, amount: number): Promise<Reply> {
    return this.once(request, async (transaction) => {
      await transaction.transfer(await transaction.account(from), to, amount);
      return { status: 201, body: { id: crypto.randomUUID(), from, to, amount } };
    });
  }

  hold(request: Request, id: string, amount: number, ttl: number): Promise<Reply> {
    return this.once(request, async (transaction) => {
      const account = await transaction.account(id);
      if (transaction.available(account) < amount) fail(409, "insufficient_funds");
      const hold: Hold = { id: crypto.randomUUID(), account: id, amount, status: "active", expiresAt: transaction.now + ttl };
      const active = Object.entries(account.holds).filter(([, held]) => held.expiresAt > transaction.now);
      account.holds = { ...Object.fromEntries(active), [hold.id]: { amount, expiresAt: hold.expiresAt } };
      transaction.write(`account/${id}`, account);
      transaction.write(`hold/${hold.id}`, hold);
      return { status: 201, body: hold };
    });
  }

  private settle(request: Request, id: string, status: "captured" | "voided", apply: (transaction: Transaction, hold: Hold, account: Account) => Promise<void>): Promise<Reply> {
    return this.once(request, async (transaction) => {
      const hold = (await transaction.read<Hold>(`hold/${id}`)) ?? fail(404, "hold_not_found");
      if (hold.status !== "active" || hold.expiresAt <= transaction.now) fail(409, "hold_not_active");
      const account = await transaction.account(hold.account);
      delete account.holds[id];
      await apply(transaction, hold, account);
      const settled = { ...hold, status };
      transaction.write(`hold/${id}`, settled);
      return { status: 200, body: settled };
    });
  }

  capture(request: Request, id: string, to: string, requested?: number): Promise<Reply> {
    return this.settle(request, id, "captured", async (transaction, hold, account) => {
      const amount = requested ?? hold.amount;
      if (amount > hold.amount) fail(422, "above_hold");
      await transaction.transfer(account, to, amount);
    });
  }

  void(request: Request, id: string): Promise<Reply> {
    return this.settle(request, id, "voided", async (transaction, _hold, account) => {
      transaction.write(`account/${account.id}`, account);
    });
  }
}
