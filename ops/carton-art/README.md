# Branded water carton art
Made-up example brands for the use-case pages (14 cartons), plus `relabel.py`, which corrects the print on finished pictures.

1. Copy the four font files from site/assets/fonts/ next to panels.html.
2. `node shoot.js` renders each front and side panel (780 x 2106) from panels.html.
3. `python3 compose.py` prints them onto `blank-gable-top-pak-logo-carton.webp` (template corners match the stage.js SKU table) and writes desktop + 480 px mobile WebP to out/.
4. Copy to site/assets/img/cartons/ and cartons/m/ as <name>-water-carton.webp.
