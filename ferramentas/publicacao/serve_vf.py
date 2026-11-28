"""Serve VIDEOS FINAIS on 127.0.0.1:8765 with CORS so the Studio tab can fetch the files."""

import functools
import http.server

ROOT = r"C:\Users\VINICIUS\Videos\MEUS PROJETOS\Canal dark Orixas\VIDEOS FINAIS"
ORIGINS = {"https://studio.youtube.com", "https://www.youtube.com"}


class H(http.server.SimpleHTTPRequestHandler):
    def end_headers(self):
        o = self.headers.get("Origin")
        if o in ORIGINS:
            self.send_header("Access-Control-Allow-Origin", o)
            self.send_header("Access-Control-Allow-Private-Network", "true")
            self.send_header("Access-Control-Allow-Headers", "*")
        super().end_headers()

    def do_OPTIONS(self):
        self.send_response(204)
        self.end_headers()


http.server.ThreadingHTTPServer(
    ("127.0.0.1", 8765), functools.partial(H, directory=ROOT)
).serve_forever()
