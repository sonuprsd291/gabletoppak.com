"""One-off print corrections on finished carton images (26 Dec 2026): claims, water type and net weight.

Each edit fades the old lettering into the paper around it, then prints new lettering in the same place, slope and colour.
Run once from the repo root; it reads the originals from git (ORIG) so it can be repeated safely.
"""
import io, subprocess
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
from fontTools.ttLib import TTFont
from fontTools.varLib import instancer

ORIG = 'daa9dd4d'
CART = 'site/assets/img/cartons/'


def original(path):
    return Image.open(io.BytesIO(subprocess.run(['git', 'show', f'{ORIG}:{path}'], capture_output=True, check=True).stdout))


def archivo(wdth, wght):
    f = TTFont('site/assets/fonts/Archivo-100-900.woff2'); f.flavor = None
    axes = {a.axisTag for a in f['fvar'].axes}
    f = instancer.instantiateVariableFont(f, {k: v for k, v in dict(wdth=wdth, wght=wght).items() if k in axes})
    b = io.BytesIO(); f.save(b); return b.getvalue()


def dmmono():
    f = TTFont('site/assets/fonts/DMMono-500.woff2'); f.flavor = None
    b = io.BytesIO(); f.save(b); return b.getvalue()


def heal(a, box, thr, grow=2, rounds=600, floor=None):
    """Fill lettering inside box from the paper around it (diffusion)."""
    x0, y0, x1, y1 = box
    r = a[y0:y1, x0:x1, :3].copy()
    med = np.asarray(Image.fromarray(r.astype(np.uint8)).filter(ImageFilter.MedianFilter(21))).astype(float)
    m = np.abs(r - med).max(2) > thr
    m = np.asarray(Image.fromarray((m * 255).astype(np.uint8)).filter(ImageFilter.MaxFilter(2 * grow + 1))) > 0
    if floor:  # (x, y), (x, y): leave everything below this line alone
        yy, xx = np.mgrid[y0:y1, x0:x1]
        (ax, ay), (bx, by) = floor
        m &= yy < ay + (xx - ax) * (by - ay) / (bx - ax)
    m[:2] = m[-2:] = False; m[:, :2] = m[:, -2:] = False
    r[m] = med[m]
    for _ in range(rounds):
        n = (np.roll(r, 1, 0) + np.roll(r, -1, 0) + np.roll(r, 1, 1) + np.roll(r, -1, 1)) / 4
        r[m] = n[m]
    a[y0:y1, x0:x1, :3] = r


def coeffs(dst, src):
    A, B = [], []
    for (x, y), (u, v) in zip(dst, src):
        A.append([x, y, 1, 0, 0, 0, -u * x, -u * y]); B.append(u)
        A.append([0, 0, 0, x, y, 1, -v * x, -v * y]); B.append(v)
    return np.linalg.solve(np.array(A, float), np.array(B, float)).tolist()


def put(a, text, font, quad, colour, blur=.35, width=None):
    """Print text so its capital-letter box fills quad (TL, TR, BR, BL)."""
    f = ImageFont.truetype(io.BytesIO(font), 200)
    l, t, r, b = f.getbbox(text)
    ct, cb = f.getbbox('H')[1], f.getbbox('H')[3]
    im = Image.new('L', (r - l + 40, b - t + 160), 0)
    ImageDraw.Draw(im).text((20 - l, 60 - ct), text, font=f, fill=255)
    src = [(20, 60), (20 + r - l, 60), (20 + r - l, 60 + cb - ct), (20, 60 + cb - ct)]
    H, W = a.shape[:2]; k = 4
    xs = [q[0] for q in quad]; ys = [q[1] for q in quad]
    ox, oy = int(min(xs)) - 8, int(min(ys)) - 8; w, h = int(max(xs)) - ox + 10, int(max(ys)) - oy + 16
    m = im.transform((w * k, h * k), Image.PERSPECTIVE, coeffs([((x - ox) * k, (y - oy) * k) for x, y in quad], src), Image.BICUBIC)
    m = np.asarray(m.resize((w, h), Image.LANCZOS).filter(ImageFilter.GaussianBlur(blur))).astype(float)[..., None] / 255
    reg = a[oy:oy + h, ox:ox + w, :3]
    a[oy:oy + h, ox:ox + w, :3] = reg * (1 - m) + np.array(colour, float) * m


def quad(cx, y, w, h, slope):
    """Cap box centred on cx, top edge at y (at cx), width w, height h, rising by slope px per px to the right."""
    d = slope * w / 2
    return [(cx - w / 2, y - d), (cx + w / 2, y + d), (cx + w / 2, y + h + d), (cx - w / 2, y + h - d)]


def save(a, path, mode, mobile=True):
    im = Image.fromarray(a.clip(0, 255).astype(np.uint8), mode)
    if path.endswith('.jpg'):
        im.save(path, quality=88, optimize=True, progressive=True); return
    im.save(path, 'WEBP', quality=90, method=6)
    if mobile:
        im.resize((480, round(im.height * 480 / im.width)), Image.LANCZOS).save(path.replace('cartons/', 'cartons/m/'), 'WEBP', quality=86, method=6)


if __name__ == '__main__':
    cond, mono, plain = archivo(74, 580), dmmono(), archivo(100, 470)
    S = 480 / 130
    # "Zero plastic" -> "Paper carton": the carton has a polyethylene lining and a plastic cap
    for name, (ox, oy), (cx1, y1, w1, h1, s1), (cx2, y2, w2, h2, s2), col, heals in [
        ('hotel', (40, 730), (226, 418, 186, 71, .08), (229, 541, 226, 71, .08), (62, 18, 84), (55, 828, 150, 905)),
        ('corporate', (30, 670), (244, 370, 166, 66, .02), (245, 477, 196, 66, .035), (250, 251, 253), (60, 763, 136, 823)),
        ('run', (30, 680), (241, 407, 196, 82, .03), (243, 540, 230, 80, .05), (252, 252, 254), (58, 783, 136, 854)),
    ]:
        p = f'{CART}{name}-water-carton-v2.webp'
        a = np.asarray(original(p).convert('RGBA')).astype(float).copy()
        heal(a, heals, 14)
        put(a, 'PAPER', cond, quad(ox + cx1 / S, oy + y1 / S, w1 / S, h1 / S, s1), col)
        put(a, 'CARTON', cond, quad(ox + cx2 / S, oy + y2 / S, w2 / S, h2 / S, s2), col)
        save(a, p, 'RGBA')

    # Hand wash: no germ-kill percentage without a test report
    p = CART + 'frosh-liquid-soap-carton-v2.webp'
    a = np.asarray(original(p).convert('RGBA')).astype(float).copy()
    heal(a, (360, 1262, 442, 1342), 14)
    for t, y, w in (('Everyday', 1272, 68), ('Hand', 1295.5, 41), ('Care', 1318.5, 35)):
        put(a, t, plain, quad(401, y, w, 14, -.02), (44, 24, 72))
    save(a, p, 'RGBA')

    # Contract manufacturing, alkaline card
    p = CART + 'cm-alkaline-water-carton.webp'
    a = np.asarray(original(p).convert('RGBA')).astype(float).copy()
    for box, line, q in (((172, 698, 317, 731), ((154, 719), (338, 741)), [(177, 703), (290, 713.2), (290, 720.7), (177, 709.5)]), ((348, 690, 432, 725), ((338, 740), (442, 705)), [(352, 717), (412, 700.4), (412, 706.6), (352, 723.3)])):
        heal(a, box, 16, 2, floor=line)
        put(a, 'ALKALINE WATER · 500 ML', mono, q, (110, 200, 225), .3)
    save(a, p, 'RGBA', False)

    # Dry tea is sold by weight
    p = 'site/assets/img/other/tea-carton-v2.jpg'
    a = np.asarray(original(p).convert('RGB')).astype(float).copy()
    heal(a, (378, 930, 474, 956), 25)
    lato = open('/usr/share/fonts/truetype/crosextra/Carlito-Regular.ttf', 'rb').read()
    put(a, 'Net Wt. 250 g', lato, quad(427, 936, 96, 12.4, -.03), (250, 240, 235))
    save(a, p, 'RGB')

    # Café: the black strip belongs to the roof, which is plain in 3D, so the 3D print leaves it out
    a = np.asarray(original(CART + 'cafe-water-carton-v2.webp').convert('RGBA')).astype(float).copy()
    r = a[280:356, 196:313, :3]
    t = (np.arange(r.shape[1]) / (r.shape[1] - 1))[None, :, None]
    left, right = a[280:356, 188:195, :3].mean(1, keepdims=True), a[280:356, 314:321, :3].mean(1, keepdims=True)
    a[280:356, 196:313, :3] = left * (1 - t) + right * t
    save(a, CART + "cafe-water-carton-3d.webp", "RGBA", False)

    # Home hero still: the same three cartons stand in the group picture, so carry the new side panels across
    import sys; sys.stdout.reconfigure(line_buffering=True)
    G = CART + 'carton-water-range-group.webp'
    g0 = np.asarray(original(G).convert('RGBA')).astype(float); g = g0.copy()
    for name, box, (gx, gy), scales in [('hotel', (50, 730, 160, 1050), (665, 390), np.arange(.44, .53, .0025)),
                                        ('corporate', (35, 660, 150, 1010), (62, 415), np.arange(.38, .47, .0025)),
                                        ('run', (40, 660, 150, 1010), (1290, 420), np.arange(.38, .47, .0025))]:
        p = f'{CART}{name}-water-carton-v2.webp'
        old, new = original(p).convert('RGB'), Image.open(p).convert('RGB')
        best = None
        for s in scales:
            w, h = round(old.width * s), round(old.height * s)
            t = np.asarray(old.resize((w, h), Image.LANCZOS)).astype(float)[round(box[1] * s):round(box[3] * s), round(box[0] * s):round(box[2] * s)]
            for y in range(gy - 60, gy + 61, 1):
                for x in range(gx - 25, gx + 26, 1):
                    e = np.abs(g0[y:y + t.shape[0]:5, x:x + t.shape[1]:4, :3] - t[::5, ::4]).mean()
                    if best is None or e < best[0]: best = (e, s, x, y, w, h)
        e, s, x, y, w, h = best; print(name, best)
        T = lambda im: np.asarray(im.resize((w, h), Image.LANCZOS)).astype(float)[round(box[1] * s):round(box[3] * s), round(box[0] * s):round(box[2] * s)]
        o, n = T(old), T(new)
        m = (np.abs(n - o).max(2) > 3).astype(np.uint8) * 255
        m = np.asarray(Image.fromarray(m).filter(ImageFilter.MaxFilter(5)).filter(ImageFilter.GaussianBlur(1))).astype(float)[..., None] / 255
        reg = g[y:y + n.shape[0], x:x + n.shape[1], :3]
        g[y:y + n.shape[0], x:x + n.shape[1], :3] = reg * (1 - m) + n * m
    im = Image.fromarray(g.clip(0, 255).astype(np.uint8), 'RGBA')
    im.save(G, 'WEBP', quality=88, method=6)
    for w in (1200, 800):
        im.resize((w, round(im.height * w / im.width)), Image.LANCZOS).save(G.replace('.webp', f'-{w}.webp'), 'WEBP', quality=86, method=6)

    # alKind naturally alkaline: cut the carton out of its white box
    p = CART + 'alkind-naturally-alkaline-water-carton.webp'
    im = original(p).convert('RGB'); k = 8
    m = Image.new('L', (im.width * k, im.height * k), 0); d = ImageDraw.Draw(m)
    box = (2.2 * k, 2.4 * k, 324.6 * k, 914.4 * k)
    d.rounded_rectangle((box[0], box[1], box[2], 300 * k), 28 * k, fill=255)
    d.rounded_rectangle((box[0], 200 * k, box[2], box[3]), 5 * k, fill=255)
    a = np.dstack([np.asarray(im), np.asarray(m.resize(im.size, Image.LANCZOS))]).astype(float)
    save(a, p, 'RGBA')
