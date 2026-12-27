// Shared by the page and the PDF: icons, icon picking, and the maps.
export const C = { paper: '#f5f1ea', ink: '#0a0908', text: '#1a1714', soft: '#5d564d', line: '#d9d0c2', violet: '#6b46c1', lilac: '#c9b2f5', pale: '#e6dcf7', orange: '#f0501e', deep: '#b5350c', sea: '#5046e5', white: '#ffffff', peach: '#fbe3d8', sun: '#ffe3b3', sand: '#ffdf9e' };

// 24 x 24, line only.
export const ICONS = {
  plane: 'M3 13.500l18-8.500-6.500 16-3-6.500zM11.500 14.500l4-4.500',
  car: 'M3 16.500v-4l2.200-5.200c.3-.8 1-1.300 1.900-1.300h9.800c.9 0 1.600.5 1.900 1.300L21 12.500v4zM3.500 12.500h17M6 16.500v2M18 16.500v2M6.500 14.500h1.500M16 14.500h1.500',
  train: 'M6 4h12a1.500 1.500 0 0 1 1.500 1.500V15a2.500 2.500 0 0 1-2.500 2.500H7A2.500 2.500 0 0 1 4.500 15V5.500A1.500 1.500 0 0 1 6 4zM4.500 11.500h15M12 4v7.500M8 14.500h.6M15.400 14.500h.6M8 17.500l-2 3M16 17.500l2 3',
  boat: 'M4 15h16l-2.500 5h-11zM12 15V3.500M12 4.500l6 8h-6M12 7l-4.500 5.500H12',
  walk: 'M12.500 5.500a1.600 1.600 0 1 0 0-3.200 1.600 1.600 0 0 0 0 3.200zM11.500 8l-1 6 3.500 3 1 5M10.500 14l-1.500 4-2.500 3.500M11.500 8l-3.500 2-.8 3.500M12 9l2.500 2.500 3 .5',
  ticket: 'M3 7.500h18v3a1.800 1.800 0 0 0 0 3.500v3H3v-3a1.800 1.800 0 0 0 0-3.500zM14.500 7.500v2M14.500 11.200v2M14.500 15v2',
  food: 'M7 3v7.500M4.500 3v4.500a2.500 2.500 0 0 0 5 0V3M7 10.500V21M17 3c-2 1.500-3 4-3 7 0 1.500 1 2.500 3 2.500zM17 3v18',
  sun: 'M12 8a4 4 0 1 0 0 8 4 4 0 0 0 0-8zM12 2.500v2.500M12 19v2.500M2.500 12H5M19 12h2.500M5.300 5.300L7 7M17 17l1.700 1.700M18.700 5.300L17 7M7 17l-1.700 1.700',
  museum: 'M3 9l9-5.500L21 9zM5 9v9M9.700 9v9M14.300 9v9M19 9v9M3 18h18v2.500H3z',
  beach: 'M12 4C7 4 4 8 3.500 12.500h17C20 8 17 4 12 4zM12 4v17M7 21h10',
  camera: 'M3.500 8h4L9 5.500h6L16.500 8h4v11.500h-17zM12 10a3.500 3.500 0 1 0 0 7 3.500 3.500 0 0 0 0-7z',
  bed: 'M3 19v-13M3 15.500h18V19M21 15.500v-2a3 3 0 0 0-3-3h-7v5M7 9a1.800 1.800 0 1 0 0 3.600A1.800 1.800 0 0 0 7 9z',
  coffee: 'M4.500 9.500h12v6a4 4 0 0 1-4 4h-4a4 4 0 0 1-4-4zM16.500 11h1.500a2.500 2.500 0 0 1 0 5h-1.500M8 3.500c-1 1.200 1 1.800 0 3M12.500 3.500c-1 1.200 1 1.800 0 3',
  wave: 'M3 8.500c2-2 4-2 6 0s4 2 6 0 4-2 6 0M3 13.500c2-2 4-2 6 0s4 2 6 0 4-2 6 0M3 18.500c2-2 4-2 6 0s4 2 6 0 4-2 6 0',
  tree: 'M12 3l6 8h-3l4 6H5l4-6H6zM12 17v4',
  shop: 'M4 9l1.500-5h13L20 9M4 9v11h16V9M4 9c0 3.300 5.300 3.300 5.300 0 0 3.300 5.400 3.300 5.400 0 0 3.300 5.300 3.300 5.300 0M9.500 20v-5h5v5',
  check: 'M4.500 12.500l5 5 10-11',
  heart: 'M12 20C5 15 3 11.500 3 8.500 3 6 5 4.200 7.300 4.200c2 0 3.700 1.100 4.700 3 1-1.900 2.700-3 4.700-3C19 4.200 21 6 21 8.500c0 3-2 6.500-9 11.500z',
  clock: 'M12 3a9 9 0 1 0 0 18 9 9 0 0 0 0-18zM12 7.500V12l3.200 2.200',
  people: 'M9 5a3 3 0 1 0 0 6 3 3 0 0 0 0-6zM3 20c0-4 2.500-6.500 6-6.500s6 2.500 6 6.500zM16 5.500a2.700 2.700 0 0 1 0 5.300M17.500 14c2.200.8 3.500 2.900 3.500 6',
  spark: 'M12 3l2.200 6.800L21 12l-6.800 2.200L12 21l-2.200-6.800L3 12l6.800-2.200z',
};
const PICK = [
  ['train', /\b(train|rail\w*|bullet|tram|steam engine\w*|locomotive\w*)\b/i], ['boat', /\b(boat|ferry|cruise|sail|catamaran|gondola|water bus|ship)\b/i],
  ['plane', /\b(fly|flight|airport)\b(?!.*\b(car|driver|transfer|ride)\b)/i], ['car', /\b(car|driver|transfer|drive|ride|4x4)\b/i],
  ['wave', /\b(snorkel|swim|cenote|surf|pool|lagoon|turtles?)\b/i], ['beach', /\b(beach|sand)\b/i],
  ['coffee', /\b(coffee|breakfast|tea)\b/i], ['food', /\b(dinner|lunch|noodles?|sushi|food|pancakes|trattoria|meal|picnic|feast)\b/i],
  ['tree', /\b(park|garden|bamboo|forest|zoo|deer|nature)\b/i], ['shop', /\b(market|shop\w*|glass|toy)\b/i],
  ['museum', /\b(museum\w*|gallery|uffizi|palace|temple|basilica|chapel|ruins|colosseum|forum|duomo|chichen|buddha|david)\b/i], ['ticket', /\b(tour|ticket\w*|guide\w*)\b/i],
  ['bed', /\b(hotel|resort|room|night in|stay|nap)\b/i], ['sun', /\b(sunset|free|sleep in|slow|view)\b/i], ['walk', /\b(walk|stroll|hike|square|streets?|piazza)\b/i],
];
export const iconFor = (s) => PICK.find(([, re]) => re.test(s))?.[0] ?? 'spark';

/* ── Maps ─────────────────────────────────────────────────────────────── */
const merc = (lat) => (Math.log(Math.tan(Math.PI / 4 + (lat * Math.PI) / 360)) * 180) / Math.PI;
/** A box of w x h around these points, with room for their labels. */
export function frame(points, w, h, { pad = 0.2, min = 0.6 } = {}) {
  const xs = points.map((p) => p.lon), ys = points.map((p) => merc(p.lat));
  const x0 = Math.min(...xs), x1 = Math.max(...xs), y0 = Math.min(...ys), y1 = Math.max(...ys);
  const k = Math.min((w * (1 - pad * 2)) / Math.max(x1 - x0, min), (h * (1 - pad * 2)) / Math.max(y1 - y0, min));
  const cx = (x0 + x1) / 2, cy = (y0 + y1) / 2;
  return { w, h, k, at: (lon, lat) => [w / 2 + (lon - cx) * k, h / 2 - (merc(lat) - cy) * k] };
}
/** Cuts an outline to the box and a little more, so nothing far away is drawn. */
const cutTo = (ring, x0, y0, x1, y1) => {
  const X = (a, b, x) => [x, a[1] + ((b[1] - a[1]) * (x - a[0])) / (b[0] - a[0])], Y = (a, b, y) => [a[0] + ((b[0] - a[0]) * (y - a[1])) / (b[1] - a[1]), y];
  for (const [ok, at] of [[(p) => p[0] >= x0, (a, b) => X(a, b, x0)], [(p) => p[0] <= x1, (a, b) => X(a, b, x1)], [(p) => p[1] >= y0, (a, b) => Y(a, b, y0)], [(p) => p[1] <= y1, (a, b) => Y(a, b, y1)]]) {
    const out = []; ring.forEach((q, i) => { const p = ring[(i + ring.length - 1) % ring.length]; if (ok(q)) { if (!ok(p)) out.push(at(p, q)); out.push(q); } else if (ok(p)) out.push(at(p, q)); });
    ring = out; if (!ring.length) break;
  }
  return ring;
};
/** A day's little map needs less detail than the big one. */
const fine = (f) => (f.w > 200 ? 0.8 : 1.8);
const path = (f, ring, close = true) => {
  let pts = ring.map(([x, y]) => f.at(x, y)); if (close) pts = cutTo(pts, -12, -12, f.w + 12, f.h + 12); let last = null, d = '';
  for (const [i, p] of pts.entries()) { if (last && i < pts.length - 1 && Math.abs(p[0] - last[0]) < fine(f) && Math.abs(p[1] - last[1]) < fine(f)) continue; d += `${last ? 'L' : 'M'}${+p[0].toFixed(1)} ${+p[1].toFixed(1)}`; last = p; }
  return d && d + (close ? 'Z' : '');
};
/** Clips a ring to a little more than the box, so a PDF holds no far-away coast. */
const near = (f, ring) => { let x0 = 1e9, x1 = -1e9, y0 = 1e9, y1 = -1e9; for (const [x, y] of ring) { const [a, b] = f.at(x, y); x0 = Math.min(x0, a); x1 = Math.max(x1, a); y0 = Math.min(y0, b); y1 = Math.max(y1, b); } return x1 > 0 && x0 < f.w && y1 > 0 && y0 < f.h && (x1 - x0 > fine(f) * 1.5 || y1 - y0 > fine(f) * 1.5); };
/** A gently bent line between two stops: it shows the order, not the exact road. */
export function bend(a, b, amount = 0.14) {
  const mx = (a[0] + b[0]) / 2, my = (a[1] + b[1]) / 2, dx = b[0] - a[0], dy = b[1] - a[1];
  const s = dx * 1 >= 0 ? 1 : -1, qx = mx + dy * amount * s, qy = my - dx * amount * s;
  const r = (n) => n.toFixed(1);
  return { d: `M${r(a[0])} ${r(a[1])}Q${r(qx)} ${r(qy)} ${r(b[0])} ${r(b[1])}`, mid: [(a[0] + 2 * qx + b[0]) / 4, (a[1] + 2 * qy + b[1]) / 4] };
}
/** An open line, only the parts of it that cross the box. */
const thread = (f, line) => {
  let d = '', last = null, pen = false; const m = 14, off = (p, q) => Math.max(p[0], q[0]) < -m || Math.min(p[0], q[0]) > f.w + m || Math.max(p[1], q[1]) < -m || Math.min(p[1], q[1]) > f.h + m, r = (n) => +n.toFixed(1);
  line.forEach((c, i) => { const p = f.at(c[0], c[1]); if (last && !off(last, p)) { if (pen && i < line.length - 1 && Math.abs(p[0] - last[0]) < fine(f) && Math.abs(p[1] - last[1]) < fine(f)) return; d += `${pen ? '' : `M${r(last[0])} ${r(last[1])}`}L${r(p[0])} ${r(p[1])}`; pen = true; } else pen = false; last = p; });
  return d;
};
export function mapShapes(geo, f) {
  const ring = (r) => (near(f, r) ? path(f, r) : '');
  return { land: geo.land.filter((l) => !l.hole).map((l) => ring(l.r)).join(''), home: geo.country.map(ring).join(''), water: [...geo.land.filter((l) => l.hole), ...geo.lakes].map((l) => ring(l.r)).join(''),
    borders: geo.borders.map((b) => thread(f, b)).join(''), coast: geo.coast ? geo.coast.map((b) => thread(f, b)).join('') : null,
    towns: geo.towns.map((t) => ({ name: t.name, p: f.at(...t.at) })).filter((t) => t.p[0] > 8 && t.p[0] < f.w - 8 && t.p[1] > 8 && t.p[1] < f.h - 8) };
}
/**
 * Where each name goes on a map: beside its pin, clear of the other names, pins and signs, and inside the box.
 * items: [{ x, y, r, wide, tall, must }] with wide/tall the size of its words. Gives back [{ x, y, al } | null],
 * y being the baseline of the name; null when there is no clear spot, as the list beside the map names it too.
 */
export function placeLabels(items, signs, w, h) {
  const up = 18, rect = (it, k) => { const { x, y, r, wide: W, tall: T } = it, g = r + 7, mid = y - T / 2;
    return [[x + g, mid], [x - g - W, mid], [x + g - 4, y - g - T + 8], [x + g - 4, y + g - 8], [x - g - W + 4, y - g - T + 8], [x - g - W + 4, y + g - 8], [x - W / 2, y - g - T], [x - W / 2, y + g]][k]; };
  const hit = (a, b) => Math.max(0, Math.min(a[2], b[2]) - Math.max(a[0], b[0])) * Math.max(0, Math.min(a[3], b[3]) - Math.max(a[1], b[1]));
  const dots = [...items.map((p) => [p.x - p.r, p.y - p.r, p.x + p.r, p.y + p.r]), ...signs.map(([x, y, r]) => [x - r, y - r, x + r, y + r])];
  const got = items.map(() => null), cost = (i, k) => { const [x, y] = rect(items[i], k), R = [x, y, x + items[i].wide, y + items[i].tall]; let c = k * 3;
    if (R[0] < 4 || R[2] > w - 4 || R[1] < 4 || R[3] > h - 4) c += 5000; dots.forEach((d) => { c += hit(R, d) * 2; }); got.forEach((g, j) => { if (g && j !== i) c += hit(R, g.R) * 3; }); return { c, k, R }; };
  for (let pass = 0; pass < 3; pass++) items.forEach((_, i) => { got[i] = null; got[i] = [0, 1, 2, 3, 4, 5, 6, 7].map((k) => cost(i, k)).sort((m, n) => m.c - n.c)[0]; });
  return got.map((g, i) => { if (g.c > 260 && !items[i].must) return null; const left = [1, 4, 5].includes(g.k), mid = g.k > 5; return { x: mid ? items[i].x : left ? g.R[2] : g.R[0], y: g.R[1] + up, al: mid ? 'c' : left ? 'r' : 'l', R: g.R }; });
}
/** Is there room for a town's name here, clear of the trip's own names and pins? */
export const clearOf = (items, spots, [x, y], wide) => { const R = [x - 5, y - 11, x + wide, y + 9], off = (b) => R[2] < b[0] || R[0] > b[2] || R[3] < b[1] || R[1] > b[3]; return spots.every((l) => !l || off(l.R)) && items.every((q) => off([q.x - q.r - 4, q.y - q.r - 4, q.x + q.r + 4, q.y + q.r + 4])); };
/** The stops, once each: a place slept in twice keeps one pin with both numbers. */
export function pinsOf(book) {
  const out = [];
  book.stops.forEach((s, i) => { if (s.lat == null) return; const same = out.find((p) => p.name === s.name); if (same) { same.ns.push(i + 1); same.nights += s.nights || 0; } else out.push({ ...s, ns: [i + 1], nights: s.nights || 0 }); });
  return out;
}
export const nightsText = (n) => (n ? `${n} ${n === 1 ? 'night' : 'nights'}` : '');

/** Day trips drawn on the big map when the trip has one base. */
export const daysOut = (book) => (pinsOf(book).length === 1 ? book.pins ?? [] : []);

/** How tight a day's little map is drawn: close for a short hop, wide enough to show the coast otherwise. */
export const zoomMin = (a, b) => (Math.hypot(a.lon - b.lon, a.lat - b.lat) < 0.13 ? 0.16 : 1.7);

/** "Flights, meals, tips": a list that reads as part of a sentence. */
export const plain = (l) => l.some((t) => t.includes(',')) ? l.join('; ') : l.join(', ').replace(/, ([A-Z])(?=[a-z])/g, (_, c) => `, ${c.toLowerCase()}`);

/** A close-up is worth drawing only when it shows a coast or a lake; otherwise the day keeps the wide map. */
export function showsCoast(book, a, b) {
  if (Math.hypot(a.lon - b.lon, a.lat - b.lat) >= 0.13) return true;
  const f = frame([a, b], 100, 100, { pad: 0.25, min: zoomMin(a, b) }); let n = 0;
  for (const r of book.geo.country) for (const [x, y] of r) { const [p, q] = f.at(x, y); if (p > 0 && p < 100 && q > 0 && q < 100 && ++n > 2) return true; }
  return false;
}
