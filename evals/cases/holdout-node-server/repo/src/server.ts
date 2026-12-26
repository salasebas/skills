import { readFileSync } from "node:fs";
import { createServer } from "node:http";
import { health } from "./health.ts";

const config: { port: number; checks: string[] } = JSON.parse(readFileSync("config.json", "utf8"));

createServer((request, response) => {
  try {
    const body = request.url === "/health" ? health(config.checks) : { error: "not found" };
    response.writeHead(request.url === "/health" ? 200 : 404, { "content-type": "application/json" });
    response.end(JSON.stringify(body));
  } catch {
    response.writeHead(500);
    response.end();
  }
}).listen(config.port, "127.0.0.1");
