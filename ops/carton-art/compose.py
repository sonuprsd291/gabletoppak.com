"""Print flat panel art onto the blank gable top carton render, matching the site's mockup template."""
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
import sys, os

HERE = os.path.dirname(os.path.abspath(__file__))
BLANK = '/home/claude/gabletoppak/site/assets/img/cartons/blank-gable-top-pak-logo-carton.webp'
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


def build(name, roof_hex, out, cap=True):
    front = Image.open(os.path.join(HERE, f'{name}-front.png')).convert('RGB')
    side = Image.open(os.path.join(HERE, f'{name}-side.png')).convert('RGB')
    canvas = np.zeros((H, W, 3))
    for img, quad in ((front, front_q), (side, side_q)):
        w, h = img.size
        warped = img.transform((W, H), Image.PERSPECTIVE, coeffs(quad, [(0, 0), (w, 0), (w, h), (0, h)]), Image.BICUBIC)
        m = np.asarray(_poly(quad).filter(ImageFilter.GaussianBlur(0.6))).astype(float)[..., None] / 255
        canvas = canvas * (1 - m) + np.asarray(warped).astype(float) * m
    body = mask(front_q) | mask(side_q)
    # roof: everything above the body edges, minus the cap
    roof = np.zeros((H, W), bool)
    yy, xx = np.mgrid[0:H, 0:W]
    edge = np.interp(xx, [P['LT'][0], P['MT'][0], P['RT'][0]], [P['LT'][1], P['MT'][1], P['RT'][1]])
    roof = (yy < edge + 2) & (rgb[..., 3] > 0)
    capm = ((xx - 424) / 98) ** 2 + ((yy - 178) / 86) ** 2 < 1
    L = lum.copy()
    if cap:
        roof &= ~capm
    else:
        # no cap (dry goods): paint the roof slope through, interpolating its shading across each row
        for y in range(H):
            row = np.where(capm[y])[0]
            if row.size:
                a, b = row[0] - 3, row[-1] + 3
                L[y, a:b + 1] = np.linspace(L[y, a], L[y, b], b - a + 1)
        L = np.asarray(Image.fromarray(L.clip(0, 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(2))).astype(float) * capm + L * ~capm
    rc = np.array([int(roof_hex[i:i + 2], 16) for i in (1, 3, 5)], float)
    canvas[roof] = rc
    shade = np.clip(L / ref, 0, 1.08)[..., None]
    # light multiply: keep art colour, carry the render's shading and edge highlights
    out_rgb = canvas * (0.18 + 0.82 * shade)
    keep = ~(body | roof)
    out_rgb[keep] = rgb[keep][:, :3]
    # subtle specular from the original render on the body (highlights only)
    hi = np.clip((L - ref * 0.97) / (255 - ref * 0.97 + 1e-6), 0, 1)[..., None] * 0.25
    out_rgb = out_rgb * (1 - hi) + 255 * hi
    res = np.dstack([out_rgb.clip(0, 255), rgb[..., 3]]).astype(np.uint8)
    im = Image.fromarray(res, 'RGBA')
    im.save(out + '.webp', 'WEBP', quality=88, method=6)
    m = im.resize((480, round(H * 480 / W)), Image.LANCZOS)
    m.save(out + '-m.webp', 'WEBP', quality=86, method=6)
    return im


if __name__ == '__main__':
    os.makedirs(os.path.join(HERE, 'out'), exist_ok=True)
    jobs = dict(wedding='#7a1f3d', hotel='#0f4a3e', restaurant='#a33510', cafe='#4a3020', corporate='#14275f', private='#0b5c72')
    sheet = Image.new('RGBA', (360 * len(jobs), 800), (110, 110, 110, 255))
    for i, (k, c) in enumerate(jobs.items()):
        im = build(k, c, os.path.join(HERE, 'out', k))
        t = im.resize((352, 790)); sheet.alpha_composite(t, (i * 360, 5))
    sheet.convert('RGB').save(os.path.join(HERE, 'out', 'sheet.jpg'), quality=90)
    print(W, H, ref)
