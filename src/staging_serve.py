"""Temporary HTTP fixture for staging hand-ins."""
import csv
import json
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path

with open('reports/scores.csv', newline='', encoding='utf-8') as file:
    scores = {row['Customer_ID']: float(row['p_buy']) for row in csv.DictReader(file)}
rounded = Path('round-scores').exists()

class Handler(BaseHTTPRequestHandler):
    def reply(self, code, body):
        self.send_response(code)
        self.send_header('Content-Type', 'application/json')
        self.end_headers()
        self.wfile.write(json.dumps(body).encode())

    def do_GET(self):
        self.reply(200, {'ok': True})

    def do_POST(self):
        try:
            ids = json.loads(self.rfile.read(int(self.headers['Content-Length'])))['customers']
        except (ValueError, KeyError, TypeError):
            ids = None
        if not isinstance(ids, list) or not 1 <= len(ids) <= 100 or not all(isinstance(x, str) for x in ids):
            self.reply(422, {'error': 'Invalid customers'})
            return
        for cid in ids:
            if cid not in scores:
                self.reply(404, {'error': f'Unknown customer: {cid}'})
                return
        self.reply(200, {'forecast_month': '2026-01', 'scores': [
            {'Customer_ID': cid, 'p_buy': round(scores[cid], 2) if rounded else scores[cid]} for cid in ids]})

HTTPServer(('127.0.0.1', 8000), Handler).serve_forever()
