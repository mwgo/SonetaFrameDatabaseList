#!/usr/bin/env python3
"""
Prosty serwer HTTP udostępniający plik DatabaseList.json pod ścieżką /DatabaseList.

Uruchomienie:
    python3 server.py
    python3 server.py 8080          # z podaniem portu
    PORT=8080 python3 server.py     # port przez zmienną środowiskową

Plik DatabaseList.json jest odczytywany z dysku przy każdym żądaniu,
więc zmiany wprowadzone przez administratora są widoczne natychmiast.
"""

import json
import os
import sys
from http.server import HTTPServer, BaseHTTPRequestHandler

JSON_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "DatabaseList.json")


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == "/DatabaseList":
            try:
                with open(JSON_FILE, "r", encoding="utf-8") as f:
                    data = f.read()
                # Validate JSON
                json.loads(data)
            except FileNotFoundError:
                self.send_error(404, "DatabaseList.json not found on server")
                return
            except json.JSONDecodeError as e:
                self.send_error(500, f"Invalid JSON in DatabaseList.json: {e}")
                return

            self.send_response(200)
            self.send_header("Content-Type", "application/json; charset=utf-8")
            self.send_header("Access-Control-Allow-Origin", "*")
            self.end_headers()
            self.wfile.write(data.encode("utf-8"))
        else:
            self.send_error(404, "Not Found")

    def do_OPTIONS(self):
        self.send_response(204)
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Access-Control-Allow-Methods", "GET, OPTIONS")
        self.send_header("Access-Control-Allow-Headers", "Content-Type")
        self.end_headers()


def main():
    port = int(sys.argv[1]) if len(sys.argv) > 1 else int(os.environ.get("PORT", 5000))
    server = HTTPServer(("0.0.0.0", port), Handler)
    print(f"Serwer nasłuchuje na http://0.0.0.0:{port}")
    print(f"Zasób dostępny pod: http://localhost:{port}/DatabaseList")
    print(f"Plik JSON: {JSON_FILE}")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nZatrzymano serwer.")
        server.server_close()


if __name__ == "__main__":
    main()
