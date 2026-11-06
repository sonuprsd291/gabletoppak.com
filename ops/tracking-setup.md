# Tracking setup

How a lead is tracked, and the steps that need the owner's accounts. Do steps 1 to 3 before launch.

```
Ad click -> crm-track.js saves UTMs, gclid, gbraid, wbraid, fbclid, _fbp, _fbc in cookies
Form -> /wp-json/gtp/v1/lead -> Gravity Forms -> CRM Lead Sync -> EasyCRM -> Meta CAPI and Google Ads
Success -> /thank-you/ -> dataLayer and GA4 event generate_lead, with event_id
```

## 1. Google Tag Manager (GTM-KS28DNCW)

Fresh container, started 6 Nov 2026. The old one (GTM-5R5PST73) is no longer used by the new site. Pixel and Google Ads accounts stay the same, so their history is kept.

1. Admin > Import Container. Choose `ops/gtm-import-gabletoppak.json`, workspace Default, option Merge > Overwrite conflicting.
2. Check it shows 4 tags, 1 trigger and 1 variable, then Confirm:
   - Conversion Linker: all pages
   - Meta Pixel - Base: pixel `1429037038141018`, all pages
   - Meta Pixel - Lead: on `generate_lead`, with `event_id`
   - Google Ads - Lead conversion: ID `17526658395`, label `nyLpCI3r9pIbENuqrqVB`, on `generate_lead`
3. Use Preview on `https://new.gabletoppak.com/get-a-quote/?gtptest=1`, send a test enquiry, and check the two lead tags fire once on the thank-you page.
4. Submit and publish.

If the import fails, create the same tags by hand with the values above. The Lead tag sends `fbq('track','Lead',{},{eventID:{{DLV - event_id}}})`.

## 2. EasyCRM, Settings > Integrations

- Meta: Pixel ID `1429037038141018`, a System User access token, and a Test Event Code while testing. Remove the Test Event Code after testing.
- Google: Developer Token, Customer ID, OAuth credentials, Conversion Action IDs.
- To avoid counting leads twice in Google, leave the Lead action blank and fill only Qualified and Converted. The GTM tag counts the lead.
- In Google Ads, create Qualified and Converted as secondary conversions first, so bidding does not change suddenly.

Enter keys only in EasyCRM. Never put them in chat, in this repo or in the site's code.

## 3. Test on staging

1. Open `https://new.gabletoppak.com/get-a-quote/?gtptest=1&utm_source=test&gclid=TEST123`.
2. Send an enquiry named Test. You should land on `/thank-you/`.
3. Forms > Entries: the entry exists. Open it and check the note says it was sent to the CRM.
4. EasyCRM: the lead shows the UTM, gclid, fbp and landing page. Settings > Ad conversion tracking shows the log.
5. Meta Events Manager > Test Events: one Lead from browser and server, deduplicated.
6. Delete the test entry, CRM lead and Google Sheet row.

## 4. On the live site at launch

Live needs: gtp-blog theme, CRM Lead Sync, a CRM feed on White Labelling Lead Form, and the static `/thank-you/` page.
On live, deactivate the HFCM snippet "GTM Intall": it loads the old container, and config.js now loads the new one. Then check no other plugin loads the Meta Pixel or Google Ads tag a second time.
Live also loads GA4 outside HFCM. Keep it loading once: config.js skips GA4 if it is already on the page.
Check GA4 Realtime and Google Ads conversion status in the days after launch.
