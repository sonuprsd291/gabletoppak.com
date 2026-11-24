#!/usr/bin/env python3
"""Export the built page copy and keyword targets for editorial review, without site chrome."""
from html import escape
from html.parser import HTMLParser
from pathlib import Path
import json
import sys

ROOT = Path(__file__).resolve().parents[1]

class Copy(HTMLParser):
    def __init__(self):
        super().__init__()
        self.in_main = False
        self.skip = 0
        self.tag = None
        self.buf = []
        self.blocks = []
        self.title = ''
        self.desc = ''
    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == 'title': self.tag = 'title'; self.buf = []
        if tag == 'meta' and attrs.get('name') == 'description': self.desc = attrs.get('content', '')
        if tag == 'main': self.in_main = True
        if self.in_main and tag in ('form', 'script', 'style', 'svg', 'canvas', 'nav'): self.skip += 1
        if self.in_main and not self.skip and tag in ('h1', 'h2', 'h3', 'h4', 'p', 'li', 'figcaption'):
            self.flush()
            self.tag = tag
            self.buf = []
    def handle_endtag(self, tag):
        if tag == 'title' and self.tag == 'title':
            self.title = ''.join(self.buf).strip(); self.tag = None; self.buf = []
        if tag == self.tag: self.flush()
        if self.in_main and tag in ('form', 'script', 'style', 'svg', 'canvas', 'nav'): self.skip = max(0, self.skip - 1)
        if tag == 'main': self.flush(); self.in_main = False
    def handle_data(self, data):
        if self.tag == 'title' or (self.in_main and not self.skip and self.tag): self.buf.append(data)
    def flush(self):
        text = ' '.join(' '.join(self.buf).split())
        if self.tag and text: self.blocks.append((self.tag, text))
        self.tag = None; self.buf = []


def main():
    white_label_only = '--white-label' in sys.argv
    locations_only = '--locations' in sys.argv
    contract_only = '--contract-manufacturing' in sys.argv
    packaging_only = '--packaging' in sys.argv
    sustainability_only = '--sustainability' in sys.argv
    enquiries_only = '--enquiries' in sys.argv
    enquiry_urls = ['/faq/', '/contact/', '/get-a-quote/']
    packaging_urls = ['/water-in-gabletop-pak/', 
                      '/edible-oil-in-gabletop-pak/', '/liquid-soap-packaging-solutions/',
                      '/other-possibilities/']
    white_label_urls = {'/white-label-carton-water/', '/white-label-carton-water-for-weddings/', '/white-label-carton-water-for-hotels/',
                        '/white-label-carton-water-for-restaurants/', '/white-label-carton-water-for-cafes/', '/white-label-carton-water-for-corporate/',
                        '/white-label-carton-water-for-events/', '/private-label-water/'}
    keyword_map = json.loads((ROOT / 'scripts/keyword-map.json').read_text())
    pages = []
    for p in (ROOT / 'site').rglob('*.html'):
        rel = p.relative_to(ROOT / 'site').as_posix()
        if rel == '404.html': slug = '/404.html'
        elif rel == 'index.html': slug = '/'
        elif rel.endswith('/index.html'): slug = '/' + rel[:-10]
        else: continue
        if white_label_only and slug not in white_label_urls: continue
        if locations_only and not slug.startswith('/white-label-water-bottles-'): continue
        if contract_only and slug != '/contract-manufacturing/': continue
        if packaging_only and slug not in packaging_urls: continue
        if sustainability_only and slug != '/sustainability/': continue
        if enquiries_only and slug not in enquiry_urls: continue
        parser = Copy(); parser.feed(p.read_text())
        if parser.blocks: pages.append((slug, parser))
    if locations_only:
        data = json.loads((ROOT / 'src/wordpress/gtp-blog/inc/city-content.json').read_text())
        for post_slug, city in data.items():
            slug = '/' + post_slug + '/'
            parser = Copy()
            parser.title = city['city'] + ': additions to the existing WordPress article'
            parser.desc = 'Existing WordPress SEO title and description retained. This preview shows only the appended city section.'
            parser.blocks = [('h2', 'Custom branded water carton manufacturers serving ' + city['city']),
                             ('p', city['lead']), ('p', city['planning'])]
            parser.blocks += [('p', label + ' — ' + url) for label, url in city['uses']]
            parser.blocks.append(('p', 'White label water in carton bottles — /white-label-carton-water/'))
            for question, answer in city['faq']:
                parser.blocks += [('h3', question), ('p', answer)]
            keyword_map[slug] = {'primary': city['primary'], 'secondary': city.get('secondary', [])}
            pages.append((slug, parser))
    first_page = '/white-label-carton-water/' if white_label_only else '/'
    pages.sort(key=lambda item: (item[0] != first_page, item[0]))
    if packaging_only: pages.sort(key=lambda item: packaging_urls.index(item[0]))
    if enquiries_only: pages.sort(key=lambda item: enquiry_urls.index(item[0]))
    nav = []; sections = []
    for i, (slug, page) in enumerate(pages):
        info = keyword_map.get(slug, {})
        primary = info.get('primary', 'Utility page — no commercial keyword target')
        secondary = ', '.join(info.get('secondary', []))
        nav.append(f'<a href="#page-{i}">{escape(slug)}</a>')
        blocks = []
        for tag, text in page.blocks:
            out = tag if tag in ('h1', 'h2', 'h3', 'h4') else 'p'
            blocks.append(f'<{out}>{escape(text)}</{out}>')
        sections.append(f'<article id="page-{i}"><p class="url">{escape(slug)}</p><h2>{escape(page.title)}</h2><dl><dt>Primary keyword</dt><dd>{escape(primary)}</dd><dt>Supporting keywords</dt><dd>{escape(secondary or "—")}</dd><dt>SEO title</dt><dd>{escape(page.title)}</dd><dt>Meta description</dt><dd>{escape(page.desc)}</dd></dl><details><summary>Read page content</summary>{"".join(blocks)}</details></article>')
    html = '''<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Gable Top Pak — SEO content review</title><style>body{font:17px/1.65 system-ui,sans-serif;background:#f3efe6;color:#161a18;margin:0}header,main{max-width:1000px;margin:auto;padding:32px}h1,h2,h3{line-height:1.2}header{background:#161a18;color:#fff;max-width:none}header>div{max-width:1000px;margin:auto}nav{display:flex;flex-wrap:wrap;gap:8px;margin:24px 0}nav a{padding:5px 10px;background:#fff;color:#161a18;border-radius:4px;font-size:13px}article{padding:28px;background:#fff;margin:24px 0;border-radius:8px;scroll-margin-top:20px}.url{font-family:monospace;color:#52611c}dt{font-weight:700;margin-top:12px}dd{margin:0}summary{cursor:pointer;font-weight:700;background:#dff24b;padding:12px}details h1{font-size:32px}details h2{font-size:26px}details h3{font-size:21px}@media print{nav,summary{display:none}details{display:block}details>*{display:block}article{break-before:page}}</style><header><div><h1>Gable Top Pak: SEO content review</h1><p>16 November 2026 · Local draft · Existing keyword map and client-approved layouts</p></div></header><main><p>Review the SEO fields and current page copy below. Existing relevant content is retained alongside updated introductions, explanations and buyer FAQs. Tree planting is confirmed by the owner; current website water specifications are retained. Forms and navigation are omitted from this reading view.</p>'''
    if white_label_only:
        html = html.replace('Gable Top Pak: SEO content review', 'Gable Top Pak: white-label content review')
        scope = 'White-label hub and seven use-case pages. Updated ordering steps, branding options, size guidance and buyer FAQs.'
    elif locations_only:
        html = html.replace('Gable Top Pak: SEO content review', 'Gable Top Pak: location content review')
        scope = 'Ten static location pages plus city additions for Delhi, Kerala and Bengaluru/Karnataka. The three existing WordPress articles and their SEO fields are retained; their original article bodies are not included in this preview.'
    elif contract_only:
        html = html.replace('Gable Top Pak: SEO content review', 'Gable Top Pak: contract manufacturing content review')
        scope = 'Contract manufacturing: product brief, water types, carton bottle sizes, filling sites, production steps and buyer FAQs. Existing plant information is retained.'
    elif packaging_only:
        html = html.replace('Gable Top Pak: SEO content review', 'Gable Top Pak: packaging content review')
        scope = 'Water, dairy, edible oil, liquid soap and dry food packaging. Product-specific copy, existing specifications, carton bottle terminology for liquids, ordering guidance and buyer FAQs.'
    elif sustainability_only:
        html = html.replace('Gable Top Pak: SEO content review', 'Gable Top Pak: sustainability content review')
        scope = 'Sustainable water packaging: carton bottle materials, FSC-certified paperboard, local recycling and the confirmed Grow Billion Trees programme. Existing forest and calculator functionality retained.'
    elif enquiries_only:
        html = html.replace('Gable Top Pak: SEO content review', 'Gable Top Pak: FAQ, contact and quote content review')
        scope = 'FAQ, Contact and Get a Quote. Updated buyer answers and enquiry guidance; contact details, form fields and lead-flow scripts are unchanged. Forms are omitted from this reading view.'
    else:
        scope = 'WordPress city support text is updated separately in the theme source; existing article bodies are preserved.'
    html = html.replace('16 November 2026', '17 November 2026')
    html += f'<p>{len(pages)} pages. {scope}</p><nav>' + ''.join(nav) + '</nav>' + ''.join(sections) + '</main></html>'
    filename = 'location-content-review.html' if locations_only else ('white-label-content-review.html' if white_label_only else 'content-review.html')
    if contract_only: filename = 'contract-manufacturing-content-review.html'
    if packaging_only: filename = 'packaging-content-review.html'
    if sustainability_only: filename = 'sustainability-content-review.html'
    if enquiries_only: filename = 'enquiry-pages-content-review.html'
    out = ROOT / filename; out.write_text(html)
    print(f'Exported {len(pages)} pages to {out}')

if __name__ == '__main__': main()
