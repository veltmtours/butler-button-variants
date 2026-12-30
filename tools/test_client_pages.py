#!/usr/bin/env python3
"""
Clients' own pages (tools/client_pages.py), through a real tools/serve.py that
asks a stand-in app.

    python3 tools/test_client_pages.py
"""
from __future__ import annotations

import http.client
import os
import subprocess
import sys
import tempfile
import threading
import time
import unittest
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OFFER = "/offer-view/11111111-2222-4333-8444-555555555555"
PAGE = """<!DOCTYPE html><html><head>
    <link rel="icon" type="image/png" sizes="32x32" href="/favicon-32x32.png" />
    <link rel="icon" type="image/png" sizes="16x16" href="/favicon-16x16.png" />
    <title>VELTM Tours - Butler Button Concierge</title>
    <link rel="dns-prefetch" href="//images.unsplash.com" />
    <meta property="og:url" content="https://www.veltmtours.com/trip/abc" />
    <script type="module" crossorigin src="/assets/main-1.js"></script>
</head><body><div id="root"></div></body></html>"""


class App(BaseHTTPRequestHandler):
    down = False
    asked: list[str] = []

    def do_GET(self):  # noqa: N802
        App.asked.append(self.path)
        self.send_response(500 if App.down else 200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.end_headers()
        self.wfile.write(PAGE.encode())

    def log_message(self, *a):  # noqa: ANN002
        pass


class ClientPages(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.app = ThreadingHTTPServer(("127.0.0.1", 0), App)
        cls.origin = f"http://127.0.0.1:{cls.app.server_port}"
        threading.Thread(target=cls.app.serve_forever, daemon=True).start()
        cls.port = 18474
        cls.log = tempfile.TemporaryFile()
        cls.site = subprocess.Popen(
            [sys.executable, "tools/serve.py", str(cls.port)], cwd=ROOT, stdout=cls.log, stderr=cls.log,
            env={**os.environ, "WEB_ROOT": "proposed", "INDEX_FILE": "index.html", "CLIENT_PAGES_ORIGIN": cls.origin})
        for _ in range(50):
            try:
                cls.get("/hotels")
                return
            except OSError:
                time.sleep(0.1)
        raise RuntimeError("the site did not start")

    @classmethod
    def tearDownClass(cls):
        cls.site.terminate()
        cls.site.wait()
        cls.app.shutdown()
        cls.app.server_close()
        cls.log.close()

    def setUp(self):
        App.down = False
        App.asked.clear()

    @classmethod
    def get(cls, path, method="GET"):
        c = http.client.HTTPConnection("127.0.0.1", cls.port, timeout=15)
        c.request(method, path)
        r = c.getresponse()
        body = r.read().decode("utf-8", "replace")
        c.close()
        return r, body

    def test_the_page_is_shown_here_with_its_scripts_from_the_app(self):
        r, body = self.get(OFFER + "?x=1")
        self.assertEqual(r.status, 200)
        self.assertEqual(App.asked, [OFFER + "?x=1"])
        self.assertIn(f'src="{self.origin}/assets/main-1.js"', body)
        self.assertIn("<title>ButlerButton</title>", body)
        self.assertIn('href="//images.unsplash.com"', body)
        self.assertIn('content="https://www.butlerbutton.co/trip/abc"', body)
        self.assertNotIn("favicon", body)
        self.assertIn("noindex", r.getheader("X-Robots-Tag"))
        self.assertEqual(r.getheader("Cache-Control"), "no-store")

    def test_every_kind_of_client_page(self):
        for p in ("/itinerary-view/abcdef1", "/trip/abcdefgh", "/voucher/abcdef1", "/pay/VLT123456", "/pay/VLT123456/success",
                  "/cc-auth/abcdef0123456789", "/d/bot-console-files/x/17_Plan.pdf", "/concierge/ab12cd34", "/concierge/ab12cd34/deals"):
            self.assertEqual(self.get(p)[0].status, 200, p)
        for p in ("/terms", "/privacy"):
            r, _ = self.get(p)
            self.assertEqual((r.status, r.getheader("X-Robots-Tag")), (200, None), p)

    def test_nothing_else_of_the_app_is_shown(self):
        for p in ("/admin", "/login", "/offer-view/", "/offer-view/../admin", "/settle/abcdef12345", "/d/../admin"):
            self.assertEqual(self.get(p)[0].status, 404, p)
        self.assertEqual(App.asked, [])

    def test_our_own_pages_are_as_before(self):
        for p in ("/", "/plan", "/hotels", "/my-trip", "/trips/italy/", "/assets/logo.svg"):
            self.assertEqual(self.get(p)[0].status, 200, p)
        self.assertEqual(App.asked, [])

    def test_the_client_still_gets_the_page_when_the_app_does_not_answer(self):
        App.down = True
        r, _ = self.get(OFFER)
        self.assertEqual((r.status, r.getheader("Location")), (302, self.origin + OFFER))

    def test_pictures_come_from_the_app(self):
        r, _ = self.get("/brand/butler-button-logo.png")
        self.assertEqual((r.status, r.getheader("Location")), (302, self.origin + "/brand/butler-button-logo.png"))
        self.assertEqual(r.getheader("Access-Control-Allow-Origin"), "*")

    def test_a_picture_with_a_space_in_its_name(self):
        r, _ = self.get("/Butler%20Button.png")
        self.assertEqual((r.status, r.getheader("Location")), (302, self.origin + "/Butler%20Button.png"))

    def test_a_clients_address_is_never_written_down(self):
        self.get("/voucher/a-secret-token-1")
        self.get("/pay-w3hq8tzn5c")
        time.sleep(0.2)
        self.log.seek(0)
        seen = self.log.read().decode()
        self.assertNotIn("a-secret-token-1", seen)
        self.assertNotIn("w3hq8tzn5c", seen)


if __name__ == "__main__":
    unittest.main()
