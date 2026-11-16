#!/usr/bin/env python3
"""On-page SEO audit of the built static site (site/). Run after build.py.

Checks each page against its target keyword in scripts/keyword-map.json:
title, meta description, H1, H2s, first paragraph, slug, image alt text, internal links,
canonical, Open Graph, JSON-LD types. Prints one block per page and a summary of failures.
Usage: python3 scripts/seo_audit.py [--brief]
"""
import json, os, re, sys, html
from html.parser import HTMLParser

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = os.path.join(ROOT, "site")
KMAP = json.load(open(os.path.join(ROOT, "scripts", "keyword-map.json"), encoding="utf8"))


class P(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.title = ""; self.desc = ""; self.canon = ""; self.og = {}; self.h = []; self.imgs = []
        self.links = []; self.ld = []; self.text = []; self._tag = None; self._buf = ""; self._skip = 0
        self._a = None; self._atext = ""

    def handle_starttag(self, t, a):
        a = dict(a)
        if t in ("script", "style", "noscript", "svg"):
            self._skip += 1
            if t == "script" and a.get("type") == "application/ld+json":
                self._tag = "ld"; self._buf = ""
            return
        if t == "meta":
            if a.get("name") == "description": self.desc = a.get("content", "")
            if (a.get("property") or "").startswith("og:"): self.og[a["property"]] = a.get("content", "")
        if t == "link" and a.get("rel") == "canonical": self.canon = a.get("href", "")
        if t == "title" and not self.title: self._tag = "title"; self._buf = ""
        if t in ("h1", "h2", "h3"): self._tag = t; self._buf = ""
        if t == "img": self.imgs.append((a.get("src", ""), a.get("alt")))
        if t == "a" and a.get("href"): self._a = a["href"]; self._atext = a.get("aria-label", "")

    def handle_endtag(self, t):
        if t in ("script", "style", "noscript", "svg"):
            if self._tag == "ld" and t == "script":
                self.ld.append(self._buf); self._tag = None
            self._skip = max(0, self._skip - 1); return
        if t == "title" and self._tag == "title": self.title = self._buf.strip(); self._tag = None
        if t in ("h1", "h2", "h3") and self._tag == t:
            self.h.append((t, re.sub(r"\s+", " ", self._buf).strip())); self._tag = None
        if t == "a" and self._a is not None:
            self.links.append((self._a, re.sub(r"\s+", " ", self._atext).strip())); self._a = None

    def handle_data(self, d):
        if self._tag == "ld": self._buf += d; return
        if self._skip: return
        if self._tag in ("title", "h1", "h2", "h3"): self._buf += d
        if self._a is not None: self._atext += d
        if d.strip(): self.text.append(d.strip())


def norm(s):
    return re.sub(r"[^a-z0-9 ]+", " ", s.lower().replace("&", " and "))


def has(hay, kw):
    """Keyword present in order, allowing small words between (e.g. 'water bottles for hotels')."""
    words = [w for w in norm(kw).split() if w not in ("for", "in", "the", "a", "of", "and", "with")]
    stem = lambda w: w[:-1] if w.endswith("s") and len(w) > 3 else w
    h = " " + " ".join(stem(w) for w in norm(hay).split()) + " "
    return all((" " + stem(w)) in h for w in words)


def ld_types(blobs):
    out = set()
    for b in blobs:
        out.update(re.findall(r'"@type"\s*:\s*"([A-Za-z]+)"', b))
    return out


def audit(slug, info):
    path = os.path.join(SITE, slug.strip("/"), "index.html") if slug != "/" else os.path.join(SITE, "index.html")
    p = P(); p.feed(open(path, encoding="utf8").read())
    kw = info["primary"]; sec = info.get("secondary", [])
    h1 = [t for tag, t in p.h if tag == "h1"]; h2 = [t for tag, t in p.h if tag == "h2"]
    body = " ".join(p.text)
    first = " ".join(body.split()[:160])
    words = len(body.split())
    internal = [(u, t) for u, t in p.links if u.startswith("/") and not u.startswith("//")]
    targets = {u.split("#")[0].split("?")[0] for u, _ in internal}
    issues = []
    if not (30 <= len(p.title) <= info.get("max_title", 62)): issues.append(f"title length {len(p.title)}")
    if not has(p.title, kw): issues.append("primary not in title")
    if not (110 <= len(p.desc) <= 160): issues.append(f"desc length {len(p.desc)}")
    if not has(p.desc, kw): issues.append("primary not in desc")
    if len(h1) != 1: issues.append(f"{len(h1)} H1")
    elif not has(h1[0], info.get("h1kw", kw)): issues.append("primary not in H1")
    if not has(first, kw): issues.append("primary not in first 160 words")
    if sec and not any(has(" ".join(h2), s) or has(body, s) for s in sec): issues.append("no secondary keyword in body")
    if sec and not any(has(" ".join(h2), s) for s in sec + [kw]): issues.append("no keyword in any H2")
    missing_alt = [s for s, a in p.imgs if a is None]
    if missing_alt: issues.append(f"{len(missing_alt)} img without alt")
    for need in info.get("links_to", []):
        if need not in targets: issues.append(f"no link to {need}")
    for need, words_any in info.get("anchor", {}).items():
        if not any(u.split("#")[0] == need and any(w in t.lower() for w in words_any) for u, t in internal):
            issues.append(f"link to {need} lacks anchor {'/'.join(words_any)}")
    want_canon = "https://gabletoppak.com" + slug
    if p.canon != want_canon: issues.append(f"canonical {p.canon or 'missing'}")
    for k in ("og:title", "og:description", "og:image", "og:url"):
        if not p.og.get(k): issues.append(f"missing {k}")
    types = ld_types(p.ld)
    for t in info.get("schema", []):
        if t not in types: issues.append(f"schema {t} missing")
    if words < info.get("min_words", 300): issues.append(f"thin: {words} words")
    return dict(slug=slug, kw=kw, title=p.title, desc=p.desc, h1=h1, h2=h2, words=words, issues=issues,
                types=sorted(types), links=len(targets))


def main():
    brief = "--brief" in sys.argv
    total = 0
    for slug, info in KMAP.items():
        if slug.startswith("_"): continue
        r = audit(slug, info)
        total += len(r["issues"])
        print(f"\n{slug}  [{r['kw']}]  {r['words']}w  {r['links']} internal targets")
        if not brief:
            print(f"  T({len(r['title'])}): {r['title']}")
            print(f"  D({len(r['desc'])}): {r['desc']}")
            print(f"  H1: {r['h1']}")
            print(f"  H2: {r['h2'][:12]}")
        for i in r["issues"]: print("  ! " + i)
    # one primary keyword per page
    seen = {}
    for slug, info in KMAP.items():
        if slug.startswith("_"): continue
        k = norm(info["primary"])
        if k in seen: print(f"\n! cannibalisation: {slug} and {seen[k]} both target '{info['primary']}'"); total += 1
        seen[k] = slug
    print(f"\n{total} issues")
    return 1 if total else 0


if __name__ == "__main__":
    sys.exit(main())
