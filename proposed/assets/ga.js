/* Google Analytics 4 for butlerbutton.co.
   Off until ID is set. Page views come from GA itself; the trip form calls
   window.bbTrack(name, params) for its steps, under the same names as
   veltmtours.com: message_us_opened -> message_us_code_requested ->
   message_us_phone_verified -> message_us_sent (the hand-off into chat).
   Never sends a name, phone or email: only short, non-personal values.
   Also: contact_click for taps on call, text, WhatsApp and email links (the
   kind only, never the number), and team browsers: open any page once with
   ?team=1 and that browser is sent as traffic_type=internal, which GA's
   Internal traffic filter leaves out (?team=0 undoes it). */
/* Daily page-view count in our own database (Supabase function page-count ->
   table site_page_views), read by the morning report. One empty POST per page
   view, nothing about the visitor. Skips team browsers (?team=1), automated
   browsers and any host other than butlerbutton.co. */
(function () {
  try {
    var flag = new URLSearchParams(location.search).get('team');
    if (flag === '1') localStorage.setItem('bb_team_browser', '1');
    if (flag === '0') localStorage.removeItem('bb_team_browser');
    var team = localStorage.getItem('bb_team_browser') === '1';
    var host = location.hostname.toLowerCase();
    if (team || navigator.webdriver || (host !== 'butlerbutton.co' && host !== 'www.butlerbutton.co')) return;
    var ANON = 'eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZSIsInJlZiI6ImdsaGJ3cGZreWt5Y2V4eXlnd2pqIiwicm9sZSI6ImFub24iLCJpYXQiOjE3NDM5NDYzMTcsImV4cCI6MjA1OTUyMjMxN30.k1acAq6Khe47kwZThROWypCfj-S4-zTVIBFOxy86DFU';
    fetch('https://glhbwpfkykycexyygwjj.supabase.co/functions/v1/page-count', {
      method: 'POST', keepalive: true, headers: { apikey: ANON, Authorization: 'Bearer ' + ANON }
    }).catch(function () {});
  } catch (e) { /* never break the page for a count */ }
})();

(function () {
  var ID = 'G-F92JKG7FDC'; // Google Analytics Measurement ID (property VELTM Tours, stream VELTM Tours)
  window.bbTrack = function () {};
  if (!/^G-[A-Z0-9]+$/.test(ID)) return;
  window.dataLayer = window.dataLayer || [];
  function gtag() { window.dataLayer.push(arguments); }
  gtag('consent', 'default', { analytics_storage: 'granted', ad_storage: 'denied', ad_user_data: 'denied', ad_personalization: 'denied' });
  gtag('js', new Date());
  var keep = [];
  try {
    new URLSearchParams(location.search).forEach(function (v, k) { if (/^(utm_[a-z]+|gclid|fbclid|_gl)$/i.test(k)) keep.push(encodeURIComponent(k) + '=' + encodeURIComponent(v)); });
  } catch (e) { /* no query */ }
  try {
    var flag = new URLSearchParams(location.search).get('team');
    if (flag === '1') localStorage.setItem('bb_team_browser', '1');
    if (flag === '0') localStorage.removeItem('bb_team_browser');
    if (localStorage.getItem('bb_team_browser') === '1') gtag('set', { traffic_type: 'internal' });
  } catch (e) { /* storage off: counted as a visitor */ }
  var set = { page_location: location.origin + location.pathname + (keep.length ? '?' + keep.join('&') : '') };
  try {
    // The page before this one. From our own site only the path of a public page:
    // the rest of an address can hold a booking or a session (the class page
    // after Stripe), or a client's private link. A guest back from paying still
    // belongs to the ad or site that first sent them.
    var from = document.referrer ? new URL(document.referrer) : null;
    if (from && /^(www\.)?butlerbutton\.co$/i.test(from.hostname)) set.page_referrer = from.origin + (/^\/((plan|hotels|trips|blog|experiences|demo|joana|terms|privacy)(\/[a-z-]*)*)?$/i.test(from.pathname) ? from.pathname : '/');
    if (from && from.hostname === 'checkout.stripe.com') set.ignore_referrer = true;
  } catch (e) { /* GA uses its own */ }
  gtag('config', ID, set);
  var s = document.createElement('script');
  s.async = true;
  s.src = 'https://www.googletagmanager.com/gtag/js?id=' + encodeURIComponent(ID);
  document.head.appendChild(s);
  var PERSONAL = /(^|_)(e-?mail|phone|name|first|last|full_name|number|token|code|proof)($|_)/i;
  window.bbTrack = function (name, params) {
    try {
      var p = {};
      for (var k in params || {}) {
        if (!Object.prototype.hasOwnProperty.call(params, k) || PERSONAL.test(k)) continue;
        var v = params[k];
        if (typeof v === 'number' || typeof v === 'boolean') p[k] = v;
        else if (typeof v === 'string' && v.length <= 100 && v.indexOf('@') < 0 && !/\d{6,}/.test(v)) p[k] = v;
      }
      gtag('event', String(name).replace(/[^A-Za-z0-9_]/g, '_').slice(0, 40), p);
    } catch (e) { /* never break the page for analytics */ }
  };
  function contactKind(href) {
    var h = String(href || '').trim().toLowerCase();
    if (h.indexOf('tel:') === 0) return 'call';
    if (h.indexOf('sms:') === 0) return 'text';
    if (h.indexOf('mailto:') === 0) return 'email';
    if (/^https?:\/\/(wa\.me|api\.whatsapp\.com|web\.whatsapp\.com|chat\.whatsapp\.com)\//.test(h) || h.indexOf('whatsapp:') === 0) return 'whatsapp';
    return null;
  }
  document.addEventListener('click', function (e) {
    var a = e.target && e.target.closest ? e.target.closest('a[href]') : null;
    var kind = a ? contactKind(a.getAttribute('href')) : null;
    if (kind) window.bbTrack('contact_click', { method: kind, page: location.pathname });
  }, true);
})();

/* Where this visitor came from, for the lead (same rules as veltmtours.com's
   src/services/adSource.ts): the latest visit that arrived with campaign tags
   or ad click ids, or from another site, kept 30 days in this browser. A plain
   visit keeps the earlier one. The trip form sends window.bbAdSource() as
   ad_source; the server checks it again and shows it in the trip file.
   Nothing personal: tags and ids, the referring site's host, the page's path. */
(function () {
  var KEY = 'bb_ad_source', DAYS = 30;
  var TAGS = ['utm_source', 'utm_medium', 'utm_campaign', 'utm_content', 'utm_term',
    'gclid', 'gbraid', 'wbraid', 'fbclid', 'msclkid', 'ttclid', 'li_fat_id'];
  var current = null;
  try {
    if (!/^\/(cc-auth|pay|settle|contribute|itinerary-view|offer-view|voucher|trip|demo|alerts\/help|concierge)(\/|$)/i.test(location.pathname)) {
      var v = {}, n = 0, q = new URLSearchParams(location.search);
      TAGS.forEach(function (k) { var val = (q.get(k) || '').trim(); if (val) { v[k] = val.slice(0, 200); n++; } });
      var host = '';
      try { host = document.referrer ? new URL(document.referrer).hostname.toLowerCase().replace(/^www\./, '') : ''; } catch (e) { host = ''; }
      if (host && !/(^|\.)(butlerbutton\.co|veltmtours\.com|butler-button\.com)$/i.test(host)) { v.referrer = host; n++; }
      if (n) {
        v.landing_page = (location.pathname || '/').slice(0, 200);
        v.seen_at = new Date().toISOString();
        current = v;
        try { localStorage.setItem(KEY, JSON.stringify(v)); } catch (e) { /* this page view only */ }
      }
    }
  } catch (e) { /* old browser: nothing sent */ }
  window.bbAdSource = function () {
    if (current) return current;
    try {
      var saved = JSON.parse(localStorage.getItem(KEY) || 'null');
      var at = saved && Date.parse(saved.seen_at);
      if (saved && at && Date.now() - at <= DAYS * 864e5) return saved;
    } catch (e) { /* nothing saved */ }
    return undefined;
  };
})();
