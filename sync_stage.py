#!/usr/bin/env python3
"""Copies the built static site and the blog theme into stage/, the complete staging site.

stage/ = exactly what lives in public_html/new on Hostinger:
WordPress (core, plugins, themes, uploads) + the static pages + the gtp-blog theme.
Run by build.py. Never edit stage/index.html, stage/assets/ or stage/<page>/ by hand:
they come from site/. Never edit stage/wp-content/themes/gtp-blog/ by hand: it comes
from src/wordpress/gtp-blog/ via build_wp.py.
"""
import os, shutil

ROOT = os.path.dirname(os.path.abspath(__file__))
SITE, STAGE = os.path.join(ROOT, "site"), os.path.join(ROOT, "stage")
THEME = os.path.join(ROOT, "wordpress", "gtp-blog")


def main():
    if not os.path.isfile(os.path.join(STAGE, "wp-load.php")):
        raise SystemExit("stage/ is missing WordPress (wp-load.php). Check out the full repo first.")
    for name in os.listdir(SITE):
        src, dst = os.path.join(SITE, name), os.path.join(STAGE, name)
        if os.path.isdir(src):
            if os.path.isdir(dst):
                shutil.rmtree(dst)
            shutil.copytree(src, dst)
        else:
            shutil.copy2(src, dst)
    tdst = os.path.join(STAGE, "wp-content", "themes", "gtp-blog")
    if os.path.isdir(tdst):
        shutil.rmtree(tdst)
    shutil.copytree(THEME, tdst)
    print("synced site/ and the gtp-blog theme into stage/")


if __name__ == "__main__":
    main()
