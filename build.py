#!/usr/bin/env python3
"""Static site generator for gabletoppak.com. Standard library only: `python3 build.py`.

src/pages/*.html      one file per page, with a JSON header in <!--meta ... -->
src/partials/*.html   shared markup, pulled in with {{> name}}
src/applications.py   data for the four application pages (one shared template)
site/                 output. site/assets is hand-maintained; HTML + SEO files are generated.
"""
import html, json, os, re, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "src"))
from applications import APPLICATIONS, render_application
from landing import all_entries, render_landing
from build_wp import asset_version

ROOT = os.path.dirname(os.path.abspath(__file__))
SRC, OUT = os.path.join(ROOT, "src"), os.path.join(ROOT, "site")
BASE = "https://gabletoppak.com"
MODIFIED = "2026-11-16"
OG = BASE + "/assets/img/og-gable-top-pak.jpg"


def fonts_css():
    """fonts.css, inlined in the page head: one request less before the first paint."""
    css = open(os.path.join(OUT, "assets", "css", "fonts.css"), encoding="utf8").read()
    return re.sub(r"\s*\n\s*", "", css).replace("url(../fonts/", "url(/assets/fonts/")


# Preview image for the main water pages: one carton with our own name on it, so AI answers and
# link previews do not show a mixed product range or another brand (owner, 23 Dec 2026).
# The carton sits in the centre so square and portrait crops still show the name.
OG_WATER = "/assets/img/og-launch-your-water-brand.jpg"
OG_WATER_ALT = "White Gable Top Pak paper water carton with the words: You bring the brand. We fill the water."
# Text shown only when a link is shared. The search title and description stay as set on each page.
OG_WATER_TITLE = "Launch your own water brand | Gable Top Pak"
OG_WATER_DESC = ("You bring the name and design. We print the cartons, fill them with mineral, drinking or alkaline water "
                 "and deliver them ready to sell. Get a quote.")
OG_WATER_PAGES = {"/", "/water-in-gabletop-pak/", "/white-label-carton-water/", "/contract-manufacturing/"}
LOGO = BASE + "/assets/img/logo/gable-top-pak-logo-registered-white.png"

ORG = {
    "@type": "Organization", "@id": BASE + "/#org",
    "name": "Gable Top Pak", "alternateName": ["GableTopPak", "Gable TopPak", "GabletopPak", "Gable Top Packaging", "Gable Top Packaging Pvt. Ltd."],
    "url": BASE + "/", "logo": LOGO, "image": OG,
    "slogan": "The Goodness Canvas",
    "description": "Gable Top Pak makes white-label and private-label water in paperboard gable top cartons: packaged drinking water, natural mineral water and alkaline water, printed with the buyer's brand and supplied filled, for hotels, restaurants, cafés, weddings, events, offices and water brands. It also fills edible oil, liquid soap and dry food for brands.",
    "email": "sales@gabletoppak.com",
    "telephone": "+91-93111-05047",
    "address": [
        {"@type": "PostalAddress", "streetAddress": "Unit No. 582, Vegas Mall, Plot No. 6, Sector 14, Dwarka", "addressLocality": "New Delhi", "postalCode": "110078", "addressCountry": "IN"},
        {"@type": "PostalAddress", "streetAddress": "P O Box 932, Office C1-1F-SF5249", "addressLocality": "Ajman", "addressCountry": "AE"},
    ],
    "contactPoint": [
        {"@type": "ContactPoint", "contactType": "sales", "telephone": "+91-93111-05047", "email": "sales@gabletoppak.com", "areaServed": ["IN", "SG"], "availableLanguage": ["en"]},
        {"@type": "ContactPoint", "contactType": "sales", "telephone": "+971-52-529-7007", "email": "sales@gabletoppak.com", "areaServed": "AE", "availableLanguage": ["en"]},
    ],
    "sameAs": ["https://www.instagram.com/gabletoppak/", "https://www.linkedin.com/company/gabletop-pak/"],
    "knowsAbout": ["Gable top cartons", "Paper water bottles", "White-label water", "Private-label water", "Packaged drinking water", "Natural mineral water", "Alkaline water", "Contract manufacturing", "Co-packing"],
}
WEBSITE = {"@type": "WebSite", "@id": BASE + "/#website", "url": BASE + "/", "name": "Gable Top Pak", "publisher": {"@id": BASE + "/#org"}, "inLanguage": "en"}


def strip_tags(s):
    return html.unescape(re.sub(r"<[^>]+>", "", s)).strip()


def faq_html(items, heading=None):
    out = ['<div class="faq" data-reveal-group>']
    for i, (q, a) in enumerate(items):
        out.append(
            f'<details class="faq__item"{" open" if i == 0 else ""}><summary><h3>{q}</h3>'
            f'<span class="faq__icon" aria-hidden="true"></span></summary>'
            f'<div class="faq__a"><div class="answer">{a}</div></div></details>'
        )
    out.append("</div>")
    return "".join(out)


def schema_for(page, url):
    og = page.get("og")
    graph = [{**ORG, "image": BASE + og} if og else ORG, WEBSITE]
    crumbs = page.get("crumbs") or []
    webpage = {
        "@type": page.get("pageType", "WebPage"), "@id": url + "#webpage", "url": url, "name": page["title"],
        "description": page["desc"], "isPartOf": {"@id": BASE + "/#website"}, "about": {"@id": BASE + "/#org"},
        "inLanguage": "en", "dateModified": page.get("modified", MODIFIED), "primaryImageOfPage": {
            "@type": "ImageObject", "url": BASE + og, "contentUrl": BASE + og, "width": 1200, "height": 630, "caption": page["og_alt"],
        } if og else BASE + page.get("image", "/assets/img/og-gable-top-pak.jpg"),
        "speakable": {"@type": "SpeakableSpecification", "cssSelector": [".answer", "h1"]},
    }
    if crumbs:
        trail = [{"name": "Home", "url": BASE + "/"}] + crumbs
        graph.append({"@type": "BreadcrumbList", "@id": url + "#crumbs", "itemListElement": [
            {"@type": "ListItem", "position": i + 1, "name": c["name"], "item": c["url"] if c["url"].startswith("http") else BASE + c["url"]}
            for i, c in enumerate(trail)]})
        webpage["breadcrumb"] = {"@id": url + "#crumbs"}
    graph.append(webpage)
    if page.get("faq"):
        graph.append({"@type": "FAQPage", "@id": url + "#faq", "mainEntity": [
            {"@type": "Question", "name": strip_tags(q), "acceptedAnswer": {"@type": "Answer", "text": strip_tags(a)}}
            for q, a in page["faq"]]})
    if page.get("howto"):
        h = page["howto"]
        graph.append({"@type": "HowTo", "@id": url + "#howto", "name": h["name"], "description": h.get("desc", ""), "totalTime": h.get("time"),
                      "step": [{"@type": "HowToStep", "position": i + 1, "name": s[0], "text": s[1]} for i, s in enumerate(h["steps"])]})
    if page.get("product"):
        p = page["product"]
        graph.append({"@type": "Product", "@id": url + "#product", "name": p["name"], "description": p["desc"], "category": p.get("category", "Paperboard packaging"),
                      "brand": {"@type": "Brand", "name": "Gable Top Pak"}, "manufacturer": {"@id": BASE + "/#org"},
                      "material": "Paperboard, polyethylene, aluminium foil", "image": BASE + p["image"],
                      "additionalProperty": [{"@type": "PropertyValue", "name": k, "value": v} for k, v in p.get("props", [])]})
    if page.get("service"):
        s = page["service"]
        graph.append({"@type": "Service", "@id": url + "#service", "name": s["name"], "serviceType": s["type"], "description": s["desc"], "provider": {"@id": BASE + "/#org"},
                      "areaServed": s.get("area", [{"@type": "Country", "name": "India"}, {"@type": "Country", "name": "United Arab Emirates"}, {"@type": "Country", "name": "Singapore"}])})
    if page.get("items"):
        graph.append({"@type": "ItemList", "@id": url + "#list", "itemListElement": [
            {"@type": "ListItem", "position": i + 1, "name": n, "url": BASE + u} for i, (n, u) in enumerate(page["items"])]})
    return json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False, separators=(",", ":"))


def partial(name):
    with open(os.path.join(SRC, "partials", name + ".html"), encoding="utf8") as f:
        return f.read()


def expand(body, page):
    for _ in range(4):  # partials may include partials
        body = re.sub(r"\{\{> ([\w-]+)\}\}", lambda m: partial(m.group(1)), body)
    if page.get("faq"):
        body = body.replace("{{faq}}", faq_html(page["faq"]))
    return body


def crumbs_html(page):
    crumbs = page.get("crumbs")
    if not crumbs:
        return ""
    bits = ['<a href="/">Home</a>']
    for c in crumbs[:-1]:
        bits.append(f'<a href="{c["url"]}">{c["name"]}</a>')
    bits.append(f'<span aria-current="page">{crumbs[-1]["name"]}</span>')
    return '<nav class="crumbs" aria-label="Breadcrumb">' + '<i aria-hidden="true">/</i>'.join(bits) + "</nav>"


def responsive(html_text):
    """Adds srcset to images that have smaller versions on disk: name-800.webp, name-1200.webp, or cartons/m/name.webp."""
    def fix(m):
        tag = m.group(0)
        if "srcset=" in tag:
            return tag
        src = re.search(r'src="(/assets/img/[^"]+\.webp)"', tag)
        width = re.search(r'width="(\d+)"', tag)
        if not src or not width:
            return tag
        path = src.group(1)
        stem = path[:-5]
        sets = [(f"{stem}-{w}.webp", w) for w in (800, 1200) if os.path.exists(OUT + f"{stem}-{w}.webp")]
        small = path.replace("/img/cartons/", "/img/cartons/m/")
        if not sets and ("ahero__fallback" in tag or "conf__fallback" in tag) and os.path.exists(OUT + small):
            # Phones get the same small file the 3D carton uses as its print, so it downloads once.
            sets, sizes = [(small, 480)], "(max-width: 800px) 160px, 400px"
        elif not sets and "loading=\"lazy\"" in tag and os.path.exists(OUT + small):
            sets, sizes = [(small, 480)], "(max-width: 800px) 40vw, 400px"
        elif not sets:
            return tag
        elif "hero__fallback" in tag:
            sizes = "(max-width: 800px) 100vw, 60vw"
        elif "data-parallax-img" in tag:
            sizes = "100vw"
        else:
            sizes = "(max-width: 800px) 100vw, 50vw"
        srcset = ", ".join(f"{u} {w}w" for u, w in sets + [(path, int(width.group(1)))])
        return tag.replace(src.group(0), f'{src.group(0)} srcset="{srcset}" sizes="{sizes}"')
    return re.sub(r"<img\b[^>]*>", fix, html_text)


ENQUIRE = ' <a href="/get-a-quote/">Enquire now for MOQ and pricing</a>.'
ENQUIRE_Q = re.compile(r"minimum|price|pricing|quote|cost|how many .*cartons", re.I)


def with_enquire(page):
    """Owner, 19 Nov 2026: no MOQ or price figures on the site; questions about them point to the quote form."""
    if page.get("faq") and page["slug"] != "/get-a-quote/":
        page["faq"] = [[q, a if ENQUIRE in a or not ENQUIRE_Q.search(q) else a + ENQUIRE] for q, a in page["faq"]]


def render(page, body):
    with_enquire(page)
    slug = page["slug"]
    if slug in OG_WATER_PAGES:
        page["og"], page["og_alt"] = OG_WATER, OG_WATER_ALT
        page["og_title"], page["og_desc"] = OG_WATER_TITLE, OG_WATER_DESC
    url = BASE + slug
    shell = partial("shell")
    body = expand(body, page).replace("{{crumbs}}", crumbs_html(page))
    robots = "noindex, follow" if page.get("noindex") else "index, follow, max-snippet:-1, max-image-preview:large, max-video-preview:-1"
    preload = "".join(f'<link rel="preload" as="image" href="{p}">' for p in page.get("preload", []))
    rep = {
        "{{title}}": html.escape(page["title"], quote=True), "{{desc}}": html.escape(page["desc"], quote=True), "{{url}}": url, "{{robots}}": robots,
        "{{og_title}}": html.escape(page.get("og_title", page["title"]), quote=True), "{{og_desc}}": html.escape(page.get("og_desc", page["desc"]), quote=True),
        "{{og}}": BASE + page["og"] if page.get("og") else OG, "{{og_alt}}": f'\n<meta property="og:image:alt" content="{html.escape(page["og_alt"], quote=True)}">' if page.get("og_alt") else "",
        "{{schema}}": schema_for(page, url), "{{body_class}}": page.get("bodyClass", ""),
        "{{preload}}": preload, "{{asset_v}}": asset_version(), "{{fonts_css}}": fonts_css(), "{{header}}": partial("header") if not page.get("bare") else partial("header-bare"),
        "{{footer}}": partial("footer") + partial("mobile-bar") if not page.get("bare") else partial("footer-bare"), "{{main}}": body, "{{theme}}": page.get("theme", "#0b0d0c"),
    }
    for k, v in rep.items():
        shell = shell.replace(k, v)
    return shell


def write(slug, content):
    path = os.path.join(OUT, slug.strip("/"), "index.html") if slug != "/404.html" else os.path.join(OUT, "404.html")
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf8") as f:
        f.write(content)


def main():
    pages = []
    pdir = os.path.join(SRC, "pages")
    for fn in sorted(os.listdir(pdir)):
        if not fn.endswith(".html"):
            continue
        raw = open(os.path.join(pdir, fn), encoding="utf8").read()
        m = re.match(r"\s*<!--meta(.*?)-->", raw, re.S)
        if not m:
            raise SystemExit("no meta header in " + fn)
        pages.append((json.loads(m.group(1)), raw[m.end():]))
    for app in APPLICATIONS:
        pages.append(render_application(app))
    for entry in all_entries():
        pages.append(render_landing(entry))

    urls = []
    modified_dates = {}
    for page, body in pages:
        write(page["slug"], responsive(render(page, body)))
        if not page.get("noindex"):
            urls.append(page["slug"])
            modified_dates[page["slug"]] = page.get("modified", MODIFIED)
    # sitemap
    prio = lambda u: "1.0" if u == "/" else ("0.9" if "white-label" in u or "quote" in u else "0.8")
    sm = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    for u in urls:
        sm.append(f"  <url><loc>{BASE}{u}</loc><lastmod>{modified_dates[u]}</lastmod><priority>{prio(u)}</priority></url>")
    sm.append("</urlset>")
    open(os.path.join(OUT, "sitemap.xml"), "w").write("\n".join(sm) + "\n")
    for name in ("robots.txt", "llms.txt", ".htaccess", "_redirects", "google9953a0b6d3a2c2e9.html"):
        with open(os.path.join(SRC, "root", name), encoding="utf8") as f:
            open(os.path.join(OUT, name), "w", encoding="utf8").write(f.read())
    print(f"built {len(pages)} pages -> site/")
    import build_wp
    build_wp.main()
    if "--no-stage" in sys.argv:
        print("source-only build: skipped stage/ sync (--no-stage)")
    else:
        import sync_stage
        sync_stage.main()
    for page, _ in pages:
        print(f"  {page['slug']:<42} title {len(page['title']):>3}  desc {len(page['desc']):>3}")
    from water_types import PENDING, SHOW_TODO
    if PENDING:
        print(f"\nNOTE: {len(PENDING)} client details still missing on the water-type pages "
              f"({'shown as [TO CONFIRM] marks' if SHOW_TODO else 'hidden behind neutral text'}; src/water_types.py):")
        for w in PENDING:
            print("  -", w)


if __name__ == "__main__":
    main()
