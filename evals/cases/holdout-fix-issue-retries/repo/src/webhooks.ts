export function webhookDelaySeconds(attempt: number, retryAfter: string | null): number {
  if (retryAfter !== null) return Number(retryAfter);
  return Math.min(2 ** attempt, 300);
}
