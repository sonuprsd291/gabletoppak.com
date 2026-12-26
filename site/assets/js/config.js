// Site settings. Fill these in before launch; everything else adapts.

// DBS EasyCRM address. Loads the CRM's crm-track.js (UTMs, click IDs, _fbp/_fbc, first touch).
window.GTP_CRM_URL = 'https://crm.gabletoppak.com';

// Quote requests go to Gravity Forms through the gtp-blog theme; the CRM Lead Sync plugin passes them on to EasyCRM.
// If this fails, the form falls back to a pre-filled email or WhatsApp message, so no enquiry is lost.
window.GTP_LEAD_ENDPOINT = '/wp-json/gtp/v1/lead';

// Google Tag Manager container (holds the Meta Pixel and Google Ads tags). Started fresh on 6 Nov 2026.
window.GTP_GTM_ID = 'GTM-KS28DNCW';

// GA4 property: the one already live on gabletoppak.com, so reporting history continues. It is not inside the GTM
// container. If a GA4 tag is ever added in GTM, clear this value or every page view counts twice.
window.GTP_GA4_ID = 'G-P3CSDM50G8';

// New GA4 property "GTP Website" (owner, 19 Nov 2026). Gets the same events as the property above while both run;
// set to '' to stop sending to it, or move it into GTP_GA4_ID and clear this to use only the new one.
window.GTP_GA4_ID_2 = 'G-4JQJX8GDVL';

// Google Ads account. Added to the same Google tag as GA4, so every site event (page views, clicks, form steps, leads)
// also reaches Google Ads for audiences and reporting. Lead and contact CONVERSIONS are counted by the GTM tags only.
window.GTP_ADS_ID = 'AW-18567071674';

// Derived: do not edit below this line
(function (d) {
  window.dataLayer = window.dataLayer || [];
  function add(src) { var s = d.createElement('script'); s.async = true; s.src = src; d.head.appendChild(s); }
  // Tags wait until the page has loaded and the browser is idle (or the visitor's first tap, scroll or key), so they never
  // slow down the first view. Events fired earlier queue in dataLayer. The thank-you page counts leads: no waiting there.
  var queue = [], go = /^\/thank-you\//.test(location.pathname);
  function flush() { if (go) return; go = true; queue.splice(0).forEach(add); }
  function load(src) { if (go) add(src); else queue.push(src); }
  function idle() { if (window.requestIdleCallback) requestIdleCallback(flush, { timeout: 1500 }); else setTimeout(flush, 300); }
  if (d.readyState === 'complete') idle(); else addEventListener('load', idle, { once: true });
  ['pointerdown', 'scroll', 'keydown'].forEach(function (e) { addEventListener(e, flush, { once: true, passive: true }); });
  // Tags already on the page: WordPress blog pages load this file too, and may already print these tags from a plugin.
  function present(fragment) { return !!d.querySelector('script[src*="' + fragment + '"]'); }
  if (window.GTP_CRM_URL && !present('crm-track.js')) load(window.GTP_CRM_URL.replace(/\/+$/, '') + '/crm-track.js');
  // GTM loads on the live domain and on staging (owner, 19 Nov 2026), so GTM Preview and Tag Assistant work there.
  // GA4 and the Google Ads tag load only on the live domain, so staging never counts as real traffic.
  // Local previews: open any page once with ?gtptest=1 to load GTM for that tab.
  var live = /^(www\.)?gabletoppak\.com$/.test(location.hostname), test = /^new\.gabletoppak\.com$/.test(location.hostname);
  try {
    if (/[?&]gtptest=1/.test(location.search)) sessionStorage.setItem('gtp-test', '1');
    test = test || sessionStorage.getItem('gtp-test') === '1';
  } catch (e) {}
  if (!live && !test) return;
  if (window.GTP_GTM_ID && !present('gtm.js?id=' + window.GTP_GTM_ID)) {
    window.dataLayer.push({ 'gtm.start': Date.now(), event: 'gtm.js' });
    load('https://www.googletagmanager.com/gtm.js?id=' + encodeURIComponent(window.GTP_GTM_ID));
  }
  if (live && window.GTP_GA4_ID && !present('gtag/js?id=' + window.GTP_GA4_ID)) {
    window.gtag = window.gtag || function () { window.dataLayer.push(arguments); };
    window.gtag('js', new Date());
    window.gtag('config', window.GTP_GA4_ID);
    if (window.GTP_GA4_ID_2) window.gtag('config', window.GTP_GA4_ID_2);
    load('https://www.googletagmanager.com/gtag/js?id=' + encodeURIComponent(window.GTP_GA4_ID));
  }
  if (live && window.GTP_ADS_ID && window.gtag) window.gtag('config', window.GTP_ADS_ID, { allow_enhanced_conversions: true });
})(document);
