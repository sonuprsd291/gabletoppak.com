"""Print flat panel art onto the blank gable top carton render, matching the site's mockup template."""
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
import sys, os

HERE = os.path.dirname(os.path.abspath(__file__))
BLANK = os.path.join(HERE, '../../site/assets/img/cartons/blank-gable-top-pak-logo-carton.webp')
X0, Y0 = 38, 42
C = dict(LT=(3, 264), MT=(235, 245), RT=(624, 257), LB=(3, 1453), MB=(235, 1491), RB=(624, 1465))
P = {k: (X0 + x, Y0 + y) for k, (x, y) in C.items()}


def coeffs(dst, src):
    """PIL perspective coeffs mapping output (dst quad) -> input (src quad)."""
    A, B = [], []
    for (x, y), (u, v) in zip(dst, src):
        A.append([x, y, 1, 0, 0, 0, -u * x, -u * y]); B.append(u)
        A.append([0, 0, 0, x, y, 1, -v * x, -v * y]); B.append(v)
    return np.linalg.solve(np.array(A, float), np.array(B, float)).tolist()


blank = Image.open(BLANK).convert('RGBA')
W, H = blank.size
rgb = np.asarray(blank).astype(float)
lum = (rgb[..., :3] @ [0.299, 0.587, 0.114])

# remove the printed logo from the front: per column, interpolate between clean rows above and below
y1, y2 = 770, 880
for x in range(300, 640):
    a, b = lum[y1, x], lum[y2, x]
    for y in range(y1, y2):
        t = (y - y1) / (y2 - y1); lum[y, x] = a * (1 - t) + b * t
lum = np.asarray(Image.fromarray(lum.clip(0, 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(1.2))).astype(float)

mask = lambda quad: np.asarray(_poly(quad)) > 0
def _poly(quad):
    m = Image.new('L', (W, H), 0); ImageDraw.Draw(m).polygon(quad, fill=255); return m

front_q = [P['MT'], P['RT'], P['RB'], P['MB']]
side_q = [P['LT'], P['MT'], P['MB'], P['LB']]
ref = np.percentile(lum[mask(front_q)], 96)  # brightest paper = full art colour


# Cap outline traced on the blank (26 Dec 2026: replaces a loose ellipse that left a white ring round the cap)
CAP = [(330, 235), (372, 190), (440, 166), (560, 160), (700, 178), (850, 232), (985, 302), (1090, 372), (1160, 450), (1197, 530),
       (1192, 600), (1140, 655), (1105, 835), (1108, 860), (1080, 905), (1055, 985), (985, 1025), (870, 1042), (740, 1032), (610, 1002),
       (460, 942), (330, 868), (235, 780), (188, 700), (183, 620), (215, 545), (236, 480), (262, 410), (300, 310)]
def _curve(pts, n=8):
    """Catmull-Rom through the traced points, so the cap has no corners."""
    out, N = [], len(pts)
    for i in range(N):
        a, b, c, d = (np.array(pts[(i + k) % N], float) for k in (-1, 0, 1, 2))
        for t in np.arange(n) / n:
            out.append(tuple(.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t ** 2 + (3 * b - a - 3 * c + d) * t ** 3)))
    return out


CAP = [(310 + x / 6, 80 + y / 6) for x, y in _curve(CAP)]


def _smooth(poly, blur):
    m = Image.new('L', (W * 4, H * 4), 0); ImageDraw.Draw(m).polygon([(x * 4, y * 4) for x, y in poly], fill=255)
    return np.asarray(m.resize((W, H), Image.LANCZOS).filter(ImageFilter.GaussianBlur(blur))).astype(float)[..., None] / 255


def build(name, roof_hex, out):
    """Ink covers the whole carton up to its own outline, so no blank paper shows at the edges."""
    front = Image.open(os.path.join(HERE, f'{name}-front.png')).convert('RGB')
    side = Image.open(os.path.join(HERE, f'{name}-side.png')).convert('RGB')
    pad = 60
    def warp(img, quad):
        a = np.pad(np.asarray(img), ((pad, pad), (pad, pad), (0, 0)), mode='edge')
        w, h = img.size
        src = [(pad, pad), (w + pad, pad), (w + pad, h + pad), (pad, h + pad)]
        # shrink first: straight sampling of a 780 px panel into ~390 px makes jagged type
        k = 2; s = Image.fromarray(a)
        big = s.transform((W * k, H * k), Image.PERSPECTIVE, coeffs([(x * k, y * k) for x, y in quad], src), Image.BICUBIC)
        return np.asarray(big.resize((W, H), Image.LANCZOS)).astype(float)
    f, sd = warp(front, front_q), warp(side, side_q)
    big = 2000
    seam = _smooth([(P['MT'][0], -big), (big, -big), (big, big), (P['MB'][0], big), P['MB'], P['MT']], 0.5)
    ink = sd * (1 - seam) + f * seam
    edge = [(-big, P['LT'][1]), P['LT'], P['MT'], P['RT'], (big, P['RT'][1]), (big, -big), (-big, -big)]
    roof = _smooth([(x, y + 1) for x, y in edge], 0.6)
    rc = np.array([int(roof_hex[i:i + 2], 16) for i in (1, 3, 5)], float)
    ink = ink * (1 - roof) + rc * roof
    shade = np.clip(lum / ref, 0, 1.08)[..., None]
    shade = np.where(roof > .5, shade, np.maximum(shade, .62))  # the thin dark outline of the blank must not eat the print
    res = ink * (0.18 + 0.82 * shade)
    hi = np.clip((lum - ref * 0.97) / (255 - ref * 0.97 + 1e-6), 0, 1)[..., None] * 0.18 * (1 - roof)
    res = res * (1 - hi) + 255 * hi
    cap = _smooth(CAP, 0.5)
    white = np.clip(rgb[..., :3] * 1.16, 0, 250)  # same white as the newer cartons
    res = res * (1 - cap) + white * cap
    im = Image.fromarray(np.dstack([res.clip(0, 255), rgb[..., 3]]).astype(np.uint8), 'RGBA')
    im.save(out + '.webp', 'WEBP', quality=88, method=6)
    im.resize((480, round(H * 480 / W)), Image.LANCZOS).save(out + '-m.webp', 'WEBP', quality=86, method=6)
    return im


# panel name -> (roof colour, output file name). The six -v2 cartons are client mockups and are not made here.
JOBS = {
    'mehendi': ('#2f5b1f', 'mehendi'), 'welcome': ('#1f2a44', 'welcome'), 'banquet': ('#0f4a3e', 'banquet'), 'spa': ('#5f8a74', 'spa'),
    'restaurant': ('#a33510', 'restaurant'), 'delivery': ('#1d1310', 'delivery'), 'chain': ('#c77a1a', 'chain'),
    'counter': ('#4a3020', 'counter'), 'takeaway': ('#4a3020', 'takeaway'), 'conference': ('#14275f', 'conference'), 'csr': ('#14275f', 'csr'),
    'fest': ('#1d1033', 'fest'), 'private': ('#0b5c72', 'private-label'), 'alkaline': ('#5a3fa0', 'alkaline'),
}

if __name__ == '__main__':
    os.makedirs(os.path.join(HERE, 'out'), exist_ok=True)
    for k, (c, n) in JOBS.items():
        build(k, c, os.path.join(HERE, 'out', n + '-water-carton'))
