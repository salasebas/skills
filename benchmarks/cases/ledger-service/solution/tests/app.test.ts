import { expect, test } from "bun:test";
import { createApp } from "../src/app";
import { Kv } from "../src/kv";

test("moves money once", async () => {
  const app = createApp({ kv: new Kv(), apiKeys: { key: "acme" }, now: () => 0 });
  const post = async (path: string, body: unknown, id = path) =>
    (
      await app.fetch(
        new Request(`http://ledger${path}`, {
          method: "POST",
          body: JSON.stringify(body),
          headers: { authorization: "Bearer key", "idempotency-key": id },
        }),
      )
    ).status;
  for (const id of ["a", "b"]) expect(await post("/accounts", { id, currency: "USD" })).toBe(201);
  expect(await post("/deposits", { account: "a", amount: 10 })).toBe(201);
  expect(await post("/transfers", { from: "a", to: "b", amount: 10 })).toBe(201);
  expect(await post("/transfers", { from: "a", to: "b", amount: 10 })).toBe(201);
  expect(await post("/transfers", { from: "a", to: "b", amount: 10 }, "again")).toBe(409);
});
