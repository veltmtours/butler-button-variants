// The drawings. Every one is flat shapes in one hand: days are 340 x 440, covers 540 x 330.
// The page uses the SVG as it is; the PDF gets the same shapes as a flat list.
const TAG = /<(\/?)(g|path|rect|circle|ellipse)\b([^>]*?)(\/?)>/g;
const mul = (a, b) => [a[0] * b[0] + a[2] * b[1], a[1] * b[0] + a[3] * b[1], a[0] * b[2] + a[2] * b[3], a[1] * b[2] + a[3] * b[3], a[0] * b[4] + a[2] * b[5] + a[4], a[1] * b[4] + a[3] * b[5] + a[5]];
const matrix = (t = '') => { let m = [1, 0, 0, 1, 0, 0]; for (const [, f, v] of t.matchAll(/(translate|rotate|scale)\(([^)]*)\)/g)) { const [a, b] = v.trim().split(/[\s,]+/).map(Number); if (f === 'translate') m = mul(m, [1, 0, 0, 1, a, b ?? 0]); else if (f === 'scale') m = mul(m, [a, 0, 0, b ?? a, 0, 0]); else { const r = (a * Math.PI) / 180, c = Math.cos(r), s = Math.sin(r); m = mul(m, [c, s, -s, c, 0, 0]); } } return m; };
const oval = (x, y, a, b) => `M${x - a} ${y}A${a} ${b} 0 1 0 ${x + a} ${y}A${a} ${b} 0 1 0 ${x - a} ${y}Z`;

/** SVG text -> [{ m, d, fill, stroke, pen, opacity, dash, round }], in drawing order. */
export function shapes(svg) {
  const stack = [[1, 0, 0, 1, 0, 0]], look = [{}], out = [], KEEP = ['fill', 'stroke', 'stroke-width', 'stroke-linecap', 'opacity'];
  for (const [, end, tag, raw, self] of svg.matchAll(TAG)) {
    if (tag === 'g') { if (end) { stack.pop(); look.pop(); } else if (!self) { stack.push(mul(stack.at(-1), matrix(/transform="([^"]*)"/.exec(raw)?.[1]))); look.push({ ...look.at(-1), ...Object.fromEntries([...raw.matchAll(/([a-z-]+)="([^"]*)"/g)].filter((m) => KEEP.includes(m[1])).map((m) => [m[1], m[2]])) }); } continue; }
    const at = Object.fromEntries([...Object.entries(look.at(-1)), ...[...raw.matchAll(/([a-z-]+)="([^"]*)"/g)].map((m) => [m[1], m[2]])]), n = (k) => Number(at[k] ?? 0); let d = at.d;
    if (tag === 'circle') d = oval(n('cx'), n('cy'), n('r'), n('r')); else if (tag === 'ellipse') d = oval(n('cx'), n('cy'), n('rx'), n('ry'));
    else if (tag === 'rect') { const [x, y, w, h, r] = [n('x'), n('y'), n('width'), n('height'), n('rx')]; d = r ? `M${x + r} ${y}H${x + w - r}A${r} ${r} 0 0 1 ${x + w} ${y + r}V${y + h - r}A${r} ${r} 0 0 1 ${x + w - r} ${y + h}H${x + r}A${r} ${r} 0 0 1 ${x} ${y + h - r}V${y + r}A${r} ${r} 0 0 1 ${x + r} ${y}Z` : `M${x} ${y}H${x + w}V${y + h}H${x}Z`; }
    out.push({ m: at.transform ? mul(stack.at(-1), matrix(at.transform)) : stack.at(-1), d, fill: at.fill && at.fill !== 'none' ? at.fill : null, stroke: at.stroke && at.stroke !== 'none' ? at.stroke : null, pen: Number(at['stroke-width'] ?? 1), opacity: at.opacity ? Number(at.opacity) : 1, dash: at['stroke-dasharray']?.split(' ').map(Number), round: at['stroke-linecap'] === 'round' });
  }
  return out;
}

/* Which drawing a day gets. A real place is used only when both the country and the sight are named. */
const REAL = [
  ['Vietnam', 'vietnam_1', /temple of literature/i], ['Vietnam', 'vietnam_2', /hoan kiem|old quarter/i], ['Vietnam', 'vietnam_3', /ha ?long|lan ha/i], ['Vietnam', 'vietnam_6', /ninh binh|mua cave|trang an|tam coc/i], ['Vietnam', 'vietnam_4', /cat ba|phu quoc/i], ['Vietnam', 'vietnam_5', /street food|\bpho\b|food tour/i],
  ['Hawaii', 'hawaii_2', /diamond head/i], ['Hawaii', 'hawaii_3', /pearl harbor|uss arizona/i], ['Hawaii', 'hawaii_4', /makapuu/i], ['Hawaii', 'hawaii_5', /luau/i], ['Hawaii', 'hawaii_6', /snorkel|turtle/i], ['Hawaii', 'hawaii_1', /waikiki|sunset/i],
  ['Iceland', 'iceland_1', /blue lagoon/i], ['Iceland', 'iceland_2', /geysir|geyser|golden circle/i], ['Iceland', 'iceland_3', /hallgrimskirkja/i], ['Iceland', 'iceland_4', /skogafoss|waterfall/i], ['Iceland', 'iceland_5', /glacier/i],
  ['Italy', 'italy_2', /colosseum/i], ['Italy', 'italy_3', /vatican|sistine|st\.? peter/i], ['Italy', 'italy_1', /pantheon/i], ['Italy', 'italy_4', /florence.*(duomo|sunset|michelangelo)|duomo.*florence/i], ['Italy', 'italy_5', /uffizi/i], ['Italy', 'italy_7', /burano/i], ['Italy', 'italy_6', /gondola|rialto/i],
  ['Japan', 'japan_7', /kyoto railway museum|umekoji/i], ['Japan', 'japan_3', /railway museum/i], ['Japan', 'japan_4', /rainbow bridge|odaiba|yurikamome/i], ['Japan', 'japan_5', /senso-?ji|asakusa/i], ['Japan', 'japan_8', /arashiyama|bamboo/i], ['Japan', 'japan_9', /\bnara\b|todai-?ji/i], ['Japan', 'japan_2', /ueno park/i], ['Japan', 'japan_6', /bullet train|shinkansen|mount fuji/i],
  ['Mexico', 'mexico_2', /chichen itza/i], ['Mexico', 'mexico_3', /tulum|akumal/i], ['Mexico', 'mexico_4', /isla mujeres|catamaran/i], ['Mexico', 'mexico_1', /cancun.*beach|beach.*cancun/i],
];
const ANY = [
  ['any_fun', /\b(disney\w*|universal studios|theme park\w*|amusement park\w*|legoland|roller ?coaster\w*|coasters?|ferris wheel|fun ?fair|water ?park|fuji-q)\b/gi], ['any_snow', /\b(snow\w*|ski|skiing|alpine|sledding|ice hotel)\b/gi],
  ['any_boat', /\b(boat|cruise|sail\w*|ferry|kayak\w*|catamaran|island hop\w*)\b/gi], ['any_beach', /\b(beach\w*|swim\w*|snorkel\w*|surf\w*|pool|lagoon)\b/gi], ['any_hike', /\b(hike\w*|hiking|trail\w*|gorge|footpath|mountain\w*|volcano|glacier|summit|waterfall\w*|national park|canyon|safari)\b/gi],
  ['any_park', /\b(garden\w*|park|zoo|farm|picnic|forest|vineyard\w*|winery)\b/gi], ['any_museum', /\b(museum\w*|galler\w*|cathedral\w*|church\w*|temple\w*|palace\w*|castle|mosque|ruins|monument\w*)\b/gi], ['any_market', /\b(market\w*|food tour|street food|shop\w*|souk\w*|bazaar)\b/gi],
  ['any_train', /\b(train|rail\w*|tram)\b/gi], ['any_drive', /\b(drive|driving|road trip|road|rental car)\b/gi], ['any_dinner', /\b(dinner|supper|celebrat\w*|toast|wine tasting)\b/gi], ['any_rest', /\b(rest|slow|free day|easy|spa|coffee|breakfast|quiet)\b/gi], ['any_town', /\b(old town|town|village\w*|square|quarter|streets)\b/gi], ['any_city', /\b(city|downtown|skyline|neighborhood)\b/gi],
];
/** Drawings that suit a day whose words name nothing we have drawn. */
const PLAIN = ['any_rest', 'any_town', 'any_dinner', 'any_park'];
const count = (s, re) => (s.match(re) ?? []).length;
/** One drawing a day, none twice while others are left. days: [{ title, place, text }] */
export function pickArt(days, country = '') {
  const used = {}, here = REAL.filter(([c]) => new RegExp(c, 'i').test(country)), order = days.map((_, i) => i), out = [];
  for (const i of order) { const d = days[i], all = `${d.place} ${d.title} ${d.text}`, real = here.find(([, id, re]) => !used[id] && re.test(`${d.place} ${d.title}`)) ?? here.find(([, id, re]) => !used[id] && re.test(all)); if (real) { used[real[1]] = 1; out[i] = real[1]; } }
  for (const i of order) { if (out[i]) continue; const d = days[i]; let best = i === 0 ? 'any_arrive' : i === days.length - 1 && days.length > 1 ? 'any_leave' : null, top = -1e9;
    if (!best) ANY.forEach(([id, re], k) => { const inland = id === 'any_beach' && /\b(lake|river)\b/i.test(`${d.place} ${d.title} ${d.text}`), n = inland ? 0 : count(d.title, re) * 4 + count(d.text, re), s = n - (used[id] ?? 0) * 6 - (id === out[i - 1] || id === out[i - 2] ? 8 : 0) - k * 0.01 - (n || PLAIN.includes(id) ? 0 : 20); if (s > top) { top = s; best = id; } });
    used[best] = (used[best] ?? 0) + 1; out[i] = best; }
  return out;
}
