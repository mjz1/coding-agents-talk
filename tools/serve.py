#!/usr/bin/env python3
"""Preview server for the deck. Sends no-store headers so the browser pane never shows a stale deck.html or asset.
Also serves poll-live.json from tools/poll_watch.py (204 when the watcher is not running)."""
import sys
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

class NoCache(SimpleHTTPRequestHandler):
    def do_GET(self):
        # live survey results: no watcher running means "nothing new" (204), not a 404 in the console
        if self.path.split('?')[0] == '/poll-live.json' and not (root / 'poll-live.json').exists():
            self.send_response(204); self.end_headers(); return
        super().do_GET()

    def end_headers(self):
        self.send_header('Cache-Control', 'no-store, max-age=0')
        super().end_headers()

port = int(sys.argv[1]) if len(sys.argv) > 1 else 8765
root = Path(__file__).resolve().parent.parent
ThreadingHTTPServer(('127.0.0.1', port), partial(NoCache, directory=str(root))).serve_forever()
