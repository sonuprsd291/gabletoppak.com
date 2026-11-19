# Gable Top Pak website — project context for Claude

Read this first. It is the handoff from the build sessions of 1–2 Nov 2026.

## What this is

gabletoppak.com: B2B white-label / co-packing manufacturer of paperboard gable top cartons (water, dairy, edible oil, liquid soap). India (New Delhi) + UAE (Ajman). Owner: Digital Branding Studio (marketingwithdbs@gmail.com, GitHub `sonuprsd291`). Consumer brand Kevala Niru and the dealer programme live on kevalaniru.com, not here.

Goal: qualified B2B leads, fast pages, keep existing Google rankings.

## Architecture (decided, do not change without the owner)

One domain, two engines, same folder on Hostinger shared hosting (LiteSpeed):

| Part | Where | Notes |
| --- | --- | --- |
| 13 conversion pages (home, 5 applications, white label, free water, sustainability, FAQ, contact, get a quote, privacy) | Static HTML built by `build.py` from `src/` into `site/` | GSAP + ScrollTrigger + Lenis, Three.js 3D carton, live brand configurator. Built by the client's developer; we maintain it |
| Blog (~122 posts at ROOT URLs like `/white-label-water-bottles-in-delhi-build-your-own-brand-easily/`), `/blog/` list, categories | WordPress | Theme `gtp-blog` (ours) renders posts in the static site's design |
| Leads | Static quote form -> `/wp-json/gtp/v1/lead` (gtp-blog `inc/lead-endpoint.php`) -> Gravity Forms ("White Labelling Lead Form"; a page with `data-gf="wedding"` on its form uses "Wedding Water Cartons LF") -> CRM Lead Sync plugin -> DBS EasyCRM (`crm.gabletoppak.com`, repo `sonuprsd291/smb-crm`) | Owner's decision, 6 Nov 2026. Do not rename these forms: the endpoint finds them by title and fills fields by type and label. Details with no field of their own go into Message. `crm-track.js` adds attribution; CRM sends Meta CAPI + Google Ads per pipeline stage. Live needs the gtp-blog theme, the plugin and each form's CRM feed before launch |
| Tracking | Google Tag Manager `GTM-KS28DNCW` (fresh container, owner's decision 6 Nov 2026), GA4 `G-P3CSDM50G8` loaded directly | Tags to import: `ops/gtm-import-gabletoppak.json`. The old container `GTM-5R5PST73` still runs on live through the HFCM plugin until launch |

`.htaccess`: `DirectoryIndex index.html index.php`; real folders are served as static files, everything else falls through to WordPress. Posts keep their URLs.

## Repo layout

- `src/pages/*.html` — static pages (JSON meta header: slug, title, desc, FAQ, schema)
- `src/applications.py` — water/dairy/oil/soap pages (data + template)
- `src/partials/` — header, footer, lead form, configurator, shell (one source for both static pages and the WP theme)
- `src/root/` — `.htaccess` (static rules + LiteSpeed Cache blocks + WordPress block + redirects), `robots.txt`, `llms.txt`, `_redirects`
- `src/wordpress/gtp-blog/` — blog theme source; `build_wp.py` adds generated header/footer → `wordpress/gtp-blog/` + `gtp-blog.zip`
- `site/` — built static site (generated; edit `src/` instead; `site/assets/` is hand-maintained)
- `stage/` — staging site for `public_html/new` on Hostinger: WordPress core, the plugins the hybrid site still uses, themes, uploads + static pages + gtp-blog (copied in by `sync_stage.py`). Elementor and its add-ons, MetForm, WP File Manager, Real-Time Find and Replace, SMTP (WP Mail SMTP Pro, GoSMTP), WP Mail Logging, Form to Chat, LiteSpeed Cache and its object-cache drop-in, Classic Editor, Joinchat (WhatsApp button), the Gravity Forms Sheets add-on and inactive plugins were removed from the repo on 5 Nov 2026 at the owner's request (they remain in git history); the deploy never deletes them from the server
- `scripts/check_hooks.py` — animation safety check (data-* hooks used by main.js/stage.js must stay on every page)
- `ops/db-cleanup-revisions.sql` — tested SQL removing 4,911 post revisions (wp_postmeta 458 MB → 7 MB)
- `.github/workflows/deploy-staging.yml` — FTP deploy of `stage/` to staging

## Commands

```
python3 build.py              # site/ + wordpress/gtp-blog(.zip) + sync into stage/
python3 scripts/check_hooks.py  # must pass before every deploy
git push origin main          # pushes touching stage/** auto-deploy to staging
```
Add `[skip ci]` to a commit message to push without deploying.

## Deploy rules (learned the hard way)

1. NEVER use Hostinger's "Deploy from GitHub" on a folder containing WordPress. It replaces the folder with the repo and deleted the staging WordPress twice on 1 Nov.
2. Staging deploys only through `.github/workflows/deploy-staging.yml` (SamKirkland/FTP-Deploy-Action, `dangerous-clean-slate: false`): uploads changed files, never deletes files it did not upload, never uploads `wp-config.php`.
3. FTP account for staging: `u699161282.claude`, directory `public_html/new` only. Secrets: `STAGING_FTP_HOST` (IP `91.108.107.204`, no `ftp://`), `STAGING_FTP_USER`, `STAGING_FTP_PASSWORD`. The main FTP account `u699161282` points at LIVE `public_html` — never use it for automated deploys.
4. Production (`public_html`) went live on 19 Nov 2026. Updates go through `.github/workflows/deploy-production.yml` only: manual run, type LIVE to confirm, secrets `PROD_FTP_HOST`/`PROD_FTP_USER`/`PROD_FTP_PASSWORD` (owner enters them). Same safety as staging: changed files only, never deletes, never touches WordPress core, plugins, uploads, wp-config or the database. Ask the owner before every production run. Never use Hostinger's staging Publish again: it overwrites the live database and keeps the live `.htaccess`.
5. Do not use the Hostinger MCP connector (owner's instruction).
6. Zip uploads: build zips with 755 dirs / 644 files (an earlier zip carried 700/600 and the server returned 403 on assets).

7. Before Elementor is switched off on any site, set Settings > Reading > Posts page to the Blog page and activate `gtp-blog`. `/blog/` is an Elementor page: without this it shows no posts. Tested on a local copy, 5 Nov 2026. Export MetForm entries and Elementor submissions first.

8. Owner's decision, 5 Nov 2026: SMTP, cache, WhatsApp button and editor plugins get set up again on staging later, before going live. Do not launch to the main domain without page caching (blog speed), working email and any tracking they replace.

9. The FTP workflow deploys only static pages, assets, gtp-blog and `.htaccess`. A full `stage/` upload is not possible: Hostinger closes the FTP session after about 60 minutes (run 42019538632 spent all of it creating folders). Never deploy `stage/robots.txt` to staging: it allows crawling, and staging's own file blocks Google.

10. CSS and JS links carry `?v=<hash>` from `build.py`, so browsers fetch changed files at once. Never hand-edit the version.

11. A lead counts only on `/thank-you/` (noindex), after the server accepts the form. GTM triggers on it: do not redirect or remove it. Steps needing the owner's accounts: `ops/tracking-setup.md`. Test tags on staging with `?gtptest=1`.

## Not in git (on purpose)

`wp-config.php` (DB password), `*.sql` databases (local testing only, contain user/lead data), caches, `ai1wm-backups`, `wp-file-manager-pro` backups, LiteSpeed cache. Repo is PRIVATE (contains paid plugins: Elementor Pro, Gravity Forms, MetForm Pro, Rank Math Pro, WP Mail SMTP Pro).

Databases (owner's Mac only): `u699161282_cPQU3` = LIVE, `u699161282_BVndn` = staging.

## Local testing

WordPress runs from `stage/` with PHP 8 + MariaDB and a router that mimics the .htaccess (static first, then WordPress). Use a local wp-config pointing at a local DB imported from the staging dump; search-replace the staging URL to the local URL (WP-CLI `search-replace`, plus the JSON-escaped form `https:\/\/new.gabletoppak.com` for Elementor data).

## SEO facts (Search Console, 31 Jul – 31 Oct 2026)

- 1,469 clicks / 57,328 impressions; ~490 clicks/month; 126 indexed
- 37% of clicks come from blog posts at root URLs — never move them
- Top queries: "gable top packaging" (164 clicks, pos 6.8), "gable top pak", "gable top", "gable top cartons", "white label water bottle manufacturer"
- Review-snippet appearance drove 448 clicks from 34 valid items — keep that markup (real reviews only)
- All 139 URLs with impressions checked on staging copy: 135 OK, 4 old/misspelled ones now 301 in `.htaccess`
- Homepage title: "Gable Top Packaging & Cartons for Water, Dairy, Oil | Gable Top Pak"

## Plans (Claude Docs)

- Website plan: https://claude.ai/artifact/RHtBqmedqtkLV92CLjLymf
- Master Growth Plan 2026 (aligned with the website plan): https://claude.ai/artifact/MZjwCyYJDBBe5LFwpGzvtb

## Owner's growth plan decisions (6 Nov 2026)

- No Google Business Profiles: there are no real locations in the target cities, so city coverage comes from website pages only.
- City pages use Service schema with areaServed. LocalBusiness only where the address is real: it would not lift rankings, and it risks a penalty that could cost the review snippets.
- Skip the disavow file and the Search Console country target.
- FAQ content stays even though Google may not show it as a rich result.
- "Only manufacturer" and "India's first" may be used: the owner confirms they can be backed up.
- Delhi, Kerala and Bengaluru articles become city pages at their existing URLs, keeping their existing content.
- Target stays +80% clicks in 3 months. Speed work comes before launch, not week 8.

## Status on 2 Nov 2026

Done: pre-launch fixes (preloader ≤1 s and skipped for ad clicks, titles, EasyCRM + GTM hooks in `config.js`, click events, WebP, hook check), blog theme 1.0.2, LiteSpeed rules merged, 4 redirects, staging site in git, FTP deploy workflow + secrets. First full staging deploy started (run 41338831902).

Open:
1. Confirm the first staging deploy succeeded; check new.gabletoppak.com, /blog/, an article, `/.git/HEAD` → 404
2. Owner: delete `create_autologin_uiyngjhc0rhromjidf4bme27q4wgdmhn.php` from live `public_html`
3. Owner: back up then run `ops/db-cleanup-revisions.sql` on the live DB; add `define('WP_POST_REVISIONS', 5);` to live wp-config
4. Owner: GTM container ID → set `GTP_GTM_ID` in `site/assets/js/config.js`, add GA4/Meta Pixel/Ads/Clarity tags in GTM
5. Owner: where EasyCRM runs + subdomain → set `GTP_CRM_URL`; create CRM custom fields Product, Service, Size, Volume, Brand
6. Password-protect new.gabletoppak.com
7. Launch plan to production (backup, deploy, purge cache, GSC sitemaps, monitor 4 weeks)
8. After launch: use-case pages (wedding/hotel/restaurant/cafe/corporate/private-label) and 13 city pages from templates

## Working with the owner

- Wait for instructions; do not start unrequested work.
- Before building something, say briefly what you will do.
- Ask before anything that touches the live site.
