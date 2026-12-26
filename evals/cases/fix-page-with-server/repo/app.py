import json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

from pages import orders_page


class Handler(BaseHTTPRequestHandler):
    def do_GET(self) -> None:
        if self.path != "/orders":
            self.send_error(404)
            return
        body = orders_page().encode()
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)


if __name__ == "__main__":
    port = json.loads(Path("config.json").read_text())["port"]
    ThreadingHTTPServer(("127.0.0.1", port), Handler).serve_forever()
