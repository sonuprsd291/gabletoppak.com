// Site settings. Fill these in before launch; everything else adapts.

// DBS EasyCRM address. Loads the CRM's crm-track.js (UTMs, click IDs, _fbp/_fbc, first touch).
window.GTP_CRM_URL = 'https://crm.gabletoppak.com';

// Quote requests go to Gravity Forms through the gtp-blog theme; the CRM Lead Sync plugin passes them on to EasyCRM.
// If this fails, the form falls back to a pre-filled email or WhatsApp message, so no enquiry is lost.
window.GTP_LEAD_ENDPOINT = '/wp-json/gtp/v1/lead';

// Google Tag Manager container: the one already live on gabletoppak.com (holds the Meta Pixel and Google Ads tags).
window.GTP_GTM_ID = 'GTM-5R5PST73';

// GA4 property: the one already live on gabletoppak.com, so reporting history continues. It is not inside the GTM
// container. If a GA4 tag is ever added in GTM, clear this value or every page view counts twice.
window.GTP_GA4_ID = 'G-P3CSDM50G8';

// Derived: do not edit below this line
(function (d) {
  window.dataLayer = window.dataLayer || [];
  function load(src) { var s = d.createElement('script'); s.async = true; s.src = src; d.head.appendChild(s); }
  // Tags already on the page: WordPress blog pages load this file too, and may already print these tags from a plugin.
  function present(fragment) { return !!d.querySelector('script[src*="' + fragment + '"]'); }
  if (window.GTP_CRM_URL && !present('crm-track.js')) load(window.GTP_CRM_URL.replace(/\/+$/, '') + '/crm-track.js');
  // Analytics only on the live domain, so staging and local previews never count as real traffic.
  if (!/^(www\.)?gabletoppak\.com$/.test(location.hostname)) return;
  if (window.GTP_GTM_ID && !present('gtm.js?id=' + window.GTP_GTM_ID)) {
    window.dataLayer.push({ 'gtm.start': Date.now(), event: 'gtm.js' });
    load('https://www.googletagmanager.com/gtm.js?id=' + encodeURIComponent(window.GTP_GTM_ID));
  }
  if (window.GTP_GA4_ID && !present('gtag/js?id=' + window.GTP_GA4_ID)) {
    window.gtag = window.gtag || function () { window.dataLayer.push(arguments); };
    window.gtag('js', new Date());
    window.gtag('config', window.GTP_GA4_ID);
    load('https://www.googletagmanager.com/gtag/js?id=' + encodeURIComponent(window.GTP_GA4_ID));
  }
})(document);
