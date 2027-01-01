export type Versioned<T> = { value: T; version: number };

/** `expected` is the version that was read, or 0 when the key must not exist. */
export type Write = { key: string; expected: number; value: unknown };

export class ConflictError extends Error {}

/** In-memory stand-in for the shared store. Every call is asynchronous. */
export class Kv {
  private readonly rows = new Map<string, { json: string; version: number }>();
  conflicts = 0;

  async get<T>(key: string): Promise<Versioned<T> | undefined> {
    await this.delay();
    const row = this.rows.get(key);
    return row && { value: JSON.parse(row.json) as T, version: row.version };
  }

  /** Rows whose key starts with `prefix`, in key order. */
  async list<T>(prefix: string): Promise<(Versioned<T> & { key: string })[]> {
    await this.delay();
    return [...this.rows]
      .filter(([key]) => key.startsWith(prefix))
      .sort(([a], [b]) => (a < b ? -1 : 1))
      .map(([key, row]) => ({ key, value: JSON.parse(row.json) as T, version: row.version }));
  }

  /** Applies every write, or none of them when a version changed. */
  async commit(writes: Write[]): Promise<void> {
    await this.delay();
    for (const { key, expected } of writes) {
      if ((this.rows.get(key)?.version ?? 0) !== expected) {
        this.conflicts++;
        throw new ConflictError(key);
      }
    }
    for (const { key, expected, value } of writes) {
      this.rows.set(key, { json: JSON.stringify(value), version: expected + 1 });
    }
  }

  protected delay(): Promise<void> {
    return new Promise((resolve) => setImmediate(resolve));
  }
}
