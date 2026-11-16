# Gable Top Pak website

Static site. `site/` is what you deploy; it needs no server code and no build on the host.

## Edit and rebuild

Python 3 only, no packages.

    python3 build.py

For this source-only handoff (without the full WordPress `stage/` checkout), use
`python3 build.py --no-stage`. This builds static pages and the blog theme without
syncing a staging mirror. The normal build and deploy behavior is unchanged.

After building, `python3 scripts/export_content_review.py` creates
`content-review.html`, a page-by-page reading view with the keyword targets,
SEO titles, descriptions and visible copy.

- `src/pages/*.html`: one file per page, with SEO title, description and FAQ in the JSON header
- `src/applications.py`: the Water, Dairy, Edible oil and Liquid soap pages (data + one template)
- `src/partials/`: header, footer, lead form, carton configurator
- `src/root/`: robots.txt, llms.txt, redirects
- `site/assets/`: CSS, JS, images and fonts. Edit these directly; they are not generated.

## Before every deploy

    python3 build.py && python3 scripts/check_hooks.py

The check fails if a page loses a `data-` hook the animation, 3D carton, configurator or form depends on. After an approved design change that removes a hook on purpose, run `python3 scripts/check_hooks.py --baseline`.

## Settings (site/assets/js/config.js)

- `GTP_CRM_URL`: DBS EasyCRM address. Loads `crm-track.js` and sends quote requests to `<CRM>/api/form` with UTMs, click IDs, `_fbp`/`_fbc`, first touch and a shared `event_id`.
- `GTP_GTM_ID`: Google Tag Manager container. The site pushes `generate_lead` (with `event_id`), `whatsapp_click`, `phone_click`, `email_click` and `configurator_used` to the dataLayer.

## Preview

    cd site && python3 -m http.server 8801

Then open http://localhost:8801. Add `?no3d` or `?nomotion` to any URL to check the fallback versions.

## Send a preview

    python3 build.py && python3 bundle.py

This writes `gable-top-pak-website-preview.html`: the whole site in one file that opens with a double-click. It is for review only; deploy `site/`.

## Before going live

1. Leads: set `window.GTP_CRM_URL` and `window.GTP_GTM_ID` in `site/assets/js/config.js`. While the CRM URL is empty, the form opens a pre-filled email or WhatsApp message instead.
2. Blog: the ~130 posts are still on WordPress and are not part of this build. Nav and FAQ links point at https://gabletoppak.com/blog/ and existing post URLs. Keep those URLs live when you switch hosting.
3. Redirects: `.htaccess` (Apache/LiteSpeed) and `_redirects` (Netlify/Cloudflare) are generated. Use whichever fits your host.
4. Analytics: `config.js` loads the live GTM container (Meta Pixel, Google Ads) and the live GA4 property, on the live domain only. Add further tags, such as Clarity, inside GTM. If GA4 is ever added in GTM, clear `GTP_GA4_ID` or page views count twice.
6. Hosting next to WordPress: `site/.htaccess` is complete (static rules on top, WordPress's standard block at the bottom). Before going live, copy any extra blocks from the live `.htaccess` (LiteSpeed Cache, security plugins) into `src/root/.htaccess`.

## WordPress blog theme

`python3 build.py` also builds `wordpress/gtp-blog/` and `wordpress/gtp-blog.zip` from `src/wordpress/gtp-blog/` plus the site's own header and footer partials. Blog posts, archives and leftover WordPress pages then use the same header, footer, CSS, motion, EasyCRM tracking and Tag Manager as the static pages. Install: WordPress admin > Appearance > Themes > Add New > Upload Theme > `gtp-blog.zip` > Activate. Re-upload the zip after a menu or footer change.

The theme loads `/assets/` from the static site, so the static files must be deployed in the same folder as WordPress.

## Staging site (stage/) and deploys

`stage/` is the complete staging site, exactly as it sits in `public_html/new` on Hostinger: WordPress core, plugins, themes and uploads, plus the static pages and the `gtp-blog` theme, which `python3 build.py` copies in (`sync_stage.py`). Not in git: `wp-config.php` (database password), caches, backups, `.sql` files. The database is never in git; use a local copy for testing only.

Deploy: push to `main`. The GitHub Action in `.github/workflows/deploy-staging.yml` uploads only changed files from `stage/` to `public_html/new` over FTP and never deletes anything it did not upload, so `wp-config.php` and media added in wp-admin are safe. Needs three repo secrets: `STAGING_FTP_HOST`, `STAGING_FTP_USER`, `STAGING_FTP_PASSWORD` (an FTP account limited to `public_html/new`). The first run uploads everything once.

Never use Hostinger's "Deploy from GitHub" on a folder that contains WordPress: it replaces the whole folder with the repo and deletes WordPress.

Plugin updates: update in `stage/` (or download the updated plugin folder from the server into `stage/`) and commit, so git and the server stay the same.
