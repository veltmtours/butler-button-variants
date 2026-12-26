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
  gtag('config', ID, { page_location: location.origin + location.pathname + (keep.length ? '?' + keep.join('&') : '') });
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
