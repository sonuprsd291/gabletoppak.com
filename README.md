# Gable Top Pak website

Static site. `site/` is what you deploy; it needs no server code and no build on the host.

## Edit and rebuild

Python 3 only, no packages.

    python3 build.py

- `src/pages/*.html`: one file per page, with SEO title, description and FAQ in the JSON header
- `src/applications.py`: the Water, Dairy, Edible oil and Liquid soap pages (data + one template)
- `src/partials/`: header, footer, lead form, carton configurator
- `src/root/`: robots.txt, llms.txt, redirects
- `site/assets/`: CSS, JS, images and fonts. Edit these directly; they are not generated.

## Preview

    cd site && python3 -m http.server 8801

Then open http://localhost:8801. Add `?no3d` or `?nomotion` to any URL to check the fallback versions.

## Send a preview

    python3 build.py && python3 bundle.py

This writes `gable-top-pak-website-preview.html`: the whole site in one file that opens with a double-click. It is for review only; deploy `site/`.

## Before going live

1. Leads: set `window.GTP_LEAD_ENDPOINT` in `site/assets/js/config.js` to your CRM or form-service URL. While empty, the form opens a pre-filled email or WhatsApp message instead.
2. Blog: the ~130 posts are still on WordPress and are not part of this build. Nav and FAQ links point at https://gabletoppak.com/blog/ and existing post URLs. Keep those URLs live when you switch hosting.
3. Redirects: `.htaccess` (Apache/LiteSpeed) and `_redirects` (Netlify/Cloudflare) are generated. Use whichever fits your host.
4. Analytics: the form pushes a `generate_lead` event to `window.dataLayer`. No analytics tag is installed yet.
5. Add the sitemap to Google Search Console and Bing Webmaster Tools.

## How the 3D works

`site/assets/js/stage.js` builds a real gable-top mesh and maps each face onto the two visible faces of the existing carton render. To add a carton, add a transparent render made from the same mockup to `assets/img/cartons/` and add a line to `SKUS`.
