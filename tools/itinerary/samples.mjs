// Writes the sample trips' pages and PDFs. Called by tools/build_trips.py with the plans in a JSON file.
import fs from 'node:fs';
import path from 'node:path';
import crypto from 'node:crypto';
import * as lib from 'pdf-lib';
import fontkit from '@pdf-lib/fontkit';
import { renderPage } from './web.mjs';
import { renderPdf } from './pdf.mjs';

const here = path.dirname(new URL(import.meta.url).pathname);
const { site: SITE, books, art, stamp, out } = JSON.parse(fs.readFileSync(process.argv[2], 'utf8'));
const draw = (id) => art[id];
const font = (n) => new Uint8Array(fs.readFileSync(path.join(here, 'fonts', `${n}.ttf`)));
const fonts = { body: font('body'), bold: font('bold'), serif: font('serif'), italic: font('italic') };
const esc = (s) => String(s).replace(/[&<>"]/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' })[c]);
const seal = { stamp, pdfs: {} };

for (const b of books) {
  const geo = JSON.parse(fs.readFileSync(path.join(here, 'geo', `${b.id}.json`), 'utf8')), book = { ...b, geo };
  const url = `${SITE}/trips/${b.id}/`, title = `${b.name} | ButlerButton`, dir = path.join(out, b.id);
  const head = `
<script src="/assets/ga.js"></script>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>${esc(title)}</title><meta name="description" content="${esc(b.desc)}">
<meta property="og:type" content="article"><meta property="og:title" content="${esc(title)}"><meta property="og:description" content="${esc(b.desc)}"><meta property="og:url" content="${url}">
<link rel="canonical" href="${url}"><link rel="icon" type="image/svg+xml" href="/assets/logo.svg">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<!-- Built by tools/build_trips.py, ${stamp}. Change the plan there, not here. -->
`;
  const others = books.filter((o) => o !== b).map((o) => { const a = draw(o.coverArt); return `<li><a href="/trips/${o.id}/"><svg class="art" viewBox="0 0 540 330" aria-hidden="true">${a.svg}</svg><b>${esc(o.short)}</b><span>${esc(o.length)} · ${esc(o.kind)}</span></a></li>`; }).join('');
  const html = renderPage(book, { draw, site: {
    head, brand: '/', go: ['Plan my trip', '/#plan'], pdf: b.pdf,
    more: `<section class="more"><h2>More sample trips</h2><ul>${others}</ul></section>`,
    foot: '<p class="links"><a href="tel:+18555031555">+1 855 503 1555</a><a href="mailto:occ@butlerbutton.co">Contact</a><a href="https://www.butlerbutton.co/terms" target="_blank" rel="noopener noreferrer">Terms</a><a href="https://www.butlerbutton.co/privacy" target="_blank" rel="noopener noreferrer">Privacy</a></p><p>© 2026 ButlerButton · VELTM Inc.</p>',
  } });
  fs.mkdirSync(dir, { recursive: true });
  fs.writeFileSync(path.join(dir, 'index.html'), html);
  const pdf = Buffer.from(await renderPdf({ ...book, made: new Date('2026-12-27T00:00:00Z') }, { lib, fontkit, fonts, draw }));
  fs.writeFileSync(path.join(dir, b.pdf), pdf);
  seal.pdfs[b.pdf] = crypto.createHash('sha256').update(pdf).digest('hex');
  console.log('built', b.id, `${Math.round(html.length / 1024)} KB page`, `${Math.round(pdf.length / 1024)} KB PDF`);
}
fs.writeFileSync(path.join(here, 'built.json'), `${JSON.stringify(seal, null, 1)}\n`);
