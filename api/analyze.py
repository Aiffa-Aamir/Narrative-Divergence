from http.server import BaseHTTPRequestHandler
from urllib.parse import urlparse, parse_qs
import json
import sys
import os

sys.path.append(os.path.join(os.path.dirname(__file__), ".."))

from src.news_fetch import fetch_articles
from src.analyzer import run_full_analysis


class handler(BaseHTTPRequestHandler):
    def do_GET(self):
        query = parse_qs(urlparse(self.path).query)
        topic = query.get("topic", [""])[0].strip()

        if not topic:
            self._send(400, {"error": "Missing 'topic' query param"})
            return

        try:
            articles = fetch_articles(topic)
            if not articles:
                self._send(404, {"error": "No articles found for this topic"})
                return
            result = run_full_analysis(articles)
            self._send(200, result)
        except Exception as e:
            self._send(500, {"error": str(e)})

    def _send(self, status: int, payload: dict):
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Access-Control-Allow-Origin", "*")
        self.end_headers()
        self.wfile.write(json.dumps(payload).encode())


# Endpoint: GET /api/analyze?topic=your+topic
