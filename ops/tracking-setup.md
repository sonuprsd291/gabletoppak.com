# Tracking setup

Conversion tracking for gabletoppak.com: what the site sends, what the GTM container does with it, and the steps that need the owner's accounts. Updated 19 Nov 2026.

```
Ad click     -> crm-track.js keeps UTMs, gclid, gbraid, wbraid, fbclid, _fbp, _fbc as first-party cookies
Quote form   -> form_start, form_step -> /wp-json/gtp/v1/lead -> Gravity Forms -> CRM Lead Sync -> EasyCRM
                (EasyCRM sends Meta CAPI and Google Ads offline conversions per pipeline stage, same event_id)
Accepted     -> /thank-you/ -> generate_lead + hashed email/phone -> GA4 (direct), Google Ads + Meta (GTM)
Not accepted -> lead_fallback, visitor offered email / WhatsApp
```

GA4 (`G-P3CSDM50G8`, the existing property, and `G-4JQJX8GDVL`, the new "GTP Website" property) and Google Ads (`AW-18567071674`) share one Google tag loaded by `config.js`, so every event from `main.js` reaches both. GA4 is deliberately not in GTM: a GA4 tag there would count everything twice. GTM carries the Meta Pixel and the Google Ads conversion tags.

## Where each event goes

| Event | GA4 | Google Ads | Meta |
| --- | --- | --- | --- |
| page_view | page_view | page view (audiences) | PageView |
| Service, use-case, city and product pages | page_view | page view (audiences) | ViewContent |
| Quote page | page_view | page view | QuotePageView |
| `form_start` | form_start | event | FormStart |
| `form_step` | form_step | event | FormStep |
| `generate_lead` | generate_lead (key event) | **Lead conversion** + event | **Lead** (deduplicated with CAPI) |
| `lead_fallback` | lead_fallback | event | LeadFallback |
| `whatsapp_click` / `phone_click` / `email_click` | same names | **Contact conversion** (after step 1.3) + event | **Contact** |
| `cta_click` | cta_click | event | CTAClick |
| `outbound_click` | outbound_click | event | OutboundClick |
| `faq_open` | faq_open | event | FAQOpen |
| `map_filter` | map_filter | event | MapFilter |

In Google Ads, every event can be used to build audiences (Tools > Audience manager > Your data segments > Website visitors > Visitors of a page / with a specific event). Analytics only load on the live domain; on staging add `?gtptest=1` once to load GTM for that tab.

## Events the site sends

| Event | When | Parameters |
| --- | --- | --- |
| `generate_lead` | Thank-you page, only after the server accepted the form. Once per lead. | `event_id`, `form_id`, `lead_product`, `lead_service`, `lead_size`, `lead_volume`, `lead_page`, `user_data` |
| `whatsapp_click` / `phone_click` / `email_click` | Click on a WhatsApp, phone or email link | `link_url`, `page`, `event_id` |
| `form_start` | First interaction with a quote form | `form_id`, `page` |
| `form_step` | Visitor moves to step 2 or 3 | `form_id`, `page`, `step` |
| `lead_fallback` | Server did not accept; email / WhatsApp offered | `form_id`, `page` |
| `cta_click` | Click on a link with `data-cta` (blog CTAs) | `cta`, `link_url`, `page` |
| `outbound_click` | Link to another site (Kevala Niru, Not A Pet Bottle, sources) | `link_url`, `link_domain`, `page` |
| `faq_open` | An FAQ answer is opened | `faq_question`, `page` |
| `map_filter` | Plant map filter used | `filter`, `page` |

**First-party data.** On a successful lead the browser hashes the email and phone with SHA-256 before anything is sent to Google or Meta (`hashUser` in `main.js`). Raw values never go to the ad platforms from the page.

- `user_data.sha256_email_address`: trimmed, lower-case email
- `user_data.sha256_phone_number`: E.164, e.g. `+919311105047` (Google format; 10-digit Indian numbers get +91)
- `user_data.meta`: `em`, `ph` (digits with country code, no +), `fn`, `ln` (Meta format)

## 1. Google Tag Manager (GTM-KS28DNCW)

The container file is generated: edit `ops/build_gtm.py`, run `python3 ops/build_gtm.py`, and import `ops/gtm-import-gabletoppak.json`.

1. GTM > Admin > **Import Container** > choose the file > workspace Default > **Merge** > **Overwrite conflicting**. The preview should show 12 tags, 7 triggers and 23 variables.
2. What it contains:

| Tag | Fires on | Notes |
| --- | --- | --- |
| Conversion Linker | All pages | Keeps the gclid for Google Ads |
| Google Ads - Lead conversion | `generate_lead` | ID `18567071674`, label from the lead conversion action, order ID = `event_id`, enhanced conversions from the hashed email and phone |
| Google Ads - Contact click | WhatsApp / phone / email click | **Paused.** Needs a label (step 3) |
| Meta Pixel - Base | All pages | Pixel `1429037038141018`, PageView |
| Meta Pixel - Lead | `generate_lead` | Advanced matching (hashed em/ph/fn/ln) and `eventID` = `event_id`, deduplicated with the CRM's Conversions API |
| Meta Pixel - Contact | WhatsApp / phone / email click | Standard Contact event |
| Meta Pixel - ViewContent (service pages) | White label, contract manufacturing, use-case, city and product pages | Retargeting audience |
| Meta Pixel - Quote page | `/get-a-quote/` | Custom `QuotePageView` |
| Meta Pixel - Form start | `form_start` | Custom `FormStart`: audience of people who started but did not finish |
| Meta Pixel - Lead fallback | `lead_fallback` | Custom `LeadFallback` |
| Meta Pixel - Site events | `form_step`, `cta_click`, `outbound_click`, `faq_open`, `map_filter` | Custom FormStep, CTAClick, OutboundClick, FAQOpen, MapFilter |
| Microsoft Clarity | All pages | **Paused.** Needs a project ID (step 4) |

3. **Contact conversion (optional, recommended):** Google Ads > Goals > Conversions > New > Website > manual setup, category **Contact**, name "Contact click", count **One**, set as a **secondary** action so bidding stays on leads. Copy the label into the variable `CONST - Google Ads Contact label`, then unpause **Google Ads - Contact click**.
4. **Clarity (optional):** create a project at clarity.microsoft.com, put the ID in `CONST - Clarity ID`, unpause **Microsoft Clarity**.
5. **Preview** on `https://new.gabletoppak.com/get-a-quote/?gtptest=1`, send a test enquiry, and check on `/thank-you/` that Google Ads - Lead conversion and Meta Pixel - Lead fire once. Then **Submit** and **Publish**.

## 2. Google Ads

- Goals > Settings > **Enhanced conversions for leads**: turn on, method **Google Tag Manager**. Accept the customer data terms.
- Lead conversion action: count **One**, primary.
- The CRM uploads Qualified and Converted as offline conversions. To avoid counting leads twice, leave the CRM's Lead action blank (the GTM tag counts the lead). Create Qualified and Converted as **secondary** first so bidding does not shift suddenly.

## 3. Meta

- Events Manager > Pixel `1429037038141018` > Settings: **Automatic advanced matching** on (email, phone, first and last name).
- EasyCRM > Settings > Integrations: Pixel ID, a System User access token, and a Test Event Code while testing (remove it afterwards). Same `event_id` as the browser Lead, so Meta deduplicates.
- Custom audiences to create: ViewContent (service pages) 30/90 days; FormStart without Lead, 30 days; Lead (to exclude from prospecting).

## 4. GA4 (`G-P3CSDM50G8` and `G-4JQJX8GDVL`: do these steps in both)

- Admin > Events: mark **generate_lead** as a key event. Optional key events: `whatsapp_click`, `phone_click`.
- Admin > Data collection: turn on **User-provided data collection** (the hashed email and phone on the lead).
- Admin > Custom definitions > event-scoped dimensions: `form_id`, `lead_product`, `lead_service`, `lead_size`, `lead_volume`, `lead_page`, `cta`, `link_domain`, `faq_question`, `filter`, `step`.
- Link GA4 to Google Ads (Admin > Product links) and import nothing from GA4 as a conversion: the GTM tag already counts the lead.

## 5. EasyCRM, Settings > Integrations

- Meta: Pixel ID, System User token, Test Event Code while testing.
- Google: Developer Token, Customer ID, OAuth credentials, Conversion Action IDs (Qualified, Converted).

Enter keys only in EasyCRM. Never put them in chat, in this repo or in the site's code.

## 6. Test on staging

1. Open `https://new.gabletoppak.com/get-a-quote/?gtptest=1&utm_source=test&gclid=TEST123` with GTM Preview connected.
2. Fill the form: Preview shows `form_start` and `form_step`. Send an enquiry named Test; you land on `/thank-you/`.
3. On `generate_lead`: Google Ads - Lead conversion and Meta Pixel - Lead fire once; the `user_data` values are 64-character hashes.
4. Click a WhatsApp link: `whatsapp_click`, Meta Pixel - Contact fires.
5. Gravity Forms > Entries: the entry exists and its note says it was sent to the CRM. EasyCRM: the lead has UTMs, gclid, fbp and landing page.
6. Meta Events Manager > Test Events: one Lead from browser and server, deduplicated.
7. Delete the test entry, CRM lead and Google Sheet row.

## 7. At launch on the live site

- Deactivate the HFCM snippet that loads the old container `GTM-5R5PST73`. Check that no plugin loads the Meta Pixel or Google Ads tag a second time.
- Live loads GA4 outside HFCM too; `config.js` skips GA4 if it is already on the page, so it loads once.
- After launch: check GA4 Realtime, Google Ads conversion status and the enhanced conversions diagnostics, and Meta's event match quality, over the first week.
- Privacy policy: it should say the site uses Google Analytics, Google Ads and Meta Pixel, and that contact details from the quote form are shared with them in hashed form for measurement.
