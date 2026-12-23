"""
Server demo untuk link publik (mis. lewat ngrok): satu origin untuk frontend statis
dan backend GraphQL, jadi tidak ada CORS dan tidak ada env var yang perlu di-bake.

  python3 scripts/demo_server.py --dist Frontend/dist --backend http://127.0.0.1:8010 --port 8090
  ngrok http 8090
"""

import argparse
import os
import sys
import urllib.error
import urllib.request
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer

BACKEND = "http://127.0.0.1:8010"
DIST = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "Frontend", "dist")
PORT = 8090
PROXY_PREFIXES = ("/graphql", "/uploads")


class DemoHandler(SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=DIST, **kwargs)

    def log_message(self, fmt, *args):
        sys.stderr.write("%s - %s\n" % (self.address_string(), fmt % args))

    def _is_proxied(self):
        return self.path.startswith(PROXY_PREFIXES)

    def _read_body(self):
        encoding = (self.headers.get("Transfer-Encoding") or "").lower()
        if "chunked" in encoding:
            data = b""
            while True:
                line = self.rfile.readline().strip()
                if not line:
                    break
                size = int(line.split(b";")[0], 16)
                if size == 0:
                    self.rfile.readline()
                    break
                data += self.rfile.read(size)
                self.rfile.readline()
            return data
        length = int(self.headers.get("Content-Length") or 0)
        return self.rfile.read(length) if length else None

    def _proxy(self):
        body = self._read_body()
        headers = {k: v for k, v in self.headers.items()
                   if k.lower() not in ("host", "content-length", "transfer-encoding")}
        if body is not None:
            headers["Content-Length"] = str(len(body))
        req = urllib.request.Request(BACKEND + self.path, data=body, headers=headers, method=self.command)
        try:
            with urllib.request.urlopen(req, timeout=60) as resp:
                payload = resp.read()
                self.send_response(resp.status)
                ctype = resp.headers.get("Content-Type", "application/octet-stream")
                self.send_header("Content-Type", ctype)
                self.send_header("Content-Length", str(len(payload)))
                self.end_headers()
                self.wfile.write(payload)
        except urllib.error.HTTPError as exc:
            payload = exc.read()
            self.send_response(exc.code)
            self.send_header("Content-Type", exc.headers.get("Content-Type", "text/plain"))
            self.send_header("Content-Length", str(len(payload)))
            self.end_headers()
            self.wfile.write(payload)
        except Exception as exc:  # noqa: BLE001
            msg = str(exc).encode()
            self.send_response(502)
            self.send_header("Content-Type", "text/plain")
            self.send_header("Content-Length", str(len(msg)))
            self.end_headers()
            self.wfile.write(msg)

    def do_GET(self):
        if self._is_proxied():
            self._proxy()
            return
        path = self.translate_path(self.path.split("?", 1)[0])
        if not os.path.exists(path) and not self.path.startswith("/assets"):
            # SPA fallback
            self.path = "/index.html"
        super().do_GET()

    def do_POST(self):
        self._proxy()

    def do_PUT(self):
        self._proxy()

    def do_DELETE(self):
        self._proxy()

    def do_OPTIONS(self):
        self._proxy()


def main():
    global BACKEND, DIST, PORT
    parser = argparse.ArgumentParser()
    parser.add_argument("--dist", default=DIST)
    parser.add_argument("--backend", default=BACKEND)
    parser.add_argument("--port", type=int, default=PORT)
    args = parser.parse_args()

    BACKEND = args.backend.rstrip("/")
    DIST = os.path.abspath(args.dist)
    PORT = args.port

    server = ThreadingHTTPServer(("127.0.0.1", PORT), DemoHandler)
    print(f"demo server: http://127.0.0.1:{PORT} (static={DIST}, backend={BACKEND})", flush=True)
    server.serve_forever()


if __name__ == "__main__":
    main()
