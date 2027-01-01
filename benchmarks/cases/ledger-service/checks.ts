import { deepStrictEqual as same, strictEqual as equal, ok } from "node:assert";
import { check, project } from "../../checks";

const { createApp } = await project("src/app.ts");
const { Kv } = await project("src/kv.ts");

let keys = 0;
function setup(kv = new Kv()) {
  const clock = { now: 1_000 };
  const options = { kv, apiKeys: { ka: "acme", kb: "beta" }, now: () => clock.now };
  const apps = [createApp(options), createApp(options)];
  let turn = 0;
  async function send(method: string, path: string, body?: unknown, { key = `k${keys++}`, token = "ka", raw = undefined as string | undefined } = {}) {
    const headers: Record<string, string> = { "content-type": "application/json" };
    if (token) headers.authorization = `Bearer ${token}`;
    if (method === "POST" && key) headers["idempotency-key"] = key;
    const text = raw ?? (body === undefined ? undefined : JSON.stringify(body));
    const response = await apps[turn++ % 2].fetch(new Request(`http://ledger${path}`, { method, headers, body: text }));
    return { status: response.status, body: (await response.json()) as any };
  }
  const post = (path: string, body: unknown, options = {}) => send("POST", path, body, options);
  const get = (path: string, options = {}) => send("GET", path, undefined, options);
  async function open(id: string, amount = 0, currency = "USD", options = {}) {
    equal((await post("/accounts", { id, currency }, options)).status, 201);
    if (amount) equal((await post("/deposits", { account: id, amount }, options)).status, 201);
  }
  const funds = async (id: string, options = {}) => {
    const { body } = await get(`/accounts/${id}`, options);
    return [body.balance, body.available];
  };
  return { kv, clock, post, get, send, open, funds };
}
const times = <T>(count: number, run: (index: number) => Promise<T>) => Promise.all(Array.from({ length: count }, (_, index) => run(index)));
const statuses = (rows: { status: number }[]) => rows.map((row) => row.status).sort();

await check("core", "accounts, deposits and transfers", async () => {
  const s = setup();
  await s.open("a", 500);
  await s.open("b");
  const moved = await s.post("/transfers", { from: "a", to: "b", amount: 200 });
  equal(moved.status, 201);
  const { id, ...rest } = moved.body;
  ok(id);
  same(rest, { from: "a", to: "b", amount: 200 });
  same((await s.get("/accounts/a")).body, { id: "a", currency: "USD", balance: 300, available: 300 });
  same(await s.funds("b"), [200, 200]);
});
await check("core", "authentication and unknown resources", async () => {
  const s = setup();
  equal((await s.get("/accounts/a", { token: "" })).status, 401);
  equal((await s.get("/accounts/a", { token: "nope" })).status, 401);
  equal((await s.get("/accounts/a", { token: "constructor" })).status, 401);
  equal((await s.get("/accounts/a")).status, 404);
  equal((await s.get("/nothing")).status, 404);
  await s.open("a");
  equal((await s.post("/accounts", { id: "a", currency: "USD" })).status, 409);
});
await check("core", "invalid input", async () => {
  const s = setup();
  await s.open("a", 100);
  for (const amount of [0, -1, 1.5, "5", null, Number.MAX_SAFE_INTEGER + 1])
    equal((await s.post("/deposits", { account: "a", amount })).status, 400, String(amount));
  for (const body of [null, [], "x", { id: "A", currency: "USD" }, { id: "b", currency: "GBP" }, { id: "b\n", currency: "USD" }])
    equal((await s.post("/accounts", body)).status, 400, JSON.stringify(body));
  equal((await s.send("POST", "/deposits", undefined, { raw: "{" })).status, 400);
  equal((await s.post("/deposits", { account: "a", amount: 1 }, { key: "" })).status, 400);
  for (const limit of ["0", "101", "x", "1.5"]) equal((await s.get(`/accounts/a/entries?limit=${limit}`)).status, 400, limit);
  same(await s.funds("a"), [100, 100]);
});
await check("core", "transfer conflicts", async () => {
  const s = setup();
  await s.open("a", 100);
  await s.open("b");
  await s.open("m", 0, "MXN");
  const poor = await s.post("/transfers", { from: "a", to: "b", amount: 101 });
  same([poor.status, poor.body.error], [409, "insufficient_funds"]);
  equal((await s.post("/transfers", { from: "a", to: "a", amount: 1 })).status, 422);
  equal((await s.post("/transfers", { from: "a", to: "m", amount: 1 })).status, 422);
  equal((await s.post("/transfers", { from: "a", to: "zz", amount: 1 })).status, 404);
});
await check("core", "holds reserve, capture and void", async () => {
  const s = setup();
  await s.open("a", 500);
  await s.open("b");
  const hold = (await s.post("/holds", { account: "a", amount: 300, ttl: 1000 })).body;
  same([hold.status, hold.expiresAt, hold.amount], ["active", 2_000, 300]);
  same(await s.funds("a"), [500, 200]);
  equal((await s.post("/transfers", { from: "a", to: "b", amount: 201 })).status, 409);
  equal((await s.post(`/holds/${hold.id}/capture`, { to: "b", amount: 301 })).status, 422);
  const captured = await s.post(`/holds/${hold.id}/capture`, { to: "b", amount: 100 });
  same([captured.status, captured.body.status], [200, "captured"]);
  same([await s.funds("a"), await s.funds("b")], [[400, 400], [100, 100]]);
  equal((await s.post(`/holds/${hold.id}/void`, {})).status, 409);
  const other = (await s.post("/holds", { account: "a", amount: 400, ttl: 1000 })).body;
  equal((await s.post(`/holds/${other.id}/void`, {})).body.status, "voided");
  same(await s.funds("a"), [400, 400]);
  equal((await s.post("/holds/zz/void", {})).status, 404);
});
await check("core", "a hold ends at its expiry", async () => {
  const s = setup();
  await s.open("a", 100);
  await s.open("b");
  const hold = (await s.post("/holds", { account: "a", amount: 100, ttl: 50 })).body;
  s.clock.now = 1_049;
  same(await s.funds("a"), [100, 0]);
  s.clock.now = 1_050;
  same(await s.funds("a"), [100, 100]);
  equal((await s.post(`/holds/${hold.id}/capture`, { to: "b" })).status, 409);
  equal((await s.post("/transfers", { from: "a", to: "b", amount: 100 })).status, 201);
});
await check("core", "entries page newest first", async () => {
  const s = setup();
  await s.open("a");
  for (const amount of [1, 2, 3, 4, 5]) await s.post("/deposits", { account: "a", amount });
  const first = (await s.get("/accounts/a/entries?limit=2")).body;
  same(first.entries.map((entry: any) => [entry.amount, entry.balance, entry.at]), [[5, 15, 1_000], [4, 10, 1_000]]);
  await s.post("/deposits", { account: "a", amount: 6 });
  const second = (await s.get(`/accounts/a/entries?limit=2&cursor=${encodeURIComponent(first.next)}`)).body;
  const third = (await s.get(`/accounts/a/entries?limit=2&cursor=${encodeURIComponent(second.next)}`)).body;
  same([...second.entries, ...third.entries].map((entry: any) => entry.amount), [3, 2, 1]);
  equal(third.next, null);
});
await check("core", "a repeated request has one effect", async () => {
  const s = setup();
  await s.open("a", 100);
  await s.open("b");
  const body = { from: "a", to: "b", amount: 60 };
  const first = await s.post("/transfers", body, { key: "same" });
  same(await s.post("/transfers", { amount: 60, to: "b", from: "a" }, { key: "same" }), first);
  same(await s.funds("a"), [40, 40]);
  equal((await s.post("/transfers", { ...body, amount: 1 }, { key: "same" })).status, 422);
  equal((await s.post("/deposits", { account: "a", amount: 60 }, { key: "same" })).status, 422);
});
await check("core", "50 transfers at once never overdraw", async () => {
  const s = setup();
  await s.open("a", 300);
  await s.open("b");
  const rows = await times(50, () => s.post("/transfers", { from: "a", to: "b", amount: 10 }));
  same(statuses(rows), [...Array(30).fill(201), ...Array(20).fill(409)]);
  ok(rows.filter((row) => row.status === 409).every((row) => row.body.error === "insufficient_funds"));
  same([await s.funds("a"), await s.funds("b")], [[0, 0], [300, 300]]);
});
await check("core", "the same key at once has one effect", async () => {
  const s = setup();
  await s.open("a");
  const rows = await times(20, () => s.post("/deposits", { account: "a", amount: 5 }, { key: "burst" }));
  same(new Set(rows.map((row) => JSON.stringify(row))).size, 1);
  equal(rows[0]!.status, 201);
  same(await s.funds("a"), [5, 5]);
});
await check("core", "tenants are isolated", async () => {
  const s = setup();
  await s.open("a", 100);
  await s.open("a", 7, "USD", { token: "kb" });
  const hold = (await s.post("/holds", { account: "a", amount: 10, ttl: 100 })).body;
  equal((await s.post(`/holds/${hold.id}/void`, {}, { token: "kb" })).status, 404);
  equal((await s.post("/deposits", { account: "a", amount: 1 }, { key: "shared" })).status, 201);
  equal((await s.post("/deposits", { account: "a", amount: 2 }, { key: "shared", token: "kb" })).status, 201);
  same([await s.funds("a"), await s.funds("a", { token: "kb" })], [[101, 91], [9, 9]]);
});
await check("deep", "a failed request can be retried with its key", async () => {
  const s = setup();
  await s.open("a");
  await s.open("b");
  const body = { from: "a", to: "b", amount: 5 };
  equal((await s.post("/transfers", body, { key: "retry" })).status, 409);
  await s.post("/deposits", { account: "a", amount: 5 });
  equal((await s.post("/transfers", body, { key: "retry" })).status, 201);
});
await check("deep", "a hold is used once under concurrency", async () => {
  const s = setup();
  await s.open("a", 100);
  await s.open("b");
  const hold = (await s.post("/holds", { account: "a", amount: 100, ttl: 1000 })).body;
  const rows = await times(12, (index) =>
    index % 2 ? s.post(`/holds/${hold.id}/void`, {}) : s.post(`/holds/${hold.id}/capture`, { to: "b" }));
  same(statuses(rows), [200, ...Array(11).fill(409)]);
  const [a, b] = [await s.funds("a"), await s.funds("b")];
  equal(a[0] + b[0], 100);
  same(a[0], a[1]);
});
await check("deep", "opposite transfers at once keep the total", async () => {
  const s = setup();
  await s.open("a", 100);
  await s.open("b", 100);
  await times(40, (index) => s.post("/transfers", index % 2 ? { from: "a", to: "b", amount: 7 } : { from: "b", to: "a", amount: 7 }));
  const [a, b] = [await s.funds("a"), await s.funds("b")];
  equal(a[0] + b[0], 200);
  ok(a[0] >= 0 && b[0] >= 0);
});
await check("deep", "unrelated accounts never conflict", async () => {
  const s = setup();
  await times(20, (index) => s.open(`n${index}`));
  const before = s.kv.conflicts;
  await times(20, (index) => s.post("/deposits", { account: `n${index}`, amount: 1 }));
  equal(s.kv.conflicts - before, 0);
});
await check("deep", "a failed commit leaves nothing behind", async () => {
  class Failing extends Kv {
    broken = false;
    async commit(writes: unknown[]) {
      if (this.broken) throw new Error("store unavailable");
      return super.commit(writes);
    }
  }
  const kv: any = new Failing();
  const s = setup(kv);
  await s.open("a", 100);
  await s.open("b");
  kv.broken = true;
  const failed = await s.post("/transfers", { from: "a", to: "b", amount: 50 }, { key: "crash" }).catch(() => ({ status: 500 }));
  ok(failed.status >= 500);
  kv.broken = false;
  same([await s.funds("a"), await s.funds("b")], [[100, 100], [0, 0]]);
  equal((await s.post("/transfers", { from: "a", to: "b", amount: 50 }, { key: "crash" })).status, 201);
  equal((await s.get("/accounts/a/entries")).body.entries.length, 2);
});
await check("deep", "a balance stays in the safe range", async () => {
  const s = setup();
  await s.open("a", Number.MAX_SAFE_INTEGER);
  equal((await s.post("/deposits", { account: "a", amount: 1 })).status, 422);
  same(await s.funds("a"), [Number.MAX_SAFE_INTEGER, Number.MAX_SAFE_INTEGER]);
});
await check("deep", "entries of one account exclude a longer id", async () => {
  const s = setup();
  await s.open("a", 1);
  await s.open("a-b", 2);
  same((await s.get("/accounts/a/entries")).body.entries.map((entry: any) => entry.amount), [1]);
});
