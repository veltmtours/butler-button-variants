// The itinerary as a PDF on real paper: US Letter, on the same grid of four equal tiles as the page.
// Two days to a sheet, every picture the same size in the same place. A4 prints it whole at "fit to page".
// pdf-lib and fontkit are passed in, so a browser, a server function and Node can all use it.
import { C, ICONS, bend, plain, daysOut, zoomMin, showsCoast, frame, iconFor, mapShapes, nightsText, pinsOf, placeLabels, clearOf } from './parts.mjs';
import { shapes } from './art.mjs';
const W = 612, H = 792, TW = 306, TH = 396, M = 48, P = 24;
const TILES = [C.paper, C.peach, C.pale, C.sand];

export async function renderPdf(book, { lib, fontkit, fonts, draw }) {
  const { PDFDocument, rgb, PDFString, PDFName, pushGraphicsState, popGraphicsState, concatTransformationMatrix, rectangle, clip, endPath, LineCapStyle, setLineJoin, setLineWidth, setTextRenderingMode, TextRenderingMode, setStrokingColor, moveTo, appendBezierCurve, closePath } = lib;
  const doc = await PDFDocument.create(); doc.registerFontkit(fontkit);
  const F = {}, has = {};
  for (const k of ['body', 'bold', 'serif', 'italic']) { F[k] = await doc.embedFont(fonts[k], { subset: true }); has[k] = new Set(F[k].getCharacterSet()); }
  doc.setTitle(book.name, { showInWindowTitleBar: true }); doc.setAuthor('ButlerButton'); doc.setCreator('butlerbutton.co'); doc.setLanguage('en-US'); if (book.made) { doc.setCreationDate(book.made); doc.setModificationDate(book.made); }
  const cols = {}, col = (s, h = s.length === 4 ? s.replace(/[0-9a-f]/gi, '$&$&') : s) => (cols[h] ??= rgb(parseInt(h.slice(1, 3), 16) / 255, parseInt(h.slice(3, 5), 16) / 255, parseInt(h.slice(5, 7), 16) / 255));
  // Signs our fonts don't have, said another way: a price or a direction is never dropped.
  const SAID = { '\u2192': '\u2013', '\u2190': '\u2013', '\u20ab': 'VND ', '\u20b9': 'INR ', '\u20a9': 'KRW ', '\u0e3f': 'THB ', '\u20ba': 'TRY ', '\u20aa': 'ILS ', '\u20b1': 'PHP ', '\u2248': '~', '\u2264': 'up to ', '\u2265': 'at least ', '\u00a0': ' ', '\u202f': ' ', '\u2011': '-', '\u2212': '-', '\u2713': 'yes', '\u2714': 'yes' };
  const fit = (f, s) => [...String(s).replace(/./gsu, (c) => (has[f].has(c.codePointAt(0)) ? c : SAID[c] ?? c))].map((c) => { if (has[f].has(c.codePointAt(0))) return c; const p = c.normalize('NFD').replace(/[\u0300-\u036f]/g, ''); return [...p].every((x) => has[f].has(x.codePointAt(0))) ? p : ''; }).join('');
  // pdf-lib adds up the letters' own widths, so a line is the sum of its words. Shaping each word once saves most of the time.
  const seen = { body: {}, bold: {}, serif: {}, italic: {} }, one = (f, w) => (seen[f][w] ??= w ? F[f].widthOfTextAtSize(w, 1000) / 1000 : 0);
  const width = (f, s, z) => { const w = fit(f, s).split(' '); return z * (w.reduce((n, x) => n + one(f, x), 0) + (w.length - 1) * one(f, ' ')); };
  const wrap = (f, s, z, max) => { const out = []; let cur = ''; for (const w of fit(f, s).split(/\s+/).filter(Boolean)) { const n = cur ? `${cur} ${w}` : w; if (!cur || width(f, n, z) <= max) cur = n; else { out.push(cur); cur = w; } } if (cur) out.push(cur); return out; };
  /** Lines of even length, so no word is left alone. */
  const even = (f, s, z, max) => { let l = wrap(f, s, z, max); for (let m = max - 8; l.length > 1 && m > 90; m -= 8) { const n = wrap(f, s, z, m); if (n.length > l.length) break; l = n; } return l; };
  /** The largest size at which the text fits in so many lines. */
  const size = (f, s, z, max, lines, floor) => { while (z > floor && (even(f, s, z, max).length > lines || even(f, s, z, max).some((l) => width(f, l, z) > max))) z--; return z; };
  let page;
  const add = (bg) => { page = doc.addPage([W, H]); page.pushOperators(setLineJoin(1)); box(0, 0, W, H, bg); };
  const box = (x, y, w, h, c) => page.drawRectangle({ x, y: H - y - h, width: w, height: h, color: col(c) });
  const write = (f, s, x, y, z, c, a = 'l') => { const t = fit(f, s), w = width(f, t, z); page.drawText(t, { x: a === 'r' ? x - w : a === 'c' ? x - w / 2 : x, y: H - y, size: z, font: F[f], color: col(c) }); return w; };
  /** Text with a soft white edge, so a name reads on land, sea and lines alike. */
  const halo = (f, s, x, y, z, a, pen = 5) => { page.pushOperators(pushGraphicsState(), setTextRenderingMode(TextRenderingMode.Outline), setLineWidth(pen), setStrokingColor(col(C.white))); write(f, s, x, y, z, C.white, a); page.pushOperators(popGraphicsState()); write(f, s, x, y, z, C.ink, a); };
  const para = (f, s, x, y, z, max, c, lead = 1.42) => { for (const l of wrap(f, s, z, max)) { write(f, l, x, y, z, c); y += z * lead; } return y; };
  const heads = (f, s, x, y, z, max, c, lead = 1) => { for (const l of even(f, s, z, max)) { write(f, l, x, y, z, c); y += z * lead; } return y; };
  const line = (d, x, y, k, c, pen = 1.6, more = {}) => d && page.drawSvgPath(d, { x, y: H - y, scale: k, borderColor: col(c), borderWidth: pen / k, borderLineCap: LineCapStyle.Round, ...more });
  const fill = (d, x, y, k, c) => d && page.drawSvgPath(d, { x, y: H - y, scale: k, color: col(c) });
  const rule = (x, y, w, h) => box(x, y, w, h, C.ink);
  const icon = (n, x, y, z, c, pen = 1.5) => line(ICONS[n] ?? ICONS.spark, x, y, z / 24, c, pen);
  const disc = (x, y, r, c, edge, pen = 2) => page.drawCircle({ x, y: H - y, size: r, color: col(c), ...(edge ? { borderColor: col(edge), borderWidth: pen } : {}) });
  const annot = (x, y, w, h, extra) => { const ref = doc.context.register(doc.context.obj({ Type: 'Annot', Subtype: 'Link', Rect: [x, H - y - h, x + w, H - y], Border: [0, 0, 0], ...extra })); const now = page.node.lookup(PDFName.of('Annots')); if (now) now.push(ref); else page.node.set(PDFName.of('Annots'), doc.context.obj([ref])); };
  const link = (x, y, w, h, url) => annot(x, y, w, h, { A: { Type: 'Action', S: 'URI', URI: PDFString.of(url) } });
  const inside = (x, y, w, h, go) => { page.pushOperators(pushGraphicsState(), rectangle(x, H - y - h, w, h), clip(), endPath()); go(); page.pushOperators(popGraphicsState()); };
  const inRound = (cx, cy, r, go) => { const Y = H - cy, k = r * 0.5523; page.pushOperators(pushGraphicsState(), moveTo(cx + r, Y), appendBezierCurve(cx + r, Y + k, cx + k, Y + r, cx, Y + r), appendBezierCurve(cx - k, Y + r, cx - r, Y + k, cx - r, Y), appendBezierCurve(cx - r, Y - k, cx - k, Y - r, cx, Y - r), appendBezierCurve(cx + k, Y - r, cx + r, Y - k, cx + r, Y), closePath(), clip(), endPath()); go(); page.pushOperators(popGraphicsState()); };
  /** A drawing in a box of its own shape: nothing is cropped, stretched or moved. */
  const cache = {}, art = (id, x, y, w) => { const a = draw(id), k = w / a.w, list = (cache[id] ??= shapes(a.svg)); inside(x, y, w, a.h * k, () => { page.pushOperators(concatTransformationMatrix(k, 0, 0, k, x, H - y));
    for (const s of list) { const [a1, b1, c1, d1, e1, f1] = s.m; page.pushOperators(pushGraphicsState(), concatTransformationMatrix(a1, -b1, -c1, d1, e1, -f1));
      page.drawSvgPath(s.d, { x: 0, y: 0, ...(s.fill ? { color: col(s.fill), opacity: s.opacity } : {}), ...(s.stroke ? { borderColor: col(s.stroke), borderWidth: s.pen, borderOpacity: s.opacity, borderLineCap: s.round ? LineCapStyle.Round : LineCapStyle.Butt, ...(s.dash ? { borderDashArray: s.dash } : {}) } : {}) }); page.pushOperators(popGraphicsState()); } }); return a.h * k; };
  const logo = (x, y, c) => { fill('M5 0h14c3 0 5 2 5 5v14c0 3-2 5-5 5H5c-3 0-5-2-5-5V5c0-3 2-5 5-5z', x, y, 0.85, '#2b1b52'); disc(x + 10.2, y + 5.4, 1, C.white); fill('M4.8 15.4c0-4.2 3.2-7.2 7.2-7.2s7.2 3 7.2 7.2zM4 16.4h16v1.8H4z', x, y, 0.85, C.white); write('bold', 'ButlerButton', x + 27, y + 14.5, 12, c); };
  const pill = (x, y, w, h, c, label, ink, url) => { const r = h / 2; fill(`M${r} 0H${w - r}A${r} ${r} 0 0 1 ${w - r} ${h}H${r}A${r} ${r} 0 0 1 ${r} 0Z`, x, y, 1, c); write('bold', label, x + w / 2, y + h / 2 + 5, 14.5, ink, 'c'); if (url) link(x, y, w, h, url); };

  const drawMap = (x, y, w, h, { small = false, on = -1, day = null } = {}) => {
    const pins = pinsOf(book), here = day?.at != null ? book.stops[day.at] : null, side = day?.side, zoom = side && here?.lat != null && showsCoast(book, here, side);
    const close = zoom && !daysOut(book).length, f = frame(close ? [here, side] : [...pins, ...daysOut(book)], w, h, { pad: small ? 0.25 : 0.17, min: close ? zoomMin(here, side) : book.geo.coast ? (pins.length > 1 ? 1.5 : 0.9) : 0.5 }), m = mapShapes(book.geo, f), edge = small ? 0.6 : 1;
    const go = () => { box(x, y, w, h, C.sea); fill(m.land, x, y, 1, C.lilac); fill(m.home, x, y, 1, C.white); if (m.coast == null) { line(m.land, x, y, 1, C.ink, edge); line(m.home, x, y, 1, C.ink, edge); } fill(m.water, x, y, 1, C.sea); line(m.borders, x, y, 1, m.coast == null ? C.white : C.violet, 0.7); line(m.coast, x, y, 1, C.ink, edge);
      const at = pins.map((p) => f.at(p.lon, p.lat)), r = small ? 4.6 : 13, outs = small || zoom ? [] : daysOut(book), signs = [];
      book.stops.slice(1).forEach((s, i) => { const a = book.stops[i]; if (a.lat == null || s.lat == null || a.name === s.name) return; const p = f.at(a.lon, a.lat), q = f.at(s.lon, s.lat), l = bend(p, q); line(l.d, x, y, 1, small && i < on ? C.orange : C.ink, small ? 1.6 : 2.4, small ? {} : { borderDashArray: [1, 6] }); const g = book.legs?.[i]; if (!small && g?.time && Math.hypot(p[0] - q[0], p[1] - q[1]) > 78) { signs.push([...l.mid, 13]); disc(x + l.mid[0], y + l.mid[1], 13, C.white, C.ink, 1.3); icon(g.icon ?? 'train', x + l.mid[0] - 8, y + l.mid[1] - 8, 16, C.ink, 1.5); } });
      if (zoom) { const a = f.at(here.lon, here.lat), b = f.at(side.lon, side.lat); line(bend(a, b).d, x, y, 1, C.orange, 2.2); disc(x + b[0], y + b[1], r, C.orange, C.ink, 1.2); }
      if (small) return pins.forEach((p, i) => { const [px, py] = at[i]; if (px < 0 || px > w || py < 0 || py > h) return; const act = p.ns.some((n) => n - 1 === on); disc(x + px, y + py, r, act ? C.orange : C.ink, act ? C.ink : C.white, 1.2); });
      const items = [...pins.map((p, i) => ({ x: at[i][0], y: at[i][1], r, name: p.name, more: nightsText(p.nights), n: p.ns.join('·') })), ...outs.map((p) => { const [px, py] = f.at(p.lon, p.lat); return { x: px, y: py, r: 7, name: p.name, more: '', must: true }; })].map((p) => ({ ...p, wide: Math.max(width('serif', p.name, 24), p.more ? width('bold', p.more, 10) : 0), tall: p.more ? 36 : 24 }));
      items.slice(pins.length).forEach((p) => line(bend(at[0], [p.x, p.y]).d, x, y, 1, C.ink, 2, { borderDashArray: [1, 6] }));
      items.forEach((p) => { disc(x + p.x, y + p.y, p.r, C.orange, C.ink, 2); if (p.n) write('bold', p.n, x + p.x, y + p.y + 4.4, p.n.length > 1 ? 9 : 12.5, C.ink, 'c'); });
      const spots = placeLabels(items, signs, w, h); for (const t of m.towns) if (clearOf(items, spots, t.p, width('body', t.name, 9.5) + 8)) { disc(x + t.p[0], y + t.p[1], 1.6, C.soft); write('body', t.name, x + t.p[0] + 5, y + t.p[1] + 3, 9.5, C.soft); }
      spots.forEach((l, i) => { if (!l) return; halo('serif', items[i].name, x + l.x, y + l.y, 24, l.al); if (items[i].more) halo('bold', items[i].more, x + l.x, y + l.y + 13, 10, l.al, 4); }); };
    if (small) { disc(x + w / 2, y + h / 2, w / 2 + 1.6, C.ink); inRound(x + w / 2, y + h / 2, w / 2, go); } else inside(x, y, w, h, go);
  };
  const mapped = book.geo && pinsOf(book).length, gets = book.price || book.in?.length || book.out?.length, more = book.days.some((d) => d.more?.length || d.tip), know = book.know ?? [];
  // After the days come half sheets: what you get, what to know, and last the one next step, always at the foot of a sheet.
  const tallOf = (n, z) => know.slice(0, n).reduce((y, [, b]) => y + 20 + wrap('body', b, z, W - 2 * M).length * z * 1.42 + 20, 96); let kz = 13, fits = Math.min(6, know.length); while (fits && tallOf(fits, kz) > TH - 10) { if (kz > 9.5) kz -= 0.5; else { fits--; kz = 13; } }
  const halves = gets ? ['get'] : fits ? ['know'] : []; if ((book.days.length + halves.length + 1) % 2) halves.push(gets && fits ? 'know' : 'art'); halves.push('ask');
  const knows = halves.includes('know') ? know.slice(fits) : know, backPage = 1 + (mapped || book.why?.length ? 1 : 0) + (book.days.length + halves.length) / 2 + 1;

  /* Cover: words, then the drawing, then the facts */
  add(book.sky); { const a = draw(book.coverArt), ah = (W * a.h) / a.w, ay = H - ah - 118; logo(M, 42, C.ink); write('bold', book.kicker, M, 96, 12.5, C.ink);
    let z = size('serif', book.title, 66, W - 2 * M, book.accent ? 2 : 3, 34); while (z > 28 && (even('serif', book.title, z, W - 2 * M).length + (book.accent ? 1 : 0)) * z > ay - 134 - (book.flag ? 22 : 0)) z -= 2; const lines = even('serif', book.title, z, W - 2 * M).length + (book.accent ? 1 : 0), top = ((book.flag ? 118 : 96) + ay) / 2 + 2 - (lines * z) / 2 + z * 0.8; const y = heads('serif', book.title, M, top, z, W - 2 * M, C.ink, 0.98); if (book.accent) write('italic', book.accent, M, y, z, C.violet);
    rule(0, ay - 3, W, 3); art(book.coverArt, 0, ay, W); box(0, ay + ah, W, 120, C.ink); const fs = book.facts.slice(0, 3), cw = (W - 2 * M) / fs.length; const two = fs.some((f) => wrap('body', f[1], 12.5, cw - 12).length > 1), fy = two ? 74 : 60; fs.forEach((f, i) => { const zz = size('serif', f[0], 32, cw - 12, 1, 15); write('serif', f[0], M + i * cw, H - fy, zz, C.white); para('body', f[1], M + i * cw, H - fy + 22, 12.5, cw - 12, '#e8e1d5', 1.25); }); if (book.flag) write('bold', book.flag, M, 116, size('bold', book.flag, 11, W - 2 * M, 1, 8), C.ink); }

  /* The route, and why it is planned this way */
  if (mapped || book.why?.length) { add(C.pale); let y = 0; if (mapped) { const mh = book.why?.length ? TH : H - 150; drawMap(0, 0, W, mh); rule(0, mh, W, 3); y = mh; }
    if (book.why?.length) { const z = size('serif', book.whyTitle, 42, W - 2 * M, 1, 26); write('serif', book.whyTitle, M, y + 66, z, C.ink); const cards = book.why.slice(0, 4), fitsAll = (t) => cards.every((w) => wrap('body', w.text, t, 196).length * t * 1.4 <= (cards.length > 2 ? 86 : 200)); let wt = 12.5; while (wt > 7.5 && !fitsAll(wt)) wt -= 0.5; cards.forEach((w, i) => { const x = M + (i % 2) * 264, yy = y + 106 + Math.floor(i / 2) * 132; disc(x + 17, yy + 12, 17, C.ink); icon(w.icon, x + 7.5, yy + 2.5, 19, C.white, 1.5); write('serif', w.head, x + 46, yy + 20, size('serif', w.head, 25, 200, 1, 17), C.ink); para('body', w.text, x + 46, yy + 41, wt, 196, C.text, 1.4); }); }
    else { write('serif', book.mapTitle, M, y + 60, size('serif', book.mapTitle, 42, W - 2 * M, 1, 26), C.ink); para('body', book.mapNote ?? '', M, y + 86, 13, W - 2 * M, C.text); }
    write('body', `${book.stops.some((s) => s.lat == null) ? `Not on the map yet: ${book.stops.filter((s) => s.lat == null).map((s) => s.name).join(', ')}. ` : ''}Lines show the order of your stops, not the exact road or track.`, M, H - 20, 8.5, C.soft); }

  /* Two days to a sheet, on four equal tiles */
  const dayTile = (d, i, x, y) => { box(x, y, TW, TH, TILES[i % 4]); const max = TW - 2 * P, leg = d.leg != null && book.legs?.[d.leg]?.time ? book.legs[d.leg] : null, hi = d.hi.slice(0, 4); const dw = write('italic', 'Day', x + P, y + 72, 38, C.orange); write('serif', String(d.n), x + P + dw + 11, y + 72, 60, C.orange); if (d.at != null && mapped) drawMap(x + TW - P - 68, y + 20, 68, 68, { small: true, on: d.at, day: d });
    let yy = y + 112; if (leg) { icon(leg.icon ?? 'train', x + P, yy - 13, 16, C.violet, 1.5); { const t = `${book.stops[d.leg].name} to ${book.stops[d.leg + 1].name}${leg.time ? `, ${leg.time}` : ''}`, z = size('bold', t, 11.5, max - 22, 1, 7); write('bold', t, x + P + 22, yy, z, C.violet); } } else { const pw = write('bold', d.place, x + P, yy, 11.5, C.violet); if (d.date) write('body', d.date, x + P + pw + 9, yy, 11.5, C.soft); }
    let z = size('serif', d.title, 33, max, 2, 20); yy = heads('serif', d.title, x + P, yy + z * 0.98 + 2, z, max, C.ink); yy = yy - z * 0.72 + 8;
    const tw = (h) => (h.tag ? 56 : 0), bh = (h, t) => Math.max(36, wrap('bold', h.text, t, max - 38 - tw(h)).length * (t + 3.4) + 12); let t = 13.5; while (t > 10 && hi.reduce((n, h) => n + bh(h, t), 0) > y + TH - 40 - yy) t -= 0.5;
    for (const h of hi) { const ls = wrap('bold', h.text, t, max - 38 - tw(h)), hh = bh(h, t), mid = yy + hh / 2; disc(x + P + 14, mid, 14, C.ink); icon(h.icon ?? iconFor(h.text), x + P + 6, mid - 8, 16, C.white, 1.5); ls.forEach((l, k) => write('bold', l, x + P + 38, mid + t * 0.36 - ((ls.length - 1) * (t + 3.4)) / 2 + k * (t + 3.4), t, C.ink)); if (h.tag) write('bold', h.tag === 'in' ? 'Included' : 'Extra', x + TW - P, mid + 4, 10, h.tag === 'in' ? '#17643a' : C.soft, 'r'); yy += hh; }
    if (d.more?.length || d.tip) { const s = `Times and details: page ${backPage}`; write('body', s, x + P, y + TH - 18, 10, C.text); jumps.push([page, x + P, y + TH - 30, width('body', s, 10), 16]); } };
  const jumps = [];
  book.days.forEach((d, i) => { const row = i % 2, y = row * TH, flip = row === 1; if (!row) add(C.paper); art(d.art, flip ? TW : 0, y, TW); dayTile(d, i, flip ? 0 : TW, y); });
  const ask = (y) => { box(0, y, W, H - y, C.ink); const tw = 250, th = tw / 2; heads('serif', book.cta.head, M, y + 74, size('serif', book.cta.head, 50, tw, 2, 28), tw, C.white, 0.98); const n = even('serif', book.cta.head, size('serif', book.cta.head, 50, tw, 2, 28), tw).length; const e = para('body', book.cta.text, M, y + 74 + n * 48 - 14, 12.5, tw, '#e8e1d5', 1.42); pill(M, Math.max(e + 6, y + 262), tw, 48, C.orange, book.pdfLabel ?? book.cta.label, C.ink, book.pdfUrl ?? book.cta.url); const py = Math.max(e + 6, y + 262) + 74; write('bold', '+1 855 503 1555', M, py, 13, C.white); link(M, py - 14, tw, 20, 'tel:+18555031555'); if (book.mail) { write('body', book.mail, M, py + 18, 12.5, '#e8e1d5'); link(M, py + 5, tw, 18, `mailto:${book.mail}`); }
    const cw = 104, ch = (cw * 440) / 340, x0 = W - M - 2 * cw - 12, y0 = y + (H - y - 2 * ch - 12) / 2; [...book.endArt, ...book.days.map((d) => d.art)].filter((v, i, a) => a.indexOf(v) === i).slice(0, 4).forEach((id, i) => art(id, x0 + (i % 2) * (cw + 12), y0 + Math.floor(i / 2) * (ch + 12), cw)); };
  const getHalf = (y0) => { box(0, y0, W, TH, C.sand); let y = y0 + 68; write('serif', 'What you get', M, y, 42, C.ink);
    if (book.price) { write('serif', book.price.big, M, y + 58, size('serif', book.price.big, 54, W - 2 * M, 1, 26), C.ink); y = para('body', book.price.small, M, y + 80, 13, W - 2 * M, C.text) - 18; }
    let z = 9.5, low = y0 + TH - 22; const foot = [...(book.out?.length ? [[`${book.outLabel ?? 'Not in the price'}: ${plain(book.out)}.`, 11.5]] : []), ...(book.price?.note ? [[book.price.note, 10]] : [])].map(([t, s]) => ({ ls: wrap('body', t, s, W - 2 * M), s })), tall = foot.reduce((n, f) => n + f.ls.length * f.s * 1.36 + 5, 0); let fy = low - tall + 10;
    const items = book.in ?? [], top = y + 40, left = low - tall - 8 - top, lay = (z, two) => { const cw = two ? 226 : W - 2 * M - 28, ls = items.map((t) => wrap('bold', t, z, cw)), hs = ls.map((l) => l.length * z * 1.3 + 8), at = []; let a = 0, b = 0; items.forEach((_, i) => { if (two && i % 2) { at.push([264, b]); b += hs[i]; } else { at.push([0, a]); a += hs[i]; } }); return { ls, at, h: Math.max(a, b), z }; };
    let L = null; for (const [zz, two] of [[17, false], [15, false], [14.5, true], [13.5, true], [12.5, true], [11.5, true], [10.5, true], [9.5, true], [8.5, true], [7.5, true]]) { L = lay(zz, two); if (L.h <= left) break; }
    L.ls.forEach((ls, i) => { const x = M + L.at[i][0], yy = top + L.at[i][1]; icon('check', x, yy - L.z, L.z + 4, '#17643a', 2.2); ls.forEach((l, k) => write('bold', l, x + L.z + 13, yy + k * L.z * 1.3, L.z, C.ink)); });
    for (const f of foot) { f.ls.forEach((l) => { write('body', l, M, fy, f.s, C.text); fy += f.s * 1.36; }); fy += 5; } };
  const knowHalf = (y0) => { box(0, y0, W, TH, C.pale); write('serif', 'Good to know', M, y0 + 64, 42, C.ink); let y = y0 + 100; for (const [a, b] of know.slice(0, fits)) { write('serif', a, M, y, size('serif', a, 23, W - 2 * M, 1, 14), C.ink); y = para('body', b, M, y + 20, kz, W - 2 * M, C.text, 1.42) + 20; } };
  const artHalf = (y0) => { const ids = [...book.endArt, ...book.days.map((d) => d.art)].filter((v, i, a) => a.indexOf(v) === i); art(ids[0], 0, y0, TW); art(ids[1] ?? ids[0], TW, y0, TW); };
  let slot = book.days.length; const ends = { get: getHalf, know: knowHalf, art: artHalf, ask }; for (const k of halves) { if (slot % 2 === 0) add(C.ink); ends[k]((slot % 2) * TH); slot++; }

  /* The details, all in one place */
  const list = (z) => [...book.days.map((d) => [...(d.more ?? []), ...(d.tip ? [['Tip', d.tip]] : [])]).filter((l) => l.length), ...(knows.length ? [knows] : [])].reduce((n, l) => n + 28 + l.reduce((m, [k, v]) => m + Math.max(wrap('body', v, z, W - 2 * M - 120).length, wrap('bold', k, z, 112).length) * z * 1.36 + 5, 0), 0), sheets = (z) => Math.ceil(list(z) / (H - 118));
  let Z = 11; for (const z of [11, 10.5, 10, 9.5]) if (sheets(z) < sheets(Z)) Z = z; const L = Z * 1.36;
  let y = H, first = null; const ensure = (n, start) => { if (y + n > H - 34 || start) { add(C.paper); first ??= page; y = 50; write(start ? 'serif' : 'bold', start ? 'Times and details' : 'Times and details, continued', M, y, start ? 34 : 11, C.ink); y += start ? 6 : 6; } };
  const row = (k, v) => { const ls = wrap('body', v, Z, W - 2 * M - 120), ks = wrap('bold', k, Z, 112), h = Math.max(ls.length, ks.length) * L + 5; ensure(h); y += L; ks.forEach((l, i) => write('bold', l, M, y + i * L, Z, C.ink)); ls.forEach((l, i) => write('body', l, M + 120, y + i * L, Z, C.text)); y += h - L; };
  const head = (t, keep = 58) => { ensure(keep); y += 9; box(M, y, W - 2 * M, 0.8, C.line); y += 17; write('bold', t, M, y, 12.5, C.violet); y += 1; };
  if (more || knows.length) { ensure(0, true);
    for (const d of book.days) if (d.more?.length || d.tip) { head(`Day ${d.n}, ${d.place}${d.date ? `, ${d.date}` : ''}`); (d.more ?? []).forEach(([a, b]) => row(a, b)); if (d.tip) row('Tip', d.tip); }
    if (knows.length) { head('Good to know'); knows.forEach(([a, b]) => row(a, b)); }
    write('body', 'Drawings by ButlerButton. Map: Natural Earth. City positions: GeoNames, CC BY 4.0.' + (book.ref ? `  ·  ${book.ref}` : ''), M, H - 16, 8, C.soft);
    const now = page; for (const [p, x, yy, w, h] of jumps) { page = p; annot(x, yy, w, h, { Dest: [first.ref, PDFName.of('Fit')] }); } page = now;
  }
  return doc.save();
}
