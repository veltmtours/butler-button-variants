#!/usr/bin/env python3
"""
Builds the sample itinerary pages and their PDFs:

    proposed/trips/<trip>/index.html
    proposed/trips/<trip>/ButlerButton-<Trip>-Itinerary.pdf

Run it after changing a plan below, or a price on the home page:

    (cd tools/itinerary && npm install)     # once
    python3 tools/build_trips.py

Prices are written in ONE place, the sample-trip section of
proposed/index.html. This script reads them from there, and the tests fail if
a page falls out of step. This file holds the words; tools/itinerary/ holds the
look, shared by the page and the PDF. The same look is used for the planner's
plans and the Admin Panel's trips (VELTM-Tours repo,
supabase/functions/_shared/itinerary/), so change it in both places.

Vietnam is a real past trip. Its plan comes from our own trip file and must
carry nothing that points to the travelers: no names, dates, hotel or ship
names, or booking references. The other three are ideas and must stay labeled
as ideas. Opening days and travel times were checked December 26, 2026.
"""
from __future__ import annotations

import hashlib
import json
import os
import re
import subprocess
import sys
import tempfile

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import day_scenes  # noqa: E402
import trip_scenes  # noqa: E402

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
WEB = os.path.join(REPO, "proposed")
LOOK_DIR = os.path.join(REPO, "tools", "itinerary")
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
        "facts": [("7 days", "for two"), ("3 places", "a city, a bay, an island")], "sky": "#e6dcf7", "end": (3, 6),
        "map": "One city, a bay and an island", "legs": [("car", "about 2.5 to 3 hours by car"), ("boat", "by car and ferry"), ("boat", "by car and ferry")],
        "why_title": "How we planned it",
        "why": [("bed", "Ready on landing", "The room is kept from the night before, so an early flight is no problem."), ("car", "A car every day", "Private cars take you between all the stops."),
                ("boat", "A night on the water", "The ship stays on Ha Long Bay, with all meals on board."), ("sun", "Room to breathe", "Free time on Cat Ba and a free evening in Hanoi.")],
        "days": [
            ("Land in Hanoi, your room is ready", "Hanoi", [
                ("Early morning", "Private car from the airport. The room is kept from the night before, so it’s ready when you land.", "in"),
                ("Day", "Car and driver for 8 hours. Suggested stops: Ho Chi Minh Complex, Temple of Literature, Hoa Lo Prison.", "in")]),
            ("The Old Quarter and a photo shoot", "Hanoi", [
                ("Day", "Car and driver for 8 hours. Suggested stops: Tran Quoc Pagoda, Hoan Kiem Lake, the Old Quarter, Mega Grand World.", "in"),
                ("4 hours", "Photo shoot. The photographer meets you at the hotel.", "in")]),
            ("Sail into Ha Long Bay", "Ha Long Bay", [
                ("Morning", "Private car from Hanoi to the harbor.", "in"),
                ("Midday", "Board the ship. Sightseeing, activities on board and all meals.", "in"),
                ("Night", "Sleep on the bay.", "in")]),
            ("From the ship to an island", "Cat Ba Island", [
                ("Morning", "Off the ship, then a private car and ferry to Cat Ba.", "in"),
                ("Afternoon", "Ocean-view room at a 5-star resort. Rest of the day free.", "in")]),
            ("Back to the city, evening free", "Hanoi", [
                ("Late morning", "Private car and ferry back to Hanoi.", "in"),
                ("Evening", "Free.", "")]),
            ("Climb above the rivers of Ninh Binh", "Ninh Binh", [
                ("8 AM to 7 PM", "Private car from Hanoi and back.", "in"),
                ("Suggested stops", "Bai Dinh Pagoda, the Trang An boat trip, and Mua Caves: about 500 steps up to the view.", "")]),
            ("A slow breakfast, then fly home", "Hanoi", [
                ("Morning", "Breakfast and a slow start.", "in"),
                ("Later", "Private car to the airport.", "in")]),
        ],
        "in": ["5-star hotels in Hanoi and on Cat Ba Island", "Overnight cruise on Ha Long Bay, all meals", "Private car every day",
               "Hanoi sightseeing and a day in Ninh Binh", "4-hour photo shoot", "Breakfast every day"],
        "out": ["Flights", "Visas", "Lunches and dinners off the ship", "Tips and personal spending"],
        "know": [
            ("This plan", "is the one we booked. Stops marked “suggested” were up to the travelers."),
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
        "facts": [("8 days", "7 hotel nights"), ("3 cities", "2 fast trains")], "sky": "#fbe3d8", "end": (7, 4),
        "map": "Three cities, one easy line", "legs": [("train", "about 1.5 hours"), ("train", "about 2 hours")],
        "why_title": "Why it feels easy",
        "why": [("plane", "No doubling back", "You fly into Rome and home from Venice."), ("car", "A soft landing", "A private car takes you from the airport to your hotel."),
                ("clock", "An easy pace", "One big thing a day, then time that’s yours."), ("ticket", "Tours booked first", "The Colosseum and the Uffizi are set before you land.")],
        "days": [
            ("Land in Rome, your car is waiting", "Rome", [
                ("On landing", "Private car to your hotel, about 30 to 40 minutes.", "in"),
                ("Evening", "First walk: Piazza Navona, the Pantheon, the Trevi Fountain.", "")]),
            ("Walk into the Colosseum", "Rome", [
                ("Morning", "Guided tour of the Colosseum. The Roman Forum and Palatine Hill are on the same ticket.", "in"),
                ("Evening", "Dinner in Trastevere, across the river.", "extra")]),
            ("Stand under the Sistine Chapel ceiling", "Rome", [
                ("Morning", "Vatican Museums and the Sistine Chapel, then St. Peter’s.", "extra"),
                ("Afternoon", "Free.", "")]),
            ("Lunch in Rome, sunset over Florence", "Florence", [
                ("Late morning", "Fast train from Rome, about 1.5 hours.", "in"),
                ("Afternoon", "The Duomo and the Ponte Vecchio on foot.", ""),
                ("Sunset", "The view from Piazzale Michelangelo.", "")]),
            ("Meet Botticelli and David", "Florence", [
                ("Morning", "Guided tour of the Uffizi: Botticelli, Leonardo, Michelangelo.", "in"),
                ("Afternoon", "Michelangelo’s David at the Accademia.", "extra")]),
            ("Step off the train, onto a boat", "Venice", [
                ("Late morning", "Fast train from Florence, about 2 hours.", "in"),
                ("Afternoon", "St. Mark’s Square, then get lost on purpose.", ""),
                ("Evening", "Gondola ride.", "extra")]),
            ("Visit the island of painted houses", "Venice", [
                ("Morning", "The Doge’s Palace.", "extra"),
                ("Afternoon", "Water bus to Murano for glass and Burano for color. Burano is about 45 minutes out.", "extra")]),
            ("One last coffee by the canal", "Venice", [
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
        "facts": [("7 days", "6 hotel nights"), ("1 hotel", "in Waikiki")], "sky": "#e6dcf7", "end": (5, 6),
        "map": "One hotel, the whole island", "legs": [],
        "why_title": "Why it feels easy",
        "why": [("bed", "Unpack once", "One hotel in Waikiki, close to the beach."), ("car", "A car when you need it", "Two days of driving, not a week of parking."),
                ("food", "The luau is set", "Dinner and the show in Waimea Valley."), ("sun", "A day with no plan", "Pool, beach, or nothing at all.")],
        "days": [
            ("Land, drop your bags, find the sand", "Waikiki", [
                ("On landing", "Transfer to your Waikiki hotel.", "in"),
                ("Evening", "Feet in the sand for sunset.", "")]),
            ("Climb Diamond Head before the heat", "Waikiki", [
                ("Early morning", "Hike to the top of the crater: 1.5 to 2 hours, steep, lots of stairs. Entry is $5 each.", "extra"),
                ("Afternoon", "Waikiki Beach, or a first surf lesson.", "extra")]),
            ("Take the boat to the USS Arizona", "Honolulu", [
                ("Morning", "USS Arizona Memorial by boat. Free, with a $1 booking fee.", "extra"),
                ("Afternoon", "Free.", "")]),
            ("Drive the east side, lighthouse to lookout", "East Oahu", [
                ("Morning", "Pick up the car. Makapuu Lighthouse Trail: paved, 2 miles there and back.", "in"),
                ("Afternoon", "Kailua Beach, then the Pali Lookout on the way home.", "")]),
            ("North Shore by day, luau by night", "North Shore", [
                ("Morning", "Drive up, 1 to 1.5 hours. Stop in Haleiwa.", "in"),
                ("Afternoon", "Waimea Valley: gardens and a waterfall.", "in"),
                ("5 PM", "Luau in the valley, with dinner and the show.", "in")]),
            ("A day with nothing planned", "Waikiki", [
                ("All day", "Pool, beach, shops. Or ask us for a snorkel sail.", "")]),
            ("One more look at the ocean, then home", "Honolulu", [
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
        "facts": [("6 days", "5 hotel nights"), ("Your own 4x4", "for the whole trip")], "sky": "#e6dcf7", "end": (4, 5),
        "map": "The south, in one easy drive", "legs": [("car", "with waterfalls on the way")],
        "why_title": "Why it feels easy",
        "why": [("wave", "Hot water first", "The Blue Lagoon is about 20 minutes from the airport."), ("car", "Your own 4x4", "Pick it up when you land, drop it when you leave."),
                ("walk", "A guide on the ice", "Crampons, ice axe and helmet are lent to you."), ("bed", "Only two hotels", "Three nights in Reykjavik, two in Vik.")],
        "days": [
            ("Land, then float in the Blue Lagoon", "Reykjavik", [
                ("On landing", "Pick up your 4x4 at the airport.", "in"),
                ("Morning", "The Blue Lagoon, about 20 minutes away.", "in"),
                ("Afternoon", "On to Reykjavik and an easy evening.", "")]),
            ("See a geyser blow and a waterfall roar", "Day trip from Reykjavik", [
                ("All day", "Thingvellir, the Geysir hot springs and Gullfoss waterfall. About 140 miles, just over 3 hours of driving.", "in")]),
            ("A slow day in Reykjavik", "Reykjavik", [
                ("Morning", "Hallgrimskirkja church and the shops below it.", ""),
                ("Afternoon", "The old harbor, or a whale-watching boat.", "extra")]),
            ("Chase waterfalls to the black sand", "South Coast", [
                ("Morning", "Seljalandsfoss, about 1.5 hours from Reykjavik.", ""),
                ("Midday", "Skogafoss.", ""),
                ("Evening", "Sleep in Vik, by the black sand.", "in")]),
            ("Walk on a glacier", "Vik", [
                ("Morning", "Guided hike on Solheimajokull, about 4 hours. Crampons, ice axe and helmet are lent to you.", "in"),
                ("Afternoon", "The cliffs at Dyrholaey and the Reynisfjara viewpoint.", "")]),
            ("One last drive, then fly home", "Vik to Keflavik", [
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

# What the new look adds to each day, in the same order as the days above:
# (stop it is spent at, leg that brings you there, day-trip place, highlights).
# A highlight is (words, tag, icon), at most three, and says nothing the plan above doesn't.
LOOK = {
    "vietnam": [
        (0, None, None, [("Private car from the airport", "in", "car"), ("Room kept from the night before", "in", "bed"), ("Car and driver for the day", "in", "car")]),
        (0, None, None, [("Car and driver for 8 hours", "in", "car"), ("Lake, pagoda and Old Quarter", "", "walk"), ("4-hour photo shoot", "in", "camera")]),
        (1, 0, None, [("Private car to the harbor", "in", "car"), ("All meals on board", "in", "food"), ("Sleep on the bay", "in", "boat")]),
        (2, 1, None, [("Car and ferry to Cat Ba", "in", "boat"), ("Ocean-view room, 5-star resort", "in", "bed"), ("The rest of the day is yours", "", "sun")]),
        (3, 2, None, [("Car and ferry back to Hanoi", "in", "boat"), ("A free evening", "", "sun")]),
        (3, None, "Ninh Binh", [("Private car, there and back", "in", "car"), ("Trang An by rowboat", "", "boat"), ("About 500 steps up Mua Caves", "", "walk")]),
        (3, None, None, [("Breakfast at the hotel", "in", "coffee"), ("Private car to the airport", "in", "car")]),
    ],
    "italy": [
        (0, None, None, [("Private car to your hotel", "in", "car"), ("Evening walk: Pantheon and Trevi", "", "walk")]),
        (0, None, None, [("Guided Colosseum tour", "in", "museum"), ("Forum and Palatine Hill", "in", "walk"), ("Dinner in Trastevere", "extra", "food")]),
        (0, None, None, [("Vatican Museums and St. Peter’s", "extra", "museum"), ("A free afternoon", "", "sun")]),
        (1, 0, None, [("Fast train to Florence", "in", "train"), ("Duomo and Ponte Vecchio on foot", "", "walk"), ("Sunset view over the city", "", "sun")]),
        (1, None, None, [("Guided Uffizi tour", "in", "museum"), ("Michelangelo’s David", "extra", "ticket")]),
        (2, 1, None, [("Fast train to Venice", "in", "train"), ("St. Mark’s Square, then get lost", "", "walk"), ("Gondola ride", "extra", "boat")]),
        (2, None, "Burano", [("The Doge’s Palace", "extra", "museum"), ("Water bus to Murano and Burano", "extra", "boat")]),
        (2, None, None, [("A slow last morning", "", "coffee"), ("Your ride to the airport", "in", "car")]),
    ],
    "hawaii": [
        (0, None, None, [("Transfer to your Waikiki hotel", "in", "car"), ("Sunset on the beach", "", "sun")]),
        (0, None, "Diamond Head", [("Hike to the crater’s top, $5 each", "extra", "walk"), ("Beach, or a first surf lesson", "extra", "wave")]),
        (0, None, "Pearl Harbor", [("Memorial by boat, $1 booking fee", "extra", "boat"), ("A free afternoon", "", "sun")]),
        (0, None, "Makapuu", [("Your car for the day", "in", "car"), ("Makapuu Lighthouse walk", "", "walk"), ("Kailua Beach and Pali Lookout", "", "beach")]),
        (0, None, "Waimea Valley", [("Drive up, stop in Haleiwa", "in", "car"), ("Waimea Valley waterfall", "in", "tree"), ("Luau with dinner and the show", "in", "food")]),
        (0, None, None, [("Pool, beach, shops", "", "beach"), ("Or ask us for a snorkel sail", "", "wave")]),
        (0, None, None, [("Transfer to the airport", "in", "car")]),
    ],
    "iceland": [
        (0, None, "Blue Lagoon", [("Pick up your 4x4", "in", "car"), ("Blue Lagoon entry", "in", "wave"), ("An easy evening in Reykjavik", "", "walk")]),
        (0, None, "Gullfoss", [("Thingvellir National Park", "in", "tree"), ("The Geysir hot springs", "in", "wave"), ("Gullfoss waterfall", "in", "camera")]),
        (0, None, None, [("Hallgrimskirkja and the shops", "", "shop"), ("The old harbor, or whale watching", "extra", "boat")]),
        (1, 0, None, [("Seljalandsfoss, then Skogafoss", "", "camera"), ("Sleep in Vik", "in", "bed")]),
        (1, None, "Solheimajokull", [("Guided hike, about 4 hours", "in", "walk"), ("Crampons and ice axe lent to you", "in", "check"), ("Dyrholaey cliffs", "", "camera")]),
        (1, None, None, [("About 3 hours to the airport", "in", "car"), ("Drop the car and fly", "", "plane")]),
    ],
}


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


# Where each stop and day trip is: (latitude, longitude). Cities as GeoNames has them.
PLACES = {
    "Hanoi": (21.0245, 105.8412), "Ha Long Bay": (20.91, 107.18), "Cat Ba Island": (20.727, 107.048), "Ninh Binh": (20.2581, 105.9797),
    "Rome": (41.8919, 12.5113), "Florence": (43.7792, 11.2463), "Venice": (45.4371, 12.3327), "Burano": (45.4855, 12.417),
    "Waikiki, Oahu": (21.2793, -157.8292), "Diamond Head": (21.262, -157.805), "Pearl Harbor": (21.365, -157.95), "Makapuu": (21.3099, -157.6497), "Waimea Valley": (21.6355, -158.053),
    "Reykjavik": (64.1355, -21.8954), "Vik": (63.4186, -19.006), "Blue Lagoon": (63.8804, -22.4495), "Gullfoss": (64.3271, -20.1199), "Solheimajokull": (63.53, -19.37),
}
SAYS = {"in": " In the price.", "extra": " Costs extra.", "": ""}


def spot(name: str) -> dict:
    lat, lon = PLACES[name]
    return {"name": name.split(",")[0], "lat": lat, "lon": lon}


def book(trip: dict, page: str) -> dict:
    """One trip in the shape tools/itinerary/ draws: the same words for the page and the PDF."""
    slug, real = trip["slug"], trip["real"]
    cost, who, note = price(trip, page)
    # Everything in the Vietnam plan that cost money was in the price, so its days carry no tags.
    said = lambda kind: "" if real else SAYS[kind]  # noqa: E731
    days = []
    for n, ((title, place, items), (at, leg, side, hi)) in enumerate(zip(trip["days"], LOOK[slug]), 1):
        days.append({"n": n, "art": f"{slug}_{n}", "at": at, "place": place, "title": title,
                     "hi": [{"text": t, "tag": "" if real else kind, "icon": icon} for t, kind, icon in hi],
                     "more": [[when, what + said(kind)] for when, what, kind in items],
                     **({} if leg is None else {"leg": leg}), **({"side": spot(side)} if side else {})})
    sides = [d["side"] for d in days if "side" in d]
    return {
        "id": slug, "name": f"{trip['name']} itinerary, {trip['length']}", "kicker": trip["kicker"].replace(" · Example", ""),
        "title": trip["title"], "accent": trip["accent"], "lead": trip["lead"],
        "facts": [*map(list, trip["facts"]), [cost, "for 2, flights extra"]],
        "price": {"big": cost, "small": who, "short": "for 2, flights extra", "note": note},
        "coverArt": f"cover_{slug}", "endArt": [f"{slug}_{n}" for n in trip["end"]], "sky": trip["sky"], "mapTitle": trip["map"],
        "stops": [{**spot(name), "nights": int(nights.split()[0])} for name, nights in trip["route"]],
        "legs": [{"icon": i, "time": t} for i, t in trip["legs"]], "pins": sides if len(trip["route"]) == 1 else [],
        "days": days, "whyTitle": trip["why_title"], "why": [{"icon": i, "head": h, "text": t} for i, h, t in trip["why"]],
        "in": trip["in"], "out": trip["out"], "know": [[a, b[0].upper() + b[1:]] for a, b in trip["know"]],
        "cta": {"head": "Want one like this?", "text": "Leave your name and number. A real planner texts you and makes your plan, free.",
                "label": trip["cta"], "short": "Plan mine, free", "url": "/#plan"},
        "pdfUrl": f"{SITE}/?utm_source=sample-pdf&utm_medium=pdf&utm_campaign={slug}#plan",
        "pdf": pdf_name(trip), "kind": "Real trip" if real else "Trip idea", "length": trip["length"], "short": trip["name"],
        "desc": (f"{'A real trip we planned' if real else 'A trip idea'}, day by day: {trip['length']}, "
                 f"{', '.join(dict.fromkeys(a for a, _ in trip['route']))}. See the full itinerary or download the PDF."),
    }


def drawings(page: str) -> dict:
    """Every drawing the four trips use: days are 340 x 440, covers 540 x 330."""
    out = {}
    for trip in TRIPS:
        slug = trip["slug"]
        out[f"cover_{slug}"] = {"w": 540, "h": 330, "alt": f"Drawing of {trip['name']}", "svg": scene(trip, page)}
        for n in range(1, len(trip["days"]) + 1):
            out[f"{slug}_{n}"] = {"w": 340, "h": 440, "alt": day_scenes.ALT[slug][n - 1], "svg": day_scenes.scene(slug, n)}
    return {k: {**v, "svg": re.sub(r"(\d+\.\d\d)\d+", r"\1", v["svg"])} for k, v in out.items()}


def plans(page: str) -> dict:
    return {"site": SITE, "books": [book(t, page) for t in TRIPS], "art": drawings(page)}


def stamp(page: str) -> str:
    """Changes when a word, a price, a drawing or the look does. Each built page carries it."""
    h = hashlib.sha256(json.dumps(plans(page), sort_keys=True).encode())
    for name in sorted(os.listdir(LOOK_DIR)):
        if name.endswith(".mjs"):
            with open(os.path.join(LOOK_DIR, name), "rb") as f:
                h.update(f.read())
    return h.hexdigest()[:16]


def main() -> None:
    page = home()
    with tempfile.NamedTemporaryFile("w", suffix=".json", encoding="utf-8") as f:
        json.dump({**plans(page), "stamp": stamp(page), "out": os.path.join(WEB, "trips")}, f)
        f.flush()
        subprocess.run(["node", os.path.join(LOOK_DIR, "samples.mjs"), f.name], check=True)


if __name__ == "__main__":
    main()
