#!/usr/bin/env python3
"""
Short links (tools/short_links.py), through a real tools/serve.py that asks a
stand-in database.

    python3 tools/test_short_links.py
"""
from __future__ import annotations

import http.client
import json
import os
import subprocess
import sys
import threading
import time
import unittest
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
OFFER = "https://www.veltmtours.com/offer-view/11111111-2222-4333-8444-555555555555"
ROWS = {
    "k7m4x9q2wd": {"target": OFFER, "title": "Sam's <b>flight</b> options", "word": "flights", "site": "butlerbutton.co"},
    "w3hq8tzn5c": {"target": "https://evil.example/pay", "title": "x", "word": "pay", "site": "butlerbutton.co"},
}
PERSON = {"User-Agent": "Mozilla/5.0 (iPhone) Safari", "Sec-Fetch-Mode": "navigate", "Sec-Fetch-Dest": "document"}
IMESSAGE = {**PERSON, "User-Agent": "Mozilla/5.0 (Macintosh) facebookexternalhit/1.1 Facebot Twitterbot/1.0"}


class Database(BaseHTTPRequestHandler):
    down = False

    def do_POST(self):  # noqa: N802
        code = json.loads(self.rfile.read(int(self.headers["Content-Length"])))["p_code"]
        body = json.dumps(ROWS.get(code)).encode()
        self.send_response(500 if Database.down else 200)
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, *a):  # noqa: ANN002
        pass


class ShortLinks(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.db = ThreadingHTTPServer(("127.0.0.1", 0), Database)
        threading.Thread(target=cls.db.serve_forever, daemon=True).start()
        cls.port = 18473
        env = {**os.environ, "WEB_ROOT": "proposed", "INDEX_FILE": "index.html",
               "SUPABASE_URL": f"http://127.0.0.1:{cls.db.server_port}"}
        cls.site = subprocess.Popen([sys.executable, "tools/serve.py", str(cls.port)], cwd=ROOT, env=env,
                                    stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        for _ in range(50):
            try:
                cls.get("/hotels")
                return
            except OSError:
                time.sleep(0.1)

    @classmethod
    def tearDownClass(cls):
        cls.site.terminate()
        cls.site.wait()
        cls.db.shutdown()

    @classmethod
    def get(cls, path, headers=None, method="GET"):
        c = http.client.HTTPConnection("127.0.0.1", cls.port, timeout=5)
        c.request(method, path, headers=headers or {})
        r = c.getresponse()
        return r.status, dict(r.getheaders()), r.read().decode("utf-8", "replace")

    def test_a_person_goes_straight_to_their_page(self):
        for path in ("/flights-k7m4x9q2wd", "/flights-k7m4x9q2wd/", "/flights-K7M4X9Q2WD", "/flights-k7m4x9q2wd?utm_source=x"):
            status, headers, _ = self.get(path, PERSON)
            self.assertEqual((status, headers["Location"]), (302, OFFER), path)
            self.assertEqual(headers["Cache-Control"], "no-store")

    def test_a_preview_reads_the_name_and_opens_nothing(self):
        for agent in (IMESSAGE, {"User-Agent": "WhatsApp/2.24"}):
            status, headers, page = self.get("/flights-k7m4x9q2wd", agent)
            self.assertEqual(status, 200)
            self.assertIn('og:title" content="Sam&#x27;s &lt;b&gt;flight&lt;/b&gt; options"', page)
            self.assertIn("/assets/link-previews/flights.png", page)
            self.assertNotIn("<script>", page)
            self.assertIn("noindex", headers["X-Robots-Tag"])

    def test_an_older_browser_still_gets_there(self):
        _, _, page = self.get("/flights-k7m4x9q2wd", {"User-Agent": "Mozilla/5.0 (iPhone; CPU iPhone OS 15_0) Safari"})
        self.assertIn(f'location.replace("{OFFER}")', page)

    def test_head_has_no_body(self):
        self.assertEqual(self.get("/flights-k7m4x9q2wd", {"User-Agent": "WhatsApp/2"}, "HEAD")[2], "")

    def test_a_code_we_never_made_or_stopped(self):
        status, _, page = self.get("/pay-bbbbbbbbbb", PERSON)
        self.assertEqual(status, 404)
        self.assertIn("Text us", page)

    def test_never_anywhere_but_our_own_sites(self):
        self.assertEqual(self.get("/pay-w3hq8tzn5c", PERSON)[0], 404)

    def test_the_database_is_down(self):
        Database.down = True
        try:
            self.assertEqual(self.get("/flights-k7m4x9q2wd", PERSON)[0], 503)
        finally:
            Database.down = False

    def test_ordinary_pages_are_untouched(self):
        self.assertEqual(self.get("/hotels", PERSON)[0], 200)
        self.assertEqual(self.get("/", PERSON)[0], 200)
        self.assertEqual(self.get("/trips", PERSON)[0], 301)
        self.assertEqual(self.get("/nothing-here", PERSON)[0], 404)

    def test_every_kind_has_its_picture(self):
        sys.path.insert(0, HERE)
        import short_links

        for word in short_links.ABOUT:
            self.assertEqual(self.get(f"/assets/link-previews/{word}.png")[0], 200, word)


if __name__ == "__main__":
    unittest.main()
