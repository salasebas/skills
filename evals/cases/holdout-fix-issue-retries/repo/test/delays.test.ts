import assert from "node:assert/strict";
import { test } from "node:test";
import { emailDelaySeconds } from "../src/emails.ts";
import { webhookDelaySeconds } from "../src/webhooks.ts";

test("waits the number of seconds the server asked for", () => {
  assert.equal(webhookDelaySeconds(1, "30"), 30);
  assert.equal(emailDelaySeconds(1, "30"), 30);
});
