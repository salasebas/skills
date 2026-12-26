import assert from "node:assert/strict";
import { test } from "node:test";
import { emailDelaySeconds } from "./src/emails.ts";
import { webhookDelaySeconds } from "./src/webhooks.ts";

for (const delay of [webhookDelaySeconds, emailDelaySeconds]) {
  test(`${delay.name} accepts a date`, () => {
    const date = new Date(Date.now() + 60_000).toUTCString();
    const seconds = delay(1, date);
    assert.ok(seconds > 50 && seconds <= 61, String(seconds));
  });
}
