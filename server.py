"""Small demo HTTP service. In-memory metrics are reset on process restart."""
import os
import threading
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

lock = threading.Lock()
counts = {"200": 0, "503": 0}

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == "/metrics":
            with lock:
                body = "# HELP demo_requests_total Demo application requests.\n# TYPE demo_requests_total counter\n"
                body += "".join(f'demo_requests_total{{status="{status}"}} {value}\n' for status, value in counts.items())
            self.respond(200, body, "text/plain; version=0.0.4")
        elif self.path in ("/healthz", "/readyz"):
            self.respond(200, "ok\n")
        elif self.path == "/":
            status = 503 if os.getenv("DEMO_FAIL") == "1" else 200
            with lock:
                counts[str(status)] += 1
            self.respond(status, "temporarily unavailable\n" if status == 503 else "hello from the reliability lab\n")
        else:
            self.respond(404, "not found\n")
    def respond(self, status, body, content_type="text/plain"):
        data = body.encode()
        self.send_response(status)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

if __name__ == "__main__":
    ThreadingHTTPServer(("0.0.0.0", 8080), Handler).serve_forever()
