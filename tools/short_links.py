"""
Short links clients are sent: https://www.butlerbutton.co/flights-k7m4x9q2wd

The database says where a code goes (open_short_link, which knows nothing about
codes that don't exist). A person's browser is sent straight on to their private
page. A phone or chat app that only wants a preview gets a small page that says
what the link opens; the private page itself is not opened for it, so a preview
is not counted as the client looking.

veltmtours.com opens the same codes: server/shortLink.js in its own repo. Keep
the two alike.
"""
from __future__ import annotations

import json
import os
import re
import urllib.request
from html import escape

PATH = re.compile(r"^/[a-z]{3,12}-([bcdfghjkmnpqrstvwxyz2-9]{10})/?$", re.I)
TARGET = re.compile(r"^https://www\.(veltmtours\.com|butlerbutton\.co)/[^\s<>\"'\\]+$")

SUPABASE_URL = os.environ.get("SUPABASE_URL", "https://glhbwpfkykycexyygwjj.supabase.co").rstrip("/")
# The project's public (anon) key, the one every page of veltmtours.com already carries.
SUPABASE_KEY = os.environ.get(
    "SUPABASE_ANON_KEY",
    "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZSIsInJlZiI6ImdsaGJ3cGZreWt5Y2V4eXlnd2pqIiwicm9sZSI6ImFub24iLCJpYXQiOjE3NDM5NDYzMTcsImV4cCI6MjA1OTUyMjMxN30.k1acAq6Khe47kwZThROWypCfj-S4-zTVIBFOxy86DFU",
)
TIMEOUT_S = 5

ABOUT = {
    "flights": "Compare your flights and pick the one you like.",
    "hotels": "Compare your hotels and pick the one you like.",
    "quote": "See your options and pick the one you like.",
    "itinerary": "Your trip, day by day.",
    "trip": "Your days and your vouchers in one place.",
    "pay": "Check the details and pay securely.",
    "voucher": "Open or save your voucher.",
    "file": "Open or save your document.",
    "card": "Fill in your details securely.",
    "stay": "Everything for your stay.",
    "deals": "Offers for guests nearby.",
    "plan": "Your trip, day by day.",
}

HEADERS = {
    "Cache-Control": "no-store",
    "X-Robots-Tag": "noindex, nofollow",
    "Referrer-Policy": "no-referrer",
    "Vary": "Sec-Fetch-Mode, User-Agent",
}

_STYLE = (
    "<style>body{margin:0;min-height:100vh;display:grid;place-items:center;background:#f7f2ea;color:#0a0908;"
    'font:17px/1.5 -apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,Arial,sans-serif;text-align:center}'
    "main{padding:28px;max-width:420px}h1{font-size:23px;line-height:1.25;margin:0 0 10px}p{margin:0 0 22px;color:#5b534b}"
    "a.b{display:inline-block;background:#f0501e;color:#0a0908;text-decoration:none;font-weight:600;padding:14px 26px;"
    "border-radius:999px}small a{color:#0a0908}</style>"
)


def code_in(path: str) -> str | None:
    """The code in a short link's path, or None for any other page."""
    m = PATH.match(path)
    return m.group(1).lower() if m else None


# Apps that fetch a preview (iMessage calls itself facebookexternalhit and
# Twitterbot, and loads the page like a browser would).
PREVIEW_AGENT = re.compile(
    r"bot\b|facebookexternalhit|facebot|whatsapp|telegram|slack|discord|skype|snapchat|preview|crawler|spider|embed", re.I
)


def visit_kind(headers) -> str:
    """preview: an app that wants a preview. browser: a person opening the link.
    unsure: an older browser, or an app that doesn't say."""
    if PREVIEW_AGENT.search(headers.get("User-Agent") or ""):
        return "preview"
    if headers.get("Sec-Fetch-Mode") == "navigate" and headers.get("Sec-Fetch-Dest", "document") == "document":
        return "browser"
    return "unsure"


def look_up(code: str) -> dict | None:
    """Where the code goes, or None when it doesn't exist or was stopped. Raises when we can't tell."""
    req = urllib.request.Request(
        f"{SUPABASE_URL}/rest/v1/rpc/open_short_link",
        data=json.dumps({"p_code": code}).encode(),
        headers={
            "Content-Type": "application/json",
            "Accept": "application/json",
            "apikey": SUPABASE_KEY,
            "Authorization": f"Bearer {SUPABASE_KEY}",
        },
    )
    with urllib.request.urlopen(req, timeout=TIMEOUT_S) as resp:
        found = json.loads(resp.read() or b"null")
    if not isinstance(found, dict) or not TARGET.match(str(found.get("target") or "")):
        return None
    word = found.get("word") if found.get("word") in ABOUT else "file"
    return {
        "target": found["target"],
        "title": str(found.get("title") or "").strip()[:120] or "Your trip",
        "word": word,
        "site": "butlerbutton.co" if found.get("site") == "butlerbutton.co" else "veltmtours.com",
    }


def _shell(head: str, body: str) -> bytes:
    return (
        '<!doctype html>\n<html lang="en">\n<head>\n<meta charset="utf-8">\n'
        '<meta name="viewport" content="width=device-width, initial-scale=1">\n'
        '<meta name="robots" content="noindex, nofollow">\n'
        f"{head}\n{_STYLE}\n</head>\n<body><main>{body}</main></body>\n</html>\n"
    ).encode("utf-8")


def preview_page(link: dict, code: str, follow: bool = False) -> bytes:
    """What a preview reads. With follow, a browser that opens it goes on by itself."""
    ours = link["site"] == "butlerbutton.co"
    brand = "ButlerButton" if ours else "VELTM Tours"
    image = (
        f"https://www.butlerbutton.co/assets/link-previews/{link['word']}.png"
        if ours
        else f"https://www.veltmtours.com/brand/link-previews/{link['word']}.png"
    )
    title, about, target = escape(link["title"]), escape(ABOUT[link["word"]]), escape(link["target"])
    url = f"https://www.{link['site']}/{link['word']}-{code}"
    script = json.dumps(link["target"]).replace("<", "\\u003c")
    return _shell(
        f"<title>{title} | {brand}</title>\n"
        f'<meta name="description" content="{about}">\n'
        '<meta property="og:type" content="website">\n'
        f'<meta property="og:site_name" content="{brand}">\n'
        f'<meta property="og:title" content="{title}">\n'
        f'<meta property="og:description" content="{about}">\n'
        f'<meta property="og:url" content="{url}">\n'
        f'<meta property="og:image" content="{image}">\n'
        '<meta property="og:image:width" content="1200">\n<meta property="og:image:height" content="630">\n'
        '<meta name="twitter:card" content="summary_large_image">\n'
        f'<meta name="twitter:title" content="{title}">\n'
        f'<meta name="twitter:description" content="{about}">\n'
        f'<meta name="twitter:image" content="{image}">'
        + (f"\n<script>location.replace({script})</script>" if follow else ""),
        f'<h1>{title}</h1><p>{about}</p><a class="b" href="{target}" rel="nofollow">Open</a>',
    )


def problem_page(retry: bool) -> bytes:
    """A code that doesn't exist or was stopped, or a moment when we can't tell."""
    head, title, line = (
        ("Please try again", "This page is taking too long", "Please open the link again in a minute.")
        if retry
        else ("This link has ended", "This link doesn’t open any more", "We can send you a new one right away.")
    )
    return _shell(
        f"<title>{head}</title>",
        f'<h1>{title}</h1><p>{line}</p><a class="b" href="sms:+18555031555">Text us</a>'
        '<p style="margin:18px 0 0"><small>Or write to <a href="mailto:occ@butlerbutton.co">occ@butlerbutton.co</a></small></p>',
    )


def answer(code: str, headers) -> tuple[int, dict, bytes]:
    """Status, headers and body for one short link."""
    try:
        link = look_up(code)
    except Exception as exc:  # noqa: BLE001
        print(f"[short-links] {type(exc).__name__}", flush=True)  # never the link itself
        return 503, {**HEADERS, "Content-Type": "text/html; charset=utf-8"}, problem_page(True)
    if link is None:
        return 404, {**HEADERS, "Content-Type": "text/html; charset=utf-8"}, problem_page(False)
    visit = visit_kind(headers)
    if visit == "browser":
        return 302, {**HEADERS, "Location": link["target"]}, b""
    return 200, {**HEADERS, "Content-Type": "text/html; charset=utf-8"}, preview_page(link, code, follow=visit == "unsure")
