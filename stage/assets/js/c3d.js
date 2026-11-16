// Procedural gable-top carton (used by bloom.js). Ported from the client's preview build, 16 Nov 2026.
// Procedural gable-top carton mockups. No photographs: every print in DESIGNS is painted
// onto a canvas at runtime, then wrapped onto a real carton mesh (body, gable roof, fin, cap).
// The same module renders the live home page scene and bakes the static fallback images.
import * as THREE from '../vendor/three.module.min.js';

/* ---------- Carton proportions (base width = 1) ---------- */
const SIZE = {
  250: { body: 1.42, scale: 1, label: '250 ml' },
  330: { body: 1.78, scale: 1, label: '330 ml' },
  500: { body: 2.5, scale: 1, label: '500 ml' },
  750: { body: 3.22, scale: 1, label: '750 ml' },
  1000: { body: 2.62, scale: 1.2, label: '1 litre' },
};
const ROOF = 0.4, FIN = 0.17, PX = 512, H = 0.5;
const SLOPE = Math.hypot(ROOF, H);
const SLOPE_PX = Math.round(SLOPE * PX), FIN_PX = Math.round(FIN * PX);

/* ---------- Small helpers ---------- */
const clamp = (v, a = 0, b = 1) => Math.min(b, Math.max(a, v));
const sstep = (a, b, v) => { const t = clamp((v - a) / (b - a)); return t * t * (3 - 2 * t); };
const lerp = (a, b, t) => a + (b - a) * t;
function rng(seed) { let s = seed >>> 0; return () => ((s = (s * 1664525 + 1013904223) >>> 0) / 4294967296); }
function canvas(w, h) { const c = document.createElement('canvas'); c.width = w; c.height = h; return c; }

function T(x, str, X, Y, o = {}) {
  const { size = 40, weight = 800, family = 'Archivo', style = 'normal', color = '#000', align = 'center', base = 'alphabetic', stretch = 'normal', track = 0, maxW = 0, alpha = 1 } = o;
  x.save();
  x.globalAlpha = alpha;
  let s = size;
  const set = () => { x.font = `${style} ${weight} ${s}px "${family}", Arial, sans-serif`; try { x.fontStretch = stretch; } catch (e) {} try { x.letterSpacing = track + 'px'; } catch (e) {} };
  set();
  if (maxW) while (x.measureText(str).width > maxW && s > 6) { s *= 0.94; set(); }
  x.fillStyle = color; x.textAlign = align; x.textBaseline = base;
  x.fillText(str, X, Y);
  x.restore();
  return s;
}
function rule(x, x0, y, x1, color, w = 2) { x.save(); x.strokeStyle = color; x.lineWidth = w; x.beginPath(); x.moveTo(x0, y); x.lineTo(x1, y); x.stroke(); x.restore(); }
function qr(x, cx, cy, size, seed, fg, bg) {
  const n = 25, c = size / n, r = rng(seed);
  x.save(); x.fillStyle = bg; x.fillRect(cx - size / 2 - c * 2, cy - size / 2 - c * 2, size + c * 4, size + c * 4);
  x.fillStyle = fg;
  const finder = (i, j) => { x.fillRect(cx - size / 2 + i * c, cy - size / 2 + j * c, c * 7, c * 7); x.fillStyle = bg; x.fillRect(cx - size / 2 + (i + 1) * c, cy - size / 2 + (j + 1) * c, c * 5, c * 5); x.fillStyle = fg; x.fillRect(cx - size / 2 + (i + 2) * c, cy - size / 2 + (j + 2) * c, c * 3, c * 3); };
  for (let j = 0; j < n; j++) for (let i = 0; i < n; i++) {
    const inF = (i < 8 && j < 8) || (i > n - 9 && j < 8) || (i < 8 && j > n - 9);
    if (!inF && r() > 0.52) x.fillRect(cx - size / 2 + i * c, cy - size / 2 + j * c, c + 0.5, c + 0.5);
  }
  finder(0, 0); finder(n - 7, 0); finder(0, n - 7);
  x.restore();
}
function grain(x, W, Hh, amt, seed = 7, dark = '60,40,20', light = '255,245,225') {
  const r = rng(seed);
  for (let i = 0; i < W * Hh * amt; i++) {
    x.fillStyle = `rgba(${r() > 0.5 ? dark : light},${r() * 0.12})`;
    x.fillRect(r() * W, r() * Hh, 1 + r() * 2, 1 + r() * 2);
  }
}
function leaf(x, len, wid, color) {
  x.fillStyle = color; x.beginPath(); x.moveTo(0, 0);
  x.quadraticCurveTo(wid, -len * 0.45, 0, -len); x.quadraticCurveTo(-wid, -len * 0.45, 0, 0); x.fill();
}
function wreath(x, cx, cy, r, color, n = 22) {
  x.save(); x.translate(cx, cy);
  for (const side of [-1, 1]) for (let i = 0; i < n; i++) {
    const a = Math.PI / 2 + side * (0.25 + (i / n) * 2.4);
    x.save(); x.translate(Math.cos(a) * r, Math.sin(a) * r); x.rotate(a + side * 1.15 + Math.PI / 2); leaf(x, r * 0.2, r * 0.07, color); x.restore();
  }
  x.restore();
}
function mountains(x, W, y, amp, color, seed, step = 18) {
  const r = rng(seed); x.fillStyle = color; x.beginPath(); x.moveTo(0, y + amp);
  let h = y;
  for (let X = 0; X <= W + step; X += step) { h += (r() - 0.5) * amp * 0.5; h = Math.min(y + amp * 0.6, Math.max(y - amp * 0.7, h)); x.lineTo(X, h); }
  x.lineTo(W, 99999); x.lineTo(0, 99999); x.fill();
}
function edgeShade(x, W, Hh) { // soft crease shading at the panel edges, sells the fold
  const g = x.createLinearGradient(0, 0, W, 0);
  g.addColorStop(0, 'rgba(0,0,0,.10)'); g.addColorStop(0.04, 'rgba(0,0,0,0)'); g.addColorStop(0.96, 'rgba(0,0,0,0)'); g.addColorStop(1, 'rgba(0,0,0,.08)');
  x.fillStyle = g; x.fillRect(0, 0, W, Hh);
}

/* ---------- Designs: all invented sample brands, one per buyer type ---------- */
// paint(x, face, W, H, ml): face 0 front, 1 right, 2 back, 3 left. W = 512.
const DESIGNS = {
  ember: {
    name: 'Ember & Salt', kind: 'Restaurant water', size: 750, roof: '#1c1a19', ear: '#121110', fin: 'WATER', finInk: '#d08348', rough: 0.42,
    paint(x, f, W, Hh, ml) {
      const cu = '#d08348';
      x.fillStyle = '#1c1a19'; x.fillRect(0, 0, W, Hh);
      const g = x.createRadialGradient(W * 0.5, Hh * 0.45, 10, W * 0.5, Hh * 0.45, Hh * 0.6); g.addColorStop(0, 'rgba(208,131,72,.10)'); g.addColorStop(1, 'rgba(0,0,0,0)'); x.fillStyle = g; x.fillRect(0, 0, W, Hh);
      if (f === 0) {
        x.strokeStyle = cu; x.lineWidth = 2; x.strokeRect(26, 26, W - 52, Hh - 52);
        T(x, 'KITCHEN  &  BAR', W / 2, Hh * 0.16, { size: 26, weight: 500, family: 'DM Mono', color: cu, track: 6 });
        x.save(); x.translate(W / 2, Hh * 0.3); x.strokeStyle = cu; x.lineWidth = 5;
        for (let i = 0; i < 3; i++) { x.beginPath(); x.arc(0, 30, 34 + i * 22, Math.PI * 1.15, Math.PI * 1.85); x.stroke(); }
        x.fillStyle = cu; x.beginPath(); x.arc(0, 30, 12, 0, 7); x.fill(); x.restore();
        T(x, 'Ember', W / 2, Hh * 0.5, { size: 170, weight: 400, family: 'Fraunces', style: 'italic', color: '#f1e6d8', maxW: W - 90 });
        T(x, '& Salt', W / 2, Hh * 0.58, { size: 110, weight: 300, family: 'Fraunces', style: 'italic', color: cu, maxW: W - 120 });
        T(x, 'Still, chilled, poured for the table.', W / 2, Hh * 0.7, { size: 24, weight: 300, family: 'Fraunces', style: 'italic', color: '#cdbfae' });
        T(x, `PACKAGED DRINKING WATER · ${ml} ML`, W / 2, Hh - 64, { size: 22, weight: 500, family: 'DM Mono', color: cu, maxW: W - 90 });
      } else if (f === 2) {
        T(x, 'Tonight’s menu', W / 2, Hh * 0.2, { size: 52, weight: 300, family: 'Fraunces', style: 'italic', color: '#f1e6d8' });
        qr(x, W / 2, Hh * 0.38, 190, 11, '#1c1a19', '#f1e6d8');
        T(x, 'SCAN · ORDER · REPEAT', W / 2, Hh * 0.52, { size: 22, weight: 500, family: 'DM Mono', color: cu, track: 3 });
        rule(x, 120, Hh * 0.6, W - 120, cu, 1.5);
        T(x, 'Carry it home.', W / 2, Hh * 0.7, { size: 46, weight: 300, family: 'Fraunces', style: 'italic', color: cu });
        T(x, 'Reseal. Refill. Remember us.', W / 2, Hh * 0.75, { size: 24, weight: 400, family: 'Archivo', color: '#cdbfae' });
      } else {
        x.save(); x.translate(W / 2, Hh / 2); x.rotate(-Math.PI / 2);
        T(x, f === 1 ? 'EMBER & SALT' : 'EST. KITCHEN & BAR', 0, 18, { size: 64, weight: 800, stretch: 'condensed', color: cu, track: 10, maxW: Hh * 0.8 });
        x.restore();
      }
    },
  },
  fern: {
    name: 'Little Fern Café', kind: 'Café water', size: 330, roof: '#d6c3a1', ear: '#c2ad88', fin: 'water', finInk: '#2f5d3a', rough: 0.85,
    paint(x, f, W, Hh, ml) {
      const gr = '#2f5d3a';
      x.fillStyle = '#dccaa8'; x.fillRect(0, 0, W, Hh); grain(x, W, Hh, 0.05, 3 + f);
      x.fillStyle = gr; x.fillRect(0, Hh - 74, W, 74);
      x.fillStyle = '#b5552f'; x.fillRect(0, Hh - 86, W, 12);
      T(x, `NATURAL MINERAL WATER · ${ml} ML`, W / 2, Hh - 28, { size: 22, weight: 500, family: 'DM Mono', color: '#efe4cc', maxW: W - 50 });
      if (f === 0) {
        x.save(); x.translate(W * 0.5, Hh * 0.44); x.rotate(-0.25);
        x.strokeStyle = gr; x.lineWidth = 5; x.beginPath(); x.moveTo(0, 60); x.quadraticCurveTo(10, -60, -6, -170); x.stroke();
        for (let i = 0; i < 9; i++) {
          const t = i / 9, y = 40 - t * 200, l = 70 * (1 - t * 0.7);
          for (const s of [-1, 1]) { x.save(); x.translate(4 - t * 8, y); x.rotate(s * (1.2 - t * 0.4)); leaf(x, l, l * 0.28, gr); x.restore(); }
        }
        x.restore();
        T(x, 'little fern', W / 2, Hh * 0.68, { size: 86, weight: 800, color: gr, maxW: W - 70 });
        T(x, 'café & bakehouse', W / 2, Hh * 0.75, { size: 42, weight: 300, family: 'Fraunces', style: 'italic', color: '#b5552f' });
      } else if (f === 2) {
        T(x, 'Your 5th coffee', W / 2, Hh * 0.2, { size: 44, weight: 800, color: gr });
        T(x, 'is on us.', W / 2, Hh * 0.27, { size: 44, weight: 300, family: 'Fraunces', style: 'italic', color: '#b5552f' });
        for (let i = 0; i < 5; i++) {
          const cx = 86 + i * 85, cy = Hh * 0.42;
          x.strokeStyle = gr; x.lineWidth = 3; x.beginPath(); x.arc(cx, cy, 30, 0, 7); x.stroke();
          if (i < 4) { x.fillStyle = gr; x.beginPath(); x.arc(cx, cy, 20, 0, 7); x.fill(); }
        }
        qr(x, W / 2, Hh * 0.62, 120, 4, gr, '#dccaa8');
      } else {
        T(x, f === 1 ? 'Sip slow.' : 'Baked daily,', W / 2, Hh * 0.3, { size: 64, weight: 300, family: 'Fraunces', style: 'italic', color: gr });
        T(x, f === 1 ? 'Stay a while.' : 'poured cold.', W / 2, Hh * 0.4, { size: 40, weight: 800, color: '#b5552f' });
      }
    },
  },
  aurelian: {
    name: 'The Aurelian', kind: 'Hotel water', size: 500, roof: '#f2ece0', ear: '#e3dccd', fin: 'WATER', finInk: '#a8834e', rough: 0.36,
    paint(x, f, W, Hh, ml) {
      const au = '#a8834e';
      x.fillStyle = '#f4efe4'; x.fillRect(0, 0, W, Hh);
      x.fillStyle = au; x.fillRect(0, Hh * 0.82, W, 60);
      T(x, `${ml} ml`, W / 2, Hh * 0.82 + 41, { size: 30, weight: 500, family: 'DM Mono', color: '#fbf7ef' });
      if (f === 0) {
        x.save(); x.translate(W / 2, Hh * 0.36); x.strokeStyle = au; x.lineWidth = 3;
        for (let i = 0; i <= 18; i++) { const a = Math.PI + (i / 18) * Math.PI; const r0 = i % 3 ? 92 : 84; x.beginPath(); x.moveTo(Math.cos(a) * r0, Math.sin(a) * r0); x.lineTo(Math.cos(a) * 104, Math.sin(a) * 104); x.stroke(); }
        x.beginPath(); x.arc(0, 0, 70, Math.PI, 0); x.stroke(); x.restore();
        T(x, 'THE AURELIAN', W / 2, Hh * 0.47, { size: 52, weight: 400, family: 'Archivo', stretch: 'expanded', color: '#5a4a33', track: 4, maxW: W - 70 });
        rule(x, 110, Hh * 0.51, W - 110, au, 2);
        x.fillStyle = au; x.beginPath(); x.arc(W / 2, Hh * 0.51, 6, 0, 7); x.fill();
        T(x, 'HOTEL  &  RESIDENCES', W / 2, Hh * 0.56, { size: 20, weight: 500, family: 'DM Mono', color: au, track: 4 });
        T(x, 'Natural Mineral Water', W / 2, Hh * 0.76, { size: 34, weight: 400, family: 'Archivo', color: '#7a6243' });
      } else if (f === 2) {
        T(x, 'Welcome back.', W / 2, Hh * 0.18, { size: 50, weight: 300, family: 'Fraunces', style: 'italic', color: '#5a4a33' });
        T(x, 'Your water is complimentary', W / 2, Hh * 0.25, { size: 24, weight: 400, color: '#7a6243' });
        T(x, 'and refreshed daily.', W / 2, Hh * 0.29, { size: 24, weight: 400, color: '#7a6243' });
        qr(x, W / 2, Hh * 0.47, 150, 21, '#5a4a33', '#f4efe4');
        T(x, 'IN-ROOM DINING · SPA · CONCIERGE', W / 2, Hh * 0.62, { size: 18, weight: 500, family: 'DM Mono', color: au, maxW: W - 60 });
      } else {
        x.save(); x.translate(W / 2, Hh * 0.42); x.rotate(-Math.PI / 2);
        T(x, f === 1 ? 'a stay worth remembering' : 'the aurelian', 0, 16, { size: 50, weight: 300, family: 'Fraunces', style: 'italic', color: au, maxW: Hh * 0.7 });
        x.restore();
      }
    },
  },
  vows: {
    name: 'Anaya & Kabir', kind: 'Wedding water', size: 250, roof: '#f1d9d2', ear: '#e2c2b9', fin: 'water', finInk: '#8e3b4a', rough: 0.5,
    paint(x, f, W, Hh, ml) {
      const ro = '#8e3b4a', sage = '#7f9a7a';
      x.fillStyle = '#f5e1db'; x.fillRect(0, 0, W, Hh);
      x.fillStyle = ro; x.fillRect(0, Hh - 58, W, 58);
      T(x, `PACKAGED DRINKING WATER · ${ml} ML`, W / 2, Hh - 21, { size: 20, weight: 500, family: 'DM Mono', color: '#f7e7e2', maxW: W - 40 });
      if (f === 0) {
        wreath(x, W / 2, Hh * 0.36, 128, sage, 18);
        T(x, 'A', W / 2 - 46, Hh * 0.38, { size: 120, weight: 300, family: 'Fraunces', style: 'italic', color: ro });
        T(x, 'K', W / 2 + 50, Hh * 0.43, { size: 120, weight: 300, family: 'Fraunces', style: 'italic', color: ro });
        T(x, '&', W / 2 + 2, Hh * 0.4, { size: 44, weight: 300, family: 'Fraunces', style: 'italic', color: sage });
        T(x, 'Anaya & Kabir', W / 2, Hh * 0.69, { size: 56, weight: 300, family: 'Fraunces', style: 'italic', color: ro, maxW: W - 60 });
        T(x, '14 · 02 · 2027 · UDAIPUR', W / 2, Hh * 0.78, { size: 20, weight: 500, family: 'DM Mono', color: sage, track: 2 });
      } else if (f === 2) {
        T(x, 'Mehendi · Sangeet · Pheras', W / 2, Hh * 0.2, { size: 30, weight: 300, family: 'Fraunces', style: 'italic', color: ro, maxW: W - 50 });
        T(x, '#AnayaWedsKabir', W / 2, Hh * 0.38, { size: 44, weight: 800, color: ro, maxW: W - 50 });
        qr(x, W / 2, Hh * 0.6, 120, 8, ro, '#f5e1db');
        T(x, 'Scan for the photo album', W / 2, Hh * 0.79, { size: 20, weight: 500, family: 'DM Mono', color: sage });
      } else {
        T(x, f === 1 ? 'Stay hydrated,' : 'Dance more,', W / 2, Hh * 0.38, { size: 50, weight: 300, family: 'Fraunces', style: 'italic', color: ro, maxW: W - 50 });
        T(x, f === 1 ? 'the baraat is long.' : 'worry less.', W / 2, Hh * 0.5, { size: 36, weight: 700, color: sage, maxW: W - 50 });
      }
    },
  },
  kestrel: {
    name: 'Kestrel Labs', kind: 'Corporate water', size: 500, roof: '#12223f', ear: '#0c1830', fin: 'WATER', finInk: '#6fd0ff', rough: 0.4,
    paint(x, f, W, Hh, ml) {
      const sky = '#6fd0ff', lime = '#c8f560';
      x.fillStyle = '#12223f'; x.fillRect(0, 0, W, Hh);
      x.save(); x.globalAlpha = 0.12; x.strokeStyle = sky; x.lineWidth = 2;
      for (let i = -Hh; i < W + Hh; i += 28) { x.beginPath(); x.moveTo(i, Hh); x.lineTo(i + Hh * 0.6, 0); x.stroke(); }
      x.restore();
      T(x, `PACKAGED DRINKING WATER · ${ml} ML`, W / 2, Hh - 40, { size: 20, weight: 500, family: 'DM Mono', color: sky, maxW: W - 50 });
      if (f === 0) {
        x.save(); x.translate(W / 2, Hh * 0.27); x.fillStyle = sky;
        x.beginPath(); x.moveTo(-120, 10); x.lineTo(0, -40); x.lineTo(120, 10); x.lineTo(30, -6); x.lineTo(0, 60); x.lineTo(-30, -6); x.closePath(); x.fill();
        x.fillStyle = lime; x.beginPath(); x.moveTo(0, -40); x.lineTo(30, -6); x.lineTo(0, 8); x.lineTo(-30, -6); x.closePath(); x.fill(); x.restore();
        T(x, 'kestrel', W / 2, Hh * 0.52, { size: 120, weight: 800, color: '#ffffff', maxW: W - 60 });
        T(x, 'LABS', W / 2, Hh * 0.58, { size: 30, weight: 500, family: 'DM Mono', color: sky, track: 12 });
        T(x, 'Hydrated teams', W / 2, Hh * 0.7, { size: 40, weight: 300, family: 'Fraunces', style: 'italic', color: lime });
        T(x, 'ship better.', W / 2, Hh * 0.75, { size: 40, weight: 300, family: 'Fraunces', style: 'italic', color: lime });
      } else if (f === 2) {
        T(x, 'OFFSITE ’27', W / 2, Hh * 0.2, { size: 60, weight: 800, stretch: 'condensed', color: '#fff' });
        T(x, 'Less plastic in the pantry.', W / 2, Hh * 0.3, { size: 28, weight: 300, family: 'Fraunces', style: 'italic', color: sky, maxW: W - 60 });
        qr(x, W / 2, Hh * 0.5, 150, 33, '#12223f', '#ffffff');
        T(x, 'We’re hiring · scan me', W / 2, Hh * 0.66, { size: 22, weight: 500, family: 'DM Mono', color: lime });
      } else {
        x.save(); x.translate(W / 2, Hh / 2); x.rotate(-Math.PI / 2);
        T(x, f === 1 ? '#TEAMKESTREL' : 'BUILD · SHIP · SIP', 0, 18, { size: 58, weight: 800, stretch: 'condensed', color: f === 1 ? lime : sky, track: 6, maxW: Hh * 0.78 });
        x.restore();
      }
    },
  },
  monsoon: {
    name: 'Monsoon Run', kind: 'Event water', size: 330, roof: '#0f8c8c', ear: '#0b6f6f', fin: 'WATER', finInk: '#fff4e6', rough: 0.45,
    paint(x, f, W, Hh, ml) {
      const or = '#ff6b2c', te = '#0f8c8c';
      x.fillStyle = te; x.fillRect(0, 0, W, Hh);
      x.save(); x.globalAlpha = 0.2; x.fillStyle = '#e8fbfb'; const r = rng(5 + f);
      for (let i = 0; i < 80; i++) { const px = r() * W, py = r() * Hh, l = 18 + r() * 30; x.fillRect(px, py, 3, l); }
      x.restore();
      x.fillStyle = or; x.fillRect(0, Hh - 70, W, 70);
      T(x, `HYDRATION · ${ml} ML`, W / 2, Hh - 24, { size: 24, weight: 500, family: 'DM Mono', color: '#fff4e6' });
      if (f === 0) {
        x.fillStyle = '#fff4e6'; x.fillRect(40, Hh * 0.2, W - 80, Hh * 0.46);
        T(x, 'MONSOON RUN', W / 2, Hh * 0.29, { size: 52, weight: 800, stretch: 'condensed', color: te, maxW: W - 120 });
        T(x, '27', W / 2, Hh * 0.55, { size: 230, weight: 900, stretch: 'condensed', color: or });
        T(x, '10K · 21K · 42K', W / 2, Hh * 0.63, { size: 26, weight: 500, family: 'DM Mono', color: te });
        T(x, 'Run wet. Finish strong.', W / 2, Hh * 0.77, { size: 34, weight: 300, family: 'Fraunces', style: 'italic', color: '#fff4e6' });
      } else if (f === 2) {
        T(x, 'POWERED BY', W / 2, Hh * 0.17, { size: 22, weight: 500, family: 'DM Mono', color: '#fff4e6', track: 4 });
        for (let i = 0; i < 3; i++) { x.strokeStyle = '#fff4e6'; x.setLineDash([10, 8]); x.lineWidth = 3; x.strokeRect(70, Hh * (0.22 + i * 0.15), W - 140, Hh * 0.11); x.setLineDash([]); T(x, 'YOUR SPONSOR', W / 2, Hh * (0.29 + i * 0.15), { size: 30, weight: 800, color: '#fff4e6', alpha: 0.85 }); }
      } else {
        x.save(); x.translate(W / 2, Hh * 0.43); x.rotate(-Math.PI / 2);
        T(x, f === 1 ? 'AID STATION 5 KM' : 'RAIN OR SHINE', 0, 20, { size: 64, weight: 900, stretch: 'condensed', color: '#fff4e6', maxW: Hh * 0.72 });
        x.restore();
      }
    },
  },
  tarn: {
    name: 'Tarn', kind: 'Your own water brand', size: 750, roof: '#d8edf7', ear: '#bcdcea', fin: 'WATER', finInk: '#1a5d9e', rough: 0.4,
    paint(x, f, W, Hh, ml) {
      const g = x.createLinearGradient(0, 0, 0, Hh); g.addColorStop(0, '#dff0f8'); g.addColorStop(0.55, '#7fb8dd'); g.addColorStop(1, '#16508c');
      x.fillStyle = g; x.fillRect(0, 0, W, Hh);
      mountains(x, W, Hh * 0.6, 110, 'rgba(255,255,255,.35)', 3 + f * 5, 26);
      mountains(x, W, Hh * 0.7, 90, 'rgba(22,80,140,.55)', 9 + f * 3, 22);
      mountains(x, W, Hh * 0.8, 60, 'rgba(10,50,95,.7)', 15 + f, 20);
      T(x, `NATURAL MINERAL WATER · ${ml} ML`, W / 2, Hh - 40, { size: 22, weight: 500, family: 'DM Mono', color: '#e8f4fb', maxW: W - 50 });
      if (f === 0) {
        if (Hh > 1000) { x.save(); x.translate(W / 2, Hh * 0.13); x.fillStyle = '#16508c';
        for (let i = 0; i < 6; i++) { x.save(); x.rotate((i / 6) * Math.PI * 2); x.fillRect(-2, -26, 4, 14); x.restore(); }
        x.beginPath(); x.arc(0, 0, 9, 0, 7); x.fill(); x.restore(); }
        T(x, 'TARN', W / 2, Hh * 0.3, { size: 190, weight: 900, stretch: 'condensed', color: '#16508c', track: 6, maxW: W - 70 });
        T(x, 'natural mineral water', W / 2, Hh * 0.36, { size: 40, weight: 300, family: 'Fraunces', style: 'italic', color: '#16508c' });
        T(x, 'Your story goes here.', W / 2, Hh * 0.47, { size: 24, weight: 500, family: 'DM Mono', color: '#16508c', alpha: 0.75 });
      } else if (f === 2) {
        T(x, 'Your brand.', W / 2, Hh * 0.16, { size: 56, weight: 800, color: '#16508c' });
        T(x, 'Your water.', W / 2, Hh * 0.22, { size: 56, weight: 300, family: 'Fraunces', style: 'italic', color: '#16508c' });
        T(x, 'Four printed sides, a resealable cap', W / 2, Hh * 0.3, { size: 22, weight: 500, family: 'DM Mono', color: '#16508c', maxW: W - 60 });
        T(x, 'and 74% paperboard.', W / 2, Hh * 0.33, { size: 22, weight: 500, family: 'DM Mono', color: '#16508c' });
        qr(x, W / 2, Hh * 0.45, 130, 51, '#16508c', '#e8f4fb');
      } else {
        x.save(); x.translate(W / 2, Hh * 0.33); x.rotate(-Math.PI / 2);
        T(x, f === 1 ? 'COLD · CLEAR · CARTON' : 'NOT A BOTTLE', 0, 20, { size: 60, weight: 900, stretch: 'condensed', color: '#16508c', track: 4, maxW: Hh * 0.55 });
        x.restore();
      }
    },
  },
  milk: {
    name: 'Fold Farm', kind: 'Fresh milk', size: 1000, roof: '#ffffff', ear: '#e9eef8', fin: 'MILK', finInk: '#2456c9', rough: 0.45,
    paint(x, f, W, Hh, ml) {
      const bl = '#2456c9';
      x.fillStyle = '#fbfcff'; x.fillRect(0, 0, W, Hh);
      x.fillStyle = '#ffd25e'; x.beginPath(); x.arc(W * 0.7, Hh * 0.62, 70, 0, 7); x.fill();
      mountains(x, W, Hh * 0.7, 40, '#7fb069', 4 + f, 40); mountains(x, W, Hh * 0.78, 30, '#4f8a43', 7 + f, 40);
      x.fillStyle = bl; x.fillRect(0, Hh - 90, W, 90);
      T(x, 'KEEP BELOW 4°C', W / 2, Hh - 36, { size: 26, weight: 500, family: 'DM Mono', color: '#fff' });
      if (f === 0 || f === 2) {
        T(x, 'Fold Farm', W / 2, Hh * 0.16, { size: 70, weight: 300, family: 'Fraunces', style: 'italic', color: bl });
        T(x, 'FRESH', W / 2, Hh * 0.33, { size: 150, weight: 900, stretch: 'condensed', color: bl });
        T(x, 'MILK', W / 2, Hh * 0.47, { size: 150, weight: 900, stretch: 'condensed', color: bl });
        T(x, 'Toned · 1 litre', W / 2, Hh * 0.53, { size: 26, weight: 500, family: 'DM Mono', color: bl });
      } else {
        T(x, 'Morning', W / 2, Hh * 0.3, { size: 60, weight: 300, family: 'Fraunces', style: 'italic', color: bl });
        T(x, 'delivered.', W / 2, Hh * 0.37, { size: 50, weight: 800, color: bl });
      }
    },
  },
  oil: {
    name: 'Kolhu', kind: 'Cold-pressed mustard oil', size: 1000, roof: '#f0b81a', ear: '#d29d0b', fin: 'OIL', finInk: '#23402c', rough: 0.4,
    paint(x, f, W, Hh, ml) {
      const dg = '#23402c';
      x.fillStyle = '#f2bd22'; x.fillRect(0, 0, W, Hh);
      x.fillStyle = dg; x.fillRect(0, 0, W, Hh * 0.08); x.fillRect(0, Hh - 100, W, 100);
      T(x, 'KACHI GHANI · 1 L', W / 2, Hh - 40, { size: 30, weight: 500, family: 'DM Mono', color: '#f2bd22' });
      if (f === 0 || f === 2) {
        x.save(); x.translate(W / 2, Hh * 0.3);
        for (let i = 0; i < 4; i++) { x.save(); x.rotate((i / 4) * Math.PI * 2 + 0.4); x.translate(0, -38); x.fillStyle = '#fff3c4'; x.beginPath(); x.ellipse(0, 0, 26, 40, 0, 0, 7); x.fill(); x.restore(); }
        x.fillStyle = dg; x.beginPath(); x.arc(0, 0, 16, 0, 7); x.fill(); x.restore();
        T(x, 'Kolhu', W / 2, Hh * 0.5, { size: 120, weight: 300, family: 'Fraunces', style: 'italic', color: dg });
        T(x, 'MUSTARD OIL', W / 2, Hh * 0.6, { size: 70, weight: 900, stretch: 'condensed', color: dg });
        T(x, 'Cold-pressed. Kept from light.', W / 2, Hh * 0.67, { size: 26, weight: 500, family: 'DM Mono', color: dg, maxW: W - 50 });
      } else {
        x.save(); x.translate(W / 2, Hh / 2); x.rotate(-Math.PI / 2);
        T(x, 'PRESSED SLOW', 0, 20, { size: 70, weight: 900, stretch: 'condensed', color: dg, maxW: Hh * 0.7 }); x.restore();
      }
    },
  },
  soap: {
    name: 'Suds & Co.', kind: 'Lavender hand wash', size: 500, roof: '#cdb9e6', ear: '#b7a0d6', fin: 'REFILL', finInk: '#4b2a6b', rough: 0.4,
    paint(x, f, W, Hh, ml) {
      const pu = '#4b2a6b';
      x.fillStyle = '#d6c4ec'; x.fillRect(0, 0, W, Hh);
      const r = rng(2 + f); x.strokeStyle = 'rgba(255,255,255,.7)'; x.lineWidth = 3;
      for (let i = 0; i < 26; i++) { x.beginPath(); x.arc(r() * W, r() * Hh * 0.6, 8 + r() * 34, 0, 7); x.stroke(); }
      x.fillStyle = pu; x.fillRect(0, Hh - 80, W, 80);
      T(x, `HAND WASH REFILL · ${ml} ML`, W / 2, Hh - 30, { size: 22, weight: 500, family: 'DM Mono', color: '#efe6fa', maxW: W - 40 });
      if (f === 0 || f === 2) {
        T(x, 'Suds', W / 2, Hh * 0.46, { size: 150, weight: 900, color: pu });
        T(x, '& Co.', W / 2, Hh * 0.55, { size: 60, weight: 300, family: 'Fraunces', style: 'italic', color: pu });
        T(x, 'Lavender & oat', W / 2, Hh * 0.68, { size: 36, weight: 700, color: '#fff' });
      } else {
        T(x, 'Pour.', W / 2, Hh * 0.35, { size: 70, weight: 300, family: 'Fraunces', style: 'italic', color: pu });
        T(x, 'Refill.', W / 2, Hh * 0.45, { size: 70, weight: 300, family: 'Fraunces', style: 'italic', color: pu });
      }
    },
  },
  brew: {
    name: 'Second Shift', kind: 'Cold coffee', size: 330, roof: '#3b2618', ear: '#2a1a10', fin: 'COLD BREW', finInk: '#f0d9b5', rough: 0.5,
    paint(x, f, W, Hh, ml) {
      x.fillStyle = '#3b2618'; x.fillRect(0, 0, W, Hh);
      x.fillStyle = '#f0d9b5'; x.beginPath(); x.ellipse(W / 2, Hh * 1.05, W * 0.9, Hh * 0.38, 0, 0, 7); x.fill();
      T(x, `${ml} ML · SHAKE WELL`, W / 2, Hh - 30, { size: 22, weight: 500, family: 'DM Mono', color: '#3b2618' });
      if (f === 0 || f === 2) {
        T(x, 'SECOND', W / 2, Hh * 0.25, { size: 110, weight: 900, stretch: 'condensed', color: '#f0d9b5' });
        T(x, 'SHIFT', W / 2, Hh * 0.43, { size: 130, weight: 900, stretch: 'condensed', color: '#e0864a' });
        T(x, 'cold coffee', W / 2, Hh * 0.52, { size: 40, weight: 300, family: 'Fraunces', style: 'italic', color: '#f0d9b5' });
      } else {
        T(x, 'Clock in.', W / 2, Hh * 0.35, { size: 56, weight: 300, family: 'Fraunces', style: 'italic', color: '#f0d9b5' });
      }
    },
  },
  grove: {
    name: 'Grow Billion Trees', kind: 'Programme carton', size: 750, roof: '#0b0d0c', ear: '#050605', fin: '10 TREES', finInk: '#dff24b', rough: 0.45,
    paint(x, f, W, Hh, ml) {
      const li = '#dff24b', pa = '#f3efe6', greens = ['#dff24b', '#c3e23f', '#9ccc4a', '#6fae4c', '#3f8f4f'];
      x.fillStyle = '#0b0d0c'; x.fillRect(0, 0, W, Hh);
      const tree = (cx, base, s, c) => {
        x.fillStyle = '#6a4a31'; x.fillRect(cx - 3 * s, base - 46 * s, 6 * s, 46 * s);
        x.fillStyle = c; x.beginPath(); x.arc(cx, base - 58 * s, 24 * s, 0, 7); x.arc(cx - 15 * s, base - 46 * s, 16 * s, 0, 7); x.arc(cx + 15 * s, base - 46 * s, 16 * s, 0, 7); x.fill();
      };
      x.fillStyle = '#1b3322'; x.fillRect(0, Hh - 120, W, 120);
      for (let i = 0; i < 10; i++) tree(30 + i * 50 + (i % 2) * 6, Hh - 104 + (i % 2) * 14, 0.95 + (i % 3) * 0.12, greens[i % greens.length]);
      T(x, `WATER · ${ml} ML`, W / 2, Hh - 30, { size: 22, weight: 500, family: 'DM Mono', color: pa });
      if (f === 0) {
        T(x, 'GABLE TOP PAK  ×', W / 2, Hh * 0.12, { size: 24, weight: 500, family: 'DM Mono', color: pa, track: 3 });
        T(x, 'GROW BILLION TREES', W / 2, Hh * 0.155, { size: 24, weight: 500, family: 'DM Mono', color: li, track: 3 });
        T(x, '1,000', W / 2, Hh * 0.36, { size: 200, weight: 900, stretch: 'condensed', color: pa, maxW: W - 70 });
        T(x, 'paks', W / 2, Hh * 0.43, { size: 64, weight: 300, family: 'Fraunces', style: 'italic', color: pa });
        T(x, '=', W / 2, Hh * 0.5, { size: 70, weight: 800, color: li });
        T(x, '10', W / 2, Hh * 0.66, { size: 220, weight: 900, stretch: 'condensed', color: li });
        T(x, 'trees', W / 2, Hh * 0.72, { size: 64, weight: 300, family: 'Fraunces', style: 'italic', color: li });
      } else if (f === 2) {
        T(x, 'This carton', W / 2, Hh * 0.2, { size: 54, weight: 300, family: 'Fraunces', style: 'italic', color: pa });
        T(x, 'is part of', W / 2, Hh * 0.25, { size: 54, weight: 300, family: 'Fraunces', style: 'italic', color: pa });
        T(x, 'A FOREST.', W / 2, Hh * 0.34, { size: 96, weight: 900, stretch: 'condensed', color: li });
        T(x, 'For every 1,000 paks sold,', W / 2, Hh * 0.42, { size: 24, weight: 500, family: 'DM Mono', color: pa, maxW: W - 60 });
        T(x, '10 trees are planted with', W / 2, Hh * 0.45, { size: 24, weight: 500, family: 'DM Mono', color: pa, maxW: W - 60 });
        T(x, 'Grow Billion Trees.', W / 2, Hh * 0.48, { size: 24, weight: 500, family: 'DM Mono', color: li, maxW: W - 60 });
        qr(x, W / 2, Hh * 0.6, 130, 77, '#0b0d0c', pa);
      } else {
        x.save(); x.translate(W / 2, Hh * 0.42); x.rotate(-Math.PI / 2);
        T(x, f === 1 ? 'TEN AT A TIME' : 'TOWARD A BILLION', 0, 20, { size: 66, weight: 900, stretch: 'condensed', color: f === 1 ? li : pa, track: 4, maxW: Hh * 0.62 });
        x.restore();
      }
    },
  },
  blank: {
    name: 'Your brand', kind: 'Blank carton', size: 500, roof: '#f6f4ef', ear: '#e6e2d9', fin: '', finInk: '#999', rough: 0.45,
    paint(x, f, W, Hh) {
      x.fillStyle = '#f7f5f0'; x.fillRect(0, 0, W, Hh);
      if (f === 0) { x.strokeStyle = '#b9b3a6'; x.setLineDash([12, 10]); x.lineWidth = 3; x.strokeRect(60, Hh * 0.22, W - 120, Hh * 0.5); x.setLineDash([]); T(x, 'YOUR BRAND', W / 2, Hh * 0.49, { size: 52, weight: 800, color: '#b9b3a6' }); }
    },
  },
};

const fontsReady = () => (document.fonts ? Promise.all([
  document.fonts.load('800 40px "Archivo"'), document.fonts.load('italic 300 40px "Fraunces"'), document.fonts.load('500 20px "DM Mono"'),
]).catch(() => {}) : Promise.resolve());

/* ---------- Texture painting ---------- */
// Q scales texture resolution (designs are authored at 512 px per face). 1 for bakes, less on phones.
let Q = 1;
function setQuality(q) { Q = q; }
function paintBody(d, ml) {
  const body = SIZE[ml].body, Hh = Math.round(PX * body);
  const c = canvas(Math.round(PX * 4 * Q), Math.round(Hh * Q)), x = c.getContext('2d');
  x.scale(Q, Q);
  for (let f = 0; f < 4; f++) {
    x.save(); x.translate(f * PX, 0); x.beginPath(); x.rect(0, 0, PX, Hh); x.clip();
    d.paint(x, f, PX, Hh, ml);
    edgeShade(x, PX, Hh);
    x.restore();
  }
  return c;
}
function paintRoof(d) {
  const c = canvas(Math.round(PX * 2 * Q), Math.round((SLOPE_PX + FIN_PX) * Q)), x = c.getContext('2d');
  x.scale(Q, Q);
  const CW = PX * 2, CH = SLOPE_PX + FIN_PX;
  x.fillStyle = d.roof; x.fillRect(0, 0, CW, CH);
  const g = x.createLinearGradient(0, 0, 0, SLOPE_PX); g.addColorStop(0, 'rgba(0,0,0,.06)'); g.addColorStop(1, 'rgba(255,255,255,.05)');
  x.fillStyle = g; x.fillRect(0, 0, CW, SLOPE_PX);
  // back slope: a tiny maker's mark, as on the real cartons
  T(x, 'gtp', PX * 1.5, SLOPE_PX * 0.62, { size: 30, weight: 800, color: d.finInk, alpha: 0.75 });
  // fin, both faces
  x.fillStyle = 'rgba(255,255,255,.04)'; x.fillRect(0, SLOPE_PX, CW, FIN_PX);
  if (d.fin) for (const ox of [0, PX]) T(x, d.fin, ox + PX / 2, SLOPE_PX + FIN_PX * 0.74, { size: FIN_PX * 0.66, weight: 800, color: d.finInk, track: 2, maxW: PX * 0.6 });
  return c;
}
function tex(c, renderer) {
  const t = new THREE.CanvasTexture(c);
  t.colorSpace = THREE.SRGBColorSpace;
  t.anisotropy = renderer ? renderer.capabilities.getMaxAnisotropy() : 4;
  return t;
}

/* ---------- Geometry ---------- */
const GEO = {};
function bodyGeo(body) {
  if (GEO['b' + body]) return GEO['b' + body];
  const P = [], U = [], N = [];
  const faces = [
    [[-H, body, H], [H, body, H], [H, 0, H], [-H, 0, H], [0, 0, 1]],
    [[H, body, H], [H, body, -H], [H, 0, -H], [H, 0, H], [1, 0, 0]],
    [[H, body, -H], [-H, body, -H], [-H, 0, -H], [H, 0, -H], [0, 0, -1]],
    [[-H, body, -H], [-H, body, H], [-H, 0, H], [-H, 0, -H], [-1, 0, 0]],
  ];
  faces.forEach(([tl, tr, br, bl, n], i) => {
    const u0 = i / 4, u1 = (i + 1) / 4;
    const uv = { tl: [u0, 1], tr: [u1, 1], br: [u1, 0], bl: [u0, 0] };
    for (const [p, q] of [[tl, uv.tl], [bl, uv.bl], [tr, uv.tr], [tr, uv.tr], [bl, uv.bl], [br, uv.br]]) { P.push(...p); U.push(...q); N.push(...n); }
  });
  const g = new THREE.BufferGeometry();
  g.setAttribute('position', new THREE.Float32BufferAttribute(P, 3));
  g.setAttribute('normal', new THREE.Float32BufferAttribute(N, 3));
  g.setAttribute('uv', new THREE.Float32BufferAttribute(U, 2));
  return (GEO['b' + body] = g);
}
function roofGeo(body) {
  if (GEO['r' + body]) return GEO['r' + body];
  const Y1 = body, YR = body + ROOF, YF = YR + FIN, t = 0.012;
  const P = [], U = [], g = new THREE.BufferGeometry();
  const vR = SLOPE_PX / (SLOPE_PX + FIN_PX); // v where slope area ends (canvas top = 1)
  const quad = (a, b, c, d, ua, ub, uc, ud) => { for (const [p, u] of [[a, ua], [d, ud], [b, ub], [b, ub], [d, ud], [c, uc]]) { P.push(...p); U.push(...u); } };
  // group 0: printed (slopes + fin faces). quad(a top-left, b top-right, c bottom-right, d bottom-left)
  quad([-H, YR, 0], [H, YR, 0], [H, Y1, H], [-H, Y1, H], [0, 1], [0.5, 1], [0.5, 1 - vR], [0, 1 - vR]);              // front slope
  quad([H, YR, 0], [-H, YR, 0], [-H, Y1, -H], [H, Y1, -H], [0.5, 1], [1, 1], [1, 1 - vR], [0.5, 1 - vR]);            // back slope
  quad([-H, YF, t], [H, YF, t], [H, YR, t], [-H, YR, t], [0, 1 - vR], [0.5, 1 - vR], [0.5, 0], [0, 0]);              // fin front
  quad([H, YF, -t], [-H, YF, -t], [-H, YR, -t], [H, YR, -t], [0.5, 1 - vR], [1, 1 - vR], [1, 0], [0.5, 0]);          // fin back
  const printed = P.length / 3;
  // group 1: plain (folded ears, fin top/ends, base)
  const tri = (a, b, c) => { P.push(...a, ...b, ...c); U.push(0, 0, 0, 0, 0, 0); };
  for (const s of [-1, 1]) {
    const A = [s * H, Y1, H], B = [s * H, Y1, -H], R = [s * H, YR, 0], V = [s * (H - 0.24), Y1 + ROOF * 0.45, 0];
    if (s < 0) { tri(A, V, B); tri(A, R, V); tri(B, V, R); } else { tri(A, B, V); tri(A, V, R); tri(B, R, V); }
    quad([s * H, YF, -t * s], [s * H, YF, t * s], [s * H, YR, t * s], [s * H, YR, -t * s], [0, 0], [0, 0], [0, 0], [0, 0]);
  }
  quad([-H, YF, -t], [H, YF, -t], [H, YF, t], [-H, YF, t], [0, 0], [0, 0], [0, 0], [0, 0]);
  quad([-H, 0, H], [H, 0, H], [H, 0, -H], [-H, 0, -H], [0, 0], [0, 0], [0, 0], [0, 0]);
  g.setAttribute('position', new THREE.Float32BufferAttribute(P, 3));
  g.setAttribute('uv', new THREE.Float32BufferAttribute(U, 2));
  g.addGroup(0, printed, 0); g.addGroup(printed, P.length / 3 - printed, 1);
  g.computeVertexNormals();
  return (GEO['r' + body] = g);
}
function capGeo() {
  if (GEO.cap) return GEO.cap;
  const teeth = 64, R0 = 0.16, s = new THREE.Shape();
  for (let i = 0; i <= teeth; i++) { const a = (i / teeth) * Math.PI * 2, r = R0 + (i % 2 ? 0.004 : 0); i ? s.lineTo(Math.cos(a) * r, Math.sin(a) * r) : s.moveTo(Math.cos(a) * r, Math.sin(a) * r); }
  const cap = new THREE.ExtrudeGeometry(s, { depth: 0.11, bevelEnabled: true, bevelSize: 0.012, bevelThickness: 0.014, bevelSegments: 3, curveSegments: 3 });
  cap.rotateX(-Math.PI / 2); cap.translate(0, 0.02, 0);
  const ring = new THREE.CylinderGeometry(0.2, 0.205, 0.02, 40); ring.translate(0, 0.01, 0);
  return (GEO.cap = [cap, ring]);
}

/* ---------- Carton factory ---------- */
const TEX = {};
const CAP_MAT = () => new THREE.MeshStandardMaterial({ color: 0xf3f2ee, roughness: 0.38 });
function carton(key, { ml, renderer, wipe = false } = {}) {
  const d = DESIGNS[key];
  ml = ml || d.size;
  const S = SIZE[ml];
  const ck = key + '|' + ml + '|' + Q;
  const bodyTex = wipe ? tex(paintBody(d, ml), renderer) : (TEX[ck] ||= tex(paintBody(d, ml), renderer));
  const roofTex = wipe ? tex(paintRoof(d), renderer) : (TEX[key + '|roof|' + Q] ||= tex(paintRoof(d), renderer));
  const bodyMat = new THREE.MeshStandardMaterial({ map: bodyTex, roughness: d.rough, envMapIntensity: 0.35 });
  const roofMat = new THREE.MeshStandardMaterial({ map: roofTex, roughness: d.rough, envMapIntensity: 0.35, side: THREE.DoubleSide });
  const earMat = new THREE.MeshStandardMaterial({ color: d.ear, roughness: 0.8, side: THREE.DoubleSide, flatShading: true });
  if (wipe) addWipe(bodyMat);
  const g = new THREE.Group(), inner = new THREE.Group();
  const body = new THREE.Mesh(bodyGeo(S.body), bodyMat);
  const roof = new THREE.Mesh(roofGeo(S.body), [roofMat, earMat]);
  const [cg, rg] = capGeo(), capMat = CAP_MAT();
  const cap = new THREE.Group(); cap.add(new THREE.Mesh(cg, capMat), new THREE.Mesh(rg, capMat));
  const k = 0.5; // fraction up the front slope
  cap.position.set(0.1, S.body + ROOF * k, H * (1 - k));
  cap.quaternion.setFromUnitVectors(new THREE.Vector3(0, 1, 0), new THREE.Vector3(0, H, ROOF).normalize());
  inner.add(body, roof, cap);
  inner.traverse(o => { if (o.isMesh) { o.castShadow = true; o.receiveShadow = true; } });
  inner.scale.setScalar(S.scale);
  g.add(inner);
  g.userData = { key, ml, height: (S.body + ROOF + FIN) * S.scale, bodyMat, roofMat, earMat, design: d };
  return g;
}

/* The hero carton re-prints itself: a scan line wipes the next design down the body */
function addWipe(mat) {
  const u = { map2: { value: null }, wipe: { value: 0 } };
  mat.userData.wipe = u;
  mat.onBeforeCompile = sh => {
    sh.uniforms.map2 = u.map2; sh.uniforms.wipe = u.wipe;
    sh.fragmentShader = 'uniform sampler2D map2;\nuniform float wipe;\n' + sh.fragmentShader.replace('#include <map_fragment>', `
      #ifdef USE_MAP
        float line = 1.0 - wipe * 1.08;
        vec4 cA = texture2D(map, vMapUv);
        vec4 cB = texture2D(map2, vMapUv);
        float k = smoothstep(line - 0.004, line + 0.004, vMapUv.y);
        vec4 sampledDiffuseColor = mix(cA, cB, k);
        float glow = (1.0 - smoothstep(0.0, 0.03, abs(vMapUv.y - line))) * step(0.001, wipe) * step(wipe, 0.999);
        sampledDiffuseColor.rgb = mix(sampledDiffuseColor.rgb, vec3(1.0, 0.97, 0.9), glow * 0.85);
        diffuseColor *= sampledDiffuseColor;
      #endif`);
  };
}
function reprint(c, key, renderer) {
  const d = DESIGNS[key], ud = c.userData, w = ud.bodyMat.userData.wipe;
  const next = tex(paintBody(d, ud.ml), renderer), nextRoof = tex(paintRoof(d), renderer);
  w.map2.value = next; w.wipe.value = 0;
  return {
    set(p) { w.wipe.value = p; },
    commit() {
      const old = ud.bodyMat.map; ud.bodyMat.map = next; w.wipe.value = 0; old && old.dispose();
      const oldR = ud.roofMat.map; ud.roofMat.map = nextRoof; oldR && oldR.dispose();
      ud.earMat.color.set(d.ear); ud.key = key; ud.design = d;
    },
  };
}

/* ---------- Props (all procedural) ---------- */
function lathe(profile, mat, seg = 48) { const g = new THREE.LatheGeometry(profile.map(([a, b]) => new THREE.Vector2(a, b)), seg); const m = new THREE.Mesh(g, mat); m.castShadow = m.receiveShadow = true; return m; }
const ceramic = (c, r = 0.85) => new THREE.MeshStandardMaterial({ color: c, roughness: r, envMapIntensity: 0.4 });
const PROPS = {
  vase(color = '#e9e1d2', k = 1) {
    const sp = new THREE.SplineCurve([[0.0, 0], [0.42, 0.02], [0.66, 0.42], [0.62, 0.95], [0.34, 1.38], [0.19, 1.62], [0.2, 1.82], [0.27, 1.95]].map(([a, b]) => new THREE.Vector2(a * k, b * k)));
    const p = sp.getPoints(48).map(v => [Math.max(0.001, v.x), v.y]);
    p.push([0.22 * k, 1.95 * k], [0.15 * k, 1.7 * k], [0.001, 1.6 * k]);
    return lathe(p, ceramic(color));
  },
  cup(color = '#efe8dc') {
    return lathe([[0, 0], [0.4, 0], [0.44, 0.08], [0.48, 0.9], [0.44, 0.9], [0.41, 0.12], [0, 0.12]], ceramic(color, 0.6));
  },
  plate(color = '#f2ede4') { return lathe([[0, 0], [0.9, 0], [1.05, 0.08], [1.0, 0.09], [0.82, 0.03], [0, 0.03]], ceramic(color, 0.5), 64); },
  coaster(color = '#c9a873') { const m = new THREE.Mesh(new THREE.CylinderGeometry(0.85, 0.85, 0.05, 48), ceramic(color, 1)); m.position.y = 0.025; m.receiveShadow = true; return m; },
  books(a = '#e8dfcf', b = '#cdbb9c') {
    const g = new THREE.Group();
    const bk = (w, h, d, c, y, r) => { const m = new THREE.Mesh(new THREE.BoxGeometry(w, h, d), ceramic(c, 0.9)); m.position.y = y; m.rotation.y = r; m.castShadow = m.receiveShadow = true; g.add(m); };
    bk(2.2, 0.22, 1.5, a, 0.11, 0.06); bk(2.0, 0.18, 1.4, b, 0.31, -0.05); return g;
  },
  candle() {
    const g = new THREE.Group();
    const c = new THREE.Mesh(new THREE.CylinderGeometry(0.28, 0.28, 0.75, 32), ceramic('#f4ece0', 0.7)); c.position.y = 0.375; c.castShadow = c.receiveShadow = true;
    const fl = new THREE.Mesh(new THREE.SphereGeometry(0.06, 12, 12), new THREE.MeshBasicMaterial({ color: 0xffb347, toneMapped: false })); fl.scale.y = 1.8; fl.position.y = 0.86;
    const pl = new THREE.PointLight(0xffa64d, 1.4, 4, 2); pl.position.y = 0.95;
    g.add(c, fl, pl); g.userData.flame = fl; g.userData.light = pl; return g;
  },
  laptop() {
    const g = new THREE.Group(), al = new THREE.MeshStandardMaterial({ color: 0xc9cbcf, roughness: 0.35, metalness: 0.6 });
    const base = new THREE.Mesh(new THREE.BoxGeometry(2.4, 0.06, 1.6), al); base.position.y = 0.03;
    const lid = new THREE.Group(); const sc = new THREE.Mesh(new THREE.BoxGeometry(2.4, 1.55, 0.05), al); sc.position.y = 0.775;
    const glass = new THREE.Mesh(new THREE.PlaneGeometry(2.2, 1.38), new THREE.MeshStandardMaterial({ color: 0x1d2a44, roughness: 0.2, emissive: 0x16243d, emissiveIntensity: 0.6 })); glass.position.set(0, 0.79, 0.03);
    lid.add(sc, glass); lid.position.set(0, 0.06, -0.8); lid.rotation.x = -0.32;
    g.add(base, lid); g.traverse(o => { if (o.isMesh) o.castShadow = o.receiveShadow = true; }); return g;
  },
};

/* ---------- The set: plaster wall, stone table, sun through a window and leaves ---------- */
function cookieTexture() {
  const c = canvas(1024, 1024), x = c.getContext('2d');
  x.fillStyle = '#000'; x.fillRect(0, 0, 1024, 1024);
  // window panes of sunlight, softened with a shadow-blur trick (works in every browser)
  const soft = (blur, draw) => { x.save(); x.shadowColor = x.fillStyle; x.shadowBlur = blur; x.shadowOffsetX = 2000; x.translate(-2000, 0); draw(); x.restore(); };
  x.fillStyle = '#fff';
  soft(28, () => { for (let i = 0; i < 2; i++) for (let j = 0; j < 2; j++) x.fillRect(150 + i * 370, 120 + j * 400, 330, 360); });
  // leaves and branches
  x.fillStyle = '#000';
  const r = rng(42);
  soft(16, () => {
    for (let b = 0; b < 5; b++) {
      let px = r() * 1024, py = 1024 + 60, a = -Math.PI / 2 + (r() - 0.5) * 0.9;
      x.lineWidth = 6;
      for (let s = 0; s < 22; s++) {
        const nx = px + Math.cos(a) * 34, ny = py + Math.sin(a) * 34;
        x.strokeStyle = '#000'; x.beginPath(); x.moveTo(px, py); x.lineTo(nx, ny); x.stroke();
        px = nx; py = ny; a += (r() - 0.5) * 0.35;
        if (s > 4 && r() > 0.3) for (const side of [-1, 1]) { x.save(); x.translate(px, py); x.rotate(a + side * (0.7 + r() * 0.5) + Math.PI / 2); leaf(x, 60 + r() * 50, 18 + r() * 12, '#000'); x.restore(); }
      }
    }
  });
  const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; return t;
}
function surfaceTexture(base, amt, seed, size = 512, streak = false) {
  const c = canvas(size, size), x = c.getContext('2d');
  x.fillStyle = base; x.fillRect(0, 0, size, size);
  grain(x, size, size, amt, seed, '70,50,30', '255,250,240');
  if (streak) { const r = rng(seed + 1); for (let i = 0; i < 60; i++) { x.strokeStyle = `rgba(110,80,50,${r() * 0.05})`; x.lineWidth = 1 + r() * 3; x.beginPath(); const y = r() * size; x.moveTo(0, y); x.bezierCurveTo(size * 0.3, y + (r() - 0.5) * 20, size * 0.6, y + (r() - 0.5) * 20, size, y + (r() - 0.5) * 10); x.stroke(); } }
  const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.wrapS = t.wrapT = THREE.RepeatWrapping; return t;
}
function envMap(renderer) {
  const pm = new THREE.PMREMGenerator(renderer), sc = new THREE.Scene();
  const sky = new THREE.Mesh(new THREE.SphereGeometry(20, 32, 16), new THREE.MeshBasicMaterial({ color: 0xcfc4b4, side: THREE.BackSide }));
  sc.add(sky);
  const panel = (w, h, x, y, z, c) => { const m = new THREE.Mesh(new THREE.PlaneGeometry(w, h), new THREE.MeshBasicMaterial({ color: c, side: THREE.DoubleSide })); m.position.set(x, y, z); m.lookAt(0, 0, 0); sc.add(m); };
  panel(14, 8, -10, 8, 8, 0xfff4e0); panel(10, 6, 12, 5, 6, 0xfaf0e4); panel(30, 2, 0, -6, 0, 0x8a7a66);
  const t = pm.fromScene(sc, 0.03).texture; pm.dispose(); return t;
}

function createSet(canvasEl, { width, height, pixelRatio, preserve = false } = {}) {
  const renderer = new THREE.WebGLRenderer({ canvas: canvasEl, antialias: true, alpha: false, preserveDrawingBuffer: preserve, powerPreference: 'high-performance' });
  renderer.setPixelRatio(pixelRatio || Math.min(devicePixelRatio, innerWidth < 800 ? 1.5 : 1.75));
  renderer.outputColorSpace = THREE.SRGBColorSpace;
  renderer.toneMapping = THREE.ACESFilmicToneMapping; renderer.toneMappingExposure = 0.96;
  renderer.shadowMap.enabled = true; renderer.shadowMap.type = THREE.PCFSoftShadowMap;
  const scene = new THREE.Scene();
  scene.environment = envMap(renderer);
  scene.background = new THREE.Color('#e9dfcf');
  scene.fog = new THREE.Fog('#e9dfcf', 30, 60);

  const wallMat = new THREE.MeshStandardMaterial({ color: '#e6d7c0', map: surfaceTexture('#ffffff', 0.08, 2, 512), roughness: 1, envMapIntensity: 0.3 });
  wallMat.map.repeat.set(12, 3);
  const wall = new THREE.Mesh(new THREE.PlaneGeometry(160, 30), wallMat); wall.position.set(60, 10, -3.2); wall.receiveShadow = true;
  const tableMat = new THREE.MeshStandardMaterial({ color: '#dccbb2', map: surfaceTexture('#ffffff', 0.05, 9, 512, true), roughness: 0.62, envMapIntensity: 0.3 });
  tableMat.map.repeat.set(20, 3);
  const table = new THREE.Mesh(new THREE.PlaneGeometry(160, 12), tableMat); table.rotation.x = -Math.PI / 2; table.position.set(60, 0, 2.8); table.receiveShadow = true;
  scene.add(wall, table);

  const hemi = new THREE.HemisphereLight(0xfff3e2, 0xbfa88a, 0.58); scene.add(hemi);
  const fill = new THREE.DirectionalLight(0xffffff, 0.3); fill.position.set(4, 5, 10); scene.add(fill);
  const sun = new THREE.SpotLight(0xffe2b8, 36, 0, 0.62, 0.5, 0);
  sun.position.set(-7, 9.5, 9); sun.castShadow = true;
  sun.shadow.mapSize.set(2048, 2048); sun.shadow.bias = -0.0004; sun.shadow.normalBias = 0.03; sun.shadow.radius = 6;
  sun.shadow.camera.near = 4; sun.shadow.camera.far = 40;
  sun.map = cookieTexture();
  scene.add(sun, sun.target);

  const camera = new THREE.PerspectiveCamera(30, 1, 0.1, 120);
  const set = { renderer, scene, camera, wall, wallMat, table, tableMat, sun, hemi, fill };
  set.resize = (w, h) => { renderer.setSize(w, h, false); camera.aspect = w / h; camera.updateProjectionMatrix(); };
  set.resize(width || canvasEl.clientWidth || 800, height || canvasEl.clientHeight || 600);
  return set;
}

/* Moods per vignette: wall tint, sun colour/strength, ambient */
const MOODS = {
  hero: { wall: '#e3d2b8', table: '#dccbb2', sun: '#ffe0b0', power: 40, hemi: 0.46, bg: '#dccab0' },
  ember: { wall: '#4a382d', table: '#6e5646', sun: '#ffaa66', power: 32, hemi: 0.3, bg: '#2f241e' },
  fern: { wall: '#dfd0b6', table: '#d6c4a8', sun: '#fff0d2', power: 42, hemi: 0.46, bg: '#d6c6aa' },
  aurelian: { wall: '#d9c29c', table: '#d2bf9f', sun: '#ffd28f', power: 44, hemi: 0.4, bg: '#cdb48c' },
  vows: { wall: '#e6c9be', table: '#dcc6b6', sun: '#ffd6bf', power: 38, hemi: 0.44, bg: '#dcbcb0' },
  kestrel: { wall: '#d3dbe2', table: '#cfcac0', sun: '#f4f7ff', power: 36, hemi: 0.5, bg: '#c6d0d9' },
  monsoon: { wall: '#cbe1dc', table: '#d4cfc2', sun: '#fffaf0', power: 42, hemi: 0.5, bg: '#bfd8d2' },
  tarn: { wall: '#d6e4ea', table: '#d8d0c2', sun: '#fff6e6', power: 42, hemi: 0.48, bg: '#c9dbe3' },
};
const _a = new THREE.Color(), _b = new THREE.Color();
function applyMood(set, A, B, t) {
  const mix = (k, target) => target.copy(_a.set(A[k])).lerp(_b.set(B[k]), t);
  mix('wall', set.wallMat.color); mix('table', set.tableMat.color); mix('sun', set.sun.color); mix('bg', set.scene.background); set.scene.fog.color.copy(set.scene.background);
  set.sun.intensity = lerp(A.power, B.power, t); set.hemi.intensity = lerp(A.hemi, B.hemi, t);
}

/* Builds every vignette along the table. Returns stations (x positions) and animated bits. */
const STATIONS = ['hero', 'ember', 'fern', 'aurelian', 'vows', 'kestrel', 'monsoon', 'tarn'];
const GAP = 9;
function buildWorld(set) {
  const { scene, renderer } = set, R = { renderer };
  const at = (o, x, z = 0, ry = 0) => { o.position.set(x, 0, z); o.rotation.y = ry; scene.add(o); return o; };
  const out = { stations: {}, spinners: [], flames: [] };
  const X = i => i * GAP;

  // 0 hero: one carton that re-prints itself, plus a vase
  const hero = at(carton('tarn', { ml: 750, wipe: true, ...R }), X(0) + 0.9, 0.2, -0.5);
  at(PROPS.vase(), X(0) + 3.1, -1.3);
  out.hero = hero; out.stations.hero = { x: X(0) + 0.9, focus: hero };
  // restaurant: plate + carton
  const em = at(carton('ember', R), X(1) + 0.6, 0.1, -0.45); at(PROPS.plate('#ece5da'), X(1) + 2.8, 0.6); at(PROPS.cup('#2b2522'), X(1) - 1.3, -1.2);
  out.stations.ember = { x: X(1) + 0.6, focus: em };
  // café: mug on a coaster
  const fe = at(carton('fern', R), X(2) + 0.6, 0.2, -0.55); const co = at(PROPS.coaster(), X(2) + 2.4, 0.4); const mug = PROPS.cup('#e9e1d4'); mug.position.set(0, 0.05, 0); co.add(mug);
  out.stations.fern = { x: X(2) + 0.6, focus: fe };
  // hotel: books + vase
  const au = at(carton('aurelian', R), X(3) + 0.4, 0.3, -0.5); at(PROPS.books(), X(3) + 2.7, -0.2, 0.2); at(PROPS.vase('#d9cbb3'), X(3) - 1.8, -1.4);
  out.stations.aurelian = { x: X(3) + 0.4, focus: au };
  // weddings: two small cartons + candle
  const vo = at(carton('vows', R), X(4) + 0.3, 0.3, -0.45); at(carton('vows', R), X(4) + 1.6, -0.5, -0.2);
  const cd = at(PROPS.candle(), X(4) + 3.0, 0.2); out.flames.push(cd);
  out.stations.vows = { x: X(4) + 0.8, focus: vo };
  // corporate: laptop
  const ke = at(carton('kestrel', R), X(5) + 0.5, 0.4, -0.5); at(PROPS.laptop(), X(5) + 3.0, -0.4, -0.35);
  out.stations.kestrel = { x: X(5) + 0.8, focus: ke };
  // events: a run of cartons, volume is the point
  const mo = at(carton('monsoon', R), X(6) + 0.2, 0.5, -0.4);
  for (let i = 1; i < 5; i++) at(carton('monsoon', R), X(6) + 0.2 + i * 1.32, 0.5 - i * 0.6, -0.4);
  out.stations.monsoon = { x: X(6) + 1.6, focus: mo };
  // your brand: the size range
  const ta = at(carton('tarn', { ml: 750, ...R }), X(7) - 0.6, 0.1, -0.35);
  at(carton('tarn', { ml: 500, ...R }), X(7) + 0.75, -0.3, -0.35); at(carton('tarn', { ml: 330, ...R }), X(7) + 2.0, -0.6, -0.35); at(carton('tarn', { ml: 250, ...R }), X(7) + 3.1, -0.9, -0.35);
  out.stations.tarn = { x: X(7) + 1.3, focus: ta };
  return out;
}

export {SIZE,sstep,lerp,DESIGNS,fontsReady,setQuality,carton,reprint,PROPS,createSet,MOODS,applyMood,STATIONS,GAP,buildWorld};
