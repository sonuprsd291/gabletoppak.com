# Gable Top Pak website: full project handoff

> Paste this whole file into a new ChatGPT conversation and upload `gabletoppak-source.zip` with it.
> It explains the business, the architecture, every file, every decision made so far, the rules that must not be broken, and what is left to do.
> Written 16 Nov 2026 at the end of the Claude build sessions (1–16 Nov 2026).

---

## 0. Instructions for the assistant reading this

You are taking over a live website build. Work like this:

1. **Read the whole document before changing anything.** The architecture and deploy rules were learned the hard way. Breaking them has deleted the staging WordPress site twice.
2. **Wait for instructions.** The owner does not want unrequested work. Before building, say in one or two lines what you will do.
3. **Ask before anything that touches the live site** (`public_html` / gabletoppak.com). Only staging (`new.gabletoppak.com`, `public_html/new`) is in scope for deploys.
4. **Edit `src/`, never the generated `site/` HTML.** `site/assets/` (CSS, JS, images, fonts) is hand-maintained and *is* edited directly.
5. After every change: `python3 build.py` → `python3 scripts/check_hooks.py` → `python3 scripts/seo_audit.py --brief`. All three must pass with 0 issues.
6. **Never enter or store passwords.** The owner signs in to Google, WordPress, Hostinger, etc. themselves.
7. Owner's style: short answers, no filler, the best option first, real copy (no lorem ipsum), no AI clichés, premium, minimal, modern.

---

## 1. The business

- **Gable Top Pak** (gabletoppak.com) is a B2B white-label / private-label / co-packing manufacturer of **paperboard gable top cartons** (the "milk carton" shape with a screw cap). Main focus: **water**. Also edible oil, liquid soap and dry food (masala, rice, dal, tea, jaggery, dry fruits).
- Locations: India (New Delhi) and UAE (Ajman).
- Water types: Packaged Drinking Water, Natural Mineral Water, Alkaline Water, Naturally Alkaline Water, plus "your own" white-label water.
- Carton materials: **74% FSC paperboard, 21% polyethylene, 5% aluminium**, BPA-free. Sizes: **250 ml, 330 ml, 500 ml, 750 ml, 1 litre**.
- Related brands (do **not** mix into this site): **Kevala Niru** (consumer water brand, kevalaniru.com, dealer programme lives there), **Not A Pet Bottle** (PLA bottles, linked from Contract Manufacturing only), Boxed Aqua, Alkind WTR.
- Sustainability partner: **Grow Billion Trees** (QR Certificate of Contribution, GeoTag, satellite monitoring). Signature line for Kevala Niru: "If we can't show you the tree, we haven't planted one." (Whether Grow Billion Trees applies to Gable Top Pak cartons is **still unconfirmed** by the client.)
- Owner/agency: Digital Branding Studio (GitHub `sonuprsd291`).
- **Goal:** qualified B2B leads, fast pages, keep existing Google rankings.
- Positioning: a business growth partner (launch your own premium water brand, white label, private label, hospitality/corporate branding, sustainable packaging as a commercial advantage), not just a packaging supplier.

---

## 2. Architecture (decided by the owner; do not change without them)

One domain, two engines, same folder on **Hostinger shared hosting (LiteSpeed)**:

| Part | Engine | Notes |
| --- | --- | --- |
| Conversion pages (home, applications, white labeling + sub-pages, contract manufacturing, free water, sustainability, FAQ, contact, get a quote, thank-you, privacy, city pages) | **Static HTML** built by `build.py` from `src/` into `site/` | GSAP + ScrollTrigger + Lenis smooth scroll, Three.js 3D cartons |
| Blog (~122 posts at **root URLs**, e.g. `/white-label-water-bottles-in-delhi-build-your-own-brand-easily/`), `/blog/`, categories | **WordPress** | Theme `gtp-blog` (ours) renders posts in the static site's design |
| Leads | Static quote form → `POST /wp-json/gtp/v1/lead` (theme file `inc/lead-endpoint.php`) → **Gravity Forms** ("White Labelling Lead Form"; forms with `data-gf="wedding"` use "Wedding Water Cartons LF") → **CRM Lead Sync** plugin → **DBS EasyCRM** (`crm.gabletoppak.com`, repo `sonuprsd291/smb-crm`) | Do **not** rename these Gravity Forms: the endpoint finds them by title and fills fields by type and label. Extra details go into the Message field. If the endpoint fails, the form falls back to a pre-filled email/WhatsApp message. CRM sends Meta CAPI + Google Ads conversions per pipeline stage. Confirmed working: form → CRM |
| Tracking | **GTM `GTM-KS28DNCW`** (fresh container, 6 Nov 2026) + **GA4 `G-P3CSDM50G8`** loaded directly (not in GTM) | Set in `site/assets/js/config.js`. Analytics load **only on the live domain**; on staging add `?gtptest=1` once to load GTM for that tab. Tags to import: `ops/gtm-import-gabletoppak.json`; setup steps: `ops/tracking-setup.md`. The old container `GTM-5R5PST73` still runs on live via the HFCM plugin until launch |

**`.htaccess`**: `DirectoryIndex index.html index.php`. Real folders are served as static files; everything else falls through to WordPress, so blog posts keep their URLs.

**A lead counts only on `/thank-you/`** (noindex), reached after the server accepts the form. GTM triggers on it: never redirect or remove it.

`cta_click` events are pushed to `dataLayer` for every element with a `data-cta` attribute.

---

## 3. Environments and repository

- **Repo:** `github.com/sonuprsd291/gabletoppak` (PRIVATE: it contains paid plugins: Elementor Pro, Gravity Forms, MetForm Pro, Rank Math Pro, WP Mail SMTP Pro).
- **Working branch:** `fix/design-and-seo-before-launch` (all work since 6 Nov is here; in sync with origin, latest commit `7a27b635`). `main` is behind.
- **Staging:** https://new.gabletoppak.com → Hostinger `public_html/new`. Blocks Google through its own server-side robots.txt.
- **Live:** https://gabletoppak.com → `public_html`. Still the old Elementor WordPress site. **Not wired to any deploy.** Launch was planned for **19 Nov 2026**.
- **Databases** (only on the owner's Mac, never in git): `u699161282_cPQU3` = LIVE, `u699161282_BVndn` = staging.

### Repo layout

```
build.py              builds site/ from src/, then build_wp.py, then sync_stage.py
build_wp.py           builds wordpress/gtp-blog/ + gtp-blog.zip (injects generated header/footer)
sync_stage.py         copies site/ + theme into stage/
bundle.py             asset bundling helper
CLAUDE.md             project context (the source of most of sections 2–5)
src/
  pages/*.html        static pages. Each starts with a JSON meta header:
                      slug, title, desc, faq[], crumbs, bodyClass, image, noindex, schema
                      Pages: home, white-label, contract-manufacturing, sustainability, other, free-water,
                      faq, contact, quote, thank-you, privacy, not-found
  applications.py     water / dairy / edible-oil / liquid-soap pages (data + template)
  landing.py          use-case pages (wedding, hotel, restaurant, cafe, corporate, events, private label)
                      + 10 city pages; USE_ART map of carton art; _wl_body() = white-label sub-page layout
  whitelabel_content.py  copy for the white-label sub-pages (from the client's preview), keyed by our URLs
  partials/           header, footer, lead-form, wedding-form, mobile-bar, shell (HTML <head>), configurator,
                      header-bare/footer-bare. One source for static pages AND the WP theme
  parked/             sections hidden at the owner's request (can be restored):
                      home-try-configurator.html ("print your name" configurator),
                      home-3d-product-panels.html, sustainability-before-grove.html (old sustainability page)
  root/               .htaccess (static rules + LiteSpeed Cache + WordPress block + redirects), robots.txt,
                      llms.txt, _redirects
  wordpress/gtp-blog/ blog theme source (see section 6)
site/                 BUILT output (do not hand-edit HTML). site/assets/ IS hand-maintained:
  assets/css/site.css (~1,056 lines), fonts.css
  assets/js/config.js  CRM URL, lead endpoint, GTM, GA4
  assets/js/main.js    boot, Lenis, GSAP scroll logic, menus, forms, tree calculator, plant map, boot3D()
  assets/js/stage.js   Three.js: hero 3D carton ring, water-portfolio 3D cartons (initWater), SKU textures
  assets/js/forest.js  Three.js sustainability-page forest scene (ES module)
  assets/js/bloom.js + c3d.js  homepage Grow Billion Trees scene (carton opens, ten trees grow)
  assets/img/cartons/  all carton mockups (WebP + 480px "-m" mobile versions)
stage/                staging mirror: WordPress core, used plugins, themes, uploads + static pages + gtp-blog
wordpress/gtp-blog/   built theme + gtp-blog.zip
scripts/
  check_hooks.py      animation safety check: data-* hooks used by main.js/stage.js must exist on pages
                      (--baseline to re-save after an intended change). Must pass before every deploy
  seo_audit.py        on-page SEO audit per page against scripts/keyword-map.json (must be 0 issues)
  keyword-map.json    one primary keyword per page (see section 7)
ops/
  carton-art/         how carton mockups are made (see section 8)
  content/what-is-a-gable-top-carton.html   pillar blog post text (already pasted into WordPress, live)
  db-cleanup-revisions.sql   removes 4,911 post revisions (wp_postmeta 458 MB → 7 MB). Tested
  gtm-import-gabletoppak.json, tracking-setup.md
.github/workflows/deploy-staging.yml   FTP deploy of stage/ to staging
```

### Removed from the repo on 5 Nov 2026 (owner's request, still in git history, still on the server)
Elementor + add-ons, MetForm, WP File Manager, Real-Time Find and Replace, WP Mail SMTP Pro, GoSMTP, WP Mail Logging, Form to Chat, LiteSpeed Cache + object-cache drop-in, Classic Editor, Joinchat (WhatsApp button), Gravity Forms Sheets add-on, inactive plugins. The deploy never deletes them from the server.

---

## 4. Commands and deploy procedure

```bash
python3 build.py                     # site/ + wordpress/gtp-blog(.zip) + sync into stage/
python3 scripts/check_hooks.py       # must pass (use --baseline only after an intended hook change)
python3 scripts/seo_audit.py --brief # must print "0 issues"

git add -A && git commit -m "Message [skip ci]"
git push origin fix/design-and-seo-before-launch
gh workflow run deploy-staging.yml --ref fix/design-and-seo-before-launch
gh run watch                          # wait for success
```

- Commits use `[skip ci]` so the push itself does not deploy; the deploy is started manually with `gh workflow run` on the branch.
- Pushes to `main` that touch `stage/**` auto-deploy.
- CSS/JS links carry `?v=<hash>` from `build.py`; never hand-edit it. The theme's style.css is versioned by file modification time.

### Deploy rules (do not break)
1. **Never** use Hostinger's "Deploy from GitHub" on a folder containing WordPress. It replaced the folder and deleted the staging WordPress twice on 1 Nov.
2. Staging deploys **only** through `.github/workflows/deploy-staging.yml` (SamKirkland/FTP-Deploy-Action v4.3.5, FTPS, `dangerous-clean-slate: false`): uploads changed files, never deletes files it did not upload, never uploads `wp-config.php`.
3. FTP account for automated deploys: **`u699161282.claude`**, directory `public_html/new` only. GitHub secrets: `STAGING_FTP_HOST` (IP `91.108.107.204`, no `ftp://`), `STAGING_FTP_USER`, `STAGING_FTP_PASSWORD`. The main FTP account `u699161282` points at LIVE `public_html`: **never** use it for automated deploys.
4. Production is not wired up. Launch = a planned step with a full backup first.
5. **Do not use the Hostinger MCP connector** (owner's instruction).
6. Zips must have 755 folders / 644 files (700/600 caused 403s on assets).
7. Before switching Elementor off on any site: set Settings › Reading › Posts page = the Blog page and activate `gtp-blog` (`/blog/` is an Elementor page and would show no posts). Export MetForm entries and Elementor submissions first.
8. SMTP, page cache, WhatsApp button and editor plugins get set up again on staging **before** going live. Do not launch without page caching, working email and any tracking they replace.
9. The workflow deploys only static pages, assets, gtp-blog and `.htaccess` (WordPress core/plugins/uploads are excluded; a full upload exceeds Hostinger's ~60-minute FTP session). **Never deploy `stage/robots.txt`** (it allows crawling; staging's own file blocks Google).
10. Never commit `wp-config.php`, `*.sql` dumps, caches, `ai1wm-backups`, file-manager backups, LiteSpeed cache.

### Local testing
WordPress runs from `stage/` with PHP 8 + MariaDB and a router mimicking .htaccess (static first, then WordPress). Local wp-config points to a local DB imported from the staging dump; search-replace the staging URL to the local URL (WP-CLI `search-replace`, plus the JSON-escaped `https:\/\/new.gabletoppak.com` for Elementor data). Playwright + Chromium screenshots were used for visual checks at desktop and 390 px phone width.

---

## 5. Design system ("The Goodness Canvas")

Ink stage + full-colour floods + poster type lifted from the carton artwork.

```css
--ink:#0b0d0c; --ink2:#161a18; --paper:#f3efe6; --paper2:#e9e3d4; --kraft:#c8a877;
--lime:#dff24b;  /* brand accent: CTAs, focus rings, closing banners */
--mute:#5e5f58; --mute-d:#a5a69c;
--display:"Archivo" (font-stretch 62%, weight 800, UPPERCASE headings);
--serif:"Fraunces"; --mono:"DM Mono";
```

- Fonts are self-hosted (`/assets/fonts/`, Archivo variable woff2 preloaded).
- Pages are dark by default; light pages use body classes (for example `body-light`). Contract Manufacturing uses `page-cm` (dark hero, white header).
- **Logo:** registered version `gable-top-pak-logo-registered-white.png` (800×145), used everywhere.
- **Menu colours:** the owner rejected dark tiles and soft tints. Final: **vibrant tiles, same family as Applications**. White labeling tiles: Weddings `#e8359b`, Hotels `#0e9fd8`, Restaurants `#7a1209`, Cafes `#efb90f`, Corporate `#1b62e4`, Events and sport `#1bb1ad`, Private label `#2f7a35`, lime overview hub tile.
- Preloader ≤1 s, skipped for ad clicks. WebP everywhere with 480 px mobile variants.
- Motion: GSAP ScrollTrigger pinned sections with colour floods; Three.js cartons. `prefers-reduced-motion` and no-WebGL fallbacks exist (e.g. `grove--static`).

---

## 6. Current site map and page contents

### Header menu (src/partials/header.html)
- Logo + **Sustainability pill** to the right of the logo, linking to /sustainability/. Continuous animation (moving border, swaying leaf) rotating four lines: "Sustainability" / "जल सेवा, वृक्ष सेवा" / "वृक्षो रक्षति रक्षितः" / "जलदानं महादानम्". Client's brief: "we are planting trees and giving water to drink which is god's work". **Client still needs to approve the Hindi/Sanskrit lines.**
- **Applications** mega menu: Water (main highlighted tile, "Our core range"), Edible oil, Liquid soap, Other products ("Dry food: masala, rice, dal, more"). **Dairy removed from the menu** (its page `/dairy-in-gabletop-pak/` still exists and is indexed).
- **White labeling** mega menu: overview hub (/white-labeling-services/) + Weddings, Hotels, Restaurants, Cafes, Corporate, Events and sport, Private label + a "Not sure which?" help tile.
- **Contract Manufacturing** (plain link, after White labeling).
- Blog, FAQ, Contact, Get a quote CTA. Mobile menu matches.
- Free water ads and Sustainability were **removed from the top nav**. Free water ads is in the footer.

### Footer
Includes "Free water ads", "Dry food products", a "White labeling for" column (all use cases incl. Corporate, Events and sport), rating figures (must match the review markup).

### Homepage section order (owner's plan, implemented)
1. **Hero**: 3D carton ring (stage.js) + headline. Homepage title: "Gable Top Packaging & Cartons for Water, Dairy, Oil | Gable Top Pak".
2. Hidden apps placeholder `<section class="apps" data-apps-skip>` (the old 3D product panels are parked; hero animation was retuned so no cream flood shows).
3. **What is a gable top carton** (anatomy).
4. **Comparison** table: 3 columns (Gable top vs PET vs glass style). **Aseptic column removed** at the owner's request. Sticky labels, swipe hint on mobile.
5. **Services**: two cards, White labeling + Contract manufacturing.
6. + 7. **Sizes merged into the Water portfolio** on one pinned stage: cartons rise in turn with an outline ml counter (`data-wport-ml`), then sink as the 3D water carton rises and the first colour flood opens. Five flood panels, each with plants and specs: Packaged drinking water, Natural mineral water, Alkaline water (spa carton), Naturally alkaline (klyn carton), Your own white-label water (mira carton, lime ink). Canvas `data-stage="water"`, scroll clock `wp.wS` in main.js read by `initWater` in stage.js.
8. **Plants** (manufacturing plants).
9. **Sustainability** (marquee + cost block).
10. **Grow Billion Trees 3D scene** (bloom.js: carton opens, ten trees grow) + tree section from the client's preview, placed at the bottom of the homepage as the client's preview had it.
11. **FAQ**.
12. **Contact** with the lead form.

Parked (hidden, restorable): "Print your name" configurator, 3D product panels.

### Other static pages
- **/white-labeling-services/**: white label hub. Keyword "white label water bottle manufacturer".
- **White-label sub-pages** (built from `landing.py` `_wl_body()` with the client's preview layout: Q&A, tag wall, grid, sizes, how-it-works steps, hub section, form, closing, "Water for every table"; each has its own designed carton mockup): `/wedding-water/`, `/hotel-water/`, `/restaurant-water/`, `/cafe-water/`, `/corporate-water/`, `/events-water/` (new), `/private-label-water/`.
- **/contract-manufacturing/**: client's design (`contract-manufacturing-page.html`) ported: dark hero "Your water. Our plants.", what is water contract manufacturing, three waters (cm-natural-mineral / cm-packaged-drinking / cm-alkaline carton images), **interactive India plant map** (`initWaterMap` in main.js, pins drop and pulse, filter by water type), five-step "one partner, end to end", table of waters/sizes/sites (`compare compare--plain`), "from brief to boxed", "Need a bottle, not a carton?" → Not A Pet Bottle, lime closing banner, 6 FAQs with FAQ schema. Indexed, in sitemap. Title "Water Contract Manufacturing in Cartons". Footer CTA hidden on this page.
- **/sustainability/**: replaced with the client's Grow Billion Trees design: 3D scroll forest (forest.js), tree calculator (`initTreeCalc`), promise carton; our header/footer/SEO/FAQ schema kept. Title "Sustainable Water Packaging That Plants Trees | Gable Top Pak". Captions use `data-gcap`.
- **Applications** (`applications.py`): `/water-in-gabletop-pak/`, `/dairy-in-gabletop-pak/`, `/edible-oil-in-gabletop-pak/`, `/liquid-soap-packaging-solutions/`.
- **/other-possibilities/**: dry food only (masala, rice, dal, tea, jaggery, dry fruits), six designed dry-goods cartons without caps.
- **/free-water-campaign/**: free water advertising (footer link only).
- **City pages** (`landing.py`): Goa, Hyderabad, Chennai, Coimbatore, Gurgaon, Chandigarh, Punjab, Indore, Gujarat, Himachal Pradesh (`/water-supplier-<city>/`). Service schema with `areaServed` (not LocalBusiness).
- /faq/, /contact/, /get-a-quote/, /thank-you/ (noindex), /privacy/, 404.

### Redirects
4 old/misspelled URLs 301 in `.htaccess` (all 139 URLs with impressions were checked on staging: 135 OK, 4 redirected).

---

## 7. SEO

### Search Console facts (31 Jul – 31 Oct 2026)
- 1,469 clicks / 57,328 impressions, ~490 clicks/month, 126 indexed pages.
- **37% of clicks come from blog posts at root URLs: never move them.**
- Top queries: "gable top packaging" (164 clicks, pos 6.8), "gable top pak", "gable top", "gable top cartons", "white label water bottle manufacturer".
- Review-snippet appearance drove 448 clicks from 34 valid items: **keep the review/rating markup** (real reviews only; numbers live in `build.py` and must match what's visible).

### Keyword map (scripts/keyword-map.json; one primary per page, audit checks title, desc, H1, first 160 words, H2s, alt text, links, canonical, OG, schema)
| URL | Primary keyword |
| --- | --- |
| / | gable top packaging |
| /white-labeling-services/ | white label water bottle manufacturer |
| /water-in-gabletop-pak/ | gable top carton water |
| /dairy-in-gabletop-pak/ | milk carton packaging |
| /edible-oil-in-gabletop-pak/ | edible oil carton packaging |
| /liquid-soap-packaging-solutions/ | liquid soap packaging |
| /other-possibilities/ | dry food carton packaging |
| /free-water-campaign/ | free water advertising |
| /sustainability/ | sustainable water packaging |
| /faq/ | gable top carton faq |
| /contact/ | contact gable top pak |
| /get-a-quote/ | gable top carton quote |
| /wedding-water/ | custom water bottles for weddings |
| /hotel-water/ | custom water bottles for hotels |
| /restaurant-water/ | custom branded water bottles for restaurants |
| /cafe-water/ | branded water bottles for cafes |
| /corporate-water/ | corporate branded water bottles |
| /events-water/ | branded water for events |
| /private-label-water/ | private label water manufacturer |
| /contract-manufacturing/ | water contract manufacturing |
| /water-supplier-{goa, hyderabad, chennai, coimbatore, gurgaon, chandigarh, punjab, indore, gujarat, himachal-pradesh}/ | water supplier {City} |

Current audit result: **0 issues**.

### Owner's growth-plan decisions (6 Nov 2026)
- No Google Business Profiles (no real locations in target cities); city coverage via website pages only.
- City pages: Service schema with areaServed. LocalBusiness only where the address is real.
- Skip disavow file and Search Console country target.
- FAQ content stays even if Google doesn't show FAQ rich results.
- "Only manufacturer" and "India's first" may be used (owner confirms they can be backed up).
- Delhi, Kerala and Bengaluru blog articles become city pages **at their existing URLs**, keeping their content (done in theme `inc/city-posts.php`).
- Target: +80% clicks in 3 months. Speed work before launch.

### Plans (Claude Docs, owner has access)
- Website plan: https://claude.ai/artifact/RHtBqmedqtkLV92CLjLymf
- Master Growth Plan 2026: https://claude.ai/artifact/MZjwCyYJDBBe5LFwpGzvtb (also exists as `GableTopPak___Master_Growth_Plan_2026.docx` with the owner)

### Growth-plan work done
- Quick-win title/meta via theme overrides: `/water-in-a-sustainable-box/` → "Water in a Box: Eco-Friendly Paper Carton Water | Gable Top Pak"; `/what-is-a-gable-top-carton/` → "What Is a Gable Top Carton? The Complete Guide | Gable Top Pak".
- Pillar post 1: `/what-is-a-gable-top-carton/` rewritten (~1,250 words, `ops/content/what-is-a-gable-top-carton.html`), pasted into WordPress, live. Rank Math focus keyword should be "what is a gable top carton".
- Every post gets a hub + service link block ("Put this into practice"), author byline/box ("By the Gable Top Pak team"), city blocks styled, city sidebar card.
- robots.txt blocks `/wp-login.php`.

### Remaining from the growth plan
Off-page profiles (owner), 12-post content schedule, post-launch redirects/merges, FAQ expansion, launch tasks, speed audit, schema audit, Rank Math focus keywords per post, Search Console seed-keyword research (see section 10).

---

## 8. WordPress blog theme `gtp-blog` (src/wordpress/gtp-blog)

- `functions.php`:
  - `gtp_card_fallback()`: carton art on post cards with no featured image.
  - `gtp_post_cta()` (filterable, wraps `gtp_post_cta_base()`): sidebar CTA chosen by **post title**, **water first** (wedding/hotel picked by title words); dairy/oil/soap only when the title has no water words.
  - `gtp_inline_cta()`: one inline CTA inside the article.
  - `gtp_seo_override()`: per-post title/meta through Rank Math filters (the theme cannot change post text in the DB).
  - `gtp_post_service()` + `the_content` filter: `.bnext` "Put this into practice" block (service + hub links), skipped on city posts.
  - City sidebar CTA filter; style.css versioned by filemtime; enqueues `js/article.js`.
- `single.php`: `.bpost__grid` with `data-toc-src`, `parts/aside.php` (sticky sidebar: contents, reading progress, topic CTA), `parts/author.php`.
- `parts/`: aside, author, card, cta, related.
- `js/article.js`: table of contents from h2 → falls back to h3 → bold paragraph heads (old posts); reading progress.
- `inc/lead-endpoint.php`: the `/wp-json/gtp/v1/lead` REST endpoint → Gravity Forms.
- `inc/city-posts.php`: Delhi/Kerala/Bengaluru city blocks + Service schema.
- `style.css`: sidebar, inline CTA, author, `.bnext`, citybox, and `body .nav a.nav__eco{color:#fff}` (fixes the Sustainability pill text on light blog pages).
- Header/footer are generated from `src/partials` by `build_wp.py`, so the blog matches the static site.

---

## 9. Carton mockup pipeline (ops/carton-art)

1. `panels*.html`: flat panel artwork (front + side) per design, 780×2106 px each, HTML/CSS/SVG.
2. `shoot*.js`: Playwright renders each panel to PNG.
3. `compose.py`: perspective-warps the front and side onto the blank render `site/assets/img/cartons/blank-gable-top-pak-logo-carton.webp` (corner points LT/MT/RT/LB/MB/RB, offset x0=38/y0=42), paints the roof colour, keeps the render's shading and highlights, removes the printed logo, and `cap=False` paints over the cap for dry goods. Outputs `<name>.webp` + `<name>-m.webp` (480 px).
4. Three.js SKU textures in `stage.js` reuse designs: wedding, hotel, restaurant, cafe, corporate, mira, spa, run, fest.

Existing designs: wedding, hotel, restaurant, cafe, corporate, private label, events, 10 city/use-case cards, water types (spa = alkaline, klyn = naturally alkaline, mira = white label), contract manufacturing three waters, dry food (masala "Tadka & Co.", rice/dal "KHET", tea "Pahadi Leaf", jaggery "Mitti", almonds "nutty box").

---

## 10. Open items (as of 16 Nov 2026)

### Waiting on the client / owner
1. **Plant locations conflict.** The Contract Manufacturing page (client's design) lists **Panchkula (mineral) + Coimbatore, Bangalore, Hyderabad (drinking)**. The homepage plants section, water portfolio panels and city FAQs say **Haryana, Maharashtra, Uttarakhand, Coimbatore**. Once the client confirms the correct list, update the homepage, water portfolio and city FAQs to match.
2. Real water specs (TDS, pH, minerals mg/L) for each water type (currently general copy).
3. Which plants make alkaline and naturally alkaline water.
4. Approval of the Hindi/Sanskrit lines in the Sustainability pill.
5. Whether Grow Billion Trees applies to Gable Top Pak cartons (the sustainability page and homepage tree scene assume it).

### Search Console keyword research (last request, blocked)
The owner asked: "fetch the last 3 months data from Search Console and provide seed keywords to do keyword research". Needs either a Google sign-in or a **Performance export (Queries + Pages, last 3 months, Excel/CSV)** from Search Console. Deliver seed keywords grouped: Water / white label, Use cases, Cities, Product (gable top / carton), Comparison (vs PET, vs Tetra Pak), plus quick wins at positions 5–20.

### Offers not yet answered by the owner
- FAQ schema for the what-is-a-gable-top-carton post.
- Titles/meta for the other three quick-win posts.
- Restoring parked sections (configurator, 3D product panels).

### Owner tasks on the live site (from CLAUDE.md, check status with the owner)
- Delete `create_autologin_uiyngjhc0rhromjidf4bme27q4wgdmhn.php` from live `public_html` (security).
- Back up, then run `ops/db-cleanup-revisions.sql` on the live DB; add `define('WP_POST_REVISIONS', 5);` to live wp-config.
- Import `ops/gtm-import-gabletoppak.json` into GTM; add Meta Pixel / Google Ads / Clarity tags (see `ops/tracking-setup.md`). Test on staging with `?gtptest=1`.
- Create CRM custom fields Product, Service, Size, Volume, Brand (form already sends them).
- Gravity Forms CRM feed per form on live.
- Password-protect new.gabletoppak.com.

### Before launch (must be done)
- Re-install/configure on staging: SMTP (email), page cache (LiteSpeed Cache), WhatsApp button, editor plugin.
- Settings › Reading › Posts page = Blog page; activate `gtp-blog`; export MetForm/Elementor submissions before disabling Elementor.
- Speed audit (Core Web Vitals) and schema audit.

### Launch plan
Full backup of live files + DB → deploy static pages, assets, `.htaccess`, gtp-blog to `public_html` (manually, never Hostinger "Deploy from GitHub") → activate theme, set posts page → purge cache → verify every top URL from Search Console returns 200/301 → submit sitemaps in GSC → monitor rankings and leads for 4 weeks.

### After launch
More use-case pages and city pages from the existing templates in `landing.py`; 12-post blog schedule from the growth plan.

---

## 11. History of decisions in this build (most recent last)

- On-page SEO for all static pages (one keyword per page, audit script).
- Menus centred; Water is the main highlight of Applications.
- Registered ® logo everywhere.
- Designed carton mockups for each use case and city card (the site renders real Three.js 3D cartons in the hero and water portfolio; other places use designed WebP mockups).
- Dairy removed from the Applications menu; "Branded water" renamed **White labeling** with sub-pages; Free water ads moved to the footer.
- Contract Manufacturing added after White labeling (first blank, now the client's full design).
- Other products = dry food only.
- Menu colours: vibrant like Applications (dark and soft-tint versions were rejected).
- Sustainability pill beside the logo with Hindi/Sanskrit rotating lines.
- Homepage reordered to the owner's plan; Not A Pet Bottle, cap and stack sections removed from the homepage.
- Water portfolio with colour floods and real 3D cartons; Sizes merged into it.
- Configurator and 3D product panels hidden (parked).
- Hero cream-flood bug fixed.
- UI/UX polish pass (comparison table, focus rings, tap targets, no duplicate footer CTA on home).
- Sustainability page replaced by the client's Grow Billion Trees preview design.
- White-label sub-pages rebuilt to the client's preview layout; Events and sport added.
- Homepage tree scene added at the bottom, as in the client's preview.
- Aseptic column removed from the comparison.
- Blog fixes: fallback card art, pill colour, CSS versioning, sticky sidebar with TOC/progress/CTA, inline CTA, water-first CTA logic, TOC fallback for old posts.
- Growth plan gaps closed (see section 7).
- Contract Manufacturing page from the client's design, deployed to staging (run 43850004625, success).

---

## 12. How to verify the site works

- `python3 build.py && python3 scripts/check_hooks.py && python3 scripts/seo_audit.py --brief` → no errors, 0 issues.
- Open staging pages at desktop (1440 px) and phone (390 px): no console errors, no horizontal scroll, 3D scenes load (or fall back), forms submit and redirect to `/thank-you/`.
- Check: `/`, `/blog/`, one article, `/contract-manufacturing/`, `/sustainability/`, a white-label sub-page, a city page, `/.git/HEAD` → 404.
