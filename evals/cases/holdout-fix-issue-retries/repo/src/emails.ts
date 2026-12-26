export function emailDelaySeconds(attempt: number, retryAfter: string | null): number {
  if (retryAfter !== null) return Number(retryAfter);
  return Math.min(5 * attempt, 600);
}
