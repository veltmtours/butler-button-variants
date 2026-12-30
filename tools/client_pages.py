"""
A client's own pages at butlerbutton.co: /offer-view/…, /pay/…, /voucher/… and
the rest, so the address a client sees after opening their link is ours.

The pages themselves are built by the app on veltmtours.com (its own repo).
This site asks that app for the page and hands it over with its scripts and
styles still loading from there; the page runs here, under this address. If the
app can't be reached, the visitor is sent to the same page over there, so a
client's link opens either way.

Links already sent to veltmtours.com are not touched by any of this.
"""
from __future__ import annotations

import os
import re
import urllib.request

APP = os.environ.get("CLIENT_PAGES_ORIGIN", "https://www.veltmtours.com").rstrip("/")
HERE = "https://www.butlerbutton.co"
TIMEOUT_S = 8
MAX_BYTES = 2_000_000

_ID = r"[A-Za-z0-9_-]"
PAGE = re.compile(
    rf"^/(?:(?:offer-view|itinerary-view|trip|voucher|cc-auth)/{_ID}{{6,100}}"
    rf"|pay/{_ID}{{6,80}}(?:/success)?"
    rf"|concierge/{_ID}{{4,64}}(?:/deals)?"
    r"|d/[^?#\s<>\"'\\]{3,400}"
    r"|terms|privacy)/?$"
)
PUBLIC = re.compile(r"^/(terms|privacy)/?$")

# Pictures and fonts the app's pages ask for by a path on "this" site.
FILE = re.compile(r"^/(?:(?:brand|fonts|lovable-uploads|concierge|team)/(?:[\w./ -]|%20)+|(?:[\w -]|%20)+)\.(?:png|jpe?g|svg|webp|gif|ico|woff2?|ttf|otf|webmanifest)$", re.I)


def is_page(path: str) -> bool:
    return ".." not in path and bool(PAGE.match(path))


def is_file(path: str) -> bool:
    return ".." not in path and bool(FILE.match(path))


def dress(html: str) -> str:
    """The app's page, ready to be served from this address."""
    html = re.sub(r'(\s(?:src|href)=")/(?!/)', rf"\1{APP}/", html)
    html = re.sub(r"<title>VELTM Tours - [^<]*</title>", "<title>ButlerButton</title>", html, count=1)
    html = re.sub(r'(<meta name="title" content=")VELTM Tours - [^"]*"', r'\1ButlerButton"', html, count=1)
    # A preview of a trip or deals page names its own address.
    html = re.sub(r'(<meta property="og:url" content=")https?://(?:www\.)?veltmtours\.com/', rf"\1{HERE}/", html, count=1)
    ours = '<link rel="icon" type="image/svg+xml" href="/assets/logo.svg">'
    html = re.sub(r'<link rel="icon"[^>]*>', ours, html, count=1)
    return re.sub(r'\s*<link rel="icon" type="image/png"[^>]*>', "", html)


def answer(path: str, query: str) -> tuple[int, dict, bytes]:
    """Status, headers and body for a client's page."""
    there = APP + path + (f"?{query}" if query else "")
    private = {} if PUBLIC.match(path) else {"X-Robots-Tag": "noindex, nofollow"}
    try:
        req = urllib.request.Request(there, headers={"Accept": "text/html", "User-Agent": "butlerbutton.co"})
        with urllib.request.urlopen(req, timeout=TIMEOUT_S) as resp:
            kind = resp.headers.get("Content-Type", "")
            html = resp.read(MAX_BYTES).decode("utf-8")
        if "text/html" not in kind or 'id="root"' not in html:
            raise ValueError("not the app's page")
    except Exception as exc:  # noqa: BLE001
        print(f"[client-pages] {type(exc).__name__}", flush=True)  # never the address itself
        return 302, {**private, "Cache-Control": "no-store", "Location": there}, b""
    return 200, {**private, "Cache-Control": "no-store", "Content-Type": "text/html; charset=utf-8"}, dress(html).encode()
