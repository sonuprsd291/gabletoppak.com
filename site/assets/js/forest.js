// Gable Top Pak x Grow Billion Trees scroll scene (sustainability page). Ported from the client's preview build, 16 Nov 2026.
// Gable Top Pak × Grow Billion Trees: 1,000 paks rain onto a field, sink back into the soil,
// and ten trees grow where they stood; then the camera pulls back on a forest.
// Scroll position drives every frame. All copy lives in the HTML captions.
import * as THREE from '../vendor/three.module.min.js';

const { ScrollTrigger } = window;
const clamp = (v, a = 0, b = 1) => Math.min(b, Math.max(a, v));
const ss = (a, b, v) => { const t = clamp((v - a) / (b - a)); return t * t * (3 - 2 * t); };
const lerp = (a, b, t) => a + (b - a) * t;
const backOut = t => { const c = 1.9; return t <= 0 ? 0 : 1 + (c + 1) * Math.pow(t - 1, 3) + c * Math.pow(t - 1, 2); };
const bounceOut = t => {
  const n = 7.5625, d = 2.75;
  if (t < 1 / d) return n * t * t;
  if (t < 2 / d) return n * (t -= 1.5 / d) * t + 0.75;
  if (t < 2.5 / d) return n * (t -= 2.25 / d) * t + 0.9375;
  return n * (t -= 2.625 / d) * t + 0.984375;
};
function rng(seed) { let s = seed >>> 0; return () => ((s = (s * 1664525 + 1013904223) >>> 0) / 4294967296); }

function merge(geos) {
  const pos = [], nor = [];
  geos.forEach(g => { const n = g.index ? g.toNonIndexed() : g; if (!n.attributes.normal) n.computeVertexNormals(); pos.push(...n.attributes.position.array); nor.push(...n.attributes.normal.array); });
  const out = new THREE.BufferGeometry();
  out.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3));
  out.setAttribute('normal', new THREE.Float32BufferAttribute(nor, 3));
  return out;
}

/* A small gable-top carton: body, roof, fin. Sits on y = 0. */
function miniCarton() {
  const w = 0.46, h = w / 2, B = 0.9, R = B + 0.2;
  const body = new THREE.BoxGeometry(w, B, w); body.translate(0, B / 2, 0);
  const roof = new THREE.BufferGeometry();
  const A = [-h, B, h], A2 = [h, B, h], C = [h, R, 0], D = [-h, R, 0], E = [h, B, -h], F = [-h, B, -h];
  roof.setAttribute('position', new THREE.Float32BufferAttribute([
    ...A, ...A2, ...C, ...A, ...C, ...D,
    ...E, ...F, ...D, ...E, ...D, ...C,
    ...F, ...A, ...D, ...A2, ...E, ...C,
  ], 3));
  roof.computeVertexNormals();
  const fin = new THREE.BoxGeometry(w, 0.07, 0.025); fin.translate(0, R + 0.035, 0);
  return merge([body, roof, fin]);
}

const GREENS = ['#dff24b', '#c3e23f', '#9ccc4a', '#6fae4c', '#3f8f4f', '#1f7a4d'];
const CARTON_COLORS = ['#f3efe6', '#f3efe6', '#f3efe6', '#f3efe6', '#dff24b', '#59b1df', '#1b62e4', '#0f8c8c', '#e9e3d4'];

/* One hand-placed tree: tapered trunk, two branches, a cluster of faceted canopy blobs */
function heroTree(seed, mats) {
  const r = rng(seed), g = new THREE.Group();
  const H = 1.5 + r() * 0.6;
  const trunkGeo = new THREE.CylinderGeometry(0.06, 0.13, H, 7); trunkGeo.translate(0, H / 2, 0);
  const trunk = new THREE.Mesh(trunkGeo, mats.bark); trunk.castShadow = true;
  const blobs = [];
  const n = 5 + Math.floor(r() * 3);
  for (let i = 0; i < n; i++) {
    const rad = 0.32 + r() * 0.34;
    const m = new THREE.Mesh(new THREE.IcosahedronGeometry(rad, 0), mats.leaf[Math.floor(r() * mats.leaf.length)]);
    const a = r() * Math.PI * 2, d = i === 0 ? 0 : 0.3 + r() * 0.35;
    m.position.set(Math.cos(a) * d, H - 0.05 + r() * 0.65 + (i === 0 ? 0.35 : 0), Math.sin(a) * d);
    m.rotation.set(r() * 3, r() * 3, r() * 3);
    m.castShadow = true;
    m.userData.base = m.position.clone();
    blobs.push(m); g.add(m);
  }
  g.add(trunk);
  g.userData = { trunk, blobs, H, phase: r() * 6 };
  return g;
}

export async function boot() {
  const jobs = [...document.querySelectorAll('[data-grove]')].map(initGrove);
  return Promise.all(jobs);
}

function initGrove(section) {
  const canvas = section.querySelector('.grove__canvas');
  if (!canvas) return;
  const caps = [...section.querySelectorAll('[data-gcap]')].map(el => { const [a, b] = el.dataset.gcap.split(',').map(Number); return { el, a, b }; });
  const hudPaks = section.querySelector('[data-paks]'), hudTrees = section.querySelector('[data-trees]');
  const mobile = () => innerWidth < 800;

  const renderer = new THREE.WebGLRenderer({ canvas, antialias: true, alpha: false, powerPreference: 'high-performance' });
  renderer.setPixelRatio(Math.min(devicePixelRatio, mobile() ? 1.5 : 1.75));
  renderer.setClearColor(0x0b0d0c, 1);
  renderer.shadowMap.enabled = !mobile();
  renderer.shadowMap.type = THREE.PCFSoftShadowMap;
  const scene = new THREE.Scene();
  scene.fog = new THREE.Fog(0x0b0d0c, 34, 92);
  const camera = new THREE.PerspectiveCamera(34, 1, 0.1, 200);

  scene.add(new THREE.HemisphereLight(0xf3efe6, 0x0b0d0c, 1.25));
  const sun = new THREE.DirectionalLight(0xfff6df, 2.1);
  sun.position.set(10, 18, 12); sun.castShadow = true;
  sun.shadow.mapSize.set(2048, 2048);
  Object.assign(sun.shadow.camera, { left: -26, right: 26, top: 26, bottom: -26, near: 1, far: 70 });
  sun.shadow.bias = -0.0006; sun.shadow.normalBias = 0.02;
  scene.add(sun);
  const rim = new THREE.DirectionalLight(0xdff24b, 0.9); rim.position.set(-12, 6, -14); scene.add(rim);

  /* ground */
  const groundMat = new THREE.MeshStandardMaterial({ color: 0x151916, roughness: 1 });
  const ground = new THREE.Mesh(new THREE.CircleGeometry(120, 72), groundMat);
  ground.rotation.x = -Math.PI / 2; ground.receiveShadow = true; scene.add(ground);
  const SOIL = new THREE.Color(0x151916), MOSS = new THREE.Color(0x1b3322), DEEP = new THREE.Color(0x173022);

  /* 1,000 paks */
  const COLS = 40, ROWS = 25, N = COLS * ROWS, S = 0.78;
  const cartonMat = new THREE.MeshStandardMaterial({ roughness: 0.55, flatShading: true });
  const cartons = new THREE.InstancedMesh(miniCarton(), cartonMat, N);
  cartons.castShadow = cartons.receiveShadow = true;
  cartons.instanceMatrix.setUsage(THREE.DynamicDrawUsage);
  const r = rng(7), P = [], col = new THREE.Color();
  const maxD = Math.hypot((COLS / 2) * S, (ROWS / 2) * S);
  for (let i = 0; i < N; i++) {
    const cx = i % COLS, cz = Math.floor(i / COLS);
    const x = (cx - (COLS - 1) / 2) * S, z = (cz - (ROWS - 1) / 2) * S;
    const d = Math.hypot(x, z) / maxD;
    P.push({ x, z, ry: (r() - 0.5) * 0.5, drop: (1 - cz / ROWS) * 0.35 + r() * 0.4, h: 14 + r() * 12, sink: (1 - d) * 0.62 + r() * 0.08 });
    cartons.setColorAt(i, col.set(CARTON_COLORS[Math.floor(r() * CARTON_COLORS.length)]));
  }
  scene.add(cartons);

  /* ten trees */
  const mats = { bark: new THREE.MeshStandardMaterial({ color: 0x6a4a31, roughness: 0.9, flatShading: true }), leaf: GREENS.map(c => new THREE.MeshStandardMaterial({ color: c, roughness: 0.7, flatShading: true })) };
  const SPOTS = [[-4.4, 0.4], [-3.1, -1.5], [-1.7, 1.2], [-0.5, -1.0], [0.7, 1.5], [1.9, -0.7], [3.1, 1.0], [4.3, -1.3], [-2.6, 3.1], [2.5, 3.2]];
  const trees = SPOTS.map(([x, z], i) => { const t = heroTree(11 + i * 7, mats); t.position.set(x, 0, z); t.rotation.y = i; t.userData.delay = i * 0.055; scene.add(t); return t; });

  /* the forest beyond */
  const FN = mobile() ? 380 : 760;
  const trunkG = new THREE.CylinderGeometry(0.05, 0.11, 1, 6); trunkG.translate(0, 0.5, 0);
  const forestTrunks = new THREE.InstancedMesh(trunkG, mats.bark, FN);
  const forestLeaves = new THREE.InstancedMesh(new THREE.IcosahedronGeometry(1, 0), new THREE.MeshStandardMaterial({ roughness: 0.7, flatShading: true }), FN * 3);
  forestTrunks.castShadow = forestLeaves.castShadow = !mobile();
  const F = [], fr = rng(99);
  while (F.length < FN) {
    const a = fr() * Math.PI * 2, rad = 6.5 + Math.sqrt(fr()) * 46;
    const x = Math.cos(a) * rad, z = Math.sin(a) * rad;
    if (Math.abs(x) < 6 && Math.abs(z) < 4.5) continue;
    const s = 0.75 + fr() * 0.75;
    F.push({ x, z, s, d: rad / 52, blobs: [0, 1, 2].map(k => ({ ox: (fr() - 0.5) * 0.7, oy: 1.55 + fr() * 0.55 + k * 0.15, oz: (fr() - 0.5) * 0.7, r: 0.4 + fr() * 0.3, rot: fr() * 6 })) });
  }
  F.forEach((t, i) => t.blobs.forEach((_, k) => forestLeaves.setColorAt(i * 3 + k, col.set(GREENS[Math.floor(fr() * GREENS.length)]))));
  scene.add(forestTrunks, forestLeaves);

  /* fireflies */
  const FF = 260, ffPos = new Float32Array(FF * 3), ffSeed = [];
  for (let i = 0; i < FF; i++) { ffSeed.push([(fr() - 0.5) * 30, fr() * 4, (fr() - 0.5) * 20, fr() * 6]); }
  const ffGeo = new THREE.BufferGeometry(); ffGeo.setAttribute('position', new THREE.BufferAttribute(ffPos, 3));
  const ffMat = new THREE.PointsMaterial({ color: 0xdff24b, size: 0.09, transparent: true, opacity: 0, depthWrite: false, blending: THREE.AdditiveBlending });
  const fireflies = new THREE.Points(ffGeo, ffMat); scene.add(fireflies);

  /* sizing + scroll */
  const resize = () => {
    const w = canvas.clientWidth || innerWidth, h = canvas.clientHeight || innerHeight;
    renderer.setSize(w, h, false); camera.aspect = w / h; camera.updateProjectionMatrix();
  };
  resize(); addEventListener('resize', resize);
  let target = 0, p = 0, visible = false;
  const forced = parseFloat(new URLSearchParams(location.search).get('grovep')); // review aid: ?grovep=0.45 freezes the scene there
  ScrollTrigger.create({ trigger: section, start: 'top top', end: 'bottom bottom', onUpdate: s => { target = s.progress; } });
  ScrollTrigger.create({ trigger: section, start: 'top bottom', end: 'bottom top', onToggle: s => { visible = s.isActive; } });
  { const rc = section.getBoundingClientRect(); visible = rc.top < innerHeight && rc.bottom > 0; }
  const ptr = { x: 0, y: 0, sx: 0, sy: 0 };
  addEventListener('pointermove', e => { ptr.x = (e.clientX / innerWidth) * 2 - 1; ptr.y = (e.clientY / innerHeight) * 2 - 1; }, { passive: true });

  /* camera path: [progress, position, look-at] */
  const KEYS = [
    [0.0, [0, 17, 27], [0, 0, 0]],
    [0.34, [0, 12.5, 20], [0, 0, 0]],
    [0.52, [0, 8.5, 15], [0, 0.6, 0]],
    [0.72, [1.5, 4.6, 11.5], [0, 1.7, 0]],
    [1.0, [0, 27, 42], [0, 0, -6]],
  ];
  const cpos = new THREE.Vector3(), clook = new THREE.Vector3();
  const camAt = q => {
    let i = 0; while (i < KEYS.length - 2 && q > KEYS[i + 1][0]) i++;
    const [a, pa, la] = KEYS[i], [b, pb, lb] = KEYS[i + 1], t = ss(a, b, q);
    cpos.set(lerp(pa[0], pb[0], t), lerp(pa[1], pb[1], t), lerp(pa[2], pb[2], t));
    clook.set(lerp(la[0], lb[0], t), lerp(la[1], lb[1], t), lerp(la[2], lb[2], t));
  };

  const m4 = new THREE.Matrix4(), q4 = new THREE.Quaternion(), v3 = new THREE.Vector3(), s3 = new THREE.Vector3(), e3 = new THREE.Euler();
  const fmt = n => n.toLocaleString('en-US');
  const clock = new THREE.Clock();
  let lastP = -1, lastPaks = -1, lastTrees = -1;

  const frame = () => {
    requestAnimationFrame(frame);
    if (document.hidden) return;
    { const rc = section.getBoundingClientRect(); visible = rc.top < innerHeight && rc.bottom > 0; }
    if (!visible) return;
    const t = clock.getElapsedTime();
    p = isNaN(forced) ? p + (target - p) * 0.1 : forced;
    const moving = Math.abs(p - lastP) > 0.00005;

    // phases
    const rain = clamp((p + 0.05) / 0.39); // a few paks are already falling when the page opens
    const sink = clamp((p - 0.37) / 0.16);
    const grow = clamp((p - 0.5) / 0.22);
    const wide = clamp((p - 0.74) / 0.24);

    // 1,000 paks fall, bounce, then sink in a wave toward the centre
    let landed = 0;
    if (moving || lastP < 0) {
      for (let i = 0; i < N; i++) {
        const c = P[i];
        const k = clamp((rain - c.drop * 0.62) / 0.3);
        if (k >= 1) landed++;
        const fall = 1 - bounceOut(k);
        const sk = ss(c.sink, c.sink + 0.36, sink);
        const y = fall * c.h - sk * 1.25;
        const sc = k <= 0 ? 0.0001 : 1;
        v3.set(c.x, y, c.z);
        e3.set(fall * 1.2, c.ry + fall * 3, fall * 0.6);
        q4.setFromEuler(e3);
        s3.set(sc * (1 - sk * 0.4), Math.max(0.0001, sc * (1 - sk)), sc * (1 - sk * 0.4));
        cartons.setMatrixAt(i, m4.compose(v3, q4, s3));
      }
      cartons.instanceMatrix.needsUpdate = true;
      cartons.visible = sink < 1;
    }

    // ten trees
    let grown = 0;
    trees.forEach(tr => {
      const u = tr.userData, g0 = clamp((grow - u.delay) / 0.5);
      if (g0 >= 0.98) grown++;
      u.trunk.scale.set(1, Math.max(0.0001, ss(0, 0.55, g0)), 1);
      u.blobs.forEach((b, j) => {
        const g1 = backOut(clamp((g0 - 0.35 - j * 0.04) / 0.45));
        b.scale.setScalar(Math.max(0.0001, g1));
        b.position.set(b.userData.base.x + Math.sin(t * 0.9 + u.phase + j) * 0.03 * g1, b.userData.base.y * Math.max(0.0001, ss(0, 0.55, g0)), b.userData.base.z);
      });
      tr.rotation.z = Math.sin(t * 0.7 + u.phase) * 0.02 * g0;
      tr.visible = g0 > 0;
    });

    // the forest grows outward in rings
    if (moving || lastP < 0) {
      F.forEach((f, i) => {
        const g = clamp((wide - f.d * 0.7) / 0.3), gt = Math.max(0.0001, ss(0, 0.6, g) * f.s);
        forestTrunks.setMatrixAt(i, m4.compose(v3.set(f.x, 0, f.z), q4.identity(), s3.set(f.s, gt * 1.6, f.s)));
        f.blobs.forEach((b, k) => {
          const gb = Math.max(0.0001, backOut(clamp((g - 0.3 - k * 0.05) / 0.5)) * b.r * f.s);
          e3.set(b.rot, b.rot * 0.7, 0); q4.setFromEuler(e3);
          forestLeaves.setMatrixAt(i * 3 + k, m4.compose(v3.set(f.x + b.ox * f.s, b.oy * f.s * ss(0, 0.6, g), f.z + b.oz * f.s), q4, s3.set(gb, gb, gb)));
        });
      });
      forestTrunks.instanceMatrix.needsUpdate = forestLeaves.instanceMatrix.needsUpdate = true;
      forestTrunks.visible = forestLeaves.visible = wide > 0;
    }

    // ground turns from soil to moss
    groundMat.color.copy(SOIL).lerp(MOSS, ss(0.4, 0.62, p)).lerp(DEEP, ss(0.78, 1, p));

    // fireflies drift once the trees are up
    const ffOn = ss(0.42, 0.56, p);
    ffMat.opacity = ffOn * 0.9;
    if (ffOn > 0) {
      const spread = 1 + wide * 1.8;
      for (let i = 0; i < FF; i++) { const s = ffSeed[i]; ffPos[i * 3] = s[0] * spread + Math.sin(t * 0.4 + s[3]) * 0.6; ffPos[i * 3 + 1] = 0.4 + s[1] + Math.sin(t * 0.7 + s[3] * 2) * 0.4; ffPos[i * 3 + 2] = s[2] * spread + Math.cos(t * 0.3 + s[3]) * 0.6; }
      ffGeo.attributes.position.needsUpdate = true;
    }

    // camera
    camAt(p);
    ptr.sx += (ptr.x - ptr.sx) * 0.05; ptr.sy += (ptr.y - ptr.sy) * 0.05;
    const far = camera.aspect < 0.8 ? 1.55 : camera.aspect < 1.2 ? 1.2 : 1;
    const orbit = wide * 0.5 + Math.sin(t * 0.15) * 0.04;
    const px = cpos.x * far, pz = cpos.z * far;
    camera.position.set(px * Math.cos(orbit) + pz * Math.sin(orbit) + ptr.sx * 0.9, cpos.y * far - ptr.sy * 0.5, -px * Math.sin(orbit) + pz * Math.cos(orbit));
    camera.lookAt(clook);
    renderer.render(scene, camera);

    // captions + counters
    caps.forEach(c => {
      const o = c.a < 0 ? 1 - ss(c.b - 0.04, c.b, p) : ss(c.a, c.a + 0.035, p) * (1 - ss(c.b - 0.035, c.b, p));
      c.el.style.opacity = o.toFixed(3);
      c.el.style.transform = `translate3d(0,${((1 - o) * 26).toFixed(1)}px,0)`;
      c.el.style.visibility = o > 0.01 ? 'visible' : 'hidden';
    });
    if (moving || lastP < 0) {
      const paks = p < 0.37 ? landed : 1000;
      if (hudPaks && paks !== lastPaks) { hudPaks.textContent = fmt(paks); lastPaks = paks; }
      const tn = p < 0.74 ? grown : 10;
      if (hudTrees && tn !== lastTrees) { hudTrees.textContent = fmt(tn); lastTrees = tn; }
    }
    lastP = p;
  };
  section.classList.add('is-live');
  frame();
}
