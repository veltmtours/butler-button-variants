#!/usr/bin/env python3
"""
Builds the sample itinerary pages and their PDFs:

    proposed/trips/<trip>/index.html
    proposed/trips/<trip>/ButlerButton-<Trip>-Itinerary.pdf

Run it after changing a plan below, or a price on the home page:

    python3 tools/build_trips.py            # pages and PDFs
    python3 tools/build_trips.py --pages    # pages only, no extra packages

Prices are written in ONE place, the sample-trip section of
proposed/index.html. This script reads them from there, and the tests fail if
a page falls out of step. The PDFs need WeasyPrint (pip install weasyprint)
and the fonts Instrument Serif, DM Mono and Inter installed.

Vietnam is a real past trip. Its plan comes from our own trip file and must
carry nothing that points to the travelers: no names, dates, hotel or ship
names, or booking references. The other three are ideas and must stay labeled
as ideas. Opening days and travel times were checked December 26, 2026.
"""
from __future__ import annotations

import html
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import trip_scenes  # noqa: E402

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
WEB = os.path.join(REPO, "proposed")
SITE = "https://www.butlerbutton.co"

# Each day: title, place, then (when, what, tag). Tag "in" = in the price,
# "extra" = costs extra, "" = free or up to you.
TRIPS = [
    {
        "slug": "vietnam", "name": "Vietnam", "real": True,
        "kicker": "A real trip we planned · December 2026",
        "title": "A week in Vietnam,", "accent": "for two.",
        "lead": "City days, a night on Ha Long Bay, an island stop and a day among the rivers of Ninh Binh.",
        "length": "7 days",
        "route": [("Hanoi", "3 nights"), ("Ha Long Bay", "1 night"), ("Cat Ba Island", "1 night"), ("Hanoi", "2 nights")],
        "days": [
            ("Land in Hanoi", "Hanoi", [
                ("Early morning", "Private car from the airport. The room is kept from the night before, so it’s ready when you land.", "in"),
                ("Day", "Car and driver for 8 hours. Suggested stops: Ho Chi Minh Complex, Temple of Literature, Hoa Lo Prison.", "in")]),
            ("Old Quarter and a photo shoot", "Hanoi", [
                ("Day", "Car and driver for 8 hours. Suggested stops: Tran Quoc Pagoda, Hoan Kiem Lake, the Old Quarter, Mega Grand World.", "in"),
                ("4 hours", "Photo shoot. The photographer meets you at the hotel.", "in")]),
            ("Sail into Ha Long Bay", "Ha Long Bay", [
                ("Morning", "Private car from Hanoi to the harbor.", "in"),
                ("Midday", "Board the ship. Sightseeing, activities on board and all meals.", "in"),
                ("Night", "Sleep on the bay.", "in")]),
            ("Ship to island", "Cat Ba Island", [
                ("Morning", "Off the ship, then a private car and ferry to Cat Ba.", "in"),
                ("Afternoon", "Ocean-view room at a 5-star resort. Rest of the day free.", "in")]),
            ("Back to the city", "Hanoi", [
                ("Late morning", "Private car and ferry back to Hanoi.", "in"),
                ("Evening", "Free.", "")]),
            ("Ninh Binh for the day", "Ninh Binh", [
                ("8 AM to 7 PM", "Private car from Hanoi and back.", "in"),
                ("Suggested stops", "Bai Dinh Pagoda, the Trang An boat trip, and Mua Caves: about 500 steps up to the view.", "")]),
            ("Fly home", "Hanoi", [
                ("Morning", "Breakfast and a slow start.", "in"),
                ("Later", "Private car to the airport.", "in")]),
        ],
        "in": ["5-star hotels in Hanoi and on Cat Ba Island", "Overnight cruise on Ha Long Bay, all meals", "Private car every day",
               "Hanoi sightseeing and a day in Ninh Binh", "4-hour photo shoot", "Breakfast every day"],
        "out": ["Flights", "Visas", "Lunches and dinners off the ship", "Tips and personal spending"],
        "know": [
            ("Mausoleum", "mornings only, closed Mondays and Fridays. Cover shoulders and knees."),
            ("Hanoi to Ha Long Bay", "about 2.5 to 3 hours by car."),
            ("Ninh Binh", "wear shoes you can climb in."),
        ],
        "cta": "Plan a trip like this, free",
    },
    {
        "slug": "italy", "name": "Italy", "real": False,
        "kicker": "Trip idea · Example for April 2027",
        "title": "Rome, Florence, Venice,", "accent": "by train.",
        "lead": "Three cities, two fast trains, and the two big tours booked before you land.",
        "length": "8 days",
        "route": [("Rome", "3 nights"), ("Florence", "2 nights"), ("Venice", "2 nights")],
        "days": [
            ("Arrive in Rome", "Rome", [
                ("On landing", "Private car to your hotel, about 30 to 40 minutes.", "in"),
                ("Evening", "First walk: Piazza Navona, the Pantheon, the Trevi Fountain.", "")]),
            ("The Colosseum", "Rome", [
                ("Morning", "Guided tour of the Colosseum. The Roman Forum and Palatine Hill are on the same ticket.", "in"),
                ("Evening", "Dinner in Trastevere, across the river.", "extra")]),
            ("The Vatican", "Rome", [
                ("Morning", "Vatican Museums and the Sistine Chapel, then St. Peter’s.", "extra"),
                ("Afternoon", "Free.", "")]),
            ("Fast train to Florence", "Florence", [
                ("Late morning", "Fast train from Rome, about 1.5 hours.", "in"),
                ("Afternoon", "The Duomo and the Ponte Vecchio on foot.", ""),
                ("Sunset", "The view from Piazzale Michelangelo.", "")]),
            ("The Uffizi", "Florence", [
                ("Morning", "Guided tour of the Uffizi: Botticelli, Leonardo, Michelangelo.", "in"),
                ("Afternoon", "Michelangelo’s David at the Accademia.", "extra")]),
            ("Fast train to Venice", "Venice", [
                ("Late morning", "Fast train from Florence, about 2 hours.", "in"),
                ("Afternoon", "St. Mark’s Square, then get lost on purpose.", ""),
                ("Evening", "Gondola ride.", "extra")]),
            ("Palace and islands", "Venice", [
                ("Morning", "The Doge’s Palace.", "extra"),
                ("Afternoon", "Water bus to Murano for glass and Burano for color. Burano is about 45 minutes out.", "extra")]),
            ("Fly home from Venice", "Venice", [
                ("Your last morning", "Coffee, then your ride to the airport.", "in")]),
        ],
        "in": ["7 hotel nights and city taxes", "Two fast trains", "Colosseum tour", "Uffizi tour", "Airport transfers"],
        "out": ["Flights", "Meals", "Anything marked “extra” in the plan"],
        "know": [
            ("Fly into Rome, home from Venice", "so you never double back."),
            ("Vatican Museums", "closed Sundays, except the last one of the month."),
            ("Uffizi and Accademia", "closed Mondays."),
            ("Your start day", "we pick it so nothing you want is closed."),
        ],
        "cta": "Plan my Italy trip, free",
    },
    {
        "slug": "hawaii", "name": "Hawaii", "real": False,
        "kicker": "Trip idea · Example for April 2027",
        "title": "A week on Oahu,", "accent": "beach first.",
        "lead": "One hotel in Waikiki, a car only on the two days you need it, and a luau in a green valley.",
        "length": "7 days",
        "route": [("Waikiki, Oahu", "6 nights")],
        "days": [
            ("Land in Honolulu", "Waikiki", [
                ("On landing", "Transfer to your Waikiki hotel.", "in"),
                ("Evening", "Feet in the sand for sunset.", "")]),
            ("Diamond Head", "Waikiki", [
                ("Early morning", "Hike to the top of the crater: 1.5 to 2 hours, steep, lots of stairs. Entry is $5 each.", "extra"),
                ("Afternoon", "Waikiki Beach, or a first surf lesson.", "extra")]),
            ("Pearl Harbor", "Honolulu", [
                ("Morning", "USS Arizona Memorial by boat. Free, with a $1 booking fee.", "extra"),
                ("Afternoon", "Free.", "")]),
            ("Car day: the east side", "East Oahu", [
                ("Morning", "Pick up the car. Makapuu Lighthouse Trail: paved, 2 miles there and back.", "in"),
                ("Afternoon", "Kailua Beach, then the Pali Lookout on the way home.", "")]),
            ("Car day: North Shore and luau", "North Shore", [
                ("Morning", "Drive up, 1 to 1.5 hours. Stop in Haleiwa.", "in"),
                ("Afternoon", "Waimea Valley: gardens and a waterfall.", "in"),
                ("5 PM", "Luau in the valley, with dinner and the show.", "in")]),
            ("Nothing planned", "Waikiki", [
                ("All day", "Pool, beach, shops. Or ask us for a snorkel sail.", "")]),
            ("Fly home", "Honolulu", [
                ("Before your flight", "Transfer to the airport.", "in")]),
        ],
        "in": ["6 nights in a Waikiki hotel, with taxes and resort fee", "Airport transfers", "Car for two days", "Luau, with Waimea Valley entry"],
        "out": ["Flights", "Other meals", "Gas and parking", "Anything marked “extra” in the plan"],
        "know": [
            ("USS Arizona", "seats open 8 weeks ahead and go fast. No bags allowed."),
            ("Diamond Head", "visitors from outside Hawaii must book a time."),
            ("Waimea Valley", "closed Mondays in April. The luau runs on weekdays."),
        ],
        "cta": "Plan my Hawaii trip, free",
    },
    {
        "slug": "iceland", "name": "Iceland", "real": False,
        "kicker": "Trip idea · Example for April 2027",
        "title": "Six days in Iceland,", "accent": "your own 4x4.",
        "lead": "Hot water on day one, waterfalls in the middle, and a walk on a glacier before you go home.",
        "length": "6 days",
        "route": [("Reykjavik", "3 nights"), ("Vik", "2 nights")],
        "days": [
            ("Land and float", "Reykjavik", [
                ("On landing", "Pick up your 4x4 at the airport.", "in"),
                ("Morning", "The Blue Lagoon, about 20 minutes away.", "in"),
                ("Afternoon", "On to Reykjavik and an easy evening.", "")]),
            ("The Golden Circle", "Day trip from Reykjavik", [
                ("All day", "Thingvellir, the Geysir hot springs and Gullfoss waterfall. About 140 miles, just over 3 hours of driving.", "in")]),
            ("A slow city day", "Reykjavik", [
                ("Morning", "Hallgrimskirkja church and the shops below it.", ""),
                ("Afternoon", "The old harbor, or a whale-watching boat.", "extra")]),
            ("Waterfalls on the way to Vik", "South Coast", [
                ("Morning", "Seljalandsfoss, about 1.5 hours from Reykjavik.", ""),
                ("Midday", "Skogafoss.", ""),
                ("Evening", "Sleep in Vik, by the black sand.", "in")]),
            ("Walk on a glacier", "Vik", [
                ("Morning", "Guided hike on Solheimajokull, about 4 hours. Crampons, ice axe and helmet are lent to you.", "in"),
                ("Afternoon", "The cliffs at Dyrholaey and the Reynisfjara viewpoint.", "")]),
            ("Fly home", "Vik to Keflavik", [
                ("Morning", "About 3 hours to the airport. Drop the car and fly.", "in")]),
        ],
        "in": ["5 hotel nights", "A 4x4 for the whole trip", "Blue Lagoon entry", "Guided glacier hike"],
        "out": ["Flights", "Meals", "Gas and parking", "Anything marked “extra” in the plan"],
        "know": [
            ("Blue Lagoon", "can close at short notice when a volcano nearby is active."),
            ("Reynisfjara beach", "storms cut it back in 2026. In November, visitors were kept to the viewpoint."),
            ("April roads", "snow is still possible, so check the road report each morning."),
            ("Glacier hike", "bring boots that cover your ankles."),
        ],
        "cta": "Plan my Iceland trip, free",
    },
]


def esc(text: str) -> str:
    return html.escape(text, quote=False)


def home() -> str:
    with open(os.path.join(WEB, "index.html"), encoding="utf-8") as f:
        return f.read()


def price(trip: dict, page: str) -> tuple[str, str, str]:
    """(price, who it covers, the small print), as the home page has them."""
    if trip["real"]:
        m = re.search(r'<p class="cost-n"><b>([^<]+)</b><span>([^<]+)</span></p>\s*<p class="cost-s">([^<]+)</p>', page)
        return m.group(1), m.group(2), m.group(3)
    m = re.search(rf"<h4>{trip['name']}</h4>.*?<div><b>([^<]+)</b>([^<]+)<", page, re.S)
    dates = re.search(r"Example prices are for ([^,]+), checked ([A-Z][a-z]+ \d+, \d{4})\.", page)
    return m.group(1), m.group(2).strip(), (
        f"An idea, not a past trip. Example price for {dates.group(1)}, checked {dates.group(2)}. Yours will depend on your dates.")


def scene(trip: dict, page: str) -> str:
    """The drawing, as SVG content for a 540x330 box. Vietnam's is the home page's own."""
    if trip["real"]:
        return re.search(r'<div class="trip-a">\s*<svg[^>]*>(.*?)</svg>', page, re.S).group(1).strip()
    return getattr(trip_scenes, trip["slug"])()


def pdf_name(trip: dict) -> str:
    return f"ButlerButton-{trip['name']}-Itinerary.pdf"


TAGS = {"in": '<i class="t-in">In the price</i>', "extra": '<i class="t-ex">Extra</i>', "": ""}


def tag(trip: dict, kind: str) -> str:
    # Everything in the Vietnam plan that cost money was in the price, so its days carry no tags.
    return "" if trip["real"] else TAGS[kind]


def days(trip: dict) -> str:
    out = []
    for n, (title, place, items) in enumerate(trip["days"], 1):
        rows = "".join(f"<li><b>{esc(when)}</b><p>{esc(what)} {tag(trip, kind)}</p></li>" for when, what, kind in items)
        out.append(f'<li class="day"><div class="day-n"><span>Day</span>{n}</div><div class="day-b"><h3>{esc(title)}</h3>'
                   f'<p class="day-p">{esc(place)}</p><ul>{rows}</ul></div></li>')
    return "\n        ".join(out)


def lists(trip: dict) -> tuple[str, str, str]:
    inc = "".join(f"<li>{esc(x)}</li>" for x in trip["in"])
    out = "".join(f"<li>{esc(x)}</li>" for x in trip["out"])
    know = "".join(f"<li><b>{esc(a)}:</b> {esc(b)}</li>" for a, b in trip["know"])
    return inc, out, know


ARROW = '<svg class="ic" viewBox="0 0 20 20" aria-hidden="true"><path d="M4 10h11M11 5l5 5-5 5"/></svg>'
DOWN = '<svg class="ic" viewBox="0 0 20 20" aria-hidden="true"><path d="M10 3v10M5.5 9l4.5 4.5L14.5 9M4 17h12"/></svg>'


def page_html(trip: dict, source: str) -> str:
    cost, who, note = price(trip, source)
    inc, out, know = lists(trip)
    url = f"{SITE}/trips/{trip['slug']}/"
    pdf = pdf_name(trip)
    route = "".join(f"<li><b>{esc(a)}</b><span>{b}</span></li>" for a, b in trip["route"])
    others = "".join(
        f'<li><a href="/trips/{t["slug"]}/"><svg viewBox="0 0 540 330" aria-hidden="true">{scene(t, source)}</svg>'
        f'<b>{t["name"]}</b><span>{t["length"]} · {"Real trip" if t["real"] else "Trip idea"}</span></a></li>'
        for t in TRIPS if t is not trip)
    stops = ", ".join(dict.fromkeys(a for a, _ in trip["route"]))
    kind = "A real trip we planned" if trip["real"] else "A trip idea"
    desc = f"{kind}, day by day: {trip['length']}, {stops}. See the full itinerary or download the PDF."
    plan_note = ("The plan as we booked it. Stops marked “suggested” were up to the travelers." if trip["real"]
                 else "One way to do it. We change anything you like.")
    return f"""<!doctype html>
<html lang="en">
<head>
<script src="/assets/ga.js"></script>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{trip['name']} itinerary, {trip['length']} | ButlerButton</title>
<meta name="description" content="{html.escape(desc)}">
<meta property="og:type" content="article">
<meta property="og:title" content="{trip['name']} itinerary, {trip['length']} | ButlerButton">
<meta property="og:description" content="{html.escape(desc)}">
<meta property="og:url" content="{url}">
<link rel="canonical" href="{url}">
<link rel="icon" type="image/svg+xml" href="/assets/logo.svg">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=Instrument+Serif:ital@0;1&family=DM+Mono:wght@400;500&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/trips/trips.css">
</head>
<body>
<!-- Built by tools/build_trips.py. Change the plan there, not here. -->
<header class="bar"><div class="wrap">
  <a class="brand" href="/"><img src="/assets/logo.svg" alt="">ButlerButton</a>
  <a class="go" href="/#plan">Plan my trip</a>
</div></header>

<main>
  <section class="top"><div class="wrap">
    <div class="top-t">
      <p class="eb">{esc(trip['kicker'])}</p>
      <h1>{esc(trip['title'])} <em>{esc(trip['accent'])}</em></h1>
      <p class="lead">{esc(trip['lead'])}</p>
      <p class="cost"><b>{esc(cost)}</b><span>{esc(who)}</span></p>
      <p class="btns"><a class="btn" href="{pdf}" download>Download the PDF{DOWN}</a><a class="pill" href="/#plan">{esc(trip['cta'])}</a></p>
    </div>
    <div class="top-a">
      <svg viewBox="0 0 540 330" role="img" aria-label="Drawing of {trip['name']}">{scene(trip, source)}</svg>
      <ul class="route">{route}</ul>
    </div>
  </div></section>

  <section class="plan"><div class="wrap">
    <div class="h"><h2>Day <em>by day.</em></h2><p>{plan_note}</p></div>
    <ol class="days">
        {days(trip)}
    </ol>
  </div></section>

  <section class="facts"><div class="wrap">
    <div class="boxes">
    <div class="box"><h2>In the price</h2><ul class="yes">{inc}</ul></div>
    <div class="box"><h2>Not in the price</h2><ul class="no">{out}</ul></div>
    <div class="box know"><h2>Good to know</h2><ul>{know}</ul></div>
    </div>
    <p class="note"><b>{esc(cost)}</b> {esc(who)}. {esc(note)}</p>
  </div></section>

  <section class="ask"><div class="wrap">
    <h2>Want one <em>like this?</em></h2>
    <p>Leave your name and number. A real planner texts you and makes your plan, free.</p>
    <p class="btns"><a class="btn" href="/#plan">{esc(trip['cta'])}{ARROW}</a><a class="pill" href="{pdf}" download>Download the PDF</a></p>
  </div></section>

  <section class="more"><div class="wrap">
    <h2>More <em>sample trips.</em></h2>
    <ul>{others}</ul>
  </div></section>
</main>

<footer><div class="wrap">
  <a class="brand" href="/"><img src="/assets/logo.svg" alt="">ButlerButton</a>
  <p><a href="tel:+18555031555">+1 855 503 1555</a><a href="mailto:occ@butlerbutton.co">Contact</a><a href="https://www.veltmtours.com/terms" target="_blank" rel="noopener noreferrer">Terms</a><a href="https://www.veltmtours.com/privacy" target="_blank" rel="noopener noreferrer">Privacy</a></p>
  <p class="c">© 2026 ButlerButton · VELTM Inc.</p>
</div></footer>
</body>
</html>
"""


SKY = {"vietnam": "#e6dcf7", "italy": "#fbe3d8", "hawaii": "#e6dcf7", "iceland": "#e6dcf7"}

PDF_CSS = """
@page{size:8.5in 11in;margin:.62in .7in .78in;background:#f5f1ea;
  @bottom-left{content:"ButlerButton";font:400 8pt "DM Mono";letter-spacing:.06em;color:#6b645b;padding-bottom:.2in}
  @bottom-right{content:counter(page) " / " counter(pages);font:400 8pt "DM Mono";color:#6b645b;padding-bottom:.2in}}
@page cover{margin:0;background:#0a0908;@bottom-left{content:none}@bottom-right{content:none}}
*{box-sizing:border-box}
body{margin:0;font:400 10.5pt/1.45 Inter;color:#1a1714}
h1,h2,h3{font-family:"Instrument Serif";font-weight:400;color:#0a0908;margin:0;letter-spacing:-.01em}
em{font-style:italic;color:#6b46c1}
ul,ol{list-style:none;margin:0;padding:0}p{margin:0}
.eb{font:400 9pt "DM Mono";letter-spacing:.07em;text-transform:uppercase;color:#c93c0f}
.cover{page:cover;position:relative;height:11in}
.sky{height:3.62in;padding:.7in .7in 0}
.logo{display:flex;align-items:center;gap:7pt;font:600 13pt Inter;color:#0a0908;margin-bottom:.5in}
.logo img{width:20pt;height:20pt}
.cover h1{font-size:50pt;line-height:1;margin-top:9pt}
.cover svg.art{display:block;width:8.5in;height:5.195in}
.foot{color:#f5f1ea;padding:.32in .7in 0}
.foot table{width:100%;border-collapse:collapse}
.foot td{vertical-align:top;padding:0}
.foot td:last-child{text-align:right}
.foot b{display:block;font:400 24pt/1.1 "Instrument Serif"}
.foot span{font:400 8.6pt "DM Mono";letter-spacing:.05em;text-transform:uppercase;color:#ffb59d}
.foot .rt{margin-top:.26in;font:400 13pt "Instrument Serif";color:#f5f1ea}
.foot .rt i{font:400 8.6pt "DM Mono";color:#ffb59d;margin:0 3pt 0 4pt}
.hd{display:flex;justify-content:space-between;align-items:flex-end;margin-bottom:14pt}
.hd h2{font-size:32pt;line-height:1;white-space:nowrap}
.hd p{font-size:9.5pt;color:#6b645b;width:3in;text-align:right}
.day{display:flex;background:#fff;border-radius:14pt;padding:13pt 18pt 11pt 14pt;margin-bottom:9pt;break-inside:avoid}
.day:nth-child(5){break-before:page}
.day-n{flex:none;width:52pt;font:400 32pt/1 "Instrument Serif";color:#f0501e}
.day-n span{display:block;font:400 7.4pt/1 "DM Mono";letter-spacing:.08em;text-transform:uppercase;color:#6b645b;margin-bottom:3pt}
.day-b{flex:1}
.day h3{font-size:18pt;line-height:1.1}
.day-p{font:400 7.8pt "DM Mono";letter-spacing:.06em;text-transform:uppercase;color:#6b46c1;margin:3pt 0 6pt}
.day li{display:flex;padding:4pt 0;border-top:.6pt solid #e2dbcf}
.day li b{flex:none;width:94pt;font-weight:600;font-size:9.4pt;padding-top:.6pt}
.day li p{flex:1;font-size:10pt}
i.t-in,i.t-ex{font:400 6.8pt "DM Mono";letter-spacing:.04em;text-transform:uppercase;border-radius:8pt;padding:1.6pt 5pt;white-space:nowrap}
i.t-in{background:#e6dcf7;color:#52309f}i.t-ex{background:#eae4da;color:#5d564d}
.two{display:flex;gap:12pt;margin-top:4pt}
.box{flex:1;background:#fff;border-radius:14pt;padding:16pt 18pt 14pt;break-inside:avoid}
.box h2{font-size:20pt;margin-bottom:7pt}
.box li{padding:3.4pt 0 3.4pt 15pt;position:relative;font-size:10.2pt}
.box li::before{content:"";position:absolute;left:1pt;top:8.4pt;width:5pt;height:5pt;border-radius:3pt;background:#f0501e}
.box .no li::before{background:#b8b0a4}.know{margin-top:12pt}.know li::before{background:#6b46c1}
.note{margin-top:14pt;font-size:9.6pt;color:#6b645b;break-inside:avoid}.note b{font:400 17pt "Instrument Serif";color:#0a0908}
.end{break-before:page}
.cta{margin-top:16pt;background:#0a0908;border-radius:18pt;padding:32pt 24pt 30pt;text-align:center;color:#f5f1ea;break-inside:avoid}
.cta h2{color:#f5f1ea;font-size:36pt;line-height:1}.cta em{color:#c9b2f5}
.cta p{font-size:11.5pt;margin:11pt auto 0;width:4.3in}
.cta a{color:inherit;text-decoration:none}
.cta .b{display:inline-block;margin-top:17pt;background:#f0501e;color:#0a0908;font:600 13pt Inter;padding:10pt 24pt;border-radius:30pt}
.cta .tel{font:400 10.5pt "DM Mono";color:#ffb59d;margin-top:14pt}
"""


def pdf_html(trip: dict, source: str) -> str:
    cost, who, note = price(trip, source)
    inc, out, know = lists(trip)
    route = " &nbsp;·&nbsp; ".join(f"{esc(a)}<i>{b}</i>" for a, b in trip["route"])
    plan_note = ("The plan as we booked it. Stops marked “suggested” were up to the travelers." if trip["real"]
                 else "One way to do it. We change anything you like.")
    logo = "file://" + os.path.join(WEB, "assets", "logo.svg")
    link = f"{SITE}/?utm_source=sample-pdf&amp;utm_medium=pdf&amp;utm_campaign={trip['slug']}#plan"
    return f"""<!doctype html><html lang="en"><head><meta charset="utf-8"><title>{trip['name']} itinerary, {trip['length']}</title>
<meta name="author" content="ButlerButton"><style>{PDF_CSS}</style></head><body>
<div class="cover"><div class="sky" style="background:{SKY[trip['slug']]}"><p class="logo"><img src="{logo}" alt="">ButlerButton</p>
<p class="eb">{esc(trip['kicker'])}</p><h1>{esc(trip['title'])}<br><em>{esc(trip['accent'])}</em></h1></div>
<svg class="art" viewBox="0 0 540 330">{scene(trip, source)}</svg>
<div class="foot"><table><tr><td><b>{trip['length']}</b><span>{esc(trip['name'])}</span></td>
<td><b>{esc(cost)}</b><span>{esc(who)}</span></td></tr></table><p class="rt">{route}</p></div></div>
<section><div class="hd"><h2>Day <em>by day.</em></h2><p>{plan_note}</p></div><ol>{days(trip)}</ol></section>
<div class="end"><div class="two"><div class="box"><h2>In the price</h2><ul>{inc}</ul></div><div class="box"><h2>Not in the price</h2><ul class="no">{out}</ul></div></div>
<div class="box know"><h2>Good to know</h2><ul>{know}</ul></div>
<p class="note"><b>{esc(cost)}</b> {esc(who)}. {esc(note)}</p>
<div class="cta"><h2>Want one <em>like this?</em></h2><p>Leave your name and number. A real planner texts you and makes your plan, free.</p>
<a class="b" href="{link}">butlerbutton.co</a><p class="tel"><a href="tel:+18555031555">+1 855 503 1555</a></p></div></div>
</body></html>"""


def main() -> None:
    source = home()
    for trip in TRIPS:
        folder = os.path.join(WEB, "trips", trip["slug"])
        os.makedirs(folder, exist_ok=True)
        with open(os.path.join(folder, "index.html"), "w", encoding="utf-8") as f:
            f.write(page_html(trip, source))
        if "--pages" not in sys.argv:
            from weasyprint import HTML
            HTML(string=pdf_html(trip, source)).write_pdf(os.path.join(folder, pdf_name(trip)))
        print("built", trip["slug"], *price(trip, source)[:2])


if __name__ == "__main__":
    main()
