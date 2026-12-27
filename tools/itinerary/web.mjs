// The itinerary as a web page. book -> HTML. Same content and order as pdf.mjs.
import { C, ICONS, bend, plain, daysOut, zoomMin, showsCoast, frame, iconFor, mapShapes, nightsText, pinsOf, placeLabels, clearOf } from './parts.mjs';
const esc = (s) => String(s ?? '').replace(/[&<>"]/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' })[c]);
const ic = (n, cls = 'ic') => `<svg class="${cls}" viewBox="0 0 24 24" aria-hidden="true"><path d="${ICONS[n] ?? ICONS.spark}"/></svg>`;
const TAG = { in: ['check', 'Included'], extra: ['', 'Extra'] };

/** The whole route. `on` marks one stop; `small` is the inset on a day's photo. */
export function mapSvg(book, w, h, { small = false, on = -1, day = null, label = '' } = {}) {
  const pins = pinsOf(book); if (!pins.length || !book.geo) return '';
  const side = day?.side, here = day?.at != null ? book.stops[day.at] : null, zoom = side && here?.lat != null && showsCoast(book, here, side);
  const outs = daysOut(book), close = zoom && !outs.length, f = frame(close ? [here, side] : [...pins, ...outs], w, h, { pad: small ? 0.24 : 0.17, min: close ? zoomMin(here, side) : book.geo.coast ? (pins.length > 1 ? 1.5 : 0.9) : 0.5 }), m = mapShapes(book.geo, f);
  const at = pins.map((p) => f.at(p.lon, p.lat)), r = small ? 6.5 : 13;
  const signs = [], legs = book.stops.slice(1).map((s, i) => { const a = book.stops[i]; if (a.lat == null || s.lat == null || a.name === s.name) return ''; const p = f.at(a.lon, a.lat), q = f.at(s.lon, s.lat), l = bend(p, q), g = book.legs?.[i], sign = !small && g?.time && Math.hypot(p[0] - q[0], p[1] - q[1]) > 84; if (sign) signs.push([...l.mid, 15]);
    return `<path class="leg" data-leg="${i}" d="${l.d}"/>` + (sign ? `<g class="lt" transform="translate(${l.mid[0].toFixed(1)} ${l.mid[1].toFixed(1)})"><circle r="15"/><g transform="translate(-9 -9) scale(.75)"><path d="${ICONS[g.icon] ?? ICONS.train}"/></g></g>` : ''); }).join('');
  let extra = '';
  if (zoom) { const a = f.at(here.lon, here.lat), b = f.at(side.lon, side.lat); extra = `<path class="leg on" d="${bend(a, b).d}"/><circle class="pin on" cx="${b[0].toFixed(1)}" cy="${b[1].toFixed(1)}" r="${r}"/>`; }
  const items = [...pins.map((p, i) => ({ x: at[i][0], y: at[i][1], r, name: p.name, more: nightsText(p.nights) })), ...(small ? [] : outs.map((p) => { const [x, y] = f.at(p.lon, p.lat); return { x, y, r: 8, name: p.name, more: '', must: true }; }))].map((p) => ({ ...p, wide: Math.max(p.name.length * 10.5, p.more.length * 7.5), tall: p.more ? 40 : 25 }));
  const spots = small ? [] : placeLabels(items, signs, w, h), A = { l: 'start', r: 'end', c: 'middle' };
  const names = spots.map((l, i) => l && `<g text-anchor="${A[l.al]}"><text class="nm" x="${l.x.toFixed(1)}" y="${l.y.toFixed(1)}">${esc(items[i].name)}</text>${items[i].more ? `<text class="ng" x="${l.x.toFixed(1)}" y="${(l.y + 17).toFixed(1)}">${items[i].more}</text>` : ''}</g>`).filter(Boolean).join('');
  if (!small && !zoom) extra += items.slice(pins.length).map((p) => `<path class="leg" d="${bend(at[0], [p.x, p.y]).d}"/><circle class="pin" cx="${p.x.toFixed(1)}" cy="${p.y.toFixed(1)}" r="8"/>`).join('');
  const marks = pins.map((p, i) => { const [x, y] = at[i], active = p.ns.some((n) => n - 1 === on); if (x < 0 || x > w || y < 0 || y > h) return '';
    return `<g class="stop${active ? ' on' : ''}"><circle class="pin" cx="${x.toFixed(1)}" cy="${y.toFixed(1)}" r="${r}"/>${small ? '' : `<text class="no" x="${x.toFixed(1)}" y="${(y + 5).toFixed(1)}">${p.ns.join('·')}</text>`}</g>`; }).join('') + names;
  const towns = small ? '' : m.towns.filter((t) => clearOf(items, spots, t.p, t.name.length * 6.5 + 10)).map((t) => `<g class="tw"><circle cx="${t.p[0].toFixed(1)}" cy="${t.p[1].toFixed(1)}" r="2"/><text x="${(t.p[0] + 6).toFixed(1)}" y="${(t.p[1] + 4).toFixed(1)}">${esc(t.name)}</text></g>`).join('');
  return `<svg class="map${small ? ' small' : ''}" viewBox="0 0 ${w} ${h}" preserveAspectRatio="xMidYMid slice" role="img" aria-label="${esc(label || `Map: ${pins.map((p) => p.name).join(', then ')}`)}"><path class="sea" d="M0 0h${w}v${h}H0z"/><g${m.coast == null ? '' : ' class="lined"'}><path class="land" d="${m.land}"/><path class="home" d="${m.home}"/><path class="lake" d="${m.water}"/><path class="bd" d="${m.borders}"/>${m.coast == null ? '' : `<path class="coast" d="${m.coast}"/>`}</g>${towns}${legs}${extra}${marks}</svg>`;
}

const TILES = [C.paper, C.peach, C.pale, C.sand];
const svgArt = (draw, id, cls = 'art', label = true) => { const a = draw(id); return `<svg class="${cls}" viewBox="0 0 ${a.w} ${a.h}" preserveAspectRatio="xMidYMid slice" ${label ? `role="img" aria-label="${esc(a.alt)}"` : 'aria-hidden="true"'}>${a.svg}</svg>`; };
const legOf = (book, d) => (d.leg != null && book.legs?.[d.leg]?.time ? { a: book.stops[d.leg], b: book.stops[d.leg + 1], ...book.legs[d.leg] } : null);

/** One day is two tiles of the same size: the drawing, and the headline with what happens. */
function dayHtml(book, d, i, draw) {
  const leg = legOf(book, d), flip = Math.floor(i / 2) % 2 === 1;
  const hi = d.hi.slice(0, 4).map((h) => `<li>${ic(h.icon ?? iconFor(h.text))}<span>${esc(h.text)}</span>${h.tag ? `<em class="${h.tag}">${TAG[h.tag][1]}</em>` : ''}</li>`).join('');
  // A long headline over long highlights needs smaller type to stay inside its tile.
  const need = Math.ceil(d.title.length / 21) * 35 + d.hi.slice(0, 4).reduce((n, h) => n + 8 + Math.max(32, Math.ceil((h.text.length + (h.tag ? 9 : 0)) / 30) * 19), -8), tight = need > 236 ? ' tight' : '';
  const where = leg && ![leg.a.name, leg.b.name].includes(d.place) ? [['Where', d.place]] : [];
  const more = d.more?.length || d.tip ? `<details><summary><span class="o">Times and details</span><span class="c">Close</span></summary><dl>${[...where, ...(d.more ?? [])].map(([k, v]) => `<div><dt>${esc(k)}</dt><dd>${esc(v)}</dd></div>`).join('')}${d.tip ? `<div><dt>Tip</dt><dd>${esc(d.tip)}</dd></div>` : ''}</dl></details>` : '';
  const inset = d.at != null && book.geo ? mapSvg(book, 120, 120, { small: true, on: d.at, day: d, label: `Where day ${d.n} is: ${d.side?.name ?? d.place}` }) : '';
  return `<article class="day${flip ? ' flip' : ''}${i % 2 ? ' even' : ''}" id="day-${d.n}"><figure>${svgArt(draw, d.art)}</figure>
<div class="tile${tight}" style="background:${TILES[i % 4]}"><div class="cell"><div class="top"><p class="dn"><i>Day</i> ${d.n}</p>${inset}</div>
<p class="pl">${leg ? `${ic(leg.icon)}<b>${esc(leg.a.name)} to ${esc(leg.b.name)}${leg.time ? `, ${esc(leg.time)}` : ''}</b>` : `<b>${esc(d.place)}</b>`}${d.date ? `<span>${esc(d.date)}</span>` : ''}</p><h3>${esc(d.title)}</h3><ul class="hi">${hi}</ul>${more}</div></div></article>`;
}
const routeList = (book) => `<ol class="stops">${pinsOf(book).map((p) => `<li><b>${p.ns.join('·')}</b><span>${esc(p.name)}</span><em>${nightsText(p.nights)}</em></li>`).join('')}${daysOut(book).map((p) => `<li class="out"><b></b><span>${esc(p.name)}</span><em>day trip</em></li>`).join('')}</ol>`;

/** The page without its frame: { css, body, script }. */
export function renderBody(book, { draw, site = {} } = {}) {
  // site: what the place that shows the page adds. { head, brand, go: [label, url], pdf, more, foot, script }
  const pins = pinsOf(book), lost = book.stops.filter((s) => s.lat == null).map((s) => s.name), get = book.price || book.in?.length || book.out?.length;
  const btns = `<p class="btns"><a class="btn" href="${esc(book.cta.url)}" data-quote>${esc(book.cta.label)}</a><a class="pill" href="${esc(site.pdf ?? '#')}"${site.pdf ? ' download' : ' data-slot="download"'}>Download itinerary</a>${site.also ?? ''}</p>`;
  const brand = `<${site.brand ? `a href="${esc(site.brand)}"` : 'p'} class="brand">${LOGO}ButlerButton</${site.brand ? 'a' : 'p'}>`;
  const why = book.why?.length ? `<div class="why${get ? '' : ' full'}${book.why.length < 3 ? ' few' : ''}"><div class="pad"><h2>${esc(book.whyTitle)}</h2><ul>${book.why.map((w) => `<li>${ic(w.icon)}<b>${esc(w.head)}</b><span>${esc(w.text)}</span></li>`).join('')}</ul></div></div>` : '';
  const got = get ? `<div class="get${why ? '' : ' full'}"><div class="pad"><h2>What you get</h2>${book.price ? `<p class="cost"><b>${esc(book.price.big)}</b><span>${esc(book.price.small)}</span></p>` : ''}${!book.in?.length ? '' : `<ul class="yes">`}${(book.in ?? []).map((t) => `<li>${ic('check')}${esc(t)}</li>`).join('')}${!book.in?.length ? '' : '</ul>'}${book.out?.length ? `<p class="nb"><b>${esc(book.outLabel ?? 'Not in the price')}:</b> ${esc(plain(book.out))}.</p>` : ''}${book.price?.note ? `<p class="nb">${esc(book.price.note)}</p>` : ''}</div></div>` : '';
  const body = `<header class="hero" style="background:${book.sky}"><div class="ht"><div class="nav">${brand}${site.go ? `<a class="go" href="${esc(site.go[1])}">${esc(site.go[0])}</a>` : ''}</div>
<div><p class="kick">${esc(book.kicker)}</p><h1>${esc(book.title)}${book.accent ? ` <em>${esc(book.accent)}</em>` : ''}</h1><p class="lead">${esc(book.lead)}</p></div>
<div><ul class="facts">${book.facts.map((f) => `<li><b>${esc(f[0])}</b><span>${esc(f[1])}</span></li>`).join('')}</ul>${btns}${book.flag ? `<p class="flag">${esc(book.flag)}</p>` : ''}</div></div>${svgArt(draw, book.coverArt)}</header>
<main>
${book.geo && pins.length ? `<section class="route"><div class="mapbox">${mapSvg(book, 684, 442)}${mapSvg(book, 400, 400).replace('class="map"', 'class="map tall"')}</div><div class="pad"><h2>${esc(book.mapTitle)}</h2>${routeList(book)}<p class="cap">${lost.length ? `Not on the map yet: ${esc(lost.join(', '))}. ` : ''}Lines show the order of your stops, not the exact road or track.</p></div></section>` : ''}
<section class="days" aria-label="Day by day">${book.days.map((d, i) => dayHtml(book, d, i, draw)).join('\n')}${book.days.length % 6 ? `<div class="rest a${book.days.length % 2} b${book.days.length % 3}" style="background:${C.violet}"><p>${esc(book.cta.head)}</p><a class="btn" href="${esc(book.cta.url)}" data-quote>${esc(book.cta.label)}</a></div>` : ''}</section>
${why || got ? `<section class="pair">${why}${got}</section>` : ''}
<section class="end"><div class="pad"><h2>${esc(book.cta.head)}</h2><p>${esc(book.cta.text)}</p>${btns}<p class="tel">+1 855 503 1555</p></div>${book.endArt.map((id) => svgArt(draw, id, 'art', false)).join('')}</section>
${book.know?.length ? `<section class="fine">${book.knowOpen ? '<h2>Good to know</h2>' : '<details><summary><span class="o">Good to know before you go</span><span class="c">Close</span></summary>'}<dl>${book.know.map(([a, b]) => `<div><dt>${esc(a)}</dt><dd>${esc(b)}</dd></div>`).join('')}</dl>${book.knowOpen ? '' : '</details>'}</section>` : ''}
${site.more ?? ''}</main>
<footer>${brand}${site.foot ?? '<p>+1 855 503 1555 · occ@butlerbutton.co</p>'}<p class="cap">Drawings by ButlerButton. Map: Natural Earth. City positions: GeoNames, CC BY 4.0.</p></footer>
<div class="bar"><span><b>${esc(book.price ? book.price.big : book.facts[0][0])}</b><i>${esc(book.price ? book.price.short : book.facts[0][1])}</i></span><a class="btn" href="${esc(book.cta.url)}" data-quote>${esc(book.cta.short ?? book.cta.label)}</a></div>
`;
  return { css: CSS, body, script: SCRIPT };
}
export function renderPage(book, { draw, fonts = true, site = {} } = {}) {
  const { css, body, script } = renderBody(book, { draw, site });
  return `<!doctype html>
<html lang="en"><head>${site.head ?? `<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>${esc(book.name)}</title><meta name="description" content="${esc(book.lead)}">`}
${fonts ? '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600&family=Instrument+Serif:ital@0;1&display=swap">' : ''}
<style>${css}</style></head><body>
${body}<script>${script}</script>${site.script ?? ''}</body></html>`;
}

const LOGO = '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="#2b1b52" d="M5 0h14c3 0 5 2 5 5v14c0 3-2 5-5 5H5c-3 0-5-2-5-5V5c0-3 2-5 5-5z"/><circle fill="#fff" cx="12" cy="6.400" r="1.200"/><path fill="#fff" d="M4.800 15.400c0-4.200 3.200-7.200 7.200-7.200s7.200 3 7.200 7.200zM4 16.400h16v1.800H4z"/></svg>';

const SCRIPT = `{
const bar=document.querySelector('.bar'),hero=document.querySelector('.hero'),end=document.querySelector('.end');
if('IntersectionObserver'in window){const hide=new Set(),watch=new IntersectionObserver(es=>{for(const e of es)e.isIntersecting?hide.add(e.target):hide.delete(e.target);bar.classList.toggle('up',!hide.size)});watch.observe(hero.querySelector('.btns'));watch.observe(end)}
}`;

/** Sizes inside a tile follow the tile: 340 units across, on every screen. */
const u = (n) => `calc(${n} * 100cqi / 340)`;
export const CSS = `
*{box-sizing:border-box;min-width:0}html{scroll-behavior:smooth}
body{margin:0;background:${C.paper};color:${C.text};font:16px/1.5 Inter,system-ui,sans-serif;overflow-x:clip;-webkit-font-smoothing:antialiased}
h1,h2,h3{font-family:"Instrument Serif",Georgia,serif;font-weight:400;letter-spacing:-.01em;color:${C.ink};margin:0;text-wrap:balance}
p,ul,ol,dl,dd,figure{margin:0;padding:0}ul,ol{list-style:none}svg{display:block;max-width:100%}
.ic{width:24px;height:24px;flex:none;fill:none;stroke:currentColor;stroke-width:1.700;stroke-linecap:round;stroke-linejoin:round}
.nav{display:flex;justify-content:space-between;align-items:center;gap:16px}.go{background:${C.ink};color:#fff;padding:9px 17px;border-radius:99px;font-size:.88rem;font-weight:500;text-decoration:none;white-space:nowrap}
.brand{text-decoration:none;display:flex;align-items:center;gap:9px;font-weight:600;font-size:1.05rem;color:${C.ink}}.brand svg{width:26px;height:26px}
button.pill{background:none;font:600 1rem Inter,system-ui,sans-serif;cursor:pointer}button:disabled{opacity:.6}.btns{display:flex;flex-wrap:wrap;gap:10px}
.btn,.pill{display:inline-flex;align-items:center;justify-content:center;min-height:50px;padding:0 24px;border-radius:99px;font-weight:600;text-decoration:none;white-space:nowrap}
.btn{background:${C.orange};color:${C.ink}}.btn:hover{background:#ff6a3a}.pill{border:2px solid currentColor;color:inherit}
a:focus-visible,summary:focus-visible{outline:3px solid ${C.sea};outline-offset:3px}
.art{width:100%;height:100%}

.hero{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.32fr);color:${C.ink}}
.hero .art{aspect-ratio:540/330;height:100%;border-left:3px solid ${C.ink}}
.ht{display:flex;flex-direction:column;justify-content:space-between;gap:22px;padding:22px clamp(20px,2.600vw,48px) 26px}
.hero h1{font-size:clamp(2.700rem,4.500vw,5.200rem);line-height:.96}.hero h1 em{font-style:italic;color:${C.violet}}
.kick{font-weight:600;font-size:.92rem;margin-bottom:8px}.lead{font-size:1.080rem;max-width:32em;margin-top:12px}
.flag{margin-top:14px;font-size:.9rem;font-weight:500;max-width:36em}.facts{display:flex;flex-wrap:wrap;gap:6px 28px;margin-bottom:18px}.facts b{display:block;white-space:nowrap;font:400 clamp(1.350rem,2vw,1.900rem)/1.1 "Instrument Serif",serif}.facts span{display:block;font-size:.9rem;line-height:1.35}

.route{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);border-top:3px solid ${C.ink};border-bottom:3px solid ${C.ink};background:${C.paper}}
.mapbox{aspect-ratio:684/442;border-right:3px solid ${C.ink}}
.pad{padding:clamp(26px,3vw,54px) clamp(20px,3.400vw,64px)}.route .pad{display:flex;flex-direction:column;justify-content:center}
.route h2,.why h2,.get h2{font-size:clamp(2.300rem,4vw,4rem);line-height:1}
.stops{margin:22px 0 18px;display:grid;gap:12px}.stops li{display:flex;align-items:center;gap:14px}.stops b{display:grid;place-items:center;width:34px;height:34px;border-radius:50%;background:${C.orange};color:${C.ink};font-weight:600;font-size:.95rem;flex:none}.stops .out b{width:16px;height:16px;margin:0 9px;background:${C.ink}}
.stops span{font:400 1.700rem/1.1 "Instrument Serif",serif;color:${C.ink}}.stops em{font-style:normal;font-weight:500;color:${C.soft}}
.map.tall{display:none}.map{width:100%;height:100%;background:${C.sea}}.sea,.lake{fill:${C.sea}}.land{fill:${C.lilac}}.home{fill:#fff}.bd{fill:none;stroke:#fff;stroke-width:1;opacity:.7}.coast{fill:none}.land,.home,.coast{stroke:${C.ink};stroke-width:1.200;stroke-linejoin:round}
.leg{fill:none;stroke:${C.ink};stroke-width:2.500;stroke-dasharray:1 7;stroke-linecap:round}.leg.on{stroke:${C.orange};stroke-dasharray:none;stroke-width:3.500}
.mapbox .pin{fill:${C.orange};stroke:${C.ink};stroke-width:2.200}.pin{fill:${C.ink};stroke:#fff;stroke-width:2.500}.on .pin,.pin.on{fill:${C.orange}}.no{fill:${C.ink};font:600 13px Inter,sans-serif;text-anchor:middle}
.nm{font:400 25px "Instrument Serif",serif;fill:${C.ink};paint-order:stroke;stroke:#fff;stroke-width:5px;stroke-linejoin:round}.ng{font:500 13px Inter,sans-serif;fill:${C.ink};paint-order:stroke;stroke:#fff;stroke-width:4px;stroke-linejoin:round}
.tw circle{fill:${C.soft}}.tw text{font:400 12px Inter,sans-serif;fill:${C.soft}}
.lt circle{fill:#fff;stroke:${C.ink};stroke-width:1.500}.lt path{fill:none;stroke:${C.ink};stroke-width:2;stroke-linecap:round;stroke-linejoin:round}
.cap{font-size:.84rem;color:${C.soft}}

.days{display:grid;grid-template-columns:repeat(2,minmax(0,1fr))}
.day{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr)}.day figure,.tile{aspect-ratio:340/440;overflow:hidden}.flip figure{order:2}
.tile{position:relative;container-type:inline-size}.cell{height:100%;padding:${u(22)} ${u(24)} ${u(12)};display:flex;flex-direction:column}
.top{display:flex;justify-content:space-between;align-items:center;height:${u(76)};flex:none}
.dn{color:${C.orange};font:400 ${u(66)}/1 "Instrument Serif",serif}.dn i{font-size:${u(42)}}
.map.small{width:${u(76)};height:${u(76)};border-radius:50%;border:2px solid ${C.ink};flex:none}.map.small .leg{stroke-width:2.200;stroke-dasharray:none}.map.small .pin{stroke-width:2}.map.small .land,.map.small .home,.map.small .coast{stroke-width:.8}.map .lined .land,.map .lined .home{stroke:none}.map .lined .bd{stroke:${C.violet};stroke-width:1;opacity:.55}
.pl{display:flex;align-items:baseline;gap:0 ${u(8)};font-weight:600;font-size:${u(13)};line-height:1.4;color:${C.violet};margin-top:${u(8)}}.pl b{font-weight:600}.pl .ic{width:${u(18)};height:${u(18)};align-self:flex-start}.pl span{white-space:nowrap;color:${C.soft};font-weight:500}
.tile h3{font-size:${u(35)};line-height:1;margin-top:${u(4)}}
.hi{margin-top:${u(14)};display:grid;gap:${u(8)}}.hi li{display:flex;align-items:center;gap:${u(11)};font-size:${u(15)};font-weight:500;line-height:1.25;color:${C.ink}}
.hi .ic{width:${u(32)};height:${u(32)};padding:${u(6.5)};border-radius:50%;background:${C.ink};color:#fff}
.tight h3{font-size:${u(28)}}.tight .hi{margin-top:${u(10)};gap:${u(5)}}.tight .hi li{font-size:${u(13.5)};line-height:1.2}.tight .hi .ic{width:${u(28)};height:${u(28)};padding:${u(5.5)}}.hi em{font-style:normal;font-size:${u(11.5)};font-weight:600;margin-left:auto;white-space:nowrap}.hi em.in{color:#17643a}.hi em.extra{color:${C.soft}}
summary{cursor:pointer;font-weight:600;list-style:none;text-decoration:underline;text-underline-offset:.25em;color:${C.ink}}summary::-webkit-details-marker{display:none}details[open] .o,details:not([open]) .c{display:none}
.tile details{margin-top:auto}.tile summary{font-size:${u(13)};padding:${u(12)} 0}
.tile details[open]{position:absolute;inset:0;margin:0;background:inherit;padding:${u(10)} ${u(24)} ${u(20)};overflow:auto;background:${C.ink};color:#fff}.tile details[open] summary{color:#fff}
.tile dl{font-size:${u(14)};line-height:1.42}dl div{padding:.7em 0;border-top:1px solid currentColor}dt{font-weight:600}
.rest{display:grid;place-content:center;justify-items:center;gap:22px;padding:30px;text-align:center;color:#fff}.rest p{font:400 clamp(2.200rem,4vw,4rem)/1 "Instrument Serif",serif}

.a0{display:none}
.pair{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));border-top:3px solid ${C.ink}}.full{grid-column:1/-1}
.why{background:${C.pale}}.why ul{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:26px 28px;margin-top:28px}.why.full ul{grid-template-columns:repeat(4,minmax(0,1fr))}.why.full.few ul{grid-template-columns:repeat(2,minmax(0,1fr));max-width:70em}.why .ic{width:38px;height:38px;color:${C.violet};stroke-width:1.400}.why b{display:block;font:400 1.600rem/1.1 "Instrument Serif",serif;margin:8px 0 4px;color:${C.ink}}
.get{background:${C.sand}}.cost b{display:block;font:400 clamp(2.800rem,5vw,4.600rem)/1 "Instrument Serif",serif;margin-top:16px;color:${C.ink}}
.yes{display:grid;gap:11px;margin-top:22px}.get.full .yes{grid-template-columns:repeat(2,minmax(0,1fr))}.yes li{display:flex;gap:12px;font-size:1.080rem;font-weight:500;align-items:center;color:${C.ink}}.yes .ic{color:#17643a;stroke-width:2.400}.nb{margin-top:16px;font-size:.92rem;max-width:44em}
.end{display:grid;grid-template-columns:2fr 1fr 1fr;background:${C.ink};color:#fff}.end .art{aspect-ratio:340/440;height:auto}.end .pad{align-self:center}.end h2{color:#fff;font-size:clamp(2.800rem,5vw,5rem);line-height:.96}.end p{margin:14px 0 0;max-width:32em;font-size:1.080rem}.end .btns{margin-top:24px}.end .tel{font-weight:600}
.fine,footer{padding:22px clamp(20px,3.400vw,64px)}.fine{border-bottom:1px solid ${C.line}}.fine dl{max-width:46em;margin-top:12px}.fine h2{font-size:clamp(2.300rem,4vw,4rem);line-height:1}footer{display:flex;flex-wrap:wrap;gap:6px 26px;align-items:center;font-size:.92rem;padding-bottom:36px}
.more{padding:clamp(26px,3vw,54px) clamp(20px,3.400vw,64px);border-bottom:1px solid ${C.line}}.more h2{font-size:clamp(2.300rem,4vw,4rem);line-height:1}.more ul{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:22px;margin-top:24px}.more a{display:block;text-decoration:none;color:${C.ink}}.more .art{height:auto;aspect-ratio:540/330}.more b{display:block;font:400 1.700rem/1.1 "Instrument Serif",serif;margin-top:10px}.more span{color:${C.soft}}
footer a{color:inherit}.links{display:flex;flex-wrap:wrap;gap:4px 20px}
.bar{display:none}
@media(max-width:1199px){
.days{grid-template-columns:repeat(3,minmax(0,1fr))}.day{grid-template-columns:minmax(0,1fr);grid-template-rows:auto 1fr}.flip figure{order:0}
.tile{aspect-ratio:auto;min-height:0}.cell{height:auto;min-height:100%;padding-top:${u(16)};padding-bottom:${u(16)}}.hi{margin-bottom:${u(6)}}
.tile details[open]{position:static;background:none;color:inherit;padding:0}.tile details[open] summary{color:${C.ink}}
.rest{display:grid}.b0{display:none}.b1{grid-column:span 2}.b2{grid-column:span 1}
.end{grid-template-columns:repeat(2,minmax(0,1fr))}.end .pad{grid-column:1/-1}.end .art{aspect-ratio:1}.why.full ul{grid-template-columns:repeat(2,minmax(0,1fr))}
.hero{grid-template-columns:minmax(0,1fr)}.hero .art{height:auto;border-left:0;border-top:3px solid ${C.ink}}.hero h1{font-size:clamp(2.900rem,8vw,5rem)}}
@media(max-width:899px){.days{grid-template-columns:repeat(2,minmax(0,1fr))}.rest{grid-column:auto}.a0{display:none}.a1{display:grid}}
@media(max-width:699px){
.more ul{grid-template-columns:minmax(0,1fr)}.days{grid-template-columns:minmax(0,1fr)}.rest{display:none}.map.tall{display:block}.map.tall~.x,.mapbox .map:not(.tall){display:none}
.route,.pair{grid-template-columns:minmax(0,1fr)}.mapbox{border-right:0;border-bottom:3px solid ${C.ink};aspect-ratio:1}.why ul,.get.full .yes{grid-template-columns:minmax(0,1fr)}.why.full ul,.why.full.few ul{grid-template-columns:minmax(0,1fr)}
.btns .btn{flex:1 1 100%}.btns .pill{flex:1 1 auto;padding:0 16px}.ht{gap:18px;padding-top:18px}
.hero{position:relative;padding-top:66px}.hero .nav{position:absolute;top:0;left:0;right:0;height:66px;padding:0 20px}.hero .art{order:-1;border-top:3px solid ${C.ink};border-bottom:3px solid ${C.ink}}.hero h1{font-size:clamp(2.500rem,11vw,3.600rem)}
.bar{position:fixed;left:0;right:0;bottom:0;display:flex;align-items:center;justify-content:space-between;gap:14px;background:#fff;padding:10px 16px calc(10px + env(safe-area-inset-bottom,0px));border-top:3px solid ${C.ink};transform:translateY(110%);transition:transform .25s;z-index:5}.bar.up{transform:none}
.bar b{display:block;font:400 1.350rem/1.1 "Instrument Serif",serif}.bar i{font-style:normal;font-size:.8rem;color:${C.soft}}.bar .btn{min-height:46px;padding:0 20px}
footer{padding-bottom:104px}}
@media(prefers-reduced-motion:reduce){html{scroll-behavior:auto}.bar{transition:none}}
`;
