/* The New Year look. It is only for the holidays and takes itself off:
   from January 2, 2027 at midnight in Dubai nothing below runs, and the pages
   are exactly what they were before.
   To stop it sooner, delete the <script src="assets/new-year.js"> line from
   index.html and hotel-concierge-program.html. After January 2 this file and
   those two lines can go.

   What a visitor sees:
   - a string of lights with luggage tags along the top of the page
   - paper planes, tickets, stamps and stars drifting down behind the top of
     the page (trip and hotel pages), kept faint wherever there are words
   - trip page: a "Next stop: 2027" luggage tag on the form card
   - trip page: a night strip under it, where New Year flies from city to city
   Not on the planner (/plan), the sample trips or anything that makes a PDF.
   With "reduce motion" on, everything stands still. */
(function () {
  var END = Date.UTC(2027, 0, 1, 20); // Jan 2, 00:00 in Dubai (UTC+4)
  if (Date.now() >= END) return;
  var doc = document, hero = doc.getElementById('top');
  if (!hero || doc.documentElement.getAttribute('data-view') === 'plan') return;
  var home = !!doc.getElementById('tf');
  var calm = !!window.matchMedia && matchMedia('(prefers-reduced-motion:reduce)').matches;
  var added = [], stops = [];

  function put(el, where, how) { where.insertAdjacentElement(how, el); added.push(el); return el; }
  function make(tag, cls, html) { var e = doc.createElement(tag); e.className = cls; if (html) e.innerHTML = html; return e; }

  function lights(glow) {
    var bulbs = [[14, 7, '#f0501e'], [38, 12, '#f2b544'], [102, 12, '#6b46c1'], [126, 7, '#f0501e']].map(function (b) {
      return glow ? '<circle cx="' + b[0] + '" cy="' + (b[1] + 6) + '" r="9" fill="' + b[2] + '" opacity=".45"/>'
        : '<path d="M' + b[0] + ' ' + b[1] + 'c5 4 5 11 0 12-5-1-5-8 0-12Z" fill="' + b[2] + '" stroke="#0a0908" stroke-width="1.4"/>';
    }).join('');
    return 'url("data:image/svg+xml,' + encodeURIComponent('<svg xmlns="http://www.w3.org/2000/svg" width="140" height="34" viewBox="0 0 140 34">' +
      (glow ? '' : '<path d="M0 1Q70 27 140 1" fill="none" stroke="#0a0908" stroke-width="1.4"/>') + bulbs +
      (glow ? '' : '<path d="M66 18 70 14 74 18V29H66Z" fill="#fff" stroke="#0a0908" stroke-width="1.4" stroke-linejoin="round"/><circle cx="70" cy="19" r="1.2" fill="#0a0908"/>') + '</svg>') + '")';
  }

  put(make('style', '', [
    '.ny-on{position:relative;isolation:isolate}',
    '.ny-sky{position:absolute;inset:0;width:100%;height:100%;z-index:-1;pointer-events:none}',
    /* the string of lights: one picture for the string, one for the glow */
    '.ny-l{position:absolute;top:0;left:0;right:0;height:34px;z-index:-1;pointer-events:none;background:' + lights(false) + ' 50% 0 repeat-x}',
    '.ny-l::after{content:"";position:absolute;inset:0;background:' + lights(true) + ' 50% 0 repeat-x;animation:ny-tw 2.8s ease-in-out infinite}',
    '@keyframes ny-tw{0%,100%{opacity:.15}50%{opacity:.75}}',
    '@media(max-width:700px){.ny-l,.ny-l::after{height:24px;background-size:100px auto}}',
    /* the luggage tag */
    '.ny-tag{position:absolute;top:-14px;right:26px;width:70px;height:104px;pointer-events:none;transform-origin:50% 4px;transform:rotate(6deg);animation:ny-sway 5s ease-in-out infinite}',
    '.ny-tag svg{width:100%;height:100%;overflow:visible}',
    '.fcard:has(#tf[hidden]) .ny-tag{display:none}',
    '@keyframes ny-sway{0%,100%{transform:rotate(8deg)}50%{transform:rotate(1deg)}}',
    /* the night strip */
    '.vh .ny{position:relative;overflow:hidden;padding:72px 0 64px;color:#f5f1ea;background:linear-gradient(#170d33,#2b1b52 62%,#47307f)}',
    '.vh .ny .wrap{position:relative}',
    '.vh .ny .mono{color:#cdbcf0}',
    '.vh .ny h2{color:#fff;max-width:min(17em,80%);text-wrap:balance}',
    '.vh .ny h2 i{color:#ffc27a}',
    '.vh .ny-p{margin:16px 0 0;font-size:1.08rem;color:#e6dcf7;max-width:30em}',
    '.vh .ny .ny-c{margin:40px 0 22px;color:#ffc27a}',
    '.ny-fw{position:absolute;fill:none;stroke-width:2.4;stroke-linecap:round;overflow:visible;pointer-events:none}',
    '.ny-f1{right:3.5%;top:36px;width:146px}.ny-f2{right:12.5%;top:172px;width:88px}.ny-f3{right:15%;top:22px;width:66px}',
    '.ny-fw path{stroke-dasharray:.34 1;stroke-dashoffset:-.62}',
    '.ny-fw{animation:ny-glow 5.4s ease-out infinite}',
    '.ny-fw path{animation:ny-burst 5.4s cubic-bezier(.15,.7,.3,1) infinite}',
    '.ny-f2,.ny-f2 path{animation-delay:1.7s!important}.ny-f3,.ny-f3 path{animation-delay:3.3s!important}',
    '@keyframes ny-burst{0%{stroke-dashoffset:.34}34%,100%{stroke-dashoffset:-.62}}',
    '@keyframes ny-glow{0%{opacity:0}4%,30%{opacity:1}58%,100%{opacity:0}}',
    '.ny-r{position:relative;list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(7,minmax(0,1fr))}',
    '.ny-r li{position:relative;display:flex;flex-direction:column;align-items:center;text-align:center;padding:0 4px}',
    '.ny-r .lm{width:min(100%,104px);height:auto;fill:none;stroke:#f5f1ea;stroke-width:2;stroke-linecap:round;stroke-linejoin:round}',
    '.ny-r .lm .o{fill:#f0501e;stroke:none}.ny-r .lm .l{fill:#8f74d6;stroke:none}.ny-r .lm .s{stroke:#8f74d6}',
    '.ny-r .dot{position:relative;z-index:1;width:14px;height:14px;margin:18px 0 14px;border-radius:50%;border:2px solid #ffc27a;background:#2b1b52}',
    '.ny-r li:not(:last-child)::after{content:"";position:absolute;z-index:0;bottom:var(--ln);left:calc(50% + 12px);width:calc(100% - 24px);border-top:2px dotted rgba(255,194,122,.6)}',
    '.ny-r b{font:400 1.45rem/1.1 var(--serif);color:#fff;height:1.1em;white-space:nowrap}',
    '.ny-r span{margin-top:6px;font:500 .74rem/1.4 var(--mono);color:#cdbcf0;height:1.4em;white-space:nowrap}',
    '.ny-r .in .dot{background:#ffc27a}.ny-r .in span{color:#ffc27a}',
    '.ny-r .next .dot{box-shadow:0 0 0 5px rgba(255,194,122,.25)}',
    '.ny-r,.ny-pl{--ln:calc(1.45rem*1.1 + 6px + .74rem*1.4 + 14px + 6px)}',
    '.ny-pl{position:absolute;z-index:2;width:34px;height:34px;margin:0;left:calc((var(--at) + .5)*100%/7 - 17px);bottom:calc(var(--ln) - 16px);pointer-events:none}',
    '.ny-pl svg{width:100%;height:100%;animation:ny-fly 3.2s ease-in-out infinite}',
    '@keyframes ny-fly{0%,100%{transform:translateY(-1px)}50%{transform:translateY(-5px)}}',
    '.vh .ny .gs{background:#fff;color:#0a0908;margin-top:36px}',
    '.vh .ny .gs:hover{background:#e6dcf7}',
    '@media(max-width:860px){',
    '.vh .ny{padding:56px 0}',
    '.vh .ny .ny-c{margin:32px 0 26px}',
    '.vh .ny h2{min-height:2.04em;max-width:none}',
    '.ny-f1{right:8px;top:6px;width:80px}.ny-f2{display:none}.ny-f3{right:94px;top:4px;width:50px}',
    '.ny-r{grid-template-columns:minmax(0,1fr);grid-auto-rows:66px}',
    '.ny-r li{display:grid;grid-template-columns:60px 34px minmax(0,1fr) auto;align-items:center;text-align:left;padding:0}',
    '.ny-r .lm{width:56px;height:56px}',
    '.ny-r .dot{margin:0;justify-self:center}',
    '.ny-r b{padding-left:8px}.ny-r span{margin:0}',
    '.ny-r li:not(:last-child)::after{bottom:auto;top:calc(50% + 12px);left:76px;width:0;height:calc(100% - 24px);border-top:0;border-left:2px dotted rgba(255,194,122,.6)}',
    '.ny-pl{left:60px;bottom:auto;top:calc((var(--ap) + .5)*100%/7 - 17px)}',
    '.ny-pl svg{transform:rotate(90deg);animation:none}',
    '.vh .ny .gs{width:100%}',
    '}',
    '@media(prefers-reduced-motion:reduce){.ny-tag,.ny-l::after,.ny-fw,.ny-fw path,.ny-pl svg{animation:none}}'
  ].join('\n')), doc.head, 'beforeend');

  hero.classList.add('ny-on');
  stops.push(function () { hero.classList.remove('ny-on'); });
  put(make('div', 'ny-l'), hero, 'afterbegin').setAttribute('aria-hidden', 'true');

  /* ── Drifting down behind the top of the page ────────────────────────── */
  (function sky() {
    var c = make('canvas', 'ny-sky'), g = c.getContext && c.getContext('2d');
    if (!g) return;
    c.setAttribute('aria-hidden', 'true');
    put(c, hero, 'afterbegin');
    var INK = '#0a0908', ORANGE = '#f0501e', PURPLE = '#6b46c1', LAV = '#d3c2f3', WHITE = '#fff', GOLD = '#f2b544';
    var W = 0, H = 0, low = 0, small = false, words = [], bits = [], raf = 0, last = 0, seen = true;

    if (!window.Path2D) return;
    // Each one is drawn about 28 units wide, around 0,0.
    function line(p, fill, stroke) {
      if (fill) { g.fillStyle = fill; g.fill(p); }
      if (stroke) { g.strokeStyle = stroke; g.stroke(p); }
    }
    var P = {
      plane: new Path2D('M-14 1 14-11 5 12-2 4Z'), fold: new Path2D('M14-11-2 4-3 12 1 7'),
      ticket: new Path2D('M-14-7H14V-3A3 3 0 0 0 14 3V7H-14V3A3 3 0 0 0-14-3Z'), tear: new Path2D('M6-5V-3M6-1V1M6 3V5'), rows: new Path2D('M-9-2H1M-9 2H-3'),
      stamp: new Path2D('M-9-11H9V11H-9Z'), hill: new Path2D('M-6 7V3L-1-3 3 2 6 0V7Z'), sun: new Path2D('M5-5A2 2 0 1 1 4.9-5Z'),
      star: new Path2D('M0-10C1-3 3-1 10 0 3 1 1 3 0 10-1 3-3 1-10 0-3-1-1-3 0-10Z'),
      flake: new Path2D('M0-8V8M-7-4 7 4M-7 4 7-4'), dot: new Path2D('M3 0A3 3 0 1 1 2.99-.1Z')
    };
    var draw = [
      function () { line(P.plane, WHITE, INK); line(P.fold, null, INK); },
      function () { line(P.star, GOLD); },
      function () { line(P.ticket, ORANGE, INK); g.lineWidth = 1.4; line(P.tear, null, INK); line(P.rows, null, WHITE); },
      function () { g.lineWidth = 2; line(P.flake, null, PURPLE); },
      function () { line(P.stamp, WHITE); g.setLineDash([2, 2]); line(P.stamp, null, INK); g.setLineDash([]); line(P.hill, PURPLE); line(P.sun, ORANGE); },
      function () { line(P.dot, ORANGE); },
      function () { line(P.plane, LAV, INK); line(P.fold, null, INK); },
      function () { line(P.star, PURPLE); },
      function () { line(P.dot, PURPLE); }
    ];

    function edges(q, box) { return [q.left - box.left, q.top - box.top, q.right - box.left, q.bottom - box.top]; }
    // Where the words are, line by line, so nothing drifts through them.
    function measure() {
      var box = hero.getBoundingClientRect(), dpr = Math.min(window.devicePixelRatio || 1, 2);
      if (!box.width) return;
      if (Math.abs(box.width - W) > 1 || Math.abs(box.height - H) > 1) {
        W = box.width; H = box.height;
        c.width = Math.round(W * dpr); c.height = Math.round(H * dpr);
      }
      g.setTransform(dpr, 0, 0, dpr, 0, 0);
      small = W < 700; words = [[0, 0, W, small ? 16 : 24]]; // the string of lights
      // On a phone the form fills the lower half, so they turn round where it starts.
      var card = hero.querySelector('.fcard,.pair');
      low = small && card ? card.getBoundingClientRect().top - box.top : H;
      hero.querySelectorAll('.hnote,h1,.lead,.notes,.gs-note,button.gs').forEach(function (e) {
        if (e.closest('.fcard')) return;
        var r = doc.createRange(); r.selectNodeContents(e);
        [].forEach.call(r.getClientRects(), function (q) {
          if (q.width > 1) words.push(edges(q, box));
        });
      });
      hero.querySelectorAll('.pair,.hero-guy').forEach(function (e) { words.push(edges(e.getBoundingClientRect(), box)); });
      var want = small ? 26 : W < 1100 ? 24 : 34;
      while (bits.length > want) bits.pop();
      while (bits.length < want) {
        var i = bits.length;
        bits.push({ k: i % draw.length, x: (i * .618 + .13) % 1, y: ((i * .381 + .07) % 1) * (low + 60) - 30,
          s: .72 + (i * 7 % 5) * .11, v: 15 + (i * 11 % 7) * 3.2, a: i * 1.7, w: 12 + (i * 5 % 4) * 7, t: (i % 2 ? 1 : -1) * (.12 + (i % 3) * .07) });
      }
    }
    // 1 in the clear, down to nothing on the words.
    function clear(x, y) {
      var near = 60;
      for (var i = 0; i < words.length; i++) {
        var q = words[i], dx = Math.max(q[0] - x, 0, x - q[2]), dy = Math.max(q[1] - y, 0, y - q[3]);
        near = Math.min(near, Math.sqrt(dx * dx + dy * dy));
      }
      return Math.max(0, Math.min(1, small ? (near - 11) / 9 : (near - 14) / 20));
    }
    function paint(dt) {
      g.clearRect(0, 0, W, H);
      g.lineCap = g.lineJoin = 'round';
      bits.forEach(function (b) {
        b.y += b.v * dt; b.a += dt * .7;
        if (b.y > low + 30) { b.y = -30; b.x = (b.x + .381) % 1; }
        var x = b.x * W + Math.sin(b.a) * b.w, on = clear(x, b.y);
        if (!on) return;
        g.save();
        g.globalAlpha = on * .92;
        g.translate(x, b.y); g.rotate(Math.sin(b.a * .8) * .45 + b.t); g.scale(b.s * (small ? .8 : 1), b.s * (small ? .8 : 1));
        g.lineWidth = 1.7;
        draw[b.k]();
        g.restore();
      });
    }
    function frame(now) {
      raf = 0;
      if (!seen || doc.hidden) { last = 0; return; }
      if (!last || now - last >= 30) { paint(last ? Math.min((now - last) / 1000, .1) : 0); last = now; }
      raf = requestAnimationFrame(frame);
    }
    function go() { if (!raf && !calm) raf = requestAnimationFrame(frame); }
    function again() { measure(); paint(0); go(); }
    again();
    if (window.ResizeObserver) { var ro = new ResizeObserver(again); ro.observe(hero); stops.push(function () { ro.disconnect(); }); }
    else window.addEventListener('resize', again);
    if (doc.fonts && doc.fonts.ready) doc.fonts.ready.then(again);
    if (window.IntersectionObserver) {
      var io = new IntersectionObserver(function (e) { seen = e[e.length - 1].isIntersecting; if (seen) go(); });
      io.observe(hero); stops.push(function () { io.disconnect(); });
    }
    doc.addEventListener('visibilitychange', go);
    stops.push(function () { seen = false; });
  })();

  /* ── Trip page: the luggage tag and the night strip ──────────────────── */
  var CITIES = [ // name, hours ahead of UTC on New Year's Eve, drawing (96 x 80)
    ['Sydney', 11, '<path d="M6 74H90"/><path d="M14 68C16 52 26 43 40 39 37 50 38 60 41 68Z"/><path class="l" d="M34 68C36 45 48 29 66 22 60 38 60 54 65 68Z"/><path d="M34 68C36 45 48 29 66 22 60 38 60 54 65 68Z"/><path d="M60 68C62 54 71 46 84 42 79 52 79 61 82 68Z"/><path class="s" d="M10 79q6-3 12 0t12 0 12 0 12 0 12 0 12 0"/>'],
    ['Tokyo', 9, '<path d="M48 4V16"/><path class="o" d="M26 30Q44 28 48 15 52 28 70 30Z"/><path d="M26 30Q44 28 48 15 52 28 70 30Z"/><path d="M36 30V42M60 30V42"/><path d="M20 48Q40 46 42 42H54Q56 46 76 48Z"/><path d="M33 48V59M63 48V59"/><path d="M14 65Q34 63 37 59H59Q62 63 82 65Z"/><path d="M30 65V76M66 65V76M43 76V69H53V76M8 76H88"/>'],
    ['Dubai', 4, '<path d="M48 2V20"/><path class="l" d="M43 76V24L48 18 53 24V76Z"/><path d="M43 76V24L48 18 53 24V76"/><path d="M36 76V42L43 36M60 76V48L53 42M29 76V58L36 53M67 76V62L60 57"/><path d="M10 76V60H20V76M76 76V54L86 48V76M6 76H90"/>'],
    ['Rome', 1, '<path d="M10 76V40Q10 32 42 30 66 29 68 34V46L78 52 86 60V76Z"/><path d="M10 47Q40 42 68 46M10 61Q44 57 85 62"/><path class="o" d="M17 76V69a4 4 0 0 1 8 0V76ZM32 76V68a4 4 0 0 1 8 0V76ZM47 76V68a4 4 0 0 1 8 0V76ZM62 76V68a4 4 0 0 1 8 0V76Z"/><path d="M18 58V54a3 3 0 0 1 6 0V57M33 56V52a3 3 0 0 1 6 0V56M48 56V52a3 3 0 0 1 6 0V56M63 57V53a3 3 0 0 1 6 0V58M6 76H90"/>'],
    ['Reykjavík', 0, '<path class="s" d="M4 24C20 8 30 30 46 14S76 20 92 6M8 34C20 22 28 38 36 30"/><path d="M48 12V20M44 16H52"/><path d="M41 76V32L48 22 55 32V76"/><path d="M41 42H36V76M36 52H30V76M30 60H24V76M24 67H18V76M55 42H60V76M60 52H66V76M66 60H72V76M72 67H78V76"/><path class="o" d="M45 76V67a3 3 0 0 1 6 0V76Z"/><path d="M6 76H90"/>'],
    ['New York', -5, '<path class="o" d="M66 20C61 15 65 11 67 5 70 11 74 15 69 20Z"/><path d="M62 22H72L69 28H65Z"/><path d="M66 28 57 42"/><circle cx="48" cy="28" r="5.5"/><path d="M41 22 38 17M45 20 44 14M50 20 51 14M55 22 58 18"/><path class="l" d="M42 36H55C59 46 59 54 59 62H37C37 52 38 44 42 36Z"/><path d="M42 36H55C59 46 59 54 59 62H37C37 52 38 44 42 36ZM41 40 33 48 38 52"/><path d="M34 62H62V68H34ZM31 76 34 68H62L65 76M10 76H86"/>'],
    ['Honolulu', -10, '<path class="o" d="M66 40a10 10 0 1 1 20 0Z" transform="translate(-6 8)"/><path d="M30 66 48 48 58 53 72 46 90 66"/><path d="M28 72C30 54 28 42 22 28"/><path class="l" d="M22 28C12 20 4 24 2 32 10 28 16 28 22 28ZM22 28C28 16 38 16 44 22 36 22 28 24 22 28Z"/><path d="M22 28C12 20 4 24 2 32 10 28 16 28 22 28ZM22 28C28 16 38 16 44 22 36 22 28 24 22 28ZM22 28C18 16 10 12 6 14M22 28C32 28 38 34 38 40M22 28C16 32 12 38 12 44"/><path class="s" d="M4 76q7-4 14 0t14 0 14 0 14 0 14 0 14 0"/>']
  ];
  function midnight(c) { return Date.UTC(2027, 0, 1) - c[1] * 36e5; }

  function burst(n, color) {
    var d = '';
    for (var i = 0; i < 14; i++) {
      var a = i * Math.PI / 7, r = i % 2 ? 36 : 50;
      d += '<path pathLength="1" d="M50 50L' + (50 + Math.cos(a) * r).toFixed(1) + ' ' + (50 + Math.sin(a) * r).toFixed(1) + '"/>';
    }
    return '<svg class="ny-fw ny-f' + n + '" viewBox="0 0 100 100" aria-hidden="true" stroke="' + color + '">' + d + '</svg>';
  }

  var tick = null;
  if (home) {
    var tag = make('div', 'ny-tag', '<svg viewBox="0 0 70 104"><path d="M35 20C30 8 44 6 40-4" fill="none" stroke="#0a0908" stroke-width="2" stroke-linecap="round"/><path d="M14 14H56L66 28V94a6 6 0 0 1-6 6H10a6 6 0 0 1-6-6V28Z" fill="#f0501e" stroke="#0a0908" stroke-width="2" stroke-linejoin="round"/><circle cx="35" cy="24" r="4.5" fill="#fff" stroke="#0a0908" stroke-width="2"/><g text-anchor="middle"><text x="35" y="50" fill="#0a0908" font-family="DM Mono,monospace" font-weight="500" font-size="9">NEXT STOP</text><text x="35" y="78" fill="#fff" font-family="Instrument Serif,Georgia,serif" font-size="31">2027</text></g><path d="M14 89H56" stroke="#0a0908" stroke-width="2" stroke-dasharray="1 3 2 2 1 2 4 2"/></svg>');
    tag.setAttribute('aria-hidden', 'true');
    put(tag, doc.getElementById('plan'), 'beforeend');

    var strip = make('section', 'ny',
      burst(1, '#ffc27a') + burst(2, '#f0501e') + burst(3, '#b79cf2') +
      '<div class="wrap"><p class="mono">New Year’s Eve, city by city</p><h2></h2>' +
      '<p class="ny-p">Seven cities, seven midnights. Which one would you like to be standing in next year?</p>' +
      '<p class="mono ny-c">When it’s midnight there, by your clock</p><ol class="ny-r">' + CITIES.map(function (c) {
        return '<li><svg class="lm" viewBox="0 0 96 82" aria-hidden="true">' + c[2] + '</svg><i class="dot"></i><b>' + c[0] + '</b><span></span></li>';
      }).join('') + '</ol>' +
      '<a class="gs gs-inline" href="#plan" data-plan><span>Plan my next New Year, free</span><svg class="ic arr" aria-hidden="true"><use href="#i-arrow"/></svg></a></div>');
    strip.setAttribute('aria-label', 'New Year’s Eve around the world');
    put(strip, hero, 'afterend');
    var list = strip.querySelector('.ny-r'), h2 = strip.querySelector('h2'), rows = list.children;
    var plane = make('div', 'ny-pl', '<svg viewBox="0 0 34 34"><path d="M31 17c0-2-2-3-4-3h-7L12 3H9l4 11H7l-3-4H2l2 7-2 7h2l3-4h6L9 31h3l8-11h7c2 0 4-1 4-3Z" fill="#fff" stroke="#170d33" stroke-width="1.6" stroke-linejoin="round"/></svg>');
    plane.setAttribute('aria-hidden', 'true');
    list.insertAdjacentElement('afterend', plane);
    // The plane is placed against the list, so give both one box.
    var box = make('div', ''); box.style.position = 'relative';
    list.parentNode.insertBefore(box, list); box.appendChild(list); box.appendChild(plane);

    var many = function (n, word) { return n + ' ' + word + (n === 1 ? '' : 's'); };
    var at = function (p) { box.style.setProperty('--at', p.toFixed(3)); box.style.setProperty('--ap', (p < 0 ? -.62 : p).toFixed(3)); };
    var clock = function (t) {
      var d = new Date(t);
      if (!d.getHours() && !d.getMinutes()) return 'Midnight';
      var f = { weekday: 'short', hour: 'numeric' };
      if (d.getMinutes()) f.minute = '2-digit';
      return d.toLocaleString('en-US', f).replace(',', '');
    };
    tick = function (now) {
      var next = 0;
      while (next < CITIES.length && midnight(CITIES[next]) <= now) next++;
      [].forEach.call(rows, function (li, i) {
        li.className = i < next ? 'in' : i === next ? 'next' : '';
        li.lastChild.textContent = i < next ? 'It’s 2027' : clock(midnight(CITIES[i]));
      });
      if (next === CITIES.length) {
        h2.innerHTML = 'It’s <i>2027</i> all the way around.';
        at(CITIES.length - 1);
        return;
      }
      var left = Math.max(1, Math.ceil((midnight(CITIES[next]) - now) / 6e4)), d = Math.floor(left / 1440), h = Math.floor(left % 1440 / 60), m = left % 60;
      h2.innerHTML = 'New Year lands in <i>' + CITIES[next][0] + '</i> in ' +
        (d ? many(d, 'day') + (h ? ', ' + many(h, 'hour') : '') : h ? many(h, 'hour') + (m ? ', ' + many(m, 'minute') : '') : many(m, 'minute')) + '.';
      // Between two cities it flies as far as the night has got; before the first it waits.
      var p = -.4;
      if (next) { var from = midnight(CITIES[next - 1]); p = next - 1 + .22 + .56 * (now - from) / (midnight(CITIES[next]) - from); }
      at(p);
    };
    tick(Date.now());
  }

  // A page left open changes by itself too, and goes back to normal at the end.
  var timer = setInterval(function () {
    var now = Date.now();
    if (now < END) { if (tick) tick(now); return; }
    clearInterval(timer);
    stops.forEach(function (f) { f(); });
    added.forEach(function (e) { e.remove(); });
  }, 15e3);
})();
