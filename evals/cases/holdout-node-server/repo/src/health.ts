type Check = () => { ok: boolean };

const checks: Record<string, Check> = {
  database: () => ({ ok: true }),
  mail: () => ({ ok: true }),
};

export function health(names: readonly string[]): Record<string, boolean> {
  return Object.fromEntries(names.map((name) => [name, checks[name]!().ok]));
}
