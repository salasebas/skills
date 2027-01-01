import type { Kv } from "./kv";
import { Ledger, LedgerError, type Reply } from "./ledger";

const ACCOUNT = /^[a-z0-9-]{1,40}$/;
const CURRENCIES = new Set(["USD", "MXN", "EUR"]);

class Fields {
  constructor(private readonly values: Record<string, unknown>) {}

  static async from(request: Request): Promise<Fields> {
    const value = await request.json().catch(() => undefined);
    if (typeof value !== "object" || value === null || Array.isArray(value)) throw new LedgerError(400, "invalid_body");
    return new Fields(value as Record<string, unknown>);
  }

  private valid<T>(name: string, test: (value: unknown) => boolean): T {
    const value = this.values[name];
    if (!test(value)) throw new LedgerError(400, `invalid_${name}`);
    return value as T;
  }

  account = (name: string) => this.valid<string>(name, (value) => typeof value === "string" && ACCOUNT.test(value) && !value.endsWith("\n"));
  currency = () => this.valid<string>("currency", (value) => CURRENCIES.has(value as string));
  count = (name: string) => this.valid<number>(name, (value) => Number.isSafeInteger(value) && (value as number) > 0);
  optionalCount = (name: string) => (this.values[name] === undefined ? undefined : this.count(name));
  fingerprint = (path: string) => JSON.stringify([path, Object.entries(this.values).sort(([a], [b]) => (a < b ? -1 : 1))]);
}

function pageSize(value: string | null): number {
  const limit = value === null ? 20 : Number(value);
  if (!Number.isInteger(limit) || limit < 1 || limit > 100) throw new LedgerError(400, "invalid_limit");
  return limit;
}

async function route(request: Request, ledger: Ledger): Promise<Reply> {
  const { pathname, searchParams } = new URL(request.url);
  const [resource, id, action, extra] = pathname.slice(1).split("/") as [string, string?, string?, string?];
  const shape = `${request.method} ${resource}${id === undefined ? "" : "/:id"}${action === undefined ? "" : `/${action}`}`;
  if (extra !== undefined) throw new LedgerError(404, "not_found");
  if (shape === "GET accounts/:id") return ledger.view(id!);
  if (shape === "GET accounts/:id/entries") return ledger.entries(id!, pageSize(searchParams.get("limit")), searchParams.get("cursor"));
  if (!["POST accounts", "POST deposits", "POST transfers", "POST holds", "POST holds/:id/capture", "POST holds/:id/void"].includes(shape))
    throw new LedgerError(404, "not_found");
  const fields = await Fields.from(request);
  if (shape === "POST accounts") return ledger.open(fields.account("id"), fields.currency());
  const key = request.headers.get("idempotency-key");
  if (!key) throw new LedgerError(400, "missing_idempotency_key");
  const once = { key, fingerprint: fields.fingerprint(pathname) };
  switch (shape) {
    case "POST deposits":
      return ledger.deposit(once, fields.account("account"), fields.count("amount"));
    case "POST transfers":
      return ledger.transfer(once, fields.account("from"), fields.account("to"), fields.count("amount"));
    case "POST holds":
      return ledger.hold(once, fields.account("account"), fields.count("amount"), fields.count("ttl"));
    case "POST holds/:id/capture":
      return ledger.capture(once, id!, fields.account("to"), fields.optionalCount("amount"));
    default:
      return ledger.void(once, id!);
  }
}

export function createApp({ kv, apiKeys, now }: { kv: Kv; apiKeys: Record<string, string>; now: () => number }) {
  const tenants = new Map(Object.entries(apiKeys));
  return {
    async fetch(request: Request): Promise<Response> {
      try {
        const tenant = tenants.get(/^Bearer (.+)$/.exec(request.headers.get("authorization") ?? "")?.[1] ?? "");
        if (tenant === undefined) throw new LedgerError(401, "unauthorized");
        const { status, body } = await route(request, new Ledger(kv, tenant, now));
        return Response.json(body, { status });
      } catch (error) {
        if (error instanceof LedgerError) return Response.json({ error: error.code }, { status: error.status });
        return Response.json({ error: "internal" }, { status: 500 });
      }
    },
  };
}
