"""Serve three local files and one strict JSON action. No general file access or proxy."""
from __future__ import annotations

from collections.abc import Callable
from http.server import BaseHTTPRequestHandler, HTTPServer
import json
from pathlib import Path
import secrets
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
ASSETS = {"/": ("index.html", "text/html"), "/app.js": ("app.js", "text/javascript"),
          "/style.css": ("style.css", "text/css")}
MAX_BODY = 65_536
Record = dict[str, Any]


class Invalid(ValueError):
    """Only fixed reason codes may be returned to a reader."""


def require(test: object, reason: str = "invalid_input") -> None:
    if not test:
        raise Invalid(reason)


def exact(obj: object, fields: str) -> Record:
    require(isinstance(obj, dict) and set(obj) == set(fields.split()), "unexpected_fields")
    assert isinstance(obj, dict)
    return obj


def integer(n: object, lo: int, hi: int) -> int:
    if type(n) is not int or n < lo or n > hi:
        raise Invalid("invalid_integer")
    return n


def decode(raw: bytes, limit: int = MAX_BODY) -> Record:
    def unique(pairs: list[tuple[str, Any]]) -> Record:
        require(len(pairs) == len(dict(pairs)), "repeated_field")
        return dict(pairs)

    def reject(_: str) -> None:
        raise Invalid("invalid_number")

    require(0 < len(raw) <= limit, "input_size")
    try:
        obj = json.loads(raw.decode("utf8"), object_pairs_hook=unique,
                         parse_float=reject, parse_constant=reject)
        json.dumps(obj, ensure_ascii=False).encode("utf8")
    except (ValueError, RecursionError):
        raise Invalid("invalid_json") from None
    if not isinstance(obj, dict):
        raise Invalid("invalid_request")
    return obj


def serve(action: Callable[[Record], Record], port: int = 0) -> HTTPServer:
    nonce = secrets.token_hex(24)

    class Handler(BaseHTTPRequestHandler):
        server_version = "Local"
        sys_version = ""

        def log_message(self, format: str, *args: Any) -> None:
            pass

        def setup(self) -> None:
            super().setup()
            self.connection.settimeout(3)

        def reply(self, code: int, raw: bytes, mime: str = "application/json") -> None:
            self.send_response(code)
            self.send_header("Content-Type", mime + "; charset=utf-8")
            self.send_header("Content-Length", str(len(raw)))
            self.send_header("Cache-Control", "no-store")
            self.send_header("X-Content-Type-Options", "nosniff")
            self.send_header("Referrer-Policy", "no-referrer")
            self.send_header("Content-Security-Policy", "default-src 'none'; script-src 'self'; style-src 'self'; "
                             "connect-src 'self'; base-uri 'none'; form-action 'none'; frame-ancestors 'none'")
            self.send_header("Cross-Origin-Resource-Policy", "same-origin")
            self.end_headers()
            self.wfile.write(raw)

        def do_GET(self) -> None:
            if self.headers.get_all("Host") != [authority] or self.path not in ASSETS:
                self.reply(404, b"{}")
                return
            name, mime = ASSETS[self.path]
            raw = (ROOT / "web" / name).read_bytes()
            if name == "index.html":
                raw = raw.replace(b"FORM_NONCE", nonce.encode("ascii"))
            self.reply(200, raw, mime)

        def do_POST(self) -> None:
            if (self.path != "/inspect" or self.headers.get_all("Host") != [authority]
                    or self.headers.get_all("Origin") != ["http://" + authority]
                    or self.headers.get_all("X-Local-Form") != [nonce]
                    or self.headers.get_all("Content-Type") != ["application/json"]
                    or self.headers.get_all("Transfer-Encoding")
                    or len(self.headers.get_all("Content-Length", [])) != 1):
                self.reply(403, b'{"error":"denied"}')
                return
            try:
                size = int(self.headers.get("Content-Length", "-1"))
                require(0 < size <= MAX_BODY, "input_size")
                raw = self.rfile.read(size)
                require(len(raw) == size, "invalid_request")
                result = action(decode(raw))
                self.reply(200, json.dumps(result, allow_nan=False, sort_keys=True).encode())
            except Invalid as exc:
                self.reply(400, json.dumps({"error": str(exc)}).encode())
            except (OSError, ValueError, TypeError, IndexError, KeyError, OverflowError, RecursionError):
                self.reply(400, b'{"error":"invalid_request"}')

    class LocalOnly(HTTPServer):
        def handle_error(self, request: Any, client_address: Any) -> None:
            return

    app = LocalOnly(("127.0.0.1", integer(port, 0, 65535)), Handler)
    authority = f"127.0.0.1:{app.server_port}"
    return app


def listen(action: Callable[[Record], Record], port: int) -> None:
    with serve(action, port) as server:
        print(f"Open http://127.0.0.1:{server.server_port}/   Ctrl+C to close.", flush=True)
        server.serve_forever()
