#!/usr/bin/env python3
"""Animation safety check. Run after `python3 build.py`, before every deploy.

The motion (GSAP, 3D carton, configurator, forms) attaches to data-* attributes.
This compares every built page against a baseline taken from the approved version:
a hook that disappears from a page = an effect that silently stops working there.

  python3 scripts/check_hooks.py            check site/ against the baseline
  python3 scripts/check_hooks.py --baseline  save the current site/ as the new baseline
"""
import json, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = os.path.join(ROOT, "site")
JS = [os.path.join(SITE, "assets", "js", f) for f in ("main.js", "stage.js")]
BASELINE = os.path.join(ROOT, "scripts", "hooks-baseline.json")

def js_hooks():
    names = set()
    for f in JS:
        names |= set(re.findall(r"data-([a-z][a-z0-9-]*)", open(f, encoding="utf8").read()))
    return names

def page_hooks(names):
    out = {}
    for dirpath, _, files in os.walk(SITE):
        if "assets" in dirpath.split(os.sep):
            continue
        for fn in files:
            if fn.endswith(".html"):
                p = os.path.join(dirpath, fn)
                html = open(p, encoding="utf8").read()
                found = sorted(n for n in names if re.search(r"\bdata-" + re.escape(n) + r"[\s=>]", html))
                out[os.path.relpath(p, SITE)] = found
    return out

def main():
    names = js_hooks()
    pages = page_hooks(names)
    if "--baseline" in sys.argv:
        json.dump(pages, open(BASELINE, "w"), indent=1, sort_keys=True)
        print(f"baseline saved: {len(pages)} pages, {len(names)} hooks known to the scripts")
        return
    if not os.path.exists(BASELINE):
        sys.exit("no baseline yet: run with --baseline on an approved build first")
    base = json.load(open(BASELINE))
    problems = []
    for page, hooks in base.items():
        now = set(pages.get(page, []))
        if page not in pages:
            problems.append(f"{page}: page missing from build")
            continue
        for h in hooks:
            if h not in now:
                problems.append(f"{page}: data-{h} is gone")
    if problems:
        print("ANIMATION CHECK FAILED")
        for p in problems: print("  " + p)
        sys.exit(1)
    print(f"animation check passed: {len(pages)} pages, every baseline hook present")

if __name__ == "__main__":
    main()
