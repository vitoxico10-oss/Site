#!/usr/bin/env python3
"""Local preview of the public build with security headers and a real 404.
Run through the Claude preview configuration, not a background shell server.
"""
import argparse
from fnmatch import fnmatch
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parent


def parse_headers(path):
    groups, current = [], None
    for line in path.read_text().splitlines():
        if not line.strip() or line.lstrip().startswith("#"): continue
        if not line.startswith((" ", "\t")):
            current = [line.strip(), []]
            groups.append(current)
        elif current and ":" in line:
            key, value = line.strip().split(":", 1)
            current[1].append((key, value.strip()))
    return groups


class Handler(SimpleHTTPRequestHandler):
    def __init__(self, *args, directory, **kwargs):
        self.public_root = Path(directory)
        self.rules = parse_headers(self.public_root / "_headers")
        super().__init__(*args, directory=directory, **kwargs)

    def handle(self):
        try:
            super().handle()
        except (BrokenPipeError, ConnectionResetError):
            # A browser can cancel a response during navigation; do not report
            # that disconnect as an application failure. Other errors still surface.
            pass

    def end_headers(self):
        request_path = self.path.split("?", 1)[0]
        values = {}
        for pattern, headers in self.rules:
            if fnmatch(request_path, pattern):
                for key, value in headers: values[key] = value
        for key, value in values.items(): self.send_header(key, value)
        super().end_headers()

    def do_GET(self):
        path = self.path.split("?", 1)[0]
        language_error = path.strip("/").split("/")
        if len(language_error) == 2 and language_error[0] in ("pt", "en", "fr", "es", "ru") and language_error[1] == "404":
            body = (self.public_root / language_error[0] / "404" / "index.html").read_bytes()
            self.send_response(404)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)
            return
        if path == "/404.html":
            self.send_error(404)
            return
        super().do_GET()

    def send_error(self, code, message=None, explain=None):
        if code != 404:
            return super().send_error(code, message, explain)
        body = (self.public_root / "404.html").read_bytes()
        self.send_response(404)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.send_header("X-Robots-Tag", "noindex, follow")
        self.end_headers()
        if self.command != "HEAD": self.wfile.write(body)

    def list_directory(self, path):
        self.send_error(404)
        return None


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--port", type=int, default=8631)
    parser.add_argument("--directory", default="public")
    args = parser.parse_args()
    directory = (ROOT / args.directory).resolve()
    if ROOT not in directory.parents or not (directory / ".arsopi-generated").is_file():
        raise SystemExit("Generate the public build before starting its preview")
    def factory(*values, **kwargs):
        return Handler(*values, directory=str(directory), **kwargs)
    server = ThreadingHTTPServer(("127.0.0.1", args.port), factory)
    print(f"Public site preview ready at http://127.0.0.1:{args.port}", flush=True)
    try: server.serve_forever()
    except KeyboardInterrupt: pass
    finally: server.server_close()


if __name__ == "__main__": main()
