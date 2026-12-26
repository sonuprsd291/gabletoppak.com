// 3D carton engine. Each carton is a real gable-top mesh whose faces are UV-mapped
// straight onto the two visible faces of the 2D renders, so all print stays authentic.
import * as THREE from '../vendor/three.module.min.js';

// Phones get 480px-wide prints instead of 720px ones: about half the download.
const IMG = new URL(innerWidth < 800 ? '../img/cartons/m/' : '../img/cartons/', import.meta.url).href;
const { gsap, ScrollTrigger } = window;

/* ---------- SKUs: measured from the alpha silhouette of each render ---------- */
const SKUS = {
  aqua:     { file: 'aqua-veda-packaged-drinking-water-carton.webp', W: 734, H: 1536, x0: 51, y0: 25, top: '#1fc7f0', name: 'Aqua Veda', kind: 'Packaged drinking water' },
  nice:     { file: 'nice-water-natural-mineral-water-carton.webp', W: 708, H: 1557, x0: 38, y0: 38, top: '#59b1df', name: 'Nice Water', kind: 'Natural mineral water' },
  klyn:     { file: 'klyn-naturally-alkaline-water-carton.webp', W: 717, H: 1550, x0: 42, y0: 33, top: '#443e49', name: 'Klyn', kind: 'Naturally alkaline water' },
  orange:   { file: 'orange-flavoured-water-carton.webp', W: 713, H: 1536, x0: 42, y0: 25, top: '#f1f1f1', name: 'Orange', kind: 'Flavoured water' },
  milk:     { file: 'milk-gable-top-carton.webp', W: 704, H: 1553, x0: 38, y0: 33, top: '#2082f0', name: 'Milk', kind: 'Fresh dairy' },
  morning:  { file: 'morning-cafe-iced-coffee-carton.webp', W: 708, H: 1545, x0: 29, y0: 33, top: '#3a675d', name: 'The Morning Café', kind: 'Iced coffee' },
  mustard:  { file: 'mustard-oil-gable-top-carton-v2.webp', W: 570, H: 1414, x0: 0, y0: 0, c: { LT: [14, 264], MT: [163, 242], RT: [554, 262], LB: [14, 1362], MB: [163, 1401], RB: [554, 1383] }, top: '#e4ddd7', name: 'Mustard Oil', kind: 'Edible oil' },
  sesame:   { file: 'sesamoir-sesame-oil-carton-v2.webp', W: 576, H: 1417, x0: 0, y0: 0, c: { LT: [14, 257], MT: [177, 235], RT: [562, 254], LB: [14, 1363], MB: [177, 1404], RB: [562, 1386] }, top: '#cec7ba', name: 'Sesame Oil', kind: 'Edible oil' },
  lemon:    { file: 'lemongrass-oil-carton-v2.webp', W: 576, H: 1417, x0: 0, y0: 0, c: { LT: [14, 257], MT: [176, 235], RT: [562, 254], LB: [14, 1364], MB: [176, 1404], RB: [562, 1385] }, top: '#dcdcda', name: 'Lemongrass Oil', kind: 'Natural oil' },
  frosh:    { file: 'frosh-liquid-soap-carton-v2.webp', W: 650, H: 1410, x0: 0, y0: 0, c: { LT: [13, 282], MT: [185, 260], RT: [636, 271], LB: [13, 1354], MB: [185, 1397], RB: [636, 1376] }, top: '#d1d1d1', name: 'Hand Wash', kind: 'Liquid soap' },
  // Branded water examples: made-up brands, printed onto the blank carton render (scratch art in ops/carton-art)
  wedding:  { file: 'wedding-water-carton-v2.webp', W: 704, H: 1423, x0: 0, y0: 0, c: { LT: [14, 288], MT: [205, 277], RT: [690, 284], LB: [14, 1354], MB: [205, 1409], RB: [690, 1384] }, top: '#d8958a', name: 'Ananya & Rohan', kind: 'Wedding water' },
  hotel:    { file: 'hotel-water-carton-v2.webp', W: 703, H: 1451, x0: 0, y0: 0, c: { LT: [15, 288], MT: [213, 281], RT: [688, 294], LB: [15, 1390], MB: [213, 1438], RB: [688, 1407] }, top: '#ded6d7', name: 'Hotel Nº1', kind: 'Hotel water' },
  restaurant:{ file: 'restaurant-water-carton.webp', W: 704, H: 1580, x0: 38, y0: 42, top: '#a33510', name: 'Tandoor House', kind: 'Restaurant water' },
  cafe:     { file: 'cafe-water-carton-3d.webp', W: 708, H: 1398, x0: 0, y0: 0, c: { LT: [12, 290], MT: [163, 295], RT: [693, 303], LB: [12, 1329], MB: [163, 1385], RB: [693, 1351] }, top: '#c1c1c1', name: 'Café', kind: 'Cafe water' },
  corporate: { file: 'corporate-water-carton-v2.webp', W: 714, H: 1419, x0: 0, y0: 0, c: { LT: [13, 296], MT: [196, 278], RT: [700, 284], LB: [13, 1358], MB: [196, 1406], RB: [700, 1380] }, top: '#8e96a4', name: 'Corporate', kind: 'Corporate water' },
  run:      { file: 'run-water-carton-v2.webp', W: 707, H: 1423, x0: 0, y0: 0, c: { LT: [13, 297], MT: [193, 273], RT: [694, 278], LB: [13, 1370], MB: [193, 1410], RB: [694, 1382] }, top: '#d1ccd0', name: 'Event & Sports', kind: 'Event water' },
  fest:     { file: 'fest-water-carton.webp', W: 704, H: 1580, x0: 38, y0: 42, top: '#1d1033', name: 'Neon Fields', kind: 'Festival water' },
  spa:      { file: 'spa-water-carton.webp', W: 704, H: 1580, x0: 38, y0: 42, top: '#5f8a74', name: 'The Palms Spa', kind: 'Alkaline water' },
  mira:     { file: 'private-label-water-carton.webp', W: 704, H: 1580, x0: 38, y0: 42, top: '#0b5c72', name: 'Mira Springs', kind: 'Private label water' },
  // Second and third designs for the use-case heroes, so each page shows cartons for one kind of business (26 Dec 2026)
  mehendi: { file: 'mehendi-water-carton.webp', W: 704, H: 1580, x0: 38, y0: 42, top: '#2f5b21', name: 'Mehendi & Sangeet', kind: 'Wedding water' },
  welcome: { file: 'welcome-water-carton.webp', W: 704, H: 1580, x0: 38, y0: 42, top: '#202c45', name: 'Udaipur', kind: 'Wedding water' },
  banquet: { file: 'banquet-water-carton.webp', W: 704, H: 1580, x0: 38, y0: 42, top: '#124a40', name: 'The Palms', kind: 'Hotel water' },
  delivery: { file: 'delivery-water-carton.webp', W: 704, H: 1580, x0: 38, y0: 42, top: '#1e1511', name: 'Tandoor House', kind: 'Restaurant water' },
  chain: { file: 'chain-water-carton.webp', W: 704, H: 1580, x0: 38, y0: 42, top: '#c5791a', name: 'Tandoor House', kind: 'Restaurant water' },
  counter: { file: 'counter-water-carton.webp', W: 704, H: 1580, x0: 38, y0: 42, top: '#4a3123', name: 'brew bay', kind: 'Cafe water' },
  takeaway: { file: 'takeaway-water-carton.webp', W: 704, H: 1580, x0: 38, y0: 42, top: '#4a3123', name: 'brew bay', kind: 'Cafe water' },
  conference: { file: 'conference-water-carton.webp', W: 704, H: 1580, x0: 38, y0: 42, top: '#172960', name: 'Summit 2027', kind: 'Conference water' },
  csr: { file: 'csr-water-carton.webp', W: 704, H: 1580, x0: 38, y0: 42, top: '#172960', name: 'Summit Partners', kind: 'Corporate water' },
  savora:   { file: 'savora-shampoo-carton-v2.webp', W: 567, H: 1420, x0: 0, y0: 0, c: { LT: [12, 265], MT: [170, 246], RT: [553, 269], LB: [12, 1366], MB: [170, 1406], RB: [553, 1389] }, top: '#d5d0c8', name: 'Body Soap', kind: 'Body wash' },
  // Kevala Niru (owner, 4 Dec 2026): flat side + front panels laid side by side, so the faces map 1:1
  knArt:    { file: 'kevala-niru-artesian-3d.webp', W: 1280, H: 1400, x0: 0, y0: 0, c: { LT: [0, 0], MT: [640, 0], RT: [1280, 0], LB: [0, 1400], MB: [640, 1400], RB: [1280, 1400] }, top: '#eef1f3', name: 'Kevala Niru', kind: 'Artesian water' },
  knVol:    { file: 'kevala-niru-volcanic-3d.webp', W: 1280, H: 1400, x0: 0, y0: 0, c: { LT: [0, 0], MT: [640, 0], RT: [1280, 0], LB: [0, 1400], MB: [640, 1400], RB: [1280, 1400] }, top: '#eef1f3', name: 'Kevala Niru', kind: 'Volcanic water' },
  knSah:    { file: 'kevala-niru-sahyadri-3d.webp', W: 1280, H: 1400, x0: 0, y0: 0, c: { LT: [0, 0], MT: [640, 0], RT: [1280, 0], LB: [0, 1400], MB: [640, 1400], RB: [1280, 1400] }, top: '#eef1f3', name: 'Kevala Niru', kind: 'Volcanic water' },
  // alKind wtr (owner, 4 Dec 2026): old (purple, lavender) and new (white, rock) designs for the alkaline panels
  akPurple: { file: 'alkind-purple-3d.webp', W: 1280, H: 1400, x0: 0, y0: 0, c: { LT: [0, 0], MT: [640, 0], RT: [1280, 0], LB: [0, 1400], MB: [640, 1400], RB: [1280, 1400] }, top: '#f1f0f4', name: 'alKind wtr', kind: 'Naturally alkaline water' },
  akLav: { file: 'alkind-lavender-3d.webp', W: 1280, H: 1400, x0: 0, y0: 0, c: { LT: [0, 0], MT: [640, 0], RT: [1280, 0], LB: [0, 1400], MB: [640, 1400], RB: [1280, 1400] }, top: '#d9d8e6', name: 'alKind wtr', kind: 'Naturally alkaline water' },
  akPh: { file: 'alkind-ph-3d.webp', W: 1280, H: 1400, x0: 0, y0: 0, c: { LT: [0, 0], MT: [640, 0], RT: [1280, 0], LB: [0, 1400], MB: [640, 1400], RB: [1280, 1400] }, top: '#e7eaee', name: 'alKind wtr', kind: 'Naturally alkaline water' },
  akVert: { file: 'alkind-vertical-3d.webp', W: 1280, H: 1400, x0: 0, y0: 0, c: { LT: [0, 0], MT: [640, 0], RT: [1280, 0], LB: [0, 1400], MB: [640, 1400], RB: [1280, 1400] }, top: '#e7eaee', name: 'alKind wtr', kind: 'Naturally alkaline water' },
  // Boxed Aqua (owner, 4 Dec 2026): mineral water panel
  baMin: { file: 'boxed-aqua-mineral-3d.webp', W: 1280, H: 1400, x0: 0, y0: 0, c: { LT: [0, 0], MT: [640, 0], RT: [1280, 0], LB: [0, 1400], MB: [640, 1400], RB: [1280, 1400] }, top: '#dbe7ee', name: 'Boxed Aqua', kind: 'Natural mineral water' },
};
// Face corners relative to (x0,y0). Every render comes from one mockup, so these hold for all SKUs.
const C = { LT: [3, 264], MT: [235, 245], RT: [624, 257], LB: [3, 1453], MB: [235, 1491], RB: [624, 1465] };

/* ---------- Carton dimensions (w = 1) ---------- */
const BODY_H = 2.7, ROOF = 0.36, FIN = 0.19;
const Y0 = -(BODY_H + ROOF + FIN) / 2, Y1 = Y0 + BODY_H, YR = Y1 + ROOF;
const clamp = (v, a = 0, b = 1) => Math.min(b, Math.max(a, v));
const sstep = (a, b, v) => { const t = clamp((v - a) / (b - a)); return t * t * (3 - 2 * t); };
const lerp = (a, b, t) => a + (b - a) * t;

function bodyGeometry(uvFront, uvSide) {
  const pos = [], uv = [], idx = [];
  const face = (P, Q) => {
    const nx = 6, ny = 12, base = pos.length / 3;
    for (let j = 0; j <= ny; j++) for (let i = 0; i <= nx; i++) {
      const s = i / nx, t = j / ny;
      for (let k = 0; k < 3; k++) pos.push(lerp(lerp(P[0][k], P[1][k], s), lerp(P[3][k], P[2][k], s), t));
      for (let k = 0; k < 2; k++) uv.push(lerp(lerp(Q[0][k], Q[1][k], s), lerp(Q[3][k], Q[2][k], s), t));
    }
    for (let j = 0; j < ny; j++) for (let i = 0; i < nx; i++) {
      const a = base + j * (nx + 1) + i, b = a + 1, c = a + nx + 1, d = c + 1;
      idx.push(a, c, b, b, c, d);
    }
  };
  const h = 0.5;
  face([[-h, Y1, h], [h, Y1, h], [h, Y0, h], [-h, Y0, h]], uvFront);       // front
  face([[h, Y1, -h], [-h, Y1, -h], [-h, Y0, -h], [h, Y0, -h]], uvFront);   // back
  face([[-h, Y1, -h], [-h, Y1, h], [-h, Y0, h], [-h, Y0, -h]], uvSide);    // left
  face([[h, Y1, h], [h, Y1, -h], [h, Y0, -h], [h, Y0, h]], uvSide);        // right
  const g = new THREE.BufferGeometry();
  g.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3));
  g.setAttribute('uv', new THREE.Float32BufferAttribute(uv, 2));
  g.setIndex(idx);
  g.computeVertexNormals();
  return g;
}

let ROOF_GEO, FIN_GEO, CAP_GEO, RING_GEO, BASE_GEO;
function sharedGeometry() {
  if (ROOF_GEO) return;
  const h = 0.5, A = [-h, Y1, h], A2 = [h, Y1, h], B = [-h, Y1, -h], B2 = [h, Y1, -h], R = [-h, YR, 0], R2 = [h, YR, 0];
  const V = [-h + 0.26, Y1 + ROOF * 0.42, 0], V2 = [h - 0.26, Y1 + ROOF * 0.42, 0];
  const tris = [A, A2, R2, A, R2, R, B2, B, R, B2, R, R2, A, V, B, A, R, V, B, V, R, A2, B2, V2, A2, V2, R2, B2, R2, V2];
  ROOF_GEO = new THREE.BufferGeometry();
  ROOF_GEO.setAttribute('position', new THREE.Float32BufferAttribute(tris.flat(), 3));
  ROOF_GEO.computeVertexNormals();

  const s = new THREE.Shape(), r = 0.05;
  s.moveTo(-h, 0); s.lineTo(h, 0); s.lineTo(h, FIN - r); s.quadraticCurveTo(h, FIN, h - r, FIN);
  s.lineTo(-h + r, FIN); s.quadraticCurveTo(-h, FIN, -h, FIN - r); s.closePath();
  FIN_GEO = new THREE.ExtrudeGeometry(s, { depth: 0.022, bevelEnabled: false });
  FIN_GEO.translate(0, YR - 0.002, -0.011);

  const teeth = 72, R0 = 0.165, gear = new THREE.Shape();
  for (let i = 0; i <= teeth; i++) {
    const a = (i / teeth) * Math.PI * 2, rad = R0 + (i % 2 ? 0.0035 : 0);
    i ? gear.lineTo(Math.cos(a) * rad, Math.sin(a) * rad) : gear.moveTo(Math.cos(a) * rad, Math.sin(a) * rad);
  }
  CAP_GEO = new THREE.ExtrudeGeometry(gear, { depth: 0.1, bevelEnabled: true, bevelSize: 0.012, bevelThickness: 0.012, bevelSegments: 3, curveSegments: 4 });
  CAP_GEO.rotateX(-Math.PI / 2);
  RING_GEO = new THREE.CylinderGeometry(0.19, 0.2, 0.018, 48);
  BASE_GEO = new THREE.PlaneGeometry(1, 1); BASE_GEO.rotateX(Math.PI / 2); BASE_GEO.translate(0, Y0, 0);
}
const CAP_MAT = () => new THREE.MeshStandardMaterial({ color: 0xe9e9e6, roughness: 0.42 });

function makeCarton(tex, top, uvFront, uvSide) {
  sharedGeometry();
  const g = new THREE.Group();
  const bodyMat = new THREE.MeshStandardMaterial({ map: tex, roughness: 0.62 });
  const topMat = new THREE.MeshStandardMaterial({ color: new THREE.Color(top), roughness: 0.62, flatShading: true, side: THREE.DoubleSide });
  const body = new THREE.Mesh(bodyGeometry(uvFront, uvSide), bodyMat);
  const roof = new THREE.Mesh(ROOF_GEO, topMat);
  const fin = new THREE.Mesh(FIN_GEO, topMat);
  const base = new THREE.Mesh(BASE_GEO, topMat);
  const capMat = CAP_MAT();
  const cap = new THREE.Group();
  cap.add(new THREE.Mesh(CAP_GEO, capMat), new THREE.Mesh(RING_GEO, capMat));
  const s = 0.56; // along the front slope
  cap.position.set(0.07, Y1 + ROOF * s, 0.5 * (1 - s));
  cap.quaternion.setFromUnitVectors(new THREE.Vector3(0, 1, 0), new THREE.Vector3(0, 0.5, ROOF).normalize());
  g.add(body, roof, fin, base, cap);
  g.traverse(o => { if (o.isMesh) o.userData.carton = g; });
  g.userData.mats = [bodyMat, topMat, capMat];
  g.userData.setDim = v => { bodyMat.color.setScalar(v * 1.08); topMat.color.set(top).multiplyScalar(v); capMat.color.setHex(0xe9e9e6).multiplyScalar(v); };
  g.userData.setTop = c => { top = c; topMat.color.set(c); };
  return g;
}

function skuCarton(key, tex) {
  const k = SKUS[key];
  const uv = ([x, y]) => [(k.x0 + x) / k.W, (k.y0 + y) / k.H]; // from the top: prints load unflipped (loadTextures)
  const F = k.c || C; // client mockups (Nov 2026) carry their own measured face corners
  const g = makeCarton(tex, k.top, [F.MT, F.RT, F.RB, F.MB].map(uv), [F.LT, F.MT, F.MB, F.LB].map(uv));
  g.userData.key = key;
  return g;
}

/* ---------- Stage: renderer + camera + loop ---------- */
const PHONE = innerWidth < 800;
let lastMove = performance.now();
['scroll', 'pointermove', 'pointerdown'].forEach(e => addEventListener(e, () => { lastMove = performance.now(); }, { passive: true }));
class Stage {
  constructor(canvas, { dist = 13, fov = 28, fallback = null } = {}) {
    this.canvas = canvas;
    this.fallback = fallback; // static image shown until the first 3D frame is drawn
    this.renderer = new THREE.WebGLRenderer({ canvas, alpha: true, antialias: true, powerPreference: 'high-performance' });
    this.pixelRatio = Math.min(window.devicePixelRatio, 1.5);
    this.renderer.setPixelRatio(this.pixelRatio);
    this.scene = new THREE.Scene();
    this.camera = new THREE.PerspectiveCamera(fov, 1, 0.1, 80);
    this.camera.position.z = dist;
    this.dist = dist;
    this.scene.add(new THREE.HemisphereLight(0xffffff, 0xb9b4ac, 2.35));
    const key = new THREE.DirectionalLight(0xffffff, 1.05); key.position.set(3, 4, 7); this.scene.add(key);
    this.sheen = new THREE.DirectionalLight(0xffffff, 0.5); this.sheen.position.set(-6, 2, 4); this.scene.add(this.sheen);
    this.ticks = [];
    this.running = false;
    this.visible = true;
    this.clock = new THREE.Clock();
    this.resize = this.resize.bind(this);
    this.loop = this.loop.bind(this);
    addEventListener('resize', this.resize);
    this.resize();
    if (window.ResizeObserver) new ResizeObserver(this.resize).observe(canvas);
  }
  resize() {
    const r = this.canvas.getBoundingClientRect();
    const w = Math.max(1, Math.round(r.width)), h = Math.max(1, Math.round(r.height));
    this.renderer.setSize(w, h, false);
    this.camera.aspect = w / h;
    this.camera.updateProjectionMatrix();
    this.w = w; this.h = h;
    this.viewH = 2 * this.dist * Math.tan(THREE.MathUtils.degToRad(this.camera.fov / 2));
    this.viewW = this.viewH * this.camera.aspect;
  }
  loop() {
    if (!this.running) return;
    requestAnimationFrame(this.loop);
    if (!this.visible || document.hidden) return;
    this.adapt();
    const t = this.clock.getElapsedTime();
    this.sheen.position.x = Math.sin(t * 0.5) * 7;
    for (const f of this.ticks) f(t);
    // Phones: 30 drawings a second are enough while nobody is scrolling or touching; full speed otherwise.
    this.n = (this.n || 0) + 1;
    if (PHONE && this.painted && this.n % 2 && performance.now() - lastMove > 400) return;
    this.renderer.render(this.scene, this.camera);
    if (!this.painted) {
      this.painted = true; performance.mark('gtp-first-3d-frame');
      if (this.fallback) this.fallback.classList.add('is-gone');
    }
  }
  // If the device can't keep up, draw fewer pixels rather than stutter. Only ever steps down.
  adapt() {
    const now = performance.now(), dt = now - (this.lastFrame || now);
    this.lastFrame = now;
    if (!dt || dt > 250) return; // tab was hidden or the page was busy loading, not a drawing problem
    this.frames = (this.frames || 0) + 1; this.spent = (this.spent || 0) + dt;
    if (this.frames < 45) return;
    const avg = this.spent / this.frames;
    this.frames = 0; this.spent = 0;
    if (avg > 26 && this.pixelRatio > 1) {
      this.pixelRatio = Math.max(1, this.pixelRatio - 0.25);
      this.renderer.setPixelRatio(this.pixelRatio);
      this.resize();
    }
  }
  start() { if (!this.running) { this.running = true; this.loop(); } }
  observe(el) {
    new IntersectionObserver(([e]) => { this.visible = e.isIntersecting; }, { rootMargin: '100px' }).observe(el);
  }
}

function loadTextures(stage, keys, onEach) {
  // Decode off the main thread where the browser can, so scrolling does not stall while prints arrive.
  const bmp = typeof createImageBitmap === 'function' && new THREE.ImageBitmapLoader();
  if (bmp) bmp.setOptions({ premultiplyAlpha: 'none' });
  const plain = new THREE.TextureLoader();
  const load = (url, ok, fail) => (bmp ? bmp.load(url, im => ok(new THREE.Texture(im)), undefined, () => plain.load(url, ok, undefined, fail)) : plain.load(url, ok, undefined, fail));
  const aniso = Math.min(4, stage.renderer.capabilities.getMaxAnisotropy());
  return Promise.all(keys.map(k => new Promise(res => {
    load(IMG + SKUS[k].file, t => {
      t.flipY = false; t.needsUpdate = true;
      t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = aniso; t.generateMipmaps = true;
      stage.renderer.initTexture(t); // upload as each arrives, not all in one long freeze at the first frame
      onEach && onEach(); res([k, t]);
    }, () => { onEach && onEach(); res([k, null]); });
  }))).then(pairs => Object.fromEntries(pairs));
}

// Second copies of the client mockups for the home ring (each carton needs its own key)
['wedding', 'hotel', 'cafe', 'corporate', 'run'].forEach(k => { SKUS[k + '2'] = SKUS[k]; });
SKUS.hotel3 = SKUS.hotel;

/* ---------- Home: the ring, the flood, the anatomy ---------- */
async function initHome(canvas) {
  const stage = new Stage(canvas, { fallback: document.querySelector('#hero .hero__fallback') });
  // Water only (owner, 19 Nov 2026): the hero sells water brands, so every carton in the ring is water. Same count as before.
  // Client mockups only (19 Nov 2026): five designs, repeated opposite each other to keep the ring at 11.
  const order = ['wedding', 'hotel', 'cafe', 'corporate', 'run', 'wedding2', 'hotel2', 'cafe2', 'corporate2', 'run2', 'hotel3'];
  let loaded = 0;
  const texs = await loadTextures(stage, order, () => {
    loaded++; document.dispatchEvent(new CustomEvent('gtp:progress', { detail: loaded / order.length }));
  });
  const cartons = order.filter(k => texs[k]).map(k => { const c = skuCarton(k, texs[k]); stage.scene.add(c); return c; });
  const byKey = Object.fromEntries(cartons.map(c => [c.userData.key, c]));

  const heroEl = document.querySelector('#hero');
  const appsEl = document.querySelector('#apps');
  const anatEl = document.querySelector('#anatomy');
  const floods = [...document.querySelectorAll('[data-flood]')];
  const panels = [...document.querySelectorAll('[data-panel]')];
  const dots = [...document.querySelectorAll('[data-app-dot]')];
  const backHero = document.querySelector('.stage-back__hero');
  const heroFront = document.querySelector('#hero .hero__ui');
  const nameEl = document.querySelector('[data-ring-name]');
  const kindEl = document.querySelector('[data-ring-kind]');

  // app index -> lead carton + two satellites
  const APPS = [
    { lead: 'aqua', sat: ['nice', 'klyn'] },
    { lead: 'wedding', sat: ['hotel', 'restaurant'] },
    { lead: 'mira', sat: ['spa', 'cafe'] },
    { lead: 'corporate', sat: ['run'] },
  ];
  const role = {};
  // Panels hidden (data-apps-skip): the ring just fades as the hero scrolls away, straight into the anatomy.
  const skipApps = appsEl.hasAttribute('data-apps-skip');
  if (!skipApps) APPS.forEach((a, i) => { role[a.lead] = { app: i, lead: true }; a.sat.forEach((s, n) => { role[s] = { app: i, n }; }); });

  /* Anatomy sheets */
  const sheets = new THREE.Group();
  stage.scene.add(sheets);
  const SHEET_H = BODY_H + ROOF + FIN;
  const makeSheet = (depth) => {
    const w = 1, h = SHEET_H, r = 0.035, s = new THREE.Shape();
    s.moveTo(-w / 2 + r, -h / 2); s.lineTo(w / 2 - r, -h / 2); s.quadraticCurveTo(w / 2, -h / 2, w / 2, -h / 2 + r);
    s.lineTo(w / 2, h / 2 - r); s.quadraticCurveTo(w / 2, h / 2, w / 2 - r, h / 2); s.lineTo(-w / 2 + r, h / 2);
    s.quadraticCurveTo(-w / 2, h / 2, -w / 2, h / 2 - r); s.lineTo(-w / 2, -h / 2 + r); s.quadraticCurveTo(-w / 2, -h / 2, -w / 2 + r, -h / 2);
    const g = new THREE.ExtrudeGeometry(s, { depth, bevelEnabled: false });
    g.translate(0, 0, -depth / 2);
    return g;
  };
  const sheetGeo = makeSheet(0.012);
  const boardGeo = makeSheet(0.075); // the paperboard is the thick structural layer, so it reads as a slab
  const paintCanvas = (w, h, fn) => {
    const c = document.createElement('canvas'); c.width = w; c.height = h; fn(c.getContext('2d'), w, h);
    const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; return t;
  };
  const uvFix = (geo) => { // extrude uvs are in world units: normalise to 0..1
    const uv = geo.attributes.uv, h = BODY_H + ROOF + FIN;
    for (let i = 0; i < uv.count; i++) uv.setXY(i, uv.getX(i) + 0.5, uv.getY(i) / h + 0.5);
    return geo;
  };
  uvFix(sheetGeo); uvFix(boardGeo);
  const printTex = paintCanvas(512, 1626, (x, w, h) => {
    const img = texs.aqua && texs.aqua.image, k = SKUS.aqua;
    x.fillStyle = k.top; x.fillRect(0, 0, w, h);
    const s = img ? img.width / k.W : 1; // the print may be the smaller phone size
    if (img) x.drawImage(img, (k.x0 + (k.c || C).MT[0]) * s, (k.y0 + (k.c || C).MT[1] + 8) * s, ((k.c || C).RT[0] - (k.c || C).MT[0]) * s, ((k.c || C).RB[1] - (k.c || C).RT[1] - 8) * s, 0, h * ((ROOF + FIN) / (BODY_H + ROOF + FIN)), w, h * (BODY_H / (BODY_H + ROOF + FIN)));
  });
  const foilTex = paintCanvas(256, 812, (x, w, h) => {
    const g = x.createLinearGradient(0, 0, w, h);
    ['#8f9499', '#eef1f3', '#a6abb0', '#fbfcfd', '#90959a', '#dfe3e6', '#9aa0a5'].forEach((c, i, a) => g.addColorStop(i / (a.length - 1), c));
    x.fillStyle = g; x.fillRect(0, 0, w, h);
  });
  const boardTex = paintCanvas(256, 812, (x, w, h) => {
    x.fillStyle = '#c8a877'; x.fillRect(0, 0, w, h);
    for (let i = 0; i < 2600; i++) {
      x.strokeStyle = `rgba(${Math.random() > 0.5 ? '90,62,30' : '245,225,190'},${Math.random() * 0.16})`;
      const px = Math.random() * w, py = Math.random() * h, a = Math.random() * 6.28, l = 3 + Math.random() * 12;
      x.beginPath(); x.moveTo(px, py); x.lineTo(px + Math.cos(a) * l, py + Math.sin(a) * l); x.stroke();
    }
  });
  // PE films are frosted with a crisp outline so they still read as sheets on the cream background
  const film = () => new THREE.MeshStandardMaterial({ color: 0xd4ecf5, transparent: true, opacity: 0.62, roughness: 0.12, depthWrite: false });
  const kraft = new THREE.MeshStandardMaterial({ map: boardTex, roughness: 0.9, transparent: true });
  const LAYERS = [
    { geo: sheetGeo, mat: film(), edge: 0x5f9db8 },
    { geo: boardGeo, mat: [new THREE.MeshStandardMaterial({ map: printTex, roughness: 0.5, transparent: true }), kraft] }, // print face + kraft edge
    { geo: sheetGeo, mat: film(), edge: 0x5f9db8 },
    { geo: sheetGeo, mat: new THREE.MeshStandardMaterial({ map: foilTex, roughness: 0.22, metalness: 0.12, transparent: true }), edge: 0x8b9095 },
    { geo: sheetGeo, mat: film(), edge: 0x5f9db8 },
  ];
  const sheetMeshes = LAYERS.map((L, i) => {
    const mesh = new THREE.Mesh(L.geo, L.mat);
    mesh.renderOrder = 10 - i;
    const mats = [].concat(L.mat);
    mesh.userData.mats = mats.map(m => ({ m, base: m.opacity }));
    if (L.edge) {
      const line = new THREE.LineSegments(new THREE.EdgesGeometry(L.geo, 30), new THREE.LineBasicMaterial({ color: L.edge, transparent: true }));
      mesh.add(line);
      mesh.userData.mats.push({ m: line.material, base: 1 });
    }
    sheets.add(mesh);
    return mesh;
  });
  // Fibre side of the board, visible from behind the stack
  const boardBack = new THREE.Mesh(sheetGeo, kraft);
  sheets.add(boardBack);
  sheets.visible = false;
  const callouts = document.querySelector('[data-anat-callouts]');
  const tags = [...document.querySelectorAll('[data-anat-tag]')];
  const leaders = callouts ? [...callouts.querySelectorAll('line')] : [];
  const dotsEl = callouts ? [...callouts.querySelectorAll('circle')] : [];
  const tagPt = new THREE.Vector3();

  /* Scroll state */
  const S = { intro: 0, ring: 0, active: 0, app: -0.55, anat: 0, rot: 0, drag: 0, mx: 0, my: 0 };
  const T = { hero: null, apps: null, anat: null };
  T.hero = ScrollTrigger.create({ trigger: heroEl, start: 'top top', end: 'bottom top' });
  T.apps = ScrollTrigger.create({ trigger: appsEl, start: 'top top', endTrigger: anatEl, end: 'top top' });
  T.anat = ScrollTrigger.create({ trigger: anatEl, start: 'top top', end: 'bottom bottom' });
  ScrollTrigger.create({
    trigger: '.stage-zone', start: 'top bottom', end: 'bottom top',
    onToggle: self => { stage.visible = self.isActive; },
  });
  gsap.to(S, { intro: 1, duration: 2.1, ease: 'power3.out', delay: 0.25 });

  /* Pointer */
  const ray = new THREE.Raycaster(), ptr = new THREE.Vector2(9, 9);
  let hovered = null, downX = null;
  addEventListener('pointermove', e => {
    S.mx = (e.clientX / innerWidth) * 2 - 1; S.my = (e.clientY / innerHeight) * 2 - 1;
    ptr.set(S.mx, -S.my);
    if (downX !== null) { S.drag += (e.clientX - downX) * 0.0045; downX = e.clientX; }
  }, { passive: true });
  addEventListener('pointerdown', e => {
    if (T.hero.progress < 0.3 && !e.target.closest('a,button,input,label')) downX = e.clientX;
  }, { passive: true });
  addEventListener('pointerup', () => { downX = null; }, { passive: true });
  addEventListener('click', e => {
    if (!hovered || e.target.closest('a,button,input,label,header,nav') || T.hero.progress > 0.3) return;
    const r = role[hovered.userData.key];
    if (r && window.GTP && window.GTP.scrollTo) {
      const start = T.apps.start, span = T.apps.end - T.apps.start;
      window.GTP.scrollTo(start + span * ((r.app + 0.55) / 4.55));
    }
  });

  // Phones stack the copy under the carton: fit the lead carton into the space between the
  // header and the tallest panel so it never covers the text.
  const anatCopy = anatEl.querySelector('.anat__copy');
  const appsSticky = appsEl.querySelector('.apps__sticky');
  const anatSticky = anatEl.querySelector('.anat__sticky');
  const mBox = { cy: 0, scale: 0.72 }, aBox = { cy: 0, scale: 0.6 }, hBox = { cy: 0.22, scale: 0.8 };
  // fit a carton (about `h` units tall at scale 1) into the band between two screen y's
  const fitBox = (box, top, bottom, maxScale, h = 3.6) => {
    const u = stage.viewH / stage.h;
    box.cy = (stage.h / 2 - (top + bottom) / 2) * u;
    box.scale = Math.min(maxScale, ((bottom - top) * u) / h);
  };
  const fitAbove = (box, copyTop, maxScale) => fitBox(box, 64, Math.max(copyTop - 14, stage.h * 0.4), maxScale);
  // Desktop hero: the ring sits in the clear band between the headline and the copy below
  const giant = document.querySelector('.hero__giant');
  const heroCopy = heroFront && heroFront.querySelector('.hero__copy');
  const heroCap = heroFront && heroFront.querySelector('.hero__caption');
  const measure = () => {
    fitAbove(mBox, Math.min(...panels.map(p => p.offsetTop)), 0.72);
    if (anatCopy) fitAbove(aBox, anatCopy.offsetTop, 0.6);
    if (giant && heroCopy) {
      const fs = parseFloat(getComputedStyle(giant).fontSize);
      const top = giant.offsetTop + giant.offsetHeight + fs * 0.12;
      const capTop = heroCap && heroCap.offsetParent ? heroCap.offsetTop : Infinity;
      const bottom = Math.max(Math.min(heroCopy.offsetTop, capTop) - 24, top + stage.h * 0.3);
      fitBox(hBox, top, bottom, 0.72, 4.3); // 4.3: the nearest cartons render larger and lower than the ring centre
    }
  };
  measure();
  addEventListener('resize', measure);
  ScrollTrigger.addEventListener('refresh', measure);
  if (document.fonts) document.fonts.ready.then(measure);

  const tmpQ = new THREE.Quaternion();
  let last = '';
  stage.ticks.push(t => {
    const mobile = stage.camera.aspect < 0.95;
    S.ring += (T.hero.progress - S.ring) * 0.12;
    const targetApp = skipApps ? 3.3 + T.hero.progress * 0.32 + T.apps.progress * 0.38 : -0.55 + T.apps.progress * 4.55;
    S.app += (targetApp - S.app) * 0.12;
    S.anat += (T.anat.progress - S.anat) * 0.12;
    S.active += (sstep(0.15, 0.85, T.hero.progress) - S.active) * 0.12;
    S.rot += 0.0016 * (1 - S.ring);
    const ringAngle = S.rot + S.drag + S.mx * 0.14;
    // phones: when the last panel scrolls away, carry the cartons up with it instead of letting the copy slide through them
    const lift = mobile ? Math.max(0, -appsSticky.getBoundingClientRect().top) * stage.viewH / stage.h : 0;

    /* hit test (hero only) */
    hovered = null;
    if (T.hero.progress < 0.3 && !mobile) {
      ray.setFromCamera(ptr, stage.camera);
      const hit = ray.intersectObjects(cartons, true)[0];
      hovered = hit ? hit.object.userData.carton : null;
    }
    document.documentElement.classList.toggle('ring-hover', !!hovered);

    /* ring + app poses */
    const R = mobile ? Math.min(stage.viewW * 0.62, 3.4) : Math.min(stage.viewW * 0.43, 5.2);
    // Every screen shape: fit the ring into the clear band under the headline, so cartons never cover the words.
    const ringScale = mobile ? Math.min(0.56, hBox.scale) : hBox.scale;
    let front = null, frontZ = -Infinity;
    cartons.forEach((c, i) => {
      const th = (i / cartons.length) * Math.PI * 2 + ringAngle + Math.PI * 0.65;
      const cs = Math.cos(th), sn = Math.sin(th);
      const intro = sstep(i * 0.035, 0.55 + i * 0.035, S.intro);
      const rx = sn * R * (1 + S.ring * 0.9);
      const rz = cs * R - R + 1.2 - S.ring * 1.2;
      const ry = hBox.cy + Math.sin(t * 0.55 + i * 1.7) * 0.12 - (1 - intro) * 7 + (S.my * -0.08);
      let px = rx, py = ry, pz = rz, sc = ringScale * (hovered === c ? 1.1 : 1);
      let rotY = th * 0.5 - 0.52 + Math.sin(t * 0.35 + i) * 0.2 + (1 - intro) * 3;
      let rotX = Math.sin(t * 0.3 + i * 2.1) * 0.05 + 0.06, rotZ = Math.sin(t * 0.42 + i * 1.3) * 0.09;
      let dim = lerp(0.32, 1, sstep(-0.5, 0.75, cs));
      if (hovered === c) dim = 1;
      if (cs > frontZ) { frontZ = cs; front = c; }

      // app choreography
      const r = role[c.userData.key];
      let vis = 1 - sstep(0.55, 0.98, S.ring);
      if (r) {
        const e = S.app - r.app;
        const hold = 0.34;
        // fully off-screen by |e| = 0.7, so the next app's cartons stay out of view while this panel is read
        const out = sstep(hold, 0.7, Math.abs(e));
        const dir = e < 0 ? -1 : 1;
        const firstIn = r.app === 0 && e < 0; // first app rises straight out of the ring
        const leadScale = mobile ? mBox.scale : Math.min(1.34, stage.viewH / 4.5);
        const cx = mobile ? 0 : stage.viewW * 0.17;
        const cy = mobile ? mBox.cy + lift : -0.02;
        // desktop cartons travel vertically; on phones they slide sideways so they never cross the copy below
        const slide = (dist) => (firstIn ? 0 : dir * out * dist);
        const offX = mobile && !firstIn ? -dir * sstep(hold, 0.8, Math.abs(e)) * (stage.viewW * 0.5 + 2) : 0;
        let ax, ay, az, as, aRy;
        if (r.lead) {
          ax = cx + Math.sin(t * 0.5) * 0.04 + offX;
          ay = cy + Math.sin(t * 0.8) * 0.05 + (mobile ? 0 : slide(7.4));
          az = 0.6 + (S.my * -0.06);
          as = leadScale * (1 - Math.abs(e) * 0.06);
          aRy = -0.5 + e * 3.6 + S.mx * 0.32 + t * 0.06;
        } else {
          const side = r.n ? 1 : -1;
          ax = cx + side * (mobile ? 1.55 : 1.8) + Math.sin(t * 0.4 + r.n) * 0.08 + offX;
          ay = cy - (r.n ? 0.5 : -0.65) * (mobile ? 0.6 : 1) + (mobile ? 0 : slide(9.5)) + Math.sin(t * 0.6 + r.n * 2) * 0.1;
          az = -3 - r.n * 0.6;
          as = (mobile ? 0.42 * mBox.scale / 0.72 : 0.72) * Math.min(1, stage.viewH / 5.2);
          aRy = 0.4 * side + e * 2.2 + t * 0.12;
        }
        const k = S.active;
        px = lerp(px, ax, k); py = lerp(py, ay, k); pz = lerp(pz, az, k); sc = lerp(sc, as, k);
        rotY = lerp(rotY, aRy, k);
        rotX = lerp(rotX, r.lead ? 0.1 + S.my * 0.05 : 0.14, k);
        rotZ = lerp(rotZ, r.lead ? Math.sin(t * 0.5) * 0.04 + e * 0.32 : 0.14 * (r.n ? -1 : 1), k);
        dim = lerp(dim, r.lead ? 1 : 0.92, k);
        const appVis = (Math.abs(e) < 1.05 || (r.app === 0 && e < 0)) ? 1 : 0;
        vis = lerp(vis > 0 ? 1 : 0, appVis, k > 0.02 ? 1 : 0);
      }
      c.visible = vis > 0.01 && S.intro > 0.001 && S.app < 4.2;
      c.position.set(px, py, pz);
      const scale = sc * (r ? 1 : Math.max(0.0001, 1 - sstep(0.5, 1, S.ring)));
      c.scale.setScalar(Math.max(0.0001, scale * lerp(0.6, 1, intro)));
      c.rotation.set(rotX, rotY, rotZ);
      c.userData.setDim(dim);
    });

    /* ring caption */
    const lab = hovered || front;
    if (lab && nameEl && lab.userData.key !== last && S.ring < 0.5) {
      last = lab.userData.key;
      nameEl.textContent = SKUS[last].name; kindEl.textContent = SKUS[last].kind;
    }

    /* hero DOM */
    if (backHero) {
      const p = S.ring;
      backHero.style.transform = `translate3d(0,${-p * 18}vh,0) scale(${1 + p * 0.12})`;
      backHero.style.opacity = 1 - sstep(0.25, 0.8, p);
    }
    if (heroFront) heroFront.style.opacity = 1 - sstep(0, 0.45, S.ring);

    /* flood circles: 4 apps + paper */
    floods.forEach((f, i) => {
      const e = S.app - i;
      const rad = sstep(-0.5, -0.06, e) * 150;
      const x = mobile ? 50 : 63, y = mobile ? 30 : 50;
      f.style.clipPath = `circle(${rad.toFixed(2)}vmax at ${x}% ${y}%)`;
      f.style.visibility = rad > 0 ? 'visible' : 'hidden';
      const word = f.firstElementChild;
      if (word) word.style.transform = `translate3d(0,${(-e * 22).toFixed(2)}vh,0)`;
    });

    /* panels */
    panels.forEach((pn, i) => {
      const e = S.app - i, a = 1 - sstep(0.26, 0.42, Math.abs(e));
      pn.style.opacity = a;
      pn.style.transform = `translate3d(0,${(-e * 90).toFixed(1)}px,0)`;
      const on = a > 0.5;
      if (pn.dataset.on !== String(on)) { pn.dataset.on = on; pn.style.visibility = a > 0.01 ? 'visible' : 'hidden'; pn.inert = !on; }
      else if (a <= 0.01) pn.style.visibility = 'hidden'; else pn.style.visibility = 'visible';
    });
    const curApp = Math.round(clamp(S.app, 0, 3));
    dots.forEach((d, i) => d.classList.toggle('is-on', i === curApp));

    /* anatomy sheets */
    const e4 = S.app - 4;
    const entry = sstep(-0.42, 0, e4);
    sheets.visible = entry > 0.001;
    if (sheets.visible) {
      const fan = sstep(0.02, 0.5, S.anat);
      const sc = mobile ? aBox.scale : Math.min(0.98, stage.viewH / 5.8);
      // phones: slide in from the right, above the copy; desktop: rise from below beside it
      // when the section scrolls away, carry the stack up with its copy instead of leaving it pinned under the next section
      const outLift = Math.max(0, -anatSticky.getBoundingClientRect().top) * stage.viewH / stage.h;
      if (mobile) sheets.position.set((1 - entry) * (stage.viewW * 0.5 + 2), aBox.cy + outLift, 0);
      else sheets.position.set(stage.viewW * 0.2, (1 - entry) * -7.5 - 0.15 + outLift, 0);
      // turn side-on as it fans out, so the stack reads as an exploded technical view
      sheets.rotation.set(0.16 + S.my * 0.03, -0.3 - fan * (mobile ? 0.55 : 0.72) + S.mx * 0.06, 0.03 - fan * 0.03);
      sheets.scale.setScalar(sc);
      // the layer named in the list lifts out of the stack while the others fade back
      const his = sheetMeshes.map((m, i) => sstep(0.42 + i * 0.1, 0.48 + i * 0.1, S.anat) * (1 - sstep(0.52 + i * 0.1, 0.58 + i * 0.1, S.anat)));
      const anyHi = Math.max(...his);
      sheetMeshes.forEach((m, i) => {
        m.position.z = (2 - i) * (0.02 + fan * (mobile ? 0.6 : 0.88));
        m.position.y = his[i] * 0.55;
        const f = 1 - anyHi * (1 - his[i]) * 0.65;
        m.userData.mats.forEach(o => { o.m.opacity = o.base * f; });
      });
      boardBack.position.copy(sheetMeshes[1].position); boardBack.position.z -= 0.04;
      // desktop callouts: a dot near each sheet's top edge, a leader line, and an ordered label column to the right
      if (!mobile && callouts) {
        sheets.updateMatrixWorld();
        // anchors step down the right edges (front sheet highest), matching the label order so leaders don't cross
        const pts = sheetMeshes.map((m, i) => {
          m.localToWorld(tagPt.set(0.46, (SHEET_H / 2) * (0.5 - i * 0.2), 0.04)).project(stage.camera);
          return [(tagPt.x + 1) / 2 * stage.w, (1 - tagPt.y) / 2 * stage.h];
        });
        const colX = Math.min(Math.max(...pts.map(p => p[0])) + 80, stage.w - 230);
        const midY = pts.reduce((s, p) => s + p[1], 0) / pts.length;
        tags.forEach((tag, i) => {
          const ly = midY + (i - 2) * 50;
          tag.style.transform = `translate3d(${colX.toFixed(1)}px,${ly.toFixed(1)}px,0)`;
          tag.classList.toggle('is-on', his[i] > 0.5);
          const [ax, ay] = pts[i], ln = leaders[i], dot = dotsEl[i];
          if (ln) { ln.setAttribute('x1', ax.toFixed(1)); ln.setAttribute('y1', ay.toFixed(1)); ln.setAttribute('x2', colX.toFixed(1)); ln.setAttribute('y2', ly.toFixed(1)); }
          if (dot) { dot.setAttribute('cx', ax.toFixed(1)); dot.setAttribute('cy', ay.toFixed(1)); }
        });
        callouts.style.opacity = sstep(0.6, 1, fan) * entry;
      }
    }
    if (callouts && (mobile || !sheets.visible)) callouts.style.opacity = 0;
    if (window.GTP) window.GTP.anat = +S.anat.toFixed(3);
  });
  tmpQ.identity();
  stage.start();
  document.dispatchEvent(new CustomEvent('gtp:ready'));
  ScrollTrigger.refresh();
}

/* ---------- Page hero: one lead carton + satellites, scroll spin ---------- */
async function initSpinner(canvas) {
  const keys = canvas.dataset.cartons.split(',');
  const stage = new Stage(canvas, { dist: 11, fallback: canvas.parentElement.querySelector('.ahero__fallback') });
  stage.observe(canvas);
  const texs = await loadTextures(stage, keys);
  const cs = keys.filter(k => texs[k]).map(k => { const c = skuCarton(k, texs[k]); stage.scene.add(c); return c; });
  const S = { in: 0, mx: 0, my: 0, sp: 0 };
  gsap.to(S, { in: 1, duration: 1.8, ease: 'expo.out', delay: 0.15 });
  addEventListener('pointermove', e => { S.mx = (e.clientX / innerWidth) * 2 - 1; S.my = (e.clientY / innerHeight) * 2 - 1; }, { passive: true });
  const st = ScrollTrigger.create({ trigger: canvas.closest('section') || canvas, start: 'top top', end: 'bottom top' });
  stage.ticks.push(t => {
    S.sp += (st.progress - S.sp) * 0.1;
    const mobile = stage.camera.aspect < 0.9;
    cs.forEach((c, i) => {
      if (i === 0) {
        const fit = Math.min(1.3, stage.viewH / 4.1, stage.viewW / 2.1);
        c.position.set(Math.sin(t * 0.5) * 0.04, -0.04 + Math.sin(t * 0.8) * 0.05 + (1 - S.in) * -7 + S.sp * 1.1, 0.4);
        c.scale.setScalar(fit);
        c.rotation.set(0.1 + S.my * 0.05, -0.5 + (1 - S.in) * 5 + S.sp * 3.6 + S.mx * 0.3 + t * 0.06, Math.sin(t * 0.5) * 0.04);
      } else {
        const side = i % 2 ? -1 : 1;
        const spread = Math.min(stage.viewW * 0.36, 2.4);
        c.position.set(side * spread + Math.sin(t * 0.4 + i) * 0.08, (i % 2 ? 0.5 : -0.6) + Math.sin(t * 0.7 + i) * 0.1 + (1 - S.in) * -9 + S.sp * (1.8 + i * 0.5), -3 - i * 0.3);
        c.scale.setScalar(Math.min(0.74, stage.viewH / 6.6));
        c.rotation.set(0.14, 0.42 * side + t * 0.12 + S.sp * 2, -0.14 * side);
      }
    });
  });
  stage.start();
}


/* ---------- Home: water portfolio, one lead carton per panel (same motion language as the hero panels) ---------- */
async function initWater(canvas) {
  const sec = canvas.closest('[data-wport]');
  const PANELS = [
    { lead: 'aqua', sat: ['aqua'] }, // purified water: a carton that says packaged drinking water (26 Dec 2026)
    { lead: 'baMin', sat: ['baMin'] }, // one brand per slide (owner, 26 Dec 2026)
    { lead: 'spa', sat: ['spa'] }, // minerals added, so not a naturally alkaline carton
    { lead: 'akPh', sat: ['akVert', 'akPh'] },
    { lead: 'knVol', sat: ['knArt'] },
  ];
  const stage = new Stage(canvas, { dist: 11 });
  stage.observe(sec);
  const keys = [...new Set(PANELS.flatMap(p => [p.lead, ...p.sat]))];
  const texs = await loadTextures(stage, keys);
  // every panel gets its own carton meshes, so a satellite can sit in two panels at once during a swap
  const sets = PANELS.map(p => [p.lead, ...p.sat].filter(k => texs[k]).map((k, n) => {
    const c = skuCarton(k, texs[k]); c.visible = false; c.userData.n = n; stage.scene.add(c); return c;
  }));
  const N = PANELS.length, st = { S: -1.7, mx: 0, my: 0 };
  addEventListener('pointermove', e => { st.mx = (e.clientX / innerWidth) * 2 - 1; st.my = (e.clientY / innerHeight) * 2 - 1; }, { passive: true });
  stage.ticks.push(t => {
    const target = typeof sec.wS === 'number' ? sec.wS : -1.7; // main.js owns the scroll clock
    st.S += (target - st.S) * 0.14;
    const mobile = stage.camera.aspect < 0.9;
    const fit = mobile ? Math.min(0.62, stage.viewH / 9.6) : Math.min(1.25, stage.viewH / 4.4);
    const cx = mobile ? 0 : stage.viewW * 0.21, cy = mobile ? stage.viewH * 0.24 : -0.15;
    sets.forEach((cs, i) => {
      const e = st.S - i;
      cs.forEach(c => {
        const n = c.userData.n, lead = n === 0;
        const vis = Math.abs(e) < (lead ? 0.75 : 0.62);
        c.visible = vis;
        if (!vis) return;
        if (lead) {
          c.position.set(cx + Math.sin(t * 0.5) * 0.04, cy + e * stage.viewH * 0.95 + Math.sin(t * 0.8) * 0.05, 0.4);
          c.scale.setScalar(fit * (1 - Math.min(0.2, Math.abs(e) * 0.3)));
          c.rotation.set(0.1 + st.my * 0.05, -0.55 + e * 2.6 + st.mx * 0.3 + t * 0.08, -e * 0.25 + Math.sin(t * 0.5) * 0.03);
        } else {
          const side = n % 2 ? -1 : 1, spread = mobile ? stage.viewW * 0.32 : Math.min(stage.viewW * 0.12, 1.6);
          c.position.set(cx + side * spread + Math.sin(t * 0.4 + n) * 0.08, cy + (side > 0 ? 0.55 : -0.5) * fit + e * stage.viewH * (1.25 + n * 0.2) + Math.sin(t * 0.7 + n) * 0.08, -3 - n * 0.4);
          c.scale.setScalar(fit * 0.58);
          c.rotation.set(0.14, 0.42 * side + t * 0.12 + e * 1.6, -0.14 * side);
        }
      });
    });
    if (!sec.classList.contains('is-3d')) sec.classList.add('is-3d');
  });
  stage.start();
}

/* ---------- Configurator: type a brand, see it printed ---------- */
const ART = 1024;
function ink(hex) {
  const n = parseInt(hex.slice(1), 16), L = (0.299 * (n >> 16 & 255) + 0.587 * (n >> 8 & 255) + 0.114 * (n & 255)) / 255;
  return L > 0.6 ? '#101311' : '#ffffff';
}
function shade(hex, f) {
  const n = parseInt(hex.slice(1), 16), c = s => Math.max(0, Math.min(255, Math.round((n >> s & 255) * f)));
  return `rgb(${c(16)},${c(8)},${c(0)})`;
}
function fitText(x, text, maxW, maxH, weight = 900) {
  let sz = 400;
  x.font = `${weight} ${sz}px Archivo, "Arial Narrow", sans-serif`;
  const m = x.measureText(text);
  return { sz, sx: Math.min(maxW / Math.max(1, m.width), 40), sy: maxH / (sz * 0.72) };
}
function drawFace(x, s, side) {
  const W = ART, H = ART * 2, c = s.color, fg = ink(c), name = (s.brand || 'YOUR BRAND').slice(0, 22);
  const product = { water: 'Packaged drinking water', milk: 'Fresh milk', oil: 'Edible oil', soap: 'Liquid soap', other: 'Your product' }[s.product] || 'Packaged drinking water';
  x.save();
  x.fillStyle = c; x.fillRect(0, 0, W, H);
  if (s.layout === 'poster') {
    // giant name running up the face, like the FROSH sample
    x.save();
    x.translate(side ? W * 0.68 : W * 0.88, H * 0.97);
    x.rotate(-Math.PI / 2);
    const f = fitText(x, name.toUpperCase(), H * 0.94, W * (side ? 0.46 : 0.6));
    x.scale(Math.min(f.sx, f.sy * 0.9) , f.sy);
    x.fillStyle = s.color === '#f4f043' ? '#101311' : (fg === '#ffffff' ? '#fff27a' : '#101311');
    x.textBaseline = 'alphabetic';
    x.fillText(name.toUpperCase(), 0, 0);
    x.restore();
    x.fillStyle = fg; x.font = '500 54px Fraunces, serif'; x.textAlign = 'left';
    if (!side) {
      x.save(); x.translate(W * 0.13, H * 0.88); x.rotate(-Math.PI / 2); x.font = 'italic 300 74px Fraunces, serif'; x.fillText(product, 0, 0); x.restore();
    }
  } else if (s.layout === 'scenic') {
    const sky = x.createLinearGradient(0, 0, 0, H * 0.6);
    sky.addColorStop(0, c); sky.addColorStop(1, shade(c, 1.35));
    x.fillStyle = sky; x.fillRect(0, 0, W, H);
    const range = (y, amp, col, ph) => {
      x.fillStyle = col; x.beginPath(); x.moveTo(0, H);
      for (let i = 0; i <= 24; i++) {
        const px = (i / 24) * W;
        x.lineTo(px, y + Math.sin(i * 0.9 + ph) * amp + Math.sin(i * 0.37 + ph * 2) * amp * 0.8);
      }
      x.lineTo(W, H); x.closePath(); x.fill();
    };
    range(H * 0.5, 62, shade(c, 0.86), side ? 1 : 0);
    range(H * 0.57, 54, shade(c, 0.68), side ? 2.4 : 1.2);
    range(H * 0.66, 40, shade(c, 0.5), side ? 3.8 : 2.6);
    x.fillStyle = 'rgba(255,255,255,.14)';
    for (let i = 0; i < 7; i++) x.fillRect(W * 0.08 * i, H * (0.72 + i * 0.012), W * 0.5, 5);
    range(H * 0.8, 26, shade(c, 0.34), side ? 5 : 4);
    x.fillStyle = ink(shade(c, 1.1).replace(/rgb\((\d+),(\d+),(\d+)\)/, (_, r, g, b) => '#' + [r, g, b].map(v => (+v).toString(16).padStart(2, '0')).join('')));
    x.textAlign = 'center';
    const f = fitText(x, name, W * 0.82, 170);
    x.save(); x.translate(W / 2, H * (s.logo ? 0.31 : 0.2)); x.scale(Math.min(f.sx, 0.72), Math.min(f.sx, 0.72)); x.fillStyle = '#fff'; x.fillText(name, 0, 0); x.restore();
    x.fillStyle = '#fff'; x.font = 'italic 300 76px Fraunces, serif'; x.fillText(side ? 'pure & simple' : product, W / 2, H * 0.93);
  } else { // badge
    x.fillStyle = '#ffffff'; x.fillRect(0, H * 0.28, W, H * 0.72);
    x.fillStyle = c; x.fillRect(0, 0, W, H * 0.28);
    x.fillStyle = fg; x.textAlign = 'left'; x.font = 'italic 300 66px Fraunces, serif';
    product.split(' ').forEach((w, i) => x.fillText(w, W * 0.1, H * 0.1 + i * 76));
    x.fillStyle = c; x.beginPath();
    const cx = W / 2, cy = H * 0.56, r = W * 0.34;
    x.arc(cx, cy, r, 0, Math.PI * 2); x.fill();
    x.beginPath(); x.moveTo(cx - r * 0.72, cy - r * 0.7); x.quadraticCurveTo(cx, cy - r * 1.9, cx, cy - r * 1.9); x.quadraticCurveTo(cx, cy - r * 1.9, cx + r * 0.72, cy - r * 0.7); x.fill();
    x.textAlign = 'center';
    x.fillStyle = fg;
    if (!s.logo) {
      const f = fitText(x, name, r * 1.7, 150);
      x.save(); x.translate(cx, cy + 40); const sc = Math.min(f.sx, 0.55); x.scale(sc, sc); x.fillText(name, 0, 0); x.restore();
    }
    x.fillStyle = '#101311'; x.font = '800 150px Archivo, sans-serif'; x.textAlign = 'left';
    x.font = '500 50px "DM Mono", monospace'; x.fillText('74% PAPERBOARD', W * 0.1, H * 0.93);
  }
  if (s.logo) {
    const im = s.logo, box = W * 0.5, k = Math.min(box / im.width, box / im.height), w = im.width * k, h = im.height * k;
    const ly = s.layout === 'badge' ? H * 0.56 - h / 2 : s.layout === 'scenic' ? H * 0.2 - h / 2 : H * 0.07;
    const lx = s.layout === 'poster' ? W * 0.06 : W / 2 - w / 2;
    x.drawImage(im, lx, ly, w, h);
  }
  x.restore();
}

async function initConfigurator(root) {
  const canvas = root.querySelector('canvas');
  const stage = new Stage(canvas, { dist: 11, fallback: root.querySelector('.conf__fallback') });
  stage.observe(canvas);
  const art = document.createElement('canvas'); const K = PHONE ? 0.5 : 1; art.width = ART * 2 * K; art.height = ART * 2 * K;
  const ctx = art.getContext('2d');
  const tex = new THREE.CanvasTexture(art);
  tex.colorSpace = THREE.SRGBColorSpace; tex.anisotropy = stage.renderer.capabilities.getMaxAnisotropy();
  const carton = makeCarton(tex, '#1fa8e0',
    [[0, 1], [0.5, 1], [0.5, 0], [0, 0]],
    [[0.5, 1], [1, 1], [1, 0], [0.5, 0]]);
  stage.scene.add(carton);

  const qs = new URLSearchParams(location.search);
  const state = {
    brand: qs.get('brand') || root.dataset.brand || '',
    color: qs.get('color') || root.dataset.color || '#0e9fd8',
    layout: qs.get('layout') || 'poster',
    product: qs.get('product') || root.dataset.product || 'water',
    size: qs.get('size') || '500',
    logo: null,
    ...((window.GTP && window.GTP.mock) || {}), // chosen while the 3D was still loading
  };
  { const typed = root.querySelector('[name=brand]'); if (typed && typed.value) state.brand = typed.value; }
  const SCALE = { 250: 0.7, 300: 0.74, 330: 0.76, 500: 0.84, 600: 0.88, 750: 0.93, 1000: 1 };
  const paint = () => {
    ctx.setTransform(K, 0, 0, K, 0, 0);
    ctx.save(); drawFace(ctx, state, false); ctx.restore();
    ctx.save(); ctx.translate(ART, 0); ctx.beginPath(); ctx.rect(0, 0, ART, ART * 2); ctx.clip(); drawFace(ctx, state, true); ctx.restore();
    tex.needsUpdate = true;
    carton.userData.setTop(state.layout === 'badge' ? state.color : state.color);
    root.dispatchEvent(new CustomEvent('gtp:mock', { bubbles: true, detail: { ...state, logo: undefined } }));
  };
  if (document.fonts && document.fonts.load) {
    await Promise.all(['900 40px Archivo', 'italic 300 40px Fraunces', '500 40px "DM Mono"'].map(f => document.fonts.load(f).catch(() => 0)));
  }
  paint();

  /* controls: any [name] inside root binds to state */
  const input = root.querySelector('[name=brand]');
  if (input) { if (state.brand) input.value = state.brand; input.addEventListener('input', () => { state.brand = input.value; paint(); }); }
  root.querySelectorAll('[data-set]').forEach(btn => {
    const key = btn.dataset.set, val = btn.dataset.value;
    const sync = () => btn.setAttribute('aria-pressed', String(state[key] === val));
    sync();
    btn.addEventListener('click', () => {
      state[key] = val;
      root.querySelectorAll(`[data-set="${key}"]`).forEach(b => b.setAttribute('aria-pressed', String(b.dataset.value === val)));
      paint();
      if (key === 'size') gsap.to(S, { scale: SCALE[val] || 1, duration: 0.7, ease: 'back.out(1.8)' });
      if (key !== 'size') gsap.fromTo(S, { pop: 1 }, { pop: 0, duration: 0.8, ease: 'power3.out' });
    });
  });
  const colorInput = root.querySelector('[name=color]');
  if (colorInput) colorInput.addEventListener('input', () => {
    state.color = colorInput.value; root.querySelectorAll('[data-set="color"]').forEach(b => b.setAttribute('aria-pressed', 'false')); paint();
  });
  const file = root.querySelector('[name=logo]');
  if (file) file.addEventListener('change', () => {
    const f = file.files && file.files[0]; if (!f) return;
    const img = new Image();
    img.onload = () => { state.logo = img; paint(); };
    img.src = URL.createObjectURL(f); // stays in the browser; nothing is uploaded
  });
  // External form fields can drive the mock (lead page)
  document.addEventListener('gtp:mock-set', e => {
    Object.assign(state, e.detail); paint();
    if (e.detail.size) gsap.to(S, { scale: SCALE[e.detail.size] || 1, duration: 0.7, ease: 'back.out(1.8)' });
  });

  const S = { in: 0, drag: 0, vel: 0, mx: 0, my: 0, scale: SCALE[state.size] || 0.84, pop: 0 };
  gsap.to(S, { in: 1, duration: 1.8, ease: 'expo.out' });
  let down = null;
  canvas.style.touchAction = 'pan-y';
  canvas.addEventListener('pointerdown', e => { down = e.clientX; canvas.setPointerCapture(e.pointerId); });
  canvas.addEventListener('pointermove', e => { if (down !== null) { S.vel = (e.clientX - down) * 0.012; S.drag += S.vel; down = e.clientX; } });
  canvas.addEventListener('pointerup', () => { down = null; });
  addEventListener('pointermove', e => { S.mx = (e.clientX / innerWidth) * 2 - 1; S.my = (e.clientY / innerHeight) * 2 - 1; }, { passive: true });
  stage.ticks.push(t => {
    if (down === null) { S.vel *= 0.94; S.drag += S.vel + 0.0035; }
    const fit = Math.min(1.25, stage.viewH / 3.75, stage.viewW / 1.7);
    carton.scale.setScalar(fit * S.scale * (1 + S.pop * 0.08) * Math.max(0.001, S.in));
    carton.position.y = Math.sin(t * 0.8) * 0.04 + (1 - S.in) * -3 - (1 - S.scale) * 0.9;
    carton.rotation.set(0.08 + S.my * 0.04, -0.5 + S.drag + (1 - S.in) * 4 + S.pop * 6.283, Math.sin(t * 0.5) * 0.025);
  });
  stage.start();
}

// main.js calls this once per canvas or configurator, when that one comes near the screen.
export function boot(el) {
  if (el.matches('[data-configurator]')) return initConfigurator(el);
  return ({ home: initHome, spinner: initSpinner, water: initWater })[el.dataset.stage](el);
}
