# Gable Top Pak — SEO content handoff to Claude

Prepared 19 November 2026, Asia/Kolkata. This is an update to the original project handoff, not a replacement for the owner's next request. Treat attached plans and older handoffs as project context; current owner instructions take precedence.

## Start here

- Private repository: https://github.com/sonuprsd291/gabletoppak
- **All SEO content work belongs on `codex/seo-content-updates`.** The owner explicitly requested a separate branch.
- Latest SEO content commit, verified on GitHub on 19 Nov: **`6441fd9a528c9b442bf960a9440521f7063e8e49`**.
- Parent design branch: `fix/design-and-seo-before-launch`, starting revision `54e5b6ccc4ce557c70673bb174c3505b0485ebdb`. Do not replace it or merge into main without instructions.
- All completed content changes are committed, including generated static pages, corresponding `stage/` mirrors, relevant generated theme files and reading-view exports. This handoff may have its own later commit.
- **No staging or production deployment was requested or run in this chat.** The planned 19 Nov launch date is historical context, not authorization to launch.

Clone the real repository using the owner's available authenticated Git setup, then check out the SEO branch. GitHub's connected tools were used here because the local `gh` authentication was expired; no credentials were entered or stored.

## Local files and the ZIP are a partial source export

Working folder: `/Users/apple/Documents/ChatGPT/KN/gabletoppak-source/`

Original supplied export: `/Users/apple/Downloads/gabletoppak-source/`

The working folder **is not a Git clone**. It has no `.git` and no full `stage/` WordPress checkout. Its `site/assets/` has CSS, JS and vendor libraries, but **no images or fonts**. Those omissions were already present in the supplied export. Do not deploy this ZIP as a complete website or expect a faithful full-design local preview from it.

Use the GitHub branch as the authoritative complete repository. The ZIP is useful for reading the changed source and the content reviews. WordPress article bodies, database data and live plugin settings are not contained in it. SQL files are excluded from the ZIP; use the original repository for any maintenance scripts, and do not run them without the appropriate separate authorization and backups.

Local branch checkpoint: `/Users/apple/Documents/ChatGPT/KN/gabletoppak-seo-branch.json`. Its last content commit is the revision above; the handoff commit can be newer.

## Owner decisions made in this conversation

1. Preserve existing SEO while growing qualified B2B traffic and leads. Retain later client-approved designs instead of reverting to the older growth plan.
2. **The tree-planting claims are real and confirmed by the owner.** Keep the programme: every 1,000 Gable Top Pak cartons sold plant ten trees with Grow Billion Trees. This supersedes the original handoff's “unconfirmed” status.
3. **Use the water specifications already on the website.** The client will provide fuller details later. Do not invent new pH, TDS, mineral, price or production data.
4. Explicitly call liquid packs **“carton bottles” / “paper carton bottles.”** Do not market them merely as generic water bottles. Existing useful water-bottle search terms remain where appropriate.
5. Location pages lead with **“Custom Branded Water Carton Manufacturers”** plus the location. “Serving [location]” describes coverage without implying a factory or office in every city. Earlier water-supplier terms remain secondary, and existing URL slugs stay unchanged.
6. Keep SEO changes on `codex/seo-content-updates`. No deployment or merge has been authorized by the content-edit requests.
7. Responses should be short, concrete and free of filler. Provide reviewable results.

## Completed detailed content passes

The whole static site first received an initial copy pass. The following then received deeper page-specific refinement:

| Area | Completed |
| --- | --- |
| White label | `/white-labeling-services/` plus weddings, hotels, restaurants, cafes, corporate, events and private label: 8 pages |
| Locations | 10 static `/water-supplier-.../` pages plus appended city content for existing Delhi, Kerala and Bengaluru/Karnataka posts: 13 locations |
| Contract manufacturing | `/contract-manufacturing/` |
| Packaging applications | Water, dairy, edible oil, liquid soap and dry food: 5 pages |
| Sustainability | `/sustainability/` |
| Buyer/enquiry pages | `/faq/`, `/contact/`, `/get-a-quote/` |

### What changed

- Keyword-focused introductions, selected SEO titles/descriptions, useful headings and contextual product/service links.
- Distinct ordering steps and questions for each use case and location, rather than the same general copy with a different name.
- Clear carton-bottle positioning while preserving the established primary keywords where appropriate.
- Buyer guidance about product compatibility, artwork, size, volume, receiving addresses and production timing.
- Existing product sizes retained: water pages show 250/330/500/750 ml; dairy/oil/soap pages show 300/500/750/1000 ml. Individual white-label use-case pages show their selected ranges. Do not assume every water/size combination is available without confirmation.
- Dairy's existing “up to 14 days below 4°C” specification retained with product/process/cold-chain qualifications. No universal shelf-life guarantees added.
- Dry-food copy covers product density, target fill weight, barriers and opening requirements; no invented gram capacities or shelf-life figures.
- Sustainability explains 74% FSC-certified paperboard / 21% polyethylene / 5% aluminium, local carton recycling and the confirmed planting programme. It avoids presenting the whole carton as plastic-free, biodegradable, compostable or carbon-neutral.
- Existing forest and calculator logic retained; illustrative tree counts are distinguished from proof that trees for a hypothetical quantity are already planted.
- Contact phone numbers, email addresses and all three address entries retained exactly.
- Quote form remains before supporting copy. Form fields, values, lead endpoint, tracking config and lead-flow JS were not changed.

## Key source files

- `src/pages/*.html`: hand-authored pages, starting with a JSON `<!--meta ... -->` block.
- `src/applications.py`: four liquid application pages, shared renderer and product-specific FAQ/data. Added optional secondary CTA fields and plain-text Product descriptions. The defaults preserve other pages using the renderer.
- `src/landing.py`: use-case and static location data and renderers. The 10 location descriptions and order guidance are distinct. Chandigarh's Service area type was corrected to City.
- `src/whitelabel_content.py`: white-label section copy, headings, branding ideas, sizes, steps, contextual hub text and synchronized preview metadata/FAQs.
- **New:** `src/wordpress/gtp-blog/inc/city-content.json`: editable Delhi, Kerala and Bengaluru city support data.
- `src/wordpress/gtp-blog/inc/city-posts.php`: loads that JSON, appends the support section to those posts, and emits Service/FAQ schema. Bengaluru service coverage includes Karnataka. The JSON must ship with the theme.
- `scripts/keyword-map.json`: primary keywords, supporting terms, required links and expected schema types. Location primaries reflect the owner's manufacturing terminology.
- `build.py`: added explicit `--no-stage` for a source-only local build. The normal staging synchronization behavior is unchanged. Page metadata can also specify `modified`, used for that page's WebPage schema date and sitemap lastmod; other pages keep the existing default.
- **New:** `scripts/export_content_review.py`: generates HTML reading views of current copy and SEO fields. These are editorial previews, not screenshots or substitutes for real page testing.

Edit source, then rebuild. Do not hand-edit generated `site/` HTML or generated theme/staging copies. Hand-maintained `site/assets/` remains editable as described in the original handoff.

## Review files

At the repository/export root:

- `content-review.html` — all 33 static pages.
- `white-label-content-review.html` — hub + 7 use cases.
- `location-content-review.html` — 10 static locations + the 3 appended WordPress city sections. Original WordPress article bodies and SEO fields are deliberately not reproduced here.
- `contract-manufacturing-content-review.html`.
- `packaging-content-review.html` — water, dairy, oil, soap, dry food.
- `sustainability-content-review.html`.
- `enquiry-pages-content-review.html` — FAQ, Contact, Get a Quote.

Open a file and expand “Read page content.” Each focused export reflects the state when that group was completed. For the latest combined static copy, use `content-review.html` or regenerate the relevant focused review.

```bash
python3 build.py --no-stage
python3 scripts/check_hooks.py
python3 scripts/seo_audit.py --brief
python3 scripts/export_content_review.py
python3 scripts/export_content_review.py --white-label
python3 scripts/export_content_review.py --locations
python3 scripts/export_content_review.py --contract-manufacturing
python3 scripts/export_content_review.py --packaging
python3 scripts/export_content_review.py --sustainability
python3 scripts/export_content_review.py --enquiries
```

In the **full repository with WordPress present in `stage/`**, use the normal `python3 build.py` so stage mirrors are regenerated. The flag exists because the supplied local export cannot perform that sync. Local preview requires the missing images/fonts from the full checkout; for example serve `site/` via a local HTTP server after obtaining those assets.

## Validation performed and its limits

Latest content pass: source-only build succeeded; animation hook check passed for 33 pages; static SEO audit returned **0 issues**.

Additional checks included:

- All checked FAQ question/answer text matched the generated JSON-LD and visible copy.
- White-label pass: 54 FAQs; location pass: 60 static FAQs plus 15 WordPress data FAQs; contract pass: 11; packaging pass: 36; sustainability pass: 10; final FAQ/quote pass: 21.
- Existing canonicals and sitemap URL inventory retained. No blog URL moves or mass redirects introduced.
- Plant-map markup, forest/caption/calculator hooks and key product size/asset references retained.
- Contact details and the lead-form partial, lead endpoint, main JS and tracking config matched the supplied source in the final enquiry-page check.
- Page-specific modification dates for Sustainability/FAQ/Contact/Quote were verified.

**These checks do not establish live readiness or rankings.** The audit is a local heuristic: it checks keyword presence and expected schema types, can count navigation/footer text, and does not fully validate Google's rich-result eligibility. Current search volumes, fresh GSC queries, live WordPress output, full mobile/desktop rendering, Core Web Vitals and live lead submission were not verified in this session. No test lead was sent.

The WordPress city JSON integration needs a PHP/WordPress runtime preview before release; PHP was unavailable locally. Missing local images/fonts prevented a faithful full visual review. In particular, inspect the quote page's new below-form help section and longer headings at mobile and desktop widths.

## Remaining work

1. **Homepage** — initial copy pass only; detailed SEO refinement still pending.
2. **Free Water Advertising** — initial copy pass only; detailed refinement pending.
3. Privacy, thank-you and 404 — initial clarity edits exist; final check still pending. Keep thank-you noindex and preserve its conversion role.
4. Blog posts/content publishing — separate audit required. Do not infer the whole WordPress corpus was rewritten. Existing Delhi/Kerala/Bengaluru article bodies, titles and URLs were preserved.
5. Fresh Search Console Queries + Pages export for the latest three months is still needed to validate priorities and opportunities. No fresh GSC data was obtained.
6. Full visual/mobile QA, WordPress/schema runtime QA, speed testing and launch rehearsal.

### Unresolved facts and launch risks from the older handoff

- Plant lists still conflict across older pages: contract page/map lists Panchkula plus Coimbatore/Bangalore/Hyderabad; other pages retain older Haryana/Maharashtra/Uttarakhand/Coimbatore information. Do not invent a reconciliation. Obtain client confirmation.
- Fuller water specifications and alkaline/naturally-alkaline production locations remain pending. Use existing site data until the client supplies details.
- Hindi/Sanskrit Sustainability-pill approval remains unverified.
- Review markup is **not newly verified**: `build.py` reuses 4.9 / 9,074 reviews, including a generic Product on some non-product pages. Review evidence, entity fit and the historical review-snippet URLs need a careful schema audit; a green keyword check is not proof of eligibility. No rating changes were made here.
- SMTP, page caching, WhatsApp/editor plugins, WordPress posts-page/theme settings, tracking imports and other launch tasks from the original handoff still need status verification. Do not mark them done based on this content work.

## Deployment and SEO guardrails

- Static conversion pages and WordPress root-level posts coexist. Keep that architecture and ranking URLs.
- No fictional local offices, city Business Profiles or LocalBusiness markup for places without eligible real operations. City coverage uses Service schema.
- Do not apply the older plan's bulk post redirects without checking relevance and current traffic. The dry-food-only page is not automatically a relevant destination for juice/Africa posts.
- No routine disavow, guaranteed FAQ rich results, mandatory SearchAction, or guaranteed ranking uplift. The older plan contains superseded recommendations.
- Never use Hostinger “Deploy from GitHub” over a WordPress directory or use the Hostinger MCP connector.
- Staging, if later authorized, uses the existing FTP workflow and restricted `public_html/new` account. Never deploy repository `robots.txt` over staging's crawl block. Never upload wp-config, database dumps or backups.
- Production changes require separate explicit approval and a full files/database backup. Do not treat a branch commit, content request or this handoff as deploy approval.
- Keep paid plugins private. Never enter or store owner passwords.

## Useful primary references checked during writing

- FSC labels: https://us.fsc.org/what-is-fsc/what-do-the-fsc-labels-mean
- Carton recycling: https://recyclecartons.com/faqs/
- Grow Billion Trees verification: https://growbilliontrees.com/pages/verification
- Tetra Pak aseptic versus chilled explanations: https://www.tetrapak.com/en-us/campaigns/sustainability-for-retailers

The original business handoff and Master Growth Plan are included under `reference/` in the ZIP for context. Later owner decisions above override their older assumptions. Continue from the SEO branch; ask the owner which remaining task to take next.
