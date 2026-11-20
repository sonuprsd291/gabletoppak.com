#!/usr/bin/env python3
"""Builds ops/gtm-import-gabletoppak.json, the GTM container (GTM-KS28DNCW) for gabletoppak.com.

Import: GTM > Admin > Import Container > this file > workspace Default > Merge > Overwrite conflicting.
GA4 is NOT in this container: config.js loads G-P3CSDM50G8 directly and main.js sends every event to it,
so adding a GA4 tag here would count everything twice.

Events the site pushes (site/assets/js/main.js):
  generate_lead   thank-you page only, after the server accepted the form. event_id, form_id, lead_product,
                  lead_service, lead_size, lead_volume, lead_page, user_data {sha256_email_address,
                  sha256_phone_number, meta {em, ph, fn, ln}} (hashes only)
  whatsapp_click / phone_click / email_click   link_url, page, event_id
  form_start / form_step / lead_fallback      form_id, page, step
  cta_click       cta, link_url, page
  outbound_click  link_url, link_domain, page
  faq_open        faq_question, page
  map_filter      filter, page
Run: python3 ops/build_gtm.py
"""
import json, os

META_PIXEL = "1429037038141018"
ADS_ID = "18567071674"
ADS_LEAD_LABEL = "REPLACE_WITH_LEAD_LABEL"   # Google Ads (AW-18567071674) > Goals > Conversions > lead action > Tag setup > Use GTM
ADS_CONTACT_LABEL = "REPLACE_WITH_CONTACT_LABEL"   # Google Ads > Goals > new conversion "Contact click"; tag stays paused until set
CLARITY_ID = "REPLACE_WITH_CLARITY_ID"             # clarity.microsoft.com > Settings > Overview; tag stays paused until set

ALL_PAGES = "2147479553"
ids = iter(range(1, 1000))
A = {"accountId": "0", "containerId": "0"}
tags, triggers, variables = [], [], []


def tpl(k, v): return {"type": "TEMPLATE", "key": k, "value": v}
def boo(k, v): return {"type": "BOOLEAN", "key": k, "value": "true" if v else "false"}


def dlv(name):
    vid = str(next(ids))
    variables.append(dict(A, variableId=vid, name=f"DLV - {name}", type="v",
                          parameter=[{"type": "INTEGER", "key": "dataLayerVersion", "value": "2"},
                                     boo("setDefaultValue", False), tpl("name", name)]))
    return "{{DLV - %s}}" % name


def const(name, value):
    variables.append(dict(A, variableId=str(next(ids)), name=f"CONST - {name}", type="c", parameter=[tpl("value", value)]))
    return "{{CONST - %s}}" % name


def ce(name, regex=False):
    tid = str(next(ids))
    triggers.append(dict(A, triggerId=tid, name=f"CE - {name}", type="CUSTOM_EVENT",
                         customEventFilter=[{"type": "MATCH_REGEX" if regex else "EQUALS",
                                             "parameter": [tpl("arg0", "{{_event}}"), tpl("arg1", name)]}]))
    return tid


def pageview(name, path_regex):
    tid = str(next(ids))
    triggers.append(dict(A, triggerId=tid, name=f"PV - {name}", type="PAGEVIEW",
                         filter=[{"type": "MATCH_REGEX", "parameter": [tpl("arg0", "{{Page Path}}"), tpl("arg1", path_regex)]}]))
    return tid


def tag(name, type_, params, fire, once=False, paused=False, setup=None, notes=None):
    t = dict(A, tagId=str(next(ids)), name=name, type=type_, parameter=params, firingTriggerId=fire,
             tagFiringOption="ONCE_PER_LOAD" if once else "ONCE_PER_EVENT", monitoringMetadata={"type": "MAP"})
    if paused: t["paused"] = True
    if setup: t["setupTag"] = [{"tagName": setup}]
    if notes: t["notes"] = notes
    tags.append(t)


def html(code): return [tpl("html", "<script>\n" + code.strip() + "\n</script>"), boo("supportDocumentWrite", False)]


# ---------- variables ----------
PIX = const("Meta Pixel ID", META_PIXEL)
AW = const("Google Ads ID", ADS_ID)
AW_LEAD = const("Google Ads Lead label", ADS_LEAD_LABEL)
AW_CONTACT = const("Google Ads Contact label", ADS_CONTACT_LABEL)
CLARITY = const("Clarity ID", CLARITY_ID)
EID = dlv("event_id")
for k in ["form_id", "lead_product", "lead_service", "lead_size", "lead_volume", "lead_page", "link_url", "cta", "step",
          "page", "link_domain", "faq_question", "filter"]:
    dlv(k)
EMAIL = dlv("user_data.sha256_email_address")
PHONE = dlv("user_data.sha256_phone_number")
META_UD = dlv("user_data.meta")
UPD = "{{User-provided data - lead}}"
variables.append(dict(A, variableId=str(next(ids)), name="User-provided data - lead", type="awec",
                      parameter=[tpl("mode", "MANUAL"), tpl("email", EMAIL), tpl("phone_number", PHONE)],
                      notes="Already SHA-256 hashed in the browser (main.js hashUser). Used for Google Ads enhanced conversions."))

# ---------- triggers ----------
T_LEAD = ce("generate_lead")
T_CONTACT = ce("^(whatsapp_click|phone_click|email_click)$", regex=True)
T_FORM_START = ce("form_start")
T_FALLBACK = ce("lead_fallback")
T_OTHER = ce("^(form_step|cta_click|outbound_click|faq_open|map_filter)$", regex=True)
T_SERVICE = pageview("Service pages",
                     r"^/(white-labeling-services|contract-manufacturing|private-label-water|water-in-gabletop-pak|"
                     r"wedding-water|hotel-water|restaurant-water|cafe-water|corporate-water|events-water|water-supplier-[a-z-]+|white-label-water-bottles-[a-z-]+|"
                     r"edible-oil-in-gabletop-pak|liquid-soap-packaging-solutions|other-possibilities|free-water-campaign)/$")
T_QUOTE = pageview("Quote page", r"^/get-a-quote/$")

# ---------- tags ----------
tag("Conversion Linker", "gclidw", [boo("enableCrossDomain", False), boo("enableCookieOverrides", False)], [ALL_PAGES])

# Google Ads audiences and events: config.js adds AW-18567071674 to the Google tag, so every site event reaches Google Ads.

tag("Google Ads - Lead conversion", "awct",
    [tpl("conversionId", AW), tpl("conversionLabel", AW_LEAD), tpl("orderId", EID), boo("enableConversionLinker", True),
     boo("enableEnhancedConversion", True), tpl("cssProvidedEnhancedConversionValue", UPD)],
    [T_LEAD], notes="Primary conversion. orderId = event_id, so the CRM's offline upload and this tag never double count.")

tag("Google Ads - Contact click", "awct",
    [tpl("conversionId", AW), tpl("conversionLabel", AW_CONTACT), tpl("orderId", EID), boo("enableConversionLinker", True)],
    [T_CONTACT], paused=True,
    notes="WhatsApp, phone and email clicks. Create a SECONDARY conversion in Google Ads, paste its label in CONST - Google Ads Contact label, then unpause.")

tag("Meta Pixel - Base", "html", html(f"""
!function(f,b,e,v,n,t,s){{if(f.fbq)return;n=f.fbq=function(){{n.callMethod?n.callMethod.apply(n,arguments):n.queue.push(arguments)}};if(!f._fbq)f._fbq=n;n.push=n;n.loaded=!0;n.version='2.0';n.queue=[];t=b.createElement(e);t.async=!0;t.src=v;s=b.getElementsByTagName(e)[0];s.parentNode.insertBefore(t,s)}}(window,document,'script','https://connect.facebook.net/en_US/fbevents.js');
fbq('init', {PIX});
fbq('track', 'PageView');
"""), [ALL_PAGES], once=True)

tag("Meta Pixel - Lead", "html", html(f"""
(function () {{
  if (!window.fbq) return;
  var ud = {META_UD};
  if (ud && typeof ud === 'object') fbq('init', {PIX}, ud);   // advanced matching, hashed em/ph/fn/ln
  fbq('track', 'Lead', {{ content_name: {{{{DLV - lead_product}}}}, content_category: {{{{DLV - lead_service}}}} }}, {{ eventID: {EID} }});
}})();
"""), [T_LEAD], setup="Meta Pixel - Base",
    notes="eventID matches the CRM's Conversions API event, so Meta counts the lead once.")

tag("Meta Pixel - Contact", "html", html(f"""
if (window.fbq) fbq('track', 'Contact', {{ content_name: {{{{Event}}}} }}, {{ eventID: {EID} }});
"""), [T_CONTACT], setup="Meta Pixel - Base")

tag("Meta Pixel - ViewContent (service pages)", "html", html("""
if (window.fbq) fbq('track', 'ViewContent', { content_name: {{Page Path}}, content_category: 'service' });
"""), [T_SERVICE], setup="Meta Pixel - Base", notes="Audience for retargeting people who read a service, use-case or city page.")

tag("Meta Pixel - Quote page", "html", html("""
if (window.fbq) fbq('trackCustom', 'QuotePageView');
"""), [T_QUOTE], setup="Meta Pixel - Base")

tag("Meta Pixel - Form start", "html", html("""
if (window.fbq) fbq('trackCustom', 'FormStart', { form_id: {{DLV - form_id}}, page: {{Page Path}} });
"""), [T_FORM_START], setup="Meta Pixel - Base", notes="Audience of people who started but did not finish the quote form.")

tag("Meta Pixel - Lead fallback", "html", html("""
if (window.fbq) fbq('trackCustom', 'LeadFallback', { form_id: {{DLV - form_id}} });
"""), [T_FALLBACK], setup="Meta Pixel - Base", notes="Server did not accept the form; the visitor was offered email or WhatsApp.")

tag("Meta Pixel - Site events", "html", html("""
(function () {
  if (!window.fbq) return;
  var names = { form_step: 'FormStep', cta_click: 'CTAClick', outbound_click: 'OutboundClick', faq_open: 'FAQOpen', map_filter: 'MapFilter' };
  var ev = {{Event}}, p = { page: {{DLV - page}} };
  if (ev === 'form_step') { p.form_id = {{DLV - form_id}}; p.step = {{DLV - step}}; }
  if (ev === 'cta_click') { p.cta = {{DLV - cta}}; p.link_url = {{DLV - link_url}}; }
  if (ev === 'outbound_click') { p.link_domain = {{DLV - link_domain}}; }
  if (ev === 'faq_open') { p.faq_question = {{DLV - faq_question}}; }
  if (ev === 'map_filter') { p.filter = {{DLV - filter}}; }
  if (names[ev]) fbq('trackCustom', names[ev], p);
})();
"""), [T_OTHER], setup="Meta Pixel - Base", notes="Every other site event as a Meta custom event, for audiences and reporting.")

tag("Microsoft Clarity", "html", html(f"""
(function(c,l,a,r,i,t,y){{c[a]=c[a]||function(){{(c[a].q=c[a].q||[]).push(arguments)}};t=l.createElement(r);t.async=1;t.src="https://www.clarity.ms/tag/"+i;y=l.getElementsByTagName(r)[0];y.parentNode.insertBefore(t,y);}})(window, document, "clarity", "script", {CLARITY});
"""), [ALL_PAGES], once=True, paused=True, notes="Heatmaps and recordings. Paste the project ID in CONST - Clarity ID, then unpause.")

builtins = [dict(A, type=t, name=n) for t, n in [("PAGE_URL", "Page URL"), ("PAGE_PATH", "Page Path"), ("PAGE_HOSTNAME", "Page Hostname"), ("REFERRER", "Referrer"), ("EVENT", "Event")]]

out = {
    "exportFormatVersion": 2,
    "exportTime": "2026-11-19 12:00:00",
    "containerVersion": dict(
        path="accounts/0/containers/0/versions/0", containerVersionId="0", **A,
        container=dict(path="accounts/0/containers/0", **A, name="gabletoppak.com", publicId="GTM-KS28DNCW", usageContext=["WEB"]),
        tag=tags, trigger=triggers, variable=variables, builtInVariable=builtins,
    ),
}
path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "gtm-import-gabletoppak.json")
json.dump(out, open(path, "w"), indent=1)
print(f"{len(tags)} tags, {len(triggers)} triggers, {len(variables)} variables -> {path}")
