"""Local HTTP server, 127.0.0.1 only, stdlib only."""
import json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from . import core
from .web import PAGE

PORT = 14380

class Handler(BaseHTTPRequestHandler):
    def log_message(self, *a):
        pass
    def _send(self, code, body, ctype="application/json"):
        data = body if isinstance(body, bytes) else body.encode()
        self.send_response(code)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)
    def do_GET(self):
        if self.path == "/":
            self._send(200, PAGE, "text/html; charset=utf-8")
        elif self.path == "/api/health":
            self._send(200, json.dumps({"ok": True, "agente": "ara1438", "porta": PORT}))
        elif self.path == "/api/demo":
            self._send(200, json.dumps(core.demo()))
        else:
            self._send(404, json.dumps({"error": "not found"}))
    def do_POST(self):
        if self.path != "/api/catalog":
            return self._send(404, json.dumps({"error": "not found"}))
        try:
            n = int(self.headers.get("Content-Length", 0))
            req = json.loads(self.rfile.read(n) or b"{}")
            rows = core.query(max_mag=float(req.get("max_mag", 9.0)), typ=req.get("type"),
                              aperture_mm=float(req.get("aperture_mm", 100.0)),
                              min_score=float(req.get("min_score", 0.0)))
            self._send(200, json.dumps({"objects": rows, "summary": core.summary(rows)}))
        except (ValueError, TypeError) as e:
            self._send(400, json.dumps({"error": str(e)}))

def serve(port=PORT):
    srv = ThreadingHTTPServer(("127.0.0.1", port), Handler)
    print(f"ARA 1438 Nebula Catalog at http://127.0.0.1:{port}")
    srv.serve_forever()
