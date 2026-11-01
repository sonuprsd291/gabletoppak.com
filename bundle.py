#!/usr/bin/env python3
"""Packs the built site into one HTML file that opens with a double-click: `python3 build.py && python3 bundle.py`.

The live site needs a web server (absolute paths, ES modules). This file does not: every page, image, font and
script is embedded, and each page runs in a full-size iframe so all the scripts behave as they do on the real site.
For review only. Deploy site/, not this file.
"""
import base64, glob, json, mimetypes, os, re

ROOT = os.path.dirname(os.path.abspath(__file__))
SITE = os.path.join(ROOT, "site")
OUT = os.path.join(ROOT, "gable-top-pak-website-preview.html")
mimetypes.add_type("image/webp", ".webp")
mimetypes.add_type("font/woff2", ".woff2")


def read(rel):
    with open(os.path.join(SITE, rel), encoding="utf8") as f:
        return f.read()


def data_url(rel):
    with open(os.path.join(SITE, rel), "rb") as f:
        return f"data:{mimetypes.guess_type(rel)[0]};base64,{base64.b64encode(f.read()).decode()}"


def must_replace(text, old, new):
    if old not in text:
        raise SystemExit(f"bundle.py: expected to find {old!r}; the source changed")
    return text.replace(old, new)


def three_as_global():
    src = read("assets/vendor/three.module.min.js")
    i = src.rfind("export{")
    names = src[i + 7: src.index("}", i)].split(",")
    pairs = [(n.split(" as ")[1], n.split(" as ")[0]) if " as " in n else (n, n) for n in names]
    return "(function(){" + src[:i] + "window.THREE={" + ",".join(f"{k}:{v}" for k, v in pairs) + "};})();"


def stage_as_global():
    s = read("assets/js/stage.js")
    s = must_replace(s, "import * as THREE from '../vendor/three.module.min.js';", "const THREE = window.THREE;")
    s = must_replace(s, "const IMG = new URL('../img/cartons/', import.meta.url).href;", "const IMG = '/assets/img/cartons/';")
    s = must_replace(s, "loader.load(IMG + SKUS[k].file,", "loader.load(window.__A[IMG + SKUS[k].file],")
    s = must_replace(s, "location.search", "window.__GTP_SEARCH")
    s = must_replace(s, "export function boot()", "window.__gtpStage = { boot }; function boot()")
    return "(function(){" + s + "})();"


def main_js():
    s = read("assets/js/main.js")
    s = must_replace(s, "import('./stage.js')", "Promise.resolve(window.__gtpStage)")
    s = must_replace(s, "location.search", "window.__GTP_SEARCH")
    return must_replace(s, "location.pathname", "window.__GTP_PATH")


fonts = re.sub(r"url\(\.\./fonts/([^)]+)\)", lambda m: f"url({data_url('assets/fonts/' + m.group(1))})", read("assets/css/fonts.css"))
LIBS = {
    "css": fonts + read("assets/css/site.css"),
    "gsap": read("assets/vendor/gsap.min.js"),
    "st": read("assets/vendor/ScrollTrigger.min.js"),
    "lenis": read("assets/vendor/lenis.min.js"),
    "three": three_as_global(),
    "stage": stage_as_global(),
    "config": read("assets/js/config.js"),
    "main": main_js(),
}
LIBS = {k: v.replace("</script", "<\\/script") for k, v in LIBS.items()}

# Runs first in every page: routes links through the outer file, because a page in an iframe has no real URL.
ROUTER = """window.__GTP_SEARCH=@@SEARCH@@;window.__GTP_PATH=@@PATH@@;
addEventListener('click',function(e){
var a=e.target.closest&&e.target.closest('a[href]');if(!a)return;var h=a.getAttribute('href');
var stop=function(){e.preventDefault();e.stopImmediatePropagation()};
if(h.charAt(0)==='#'){stop();var t=h.length>1&&document.querySelector(h);if(t){window.GTP&&GTP.scrollTo?GTP.scrollTo(t.getBoundingClientRect().top+scrollY):t.scrollIntoView()}return}
if(/^https?:/.test(h)){stop();window.open(h,'_blank','noopener');return}
if(h.charAt(0)==='/'){stop();var go=function(){parent.postMessage({gtpGo:h},'*')};var w=document.querySelector('.wipe');
if(window.gsap&&w&&document.documentElement.classList.contains('motion')){gsap.fromTo(w,{yPercent:100},{yPercent:0,duration:.5,ease:'expo.inOut',onComplete:go})}else{go()}}
},true);"""


def pack_page(html, slug):
    html = re.sub(r'<link rel="(preload|icon|apple-touch-icon)"[^>]*>\n?', "", html)
    html = must_replace(html, '<link rel="stylesheet" href="/assets/css/fonts.css">\n', "")
    html = must_replace(html, '<link rel="stylesheet" href="/assets/css/site.css">', "<style>@@LIB:css@@</style>")
    html = re.sub(r'<script type="application/ld\+json">.*?</script>', "", html, flags=re.S)
    html = html.replace("location.search", "window.__GTP_SEARCH")
    html = html.replace("<head>", "<head>\n<script>" + ROUTER.replace("@@PATH@@", json.dumps(slug)) + "</script>", 1)
    three = ""
    if "data-stage=" in html or "data-configurator" in html:
        three = "<script>@@CARTONS@@</script><script>@@LIB:three@@</script><script>@@LIB:stage@@</script>\n"
    for src, lib in (("vendor/gsap.min.js", "gsap"), ("vendor/ScrollTrigger.min.js", "st"), ("vendor/lenis.min.js", "lenis"), ("js/config.js", "config"), ("js/main.js", "main")):
        html = must_replace(html, f'<script src="/assets/{src}" defer></script>', (three if lib == "config" else "") + f"<script>@@LIB:{lib}@@</script>")
    return html


pages = {}
for f in glob.glob(os.path.join(SITE, "**", "index.html"), recursive=True) + [os.path.join(SITE, "404.html")]:
    rel = os.path.relpath(f, SITE)
    slug = "/404.html" if rel == "404.html" else "/" + rel.replace("index.html", "")
    with open(f, encoding="utf8") as fh:
        pages[slug] = pack_page(fh.read(), slug)

paths = set()
for html in pages.values():
    paths.update(re.findall(r'"(/assets/img/[^"]+)"', html))
paths.update("/assets/img/cartons/" + m for m in re.findall(r"file: '([^']+)'", read("assets/js/stage.js")))
assets = {p: data_url(p.lstrip("/")) for p in sorted(paths)}


def embed(obj):
    return json.dumps(obj, separators=(",", ":")).replace("</", "<\\/").replace("<!--", "<\\u0021--")


SHELL = """var read=function(id){return JSON.parse(document.getElementById(id).textContent)};
var P=read('gtp-pages'),A=read('gtp-assets'),L=read('gtp-libs'),frame=document.getElementById('site'),cartons={};
Object.keys(A).forEach(function(k){if(k.indexOf('/assets/img/cartons/')===0)cartons[k]=A[k]});
L.CARTONS='window.__A='+JSON.stringify(cartons)+';';
function show(){
  var path=decodeURI(location.hash.slice(1))||'/',q=path.indexOf('?'),slug=q<0?path:path.slice(0,q),search=q<0?'':path.slice(q);
  var page=Object.prototype.hasOwnProperty.call(P,slug)?P[slug]:P['/404.html'];
  frame.srcdoc=page.replace(/"(\\/assets\\/img\\/[^"]+)"/g,function(m,p){return A[p]?'"'+A[p]+'"':m})
    .replace('@@SEARCH@@',function(){return JSON.stringify(search)})
    .replace(/@@LIB:(\\w+)@@/g,function(m,k){return L[k]})
    .replace('@@CARTONS@@',function(){return L.CARTONS});
}
addEventListener('message',function(e){if(e.source===frame.contentWindow&&e.data&&e.data.gtpGo){var n='#'+e.data.gtpGo;if(location.hash===n||(n==='#/'&&!location.hash))show();else location.hash=n}});
addEventListener('hashchange',show);
frame.addEventListener('load',function(){try{document.title=frame.contentDocument.title;frame.contentWindow.focus()}catch(e){}});
show();"""

out = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<meta name="robots" content="noindex">
<title>Gable Top Pak website preview</title>
<style>html,body{{margin:0;height:100%;background:#0b0d0c}}iframe{{position:fixed;inset:0;width:100%;height:100%;border:0}}</style>
</head>
<body>
<iframe id="site" title="Gable Top Pak website"></iframe>
<script type="application/json" id="gtp-pages">{embed(pages)}</script>
<script type="application/json" id="gtp-assets">{embed(assets)}</script>
<script type="application/json" id="gtp-libs">{embed(LIBS)}</script>
<script>{SHELL}</script>
</body>
</html>
"""
with open(OUT, "w", encoding="utf8") as f:
    f.write(out)
print(f"{os.path.basename(OUT)}: {len(pages)} pages, {len(assets)} images, {os.path.getsize(OUT) / 1048576:.1f} MB")
