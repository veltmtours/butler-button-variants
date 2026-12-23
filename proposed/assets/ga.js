/* Google Analytics 4 for butlerbutton.co.
   Off until ID is set. Page views come from GA itself; the trip form calls
   window.bbTrack(name, params) for its steps, under the same names as
   veltmtours.com: message_us_opened -> message_us_code_requested ->
   message_us_phone_verified -> message_us_sent (the hand-off into chat).
   Never sends a name, phone or email: only short, non-personal values. */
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
    new URLSearchParams(location.search).forEach(function (v, k) { if (/^utm_[a-z]+$/i.test(k)) keep.push(encodeURIComponent(k) + '=' + encodeURIComponent(v)); });
  } catch (e) { /* no query */ }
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
})();
