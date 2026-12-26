// Homepage tree programme scene. Ported from the client's preview build, 16 Nov 2026.
// Home page tree programme: one pak opens like a flower, its paperboard turns to soil,
// a tree grows out of it, then nine more ring around it. Scroll drives every frame.
import * as THREE from '../vendor/three.module.min.js';
import { carton, SIZE, fontsReady, setQuality } from './c3d.js';

const { ScrollTrigger } = window;
const clamp = (v, a = 0, b = 1) => Math.min(b, Math.max(a, v));
const ss = (a, b, v) => { const t = clamp((v - a) / (b - a)); return t * t * (3 - 2 * t); };
const lerp = (a, b, t) => a + (b - a) * t;
const backOut = (t, c = 1.8) => (t <= 0 ? 0 : 1 + (c + 1) * Math.pow(t - 1, 3) + c * Math.pow(t - 1, 2));
function rng(seed) { let s = seed >>> 0; return () => ((s = (s * 1664525 + 1013904223) >>> 0) / 4294967296); }
const GREENS = ['#dff24b', '#c3e23f', '#9ccc4a', '#6fae4c', '#3f8f4f', '#1f7a4d'];

function kraftTexture() {
  const c = document.createElement('canvas'); c.width = 256; c.height = 512;
  const x = c.getContext('2d'), r = rng(5);
  x.fillStyle = '#c8a877'; x.fillRect(0, 0, 256, 512);
  for (let i = 0; i < 3000; i++) {
    x.strokeStyle = `rgba(${r() > 0.5 ? '90,62,30' : '245,225,190'},${r() * 0.18})`;
    const px = r() * 256, py = r() * 512, a = r() * 6.28, l = 3 + r() * 12;
    x.beginPath(); x.moveTo(px, py); x.lineTo(px + Math.cos(a) * l, py + Math.sin(a) * l); x.stroke();
  }
  const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; return t;
}

/* A branching tree. Each segment grows from its parent's tip; leaves pop at the ends. */
function growingTree(seed, mats, { trunk = 1.5, levels = 3, leaf = 0.55 } = {}) {
  const r = rng(seed), segs = [], leaves = [];
  const make = (level, len, rad, delay) => {
    const g = new THREE.Group();
    const geo = new THREE.CylinderGeometry(rad * 0.62, rad, len, 7); geo.translate(0, len / 2, 0);
    const m = new THREE.Mesh(geo, mats.bark); m.castShadow = true; g.add(m);
    const tip = new THREE.Group(); g.add(tip);
    segs.push({ m, tip, len, delay, span: 0.32 - level * 0.04 });
    if (level < levels) {
      const n = level === 0 ? 3 : 2 + (r() > 0.5 ? 1 : 0);
      for (let i = 0; i < n; i++) {
        const c = make(level + 1, len * (0.62 + r() * 0.18), rad * 0.62, delay + 0.2 + r() * 0.06);
        c.rotation.set((0.45 + r() * 0.35) * (level === 0 ? 1 : 1.1), (i / n) * Math.PI * 2 + r(), 0, 'YXZ');
        tip.add(c);
      }
      if (level > 0) addLeaves(tip, level, delay + 0.25);
    } else addLeaves(tip, level, delay + 0.18);
    return g;
  };
  const addLeaves = (tip, level, delay) => {
    const n = level === levels ? 3 : 1;
    for (let i = 0; i < n; i++) {
      const rad = leaf * (0.7 + r() * 0.6) * (level === levels ? 1 : 0.8);
      const m = new THREE.Mesh(new THREE.IcosahedronGeometry(rad, 0), mats.leaf[Math.floor(r() * mats.leaf.length)]);
      m.position.set((r() - 0.5) * 0.4, r() * 0.25, (r() - 0.5) * 0.4); m.rotation.set(r() * 3, r() * 3, r() * 3);
      m.castShadow = true; m.scale.setScalar(0.0001);
      leaves.push({ m, delay: delay + r() * 0.08, ph: r() * 6 }); tip.add(m);
    }
  };
  const root = make(0, trunk, 0.13, 0);
  return { root, segs, leaves, set(g, t) {
    segs.forEach(s => { const k = ss(s.delay, s.delay + s.span, g); s.m.scale.set(Math.max(0.001, 0.4 + 0.6 * k), Math.max(0.0001, k), Math.max(0.001, 0.4 + 0.6 * k)); s.tip.position.y = s.len * k; s.tip.visible = k > 0.02; });
    leaves.forEach(l => { const k = backOut(clamp((g - l.delay) / 0.22)); l.m.scale.setScalar(Math.max(0.0001, k)); l.m.rotation.z = Math.sin(t * 0.8 + l.ph) * 0.08; });
  } };
}

export async function boot() {
  return Promise.all([...document.querySelectorAll('[data-bloom]')].map(init));
}

async function init(section) {
  const canvas = section.querySelector('.grove__canvas');
  const caps = [...section.querySelectorAll('[data-gcap]')].map(el => { const [a, b] = el.dataset.gcap.split(',').map(Number); return { el, a, b }; });
  const hudTrees = section.querySelector('[data-trees]');
  const small = innerWidth < 800;
  await fontsReady();
  setQuality(small ? 0.5 : 0.75);

  const renderer = new THREE.WebGLRenderer({ canvas, antialias: true, powerPreference: 'high-performance' });
  renderer.setPixelRatio(Math.min(devicePixelRatio, small ? 1.5 : 1.75));
  renderer.setClearColor(0x0b0d0c, 1);
  renderer.shadowMap.enabled = true; renderer.shadowMap.type = THREE.PCFSoftShadowMap;
  const scene = new THREE.Scene();
  scene.fog = new THREE.Fog(0x0b0d0c, 16, 40);
  const camera = new THREE.PerspectiveCamera(32, 1, 0.1, 100);

  scene.add(new THREE.HemisphereLight(0xf3efe6, 0x0b0d0c, 1.3));
  const key = new THREE.DirectionalLight(0xfff4dc, 2.2); key.position.set(5, 10, 7); key.castShadow = true;
  key.shadow.mapSize.setScalar(small ? 1024 : 2048); Object.assign(key.shadow.camera, { left: -8, right: 8, top: 10, bottom: -4, near: 1, far: 30 });
  key.shadow.bias = -0.0005; key.shadow.normalBias = 0.02; scene.add(key);
  const rim = new THREE.DirectionalLight(0xdff24b, 1.3); rim.position.set(-6, 4, -7); scene.add(rim);
  const glow = new THREE.PointLight(0xdff24b, 0, 7, 2); glow.position.set(0, 0.6, 0); scene.add(glow);

  const groundMat = new THREE.MeshStandardMaterial({ color: 0x121512, roughness: 1 });
  const ground = new THREE.Mesh(new THREE.CircleGeometry(40, 64), groundMat); ground.rotation.x = -Math.PI / 2; ground.receiveShadow = true; scene.add(ground);
  const ring = new THREE.Mesh(new THREE.RingGeometry(3.05, 3.1, 128), new THREE.MeshBasicMaterial({ color: 0xdff24b, transparent: true, opacity: 0, side: THREE.DoubleSide }));
  ring.rotation.x = -Math.PI / 2; ring.position.y = 0.01; scene.add(ring);

  /* the pak: lid from carton3d, four hinged printed sides, kraft inside */
  const ML = 750, H = SIZE[ML].body;
  const full = carton('grove', { ml: ML, renderer });
  const inner = full.children[0];
  const bodyTex = full.userData.bodyMat.map;
  inner.remove(inner.children[0]); // keep roof + cap as the lid
  const lid = full; scene.add(lid);
  const printMat = new THREE.MeshStandardMaterial({ map: bodyTex, roughness: 0.45 });
  const kraftMat = new THREE.MeshStandardMaterial({ map: kraftTexture(), roughness: 0.9, side: THREE.BackSide });
  const panels = [];
  for (let i = 0; i < 4; i++) {
    const geo = new THREE.PlaneGeometry(1, H);
    const uv = geo.attributes.uv; for (let j = 0; j < uv.count; j++) uv.setX(j, (i + uv.getX(j)) / 4);
    const pivot = new THREE.Group(); pivot.rotation.y = i * Math.PI / 2;
    const hinge = new THREE.Group(); hinge.position.z = 0.5; pivot.add(hinge);
    const front = new THREE.Mesh(geo, printMat), back = new THREE.Mesh(geo, kraftMat);
    [front, back].forEach(m => { m.position.y = H / 2; m.castShadow = m.receiveShadow = true; hinge.add(m); });
    scene.add(pivot); panels.push(hinge);
  }
  const base = new THREE.Mesh(new THREE.PlaneGeometry(1, 1), new THREE.MeshStandardMaterial({ map: kraftMat.map, roughness: 0.9 }));
  base.rotation.x = -Math.PI / 2; base.position.y = 0.004; base.receiveShadow = true; scene.add(base);
  const soil = new THREE.Mesh(new THREE.CircleGeometry(0.52, 32), new THREE.MeshStandardMaterial({ color: 0x2a1e14, roughness: 1 }));
  soil.rotation.x = -Math.PI / 2; soil.position.y = 0.006; scene.add(soil);

  /* trees */
  const mats = { bark: new THREE.MeshStandardMaterial({ color: 0x6a4a31, roughness: 0.9, flatShading: true }), leaf: GREENS.map(c => new THREE.MeshStandardMaterial({ color: c, roughness: 0.7, flatShading: true })) };
  const hero = growingTree(3, mats, { trunk: 1.6, levels: 3, leaf: 0.5 }); scene.add(hero.root);
  const nine = Array.from({ length: 9 }, (_, i) => {
    const a = (i / 9) * Math.PI * 2 + 0.3, rr = 3.1 + (i % 2) * 0.5;
    const t = growingTree(40 + i * 13, mats, { trunk: 0.8 + (i % 3) * 0.15, levels: 2, leaf: 0.42 });
    t.root.position.set(Math.cos(a) * rr, 0, Math.sin(a) * rr); t.root.rotation.y = i * 1.7; scene.add(t.root);
    t.delay = 0.03 * i; return t;
  });

  /* pollen */
  const PN = 180, pp = new Float32Array(PN * 3), ps = [], pr = rng(9);
  for (let i = 0; i < PN; i++) ps.push([(pr() - 0.5) * 9, pr() * 6, (pr() - 0.5) * 9, pr() * 6]);
  const pgeo = new THREE.BufferGeometry(); pgeo.setAttribute('position', new THREE.BufferAttribute(pp, 3));
  const pmat = new THREE.PointsMaterial({ color: 0xdff24b, size: 0.06, transparent: true, opacity: 0, depthWrite: false, blending: THREE.AdditiveBlending });
  scene.add(new THREE.Points(pgeo, pmat));

  /* layout */
  let W = 1, Hh = 1;
  const resize = () => {
    W = canvas.clientWidth || innerWidth; Hh = canvas.clientHeight || innerHeight;
    renderer.setSize(W, Hh, false); camera.aspect = W / Hh;
    // push the subject right of the captions on wide screens, lower on phones
    if (W / Hh > 1) camera.setViewOffset(W, Hh, -W * 0.28, -Hh * 0.06, W, Hh); else camera.setViewOffset(W, Hh, 0, Hh * 0.2, W, Hh);
    camera.updateProjectionMatrix();
  };
  resize(); addEventListener('resize', resize);

  let target = 0, p = 0, visible = false;
  const forced = parseFloat(new URLSearchParams(location.search).get('bloomp')); // review aid: ?bloomp=0.6
  ScrollTrigger.create({ trigger: section, start: 'top top', end: 'bottom bottom', onUpdate: s => { target = s.progress; } });
  ScrollTrigger.create({ trigger: section, start: 'top bottom', end: 'bottom top', onToggle: s => { visible = s.isActive; } });
  { const rc = section.getBoundingClientRect(); visible = rc.top < innerHeight && rc.bottom > 0; }
  const ptr = { x: 0, y: 0, sx: 0, sy: 0 };
  addEventListener('pointermove', e => { ptr.x = (e.clientX / innerWidth) * 2 - 1; ptr.y = (e.clientY / innerHeight) * 2 - 1; }, { passive: true });

  const clock = new THREE.Clock();
  let lastTrees = -1;
  const frame = () => {
    requestAnimationFrame(frame);
    if (document.hidden) return;
    { const rc = section.getBoundingClientRect(); visible = rc.top < innerHeight && rc.bottom > 0; }
    if (!visible) return;
    const t = clock.getElapsedTime();
    p = isNaN(forced) ? p + (target - p) * 0.1 : forced;

    const open = ss(0.16, 0.4, p), lift = ss(0.12, 0.34, p);
    const grow = clamp((p - 0.36) / 0.32), ten = clamp((p - 0.64) / 0.24);

    // lid lifts, turns and flies off
    lid.position.set(lift * 2.4, Math.sin(t * 1.1) * 0.03 + lift * 5.5, -lift * 1.5);
    lid.rotation.set(lift * 1.4, -0.6 + t * 0.15 * (1 - lift) + lift * 3, lift * 0.8);
    lid.scale.setScalar(Math.max(0.0001, 1 - lift * 0.4));
    lid.visible = lift < 0.999;

    // the four sides fall open like petals, each a beat after the last
    panels.forEach((h, i) => { h.rotation.x = 1.02 * backOut(clamp((open - i * 0.06) / 0.76), 1.4) + Math.sin(t * 0.9 + i) * 0.015 * open; });
    soil.scale.setScalar(Math.max(0.001, 0.2 + ss(0.3, 0.45, p) * 0.8));
    glow.intensity = ss(0.3, 0.5, p) * 3 * (1 - ten * 0.6);

    hero.set(grow, t);
    nine.forEach(n => n.set(clamp((ten - n.delay) / 0.75), t));
    ring.material.opacity = ss(0.66, 0.8, p) * 0.55;
    ring.scale.setScalar(0.4 + ss(0.64, 0.82, p) * 0.6);
    groundMat.color.setHex(0x121512).lerp(new THREE.Color(0x183020), ss(0.45, 0.9, p));

    const pOn = ss(0.4, 0.55, p); pmat.opacity = pOn * 0.9;
    if (pOn > 0) { for (let i = 0; i < PN; i++) { const s = ps[i]; pp[i * 3] = s[0] + Math.sin(t * 0.3 + s[3]) * 0.4; pp[i * 3 + 1] = (s[1] + t * 0.25) % 6; pp[i * 3 + 2] = s[2] + Math.cos(t * 0.4 + s[3]) * 0.4; } pgeo.attributes.position.needsUpdate = true; }

    // camera circles and rises as the grove fills in
    ptr.sx += (ptr.x - ptr.sx) * 0.05; ptr.sy += (ptr.y - ptr.sy) * 0.05;
    const az = -0.35 + p * 1.1 + ptr.sx * 0.12 + Math.sin(t * 0.12) * 0.03;
    const dist = lerp(12.5, 15, ss(0.55, 1, p)) * (camera.aspect < 0.8 ? 1.45 : 1);
    const y = lerp(2.6, 6.2, ss(0.5, 1, p)) - ptr.sy * 0.4;
    camera.position.set(Math.sin(az) * dist, y, Math.cos(az) * dist);
    camera.lookAt(0, lerp(1.2, 1.75, ss(0.45, 1, p)), 0);
    renderer.render(scene, camera);

    caps.forEach(c => {
      const o = c.a < 0 ? 1 - ss(c.b - 0.04, c.b, p) : ss(c.a, c.a + 0.035, p) * (1 - ss(c.b - 0.035, c.b, p));
      c.el.style.opacity = o.toFixed(3);
      c.el.style.transform = `translate3d(0,${((1 - o) * 26).toFixed(1)}px,0)`;
      c.el.style.visibility = o > 0.01 ? 'visible' : 'hidden';
    });
    const trees = (grow > 0.9 ? 1 : 0) + nine.filter(n => clamp((ten - n.delay) / 0.75) > 0.6).length;
    if (hudTrees && trees !== lastTrees) { hudTrees.textContent = trees; lastTrees = trees; }
  };
  section.classList.add('is-live');
  frame();
}

