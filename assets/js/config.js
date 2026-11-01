// Site settings. Fill these in before launch; everything else adapts.

// DBS EasyCRM address, e.g. 'https://crm.gabletoppak.com'
// Loads the CRM's crm-track.js (UTMs, click IDs, _fbp/_fbc, first touch) and sends quote requests to <CRM>/api/form.
// While empty, the form falls back to a pre-filled email or WhatsApp message, so no enquiry is lost.
window.GTP_CRM_URL = '';

// Google Tag Manager container, e.g. 'GTM-ABC1234'. GA4, Meta Pixel, Google Ads and Clarity are added inside GTM.
window.GTP_GTM_ID = '';

// Derived: do not edit below this line
window.GTP_LEAD_ENDPOINT = window.GTP_CRM_URL ? window.GTP_CRM_URL.replace(/\/+$/, '') + '/api/form' : '';
(function (d) {
  window.dataLayer = window.dataLayer || [];
  function load(src) { var s = d.createElement('script'); s.async = true; s.src = src; d.head.appendChild(s); }
  if (window.GTP_CRM_URL) load(window.GTP_CRM_URL.replace(/\/+$/, '') + '/crm-track.js');
  if (window.GTP_GTM_ID) {
    window.dataLayer.push({ 'gtm.start': Date.now(), event: 'gtm.js' });
    load('https://www.googletagmanager.com/gtm.js?id=' + encodeURIComponent(window.GTP_GTM_ID));
  }
})(document);
