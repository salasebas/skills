export const name = "http";
export async function legacyFetch(url: string): Promise<string> {
  return (await fetch(url)).text();
}
