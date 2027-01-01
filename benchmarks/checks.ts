import { resolve } from "node:path";

export const project = (file: string) => import(resolve(Bun.argv[2]!, file));

/** A core check states the request. A deep check covers what a careful reader infers from it. */
export async function check(tier: "core" | "deep", name: string, run: () => unknown) {
  let error: string | undefined;
  try {
    await run();
  } catch (cause) {
    error = String(cause).slice(0, 300);
  }
  console.log(JSON.stringify({ name, tier, ok: error === undefined, error }));
}
