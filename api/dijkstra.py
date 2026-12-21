from http.server import BaseHTTPRequestHandler
from urllib.parse import parse_qs, urlparse
import json
import os
import sys

sys.path.append(os.path.dirname(os.path.dirname(__file__)))
import logic

GRAF, INFO = logic.bangun_graf()


class handler(BaseHTTPRequestHandler):
    def do_GET(self):
        asal = parse_qs(urlparse(self.path).query).get("asal", ["v0"])[0]
        hasil = logic.cari_masjid_alternatif(GRAF, INFO, asal)
        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.end_headers()
        self.wfile.write(json.dumps({"top5": hasil}).encode())
