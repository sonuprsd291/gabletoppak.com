// Scroll, reveals, nav, forms. Page content is all in the HTML; this file only enhances it.
(function () {
  const d = document, root = d.documentElement;
  const motion = root.classList.contains('motion');
  const has3D = root.classList.contains('has-3d');
  const $ = (s, c = d) => c.querySelector(s), $$ = (s, c = d) => [...c.querySelectorAll(s)];
  const { gsap, ScrollTrigger } = window;
  window.GTP = {};

  /* ---------- Nav + mobile menu (works without gsap) ---------- */
  const nav = $('[data-nav]');
  const burger = $('.nav__burger'), menu = $('#menu');
  if (burger && menu) burger.addEventListener('click', () => {
    const open = burger.getAttribute('aria-expanded') !== 'true';
    burger.setAttribute('aria-expanded', open);
    burger.setAttribute('aria-label', open ? 'Close menu' : 'Open menu');
    menu.hidden = !open;
    if (nav) nav.classList.toggle('is-menu', open);
    d.body.style.overflow = open ? 'hidden' : '';
    if (window.GTP.lenis) open ? window.GTP.lenis.stop() : window.GTP.lenis.start();
  });
  const drops = $$('.nav__drop');
  const closeDrops = keep => drops.forEach(x => { if (x !== keep) { x.classList.remove('is-open'); $('button', x).setAttribute('aria-expanded', false); } });
  drops.forEach(drop => {
    const b = $('button', drop);
    b.addEventListener('click', () => { closeDrops(drop); const o = drop.classList.toggle('is-open'); b.setAttribute('aria-expanded', o); });
  });
  // Menu cartons are lazy images in a hidden panel: start loading them when the pointer reaches the menu, not when it opens.
  const warm = () => $$('.mega img[loading="lazy"]').forEach(i => { i.loading = 'eager'; });
  const links = $('.nav__links');
  if (links) { links.addEventListener('pointerenter', warm, { once: true }); links.addEventListener('focusin', warm, { once: true }); }
  if (drops.length) {
    d.addEventListener('click', e => { if (!drops.some(x => x.contains(e.target))) closeDrops(); });
    d.addEventListener('keydown', e => { if (e.key === 'Escape') closeDrops(); });
  }
  // Phone bar: appears after the first screen, and steps aside for forms and the footer, which offer the same actions.
  const mbar = $('[data-mbar]');
  let mbarBlocked = false;
  if (mbar) {
    if ($('#order')) $('[data-mbar-quote]', mbar).href = '#order';
    const seen = new Set();
    new IntersectionObserver(es => {
      es.forEach(e => (e.isIntersecting ? seen.add(e.target) : seen.delete(e.target)));
      mbarBlocked = seen.size > 0;
      mbar.classList.toggle('is-on', scrollY > innerHeight * 0.7 && !mbarBlocked);
    }).observe($('.foot') || d.body);
    const io = new IntersectionObserver(es => {
      es.forEach(e => (e.isIntersecting ? seen.add(e.target) : seen.delete(e.target)));
      mbarBlocked = seen.size > 0;
      mbar.classList.toggle('is-on', scrollY > innerHeight * 0.7 && !mbarBlocked);
    });
    $$('[data-lead]').forEach(f => io.observe(f));
  }
  let lastY = 0;
  const onScrollNav = y => {
    if (!nav) return;
    // white nav text needs its dark backing as soon as we leave the top: the 3D section passes over cream and yellow
    nav.classList.toggle('is-solid', y > 60);
    if (mbar) mbar.classList.toggle('is-on', y > innerHeight * 0.7 && !mbarBlocked);
    if (y > lastY + 6 && y > 200 && !drops.some(x => x.matches(':hover'))) nav.classList.add('is-hidden');
    else if (y < lastY - 6) nav.classList.remove('is-hidden');
    lastY = y;
  };
  addEventListener('scroll', () => onScrollNav(scrollY), { passive: true });

  initForms();
  initMockLinks();
  initTrackingEvents();
  initWaterMap();

  if (!gsap || !ScrollTrigger) { root.classList.add('hero-in'); boot3D(); return; }
  gsap.registerPlugin(ScrollTrigger);

  /* ---------- Smooth scroll ---------- */
  let lenis = null;
  if (motion && window.Lenis) {
    lenis = new window.Lenis({ duration: 1.05, smoothWheel: true, wheelMultiplier: 0.95 });
    lenis.on('scroll', ScrollTrigger.update);
    gsap.ticker.add(t => lenis.raf(t * 1000));
    gsap.ticker.lagSmoothing(0);
    window.GTP.lenis = lenis;
  }
  window.GTP.scrollTo = y => (lenis ? lenis.scrollTo(y, { duration: 1.6 }) : scrollTo({ top: y, behavior: 'smooth' }));

  /* ---------- Details: FAQ height animation ---------- */
  $$('.faq__item').forEach(item => {
    const sum = $('summary', item), body = $('.faq__a', item);
    sum.addEventListener('click', e => {
      if (!motion) return;
      e.preventDefault();
      if (item.open) {
        gsap.to(body, { height: 0, duration: 0.4, ease: 'power3.inOut', onComplete: () => { item.open = false; body.style.height = ''; ScrollTrigger.refresh(); } });
      } else {
        item.open = true;
        gsap.fromTo(body, { height: 0 }, { height: 'auto', duration: 0.5, ease: 'power3.out', onComplete: () => ScrollTrigger.refresh() });
      }
    });
  });

  if (motion) initMotion();

  /* ---------- Home: sizes + water portfolio (one pinned stage, scroll-driven) ---------- */
  // S runs from -1.7 to N-0.65: -1.7..-0.7 is the sizes intro, then one unit per water panel.
  // stage.js reads wp.wS so the 3D cartons move on exactly the same clock.
  const wp = $('[data-wport]');
  if (wp && motion) {
    const fl = $$('.wport__flood', wp), pns = $$('[data-wport-panel]', wp), wdots = $$('[data-wport-dot]', wp);
    const intro = $('.wport__intro', wp), icopy = $('.wport__introcopy', wp), sizesRow = $('.wport__sizes', wp);
    const figs = $$('.wport__sizes figure', wp), mlEl = $('[data-wport-ml]', wp), mlBox = $('.wport__ml', wp);
    const N = pns.length, S0 = -1.7, S1 = N - 0.65;
    const sst = (a, b, x) => { const t = Math.min(1, Math.max(0, (x - a) / (b - a))); return t * t * (3 - 2 * t); };
    const span = () => wp.offsetHeight - innerHeight;
    const toS = p => S0 + p * (S1 - S0);
    let last = null, lastMl = '';
    const draw = () => {
      const r = wp.getBoundingClientRect();
      const p = Math.min(1, Math.max(0, -r.top / span()));
      const S = toS(p);
      wp.wS = S;
      if (S === last) return; last = S;
      const mob = innerWidth <= 860, cx = mob ? 50 : 63, cy = mob ? 30 : 50;
      /* sizes intro: cartons rise in one by one, the outline number counts up, then everything sinks as the first flood opens */
      const q = sst(S0 - 0.35, S0 + 0.85, S);
      const out = sst(-0.8, -0.42, S);
      figs.forEach((f, k) => {
        const a = sst(k * 0.14, k * 0.14 + 0.32, q);
        const sink = sst(0.1 * k, 0.1 * k + 0.6, out);
        f.style.opacity = (a * (1 - sink)).toFixed(3);
        f.style.transform = `translate3d(0,${((1 - a) * 70 + sink * 50).toFixed(1)}%,0) scale(${(0.86 + a * 0.14).toFixed(3)})`;
      });
      const cur = Math.min(figs.length - 1, Math.floor(q * figs.length * 0.999));
      figs.forEach((f, k) => f.classList.toggle('is-on', k === cur && q > 0.02));
      const ml = figs[cur] ? figs[cur].dataset.ml : '';
      if (ml !== lastMl) { lastMl = ml; mlEl.textContent = ml; }
      mlBox.style.opacity = (1 - out).toFixed(3);
      mlBox.style.transform = `translate3d(0,${(-out * 30).toFixed(1)}vh,0)`;
      icopy.style.opacity = (1 - out).toFixed(3);
      icopy.style.transform = `translate3d(0,${(-out * 90).toFixed(1)}px,0)`;
      intro.style.visibility = out >= 1 ? 'hidden' : 'visible';
      /* water floods + panels */
      fl.forEach((f, i) => {
        const e = S - i, rad = sst(-0.5, -0.06, e) * 150;
        f.style.clipPath = `circle(${rad.toFixed(2)}vmax at ${cx}% ${cy}%)`;
        f.style.visibility = rad > 0 ? 'visible' : 'hidden';
        f.firstElementChild.style.transform = `translate3d(0,${(-e * 22).toFixed(2)}vh,0)`;
      });
      pns.forEach((pn, i) => {
        const e = S - i, a = 1 - sst(0.36, 0.5, Math.abs(e));
        pn.style.opacity = a; pn.style.visibility = a > 0.01 ? 'visible' : 'hidden'; pn.inert = a < 0.5;
        $('.wport__copy', pn).style.transform = `translate3d(0,${(-e * 90).toFixed(1)}px,0)`;
        $('.wport__img', pn).style.transform = `translate3d(0,${(-e * 36).toFixed(2)}vh,0) rotate(${(e * 14).toFixed(2)}deg) scale(${(1 - Math.min(0.25, Math.abs(e) * 0.4)).toFixed(3)})`;
      });
      const curW = Math.round(Math.min(N - 1, Math.max(0, S)));
      wdots.forEach((dt, i) => dt.classList.toggle('is-on', i === curW));
      wp.classList.toggle('is-port', S > -0.45);
      wp.classList.toggle('is-ink', curW === N - 1 && S > N - 1.5);
    };
    wdots.forEach((dt, i) => dt.addEventListener('click', () => {
      const y = wp.getBoundingClientRect().top + scrollY + span() * ((i - S0) / (S1 - S0));
      if (window.GTP.lenis) window.GTP.lenis.scrollTo(y); else scrollTo({ top: y, behavior: 'smooth' });
    }));
    let raf = 0; const tick = () => { raf = 0; draw(); };
    addEventListener('scroll', () => { if (!raf) raf = requestAnimationFrame(tick); }, { passive: true });
    addEventListener('resize', () => { last = null; draw(); });
    draw();
  }
  boot3D();
  heroIn();

  /* ---------- 3D boot ---------- */
  function boot3D() {
    initTreeCalc();
    const v = ($('script[src*="/assets/js/main.js"]') || { src: '' }).src.split('?')[1];
    const file = name => import('./' + name + (v ? '?' + v : '')); // same version as main.js, so old and new files never mix
    const idle = fn => (window.requestIdleCallback ? requestIdleCallback(fn, { timeout: 800 }) : setTimeout(fn, 200));
    // The page paints first. Then 3D starts: at once on computers; on phones at the first touch or scroll, or after 3.5 s,
    // so the phone's processor is free while people read the headline. Still images hold the place until then.
    const ready = new Promise(res => {
      const loaded = () => {
        if (innerWidth > 820) return idle(res);
        const evs = ['pointerdown', 'scroll', 'keydown'];
        const start = () => { evs.forEach(e => removeEventListener(e, start)); clearTimeout(timer); idle(res); };
        const timer = setTimeout(start, 3500);
        evs.forEach(e => addEventListener(e, start, { passive: true }));
      };
      if (d.readyState === 'complete') loaded(); else addEventListener('load', loaded, { once: true });
    });
    // Each scene loads when it is about 1.5 screens away, not all together at page load.
    const near = (el, fn) => ready.then(() => {
      if (!('IntersectionObserver' in window)) return fn();
      const io = new IntersectionObserver(es => { if (es.some(e => e.isIntersecting)) { io.disconnect(); idle(fn); } }, { rootMargin: '150% 0px' });
      io.observe(el);
    });
    // Scroll-driven tree scenes: bloom.js on the homepage, forest.js on Sustainability
    [['[data-bloom]', 'bloom.js'], ['[data-grove]', 'forest.js']].forEach(([sel, name]) => {
      const els = $$(sel);
      if (!els.length) return;
      const still = () => { els.forEach(g => g.classList.add('grove--static')); if (window.ScrollTrigger) ScrollTrigger.refresh(); };
      if (!has3D) return els.forEach(g => g.classList.add('grove--static'));
      near(els[0], () => file(name).then(m => m.boot()).catch(err => { console.error('Tree scene failed, showing the static version', err); still(); }));
    });
    if (!has3D) return;
    // Choices made on a mock-up before its 3D is ready are kept, and stage.js starts from them.
    const early = window.GTP.mock = {};
    d.addEventListener('gtp:mock-set', e => Object.assign(early, e.detail));
    d.addEventListener('click', e => { const b = e.target.closest && e.target.closest('[data-configurator] [data-set]'); if (b) early[b.dataset.set] = b.dataset.value; });
    $$('canvas[data-stage],[data-configurator]').forEach(el => {
      near(el.matches('canvas') ? el : $('canvas', el) || el, () => file('stage.js').then(m => m.boot(el)).catch(err => {
        console.error('3D stage failed, falling back to static imagery', err);
        root.classList.remove('has-3d');
        if (window.ScrollTrigger) ScrollTrigger.refresh();
      }));
    });
  }

  /* ---------- Tree calculator: 10 trees for every 1,000 paks (sustainability page) ---------- */
  function initTreeCalc() {
    $$('[data-tree-calc]').forEach(box => {
      const range = $('[data-calc-range]', box), out = $('[data-calc-paks]', box), trees = $('[data-calc-trees]', box);
      const grove = $('[data-calc-grove]', box), note = $('[data-calc-note]', box);
      if (!range || !grove) return;
      const ICONS = 100;
      grove.innerHTML = Array.from({ length: ICONS }, (_, i) => `<svg viewBox="0 0 40 56" style="--d:${(i % 10) * 18 + Math.floor(i / 10) * 10}ms"><use href="#gtp-tree"/></svg>`).join('');
      const icons = [...grove.children];
      // slider 0..100 maps to 1,000 .. 1,000,000 paks on a log scale, snapped to whole thousands
      const paksAt = v => Math.max(1, Math.round(Math.pow(10, 3 + (v / 100) * 3) / 1000)) * 1000;
      const fmt = n => n.toLocaleString('en-US');
      const update = () => {
        const paks = paksAt(+range.value), t = Math.floor(paks / 1000) * 10;
        out.textContent = fmt(paks);
        trees.textContent = fmt(t);
        const per = t <= ICONS ? 1 : Math.pow(10, Math.ceil(Math.log10(t / ICONS)));
        const on = Math.min(ICONS, Math.ceil(t / per));
        icons.forEach((ic, i) => ic.classList.toggle('is-on', i < on));
        if (note) note.textContent = per === 1 ? 'Each icon is one tree.' : `Each icon is ${fmt(per)} trees.`;
        range.setAttribute('aria-valuetext', `${fmt(paks)} paks, ${fmt(t)} trees`);
      };
      range.addEventListener('input', update);
      update();
    });
  }

  /* ---------- Water plant map: filter tabs, linked hover, draw-in (contract manufacturing) ---------- */
  function initWaterMap() {
    $$('[data-wmap]').forEach(box => {
      const pins = $$('.wmap__pin', box), rows = $$('.wmap__list li[data-pin]', box), groups = $$('.wmap__list > div', box);
      const hot = (key, on) => {
        pins.forEach(p => p.classList.toggle('is-hot', on && p.dataset.pin === key));
        rows.forEach(r => r.classList.toggle('is-hot', on && r.dataset.pin === key));
      };
      [...pins, ...rows].forEach(el => {
        const k = el.dataset.pin;
        el.addEventListener('mouseenter', () => hot(k, true));
        el.addEventListener('mouseleave', () => hot(k, false));
        el.addEventListener('focus', () => hot(k, true));
        el.addEventListener('blur', () => hot(k, false));
        el.addEventListener('click', () => hot(k, !el.classList.contains('is-hot')));
      });
      $$('.wmap__tabs button', box).forEach(b => b.addEventListener('click', () => {
        const kind = b.dataset.kind;
        $$('.wmap__tabs button', box).forEach(x => x.setAttribute('aria-pressed', String(x === b)));
        pins.forEach(p => p.classList.toggle('is-dim', kind !== 'all' && p.dataset.kind !== kind));
        groups.forEach(g => g.classList.toggle('is-dim', kind !== 'all' && g.dataset.kind !== kind));
      }));
      const reveal = () => { box.classList.add('is-in'); setTimeout(() => box.classList.add('is-done'), 1300 + pins.length * 120 + 800); };
      if (!('IntersectionObserver' in window) || matchMedia('(prefers-reduced-motion: reduce)').matches) return reveal();
      const io = new IntersectionObserver(es => { if (es.some(e => e.isIntersecting)) { reveal(); io.disconnect(); } }, { threshold: 0.25 });
      io.observe(box);
    });
  }

  /* ---------- Hero text ---------- */
  function heroIn(delay = 0) {
    const lines = $$('[data-hero-line]');
    root.classList.add('hero-in');
    if (!lines.length || !motion || innerWidth <= 820) return; // phones: site.css moves the headline in without waiting for scripts
    lines.forEach(l => { const inner = l.innerHTML; l.innerHTML = `<span class="w" style="display:block"><span class="wi" style="display:block">${inner}</span></span>`; });
    gsap.from('[data-hero-line] .wi', { yPercent: 110, duration: 0.9, ease: 'expo.out', stagger: 0.08, delay });
    gsap.from('.hero__ui > *', { y: 20, opacity: 0, duration: 0.7, ease: 'power3.out', stagger: 0.05, delay: delay + 0.2 });
    gsap.set('.hero__kicker', { opacity: 1, delay: delay + 0.4 });
  }

  /* ---------- Motion system ---------- */
  function splitWords(el) {
    const walk = node => {
      [...node.childNodes].forEach(n => {
        if (n.nodeType === 3) {
          const frag = d.createDocumentFragment();
          n.textContent.split(/(\s+)/).forEach(tok => {
            if (!tok) return;
            if (/^\s+$/.test(tok)) { frag.append(' '); return; }
            const w = d.createElement('span'); w.className = 'w';
            const i = d.createElement('span'); i.className = 'wi'; i.textContent = tok;
            w.append(i); frag.append(w);
          });
          n.replaceWith(frag);
        } else if (n.nodeType === 1 && !n.classList.contains('w')) walk(n);
      });
    };
    walk(el);
  }

  function initMotion() {
    $$('[data-split]').forEach(el => {
      splitWords(el);
      gsap.from($$('.wi', el), { yPercent: 112, duration: 1.05, ease: 'expo.out', stagger: 0.045,
        scrollTrigger: { trigger: el, start: 'top 88%', once: true } });
    });
    $$('[data-reveal]').forEach(el => {
      gsap.to(el, { opacity: 1, y: 0, duration: 0.9, ease: 'power3.out', scrollTrigger: { trigger: el, start: 'top 90%', once: true } });
    });
    $$('[data-reveal-group]').forEach(g => {
      gsap.to(g.children, { opacity: 1, y: 0, duration: 0.8, ease: 'power3.out', stagger: 0.08, scrollTrigger: { trigger: g, start: 'top 88%', once: true } });
    });
    if (innerWidth > 820) $$('.ahero__copy .eyebrow, .ahero__copy .lede, .ahero__copy .hero__cta, .ahero__copy .crumbs, .phero .lede, .phero .eyebrow, .phero .hero__cta, .phero .crumbs').forEach((el, i) => {
      gsap.from(el, { y: 22, opacity: 0, duration: 0.9, ease: 'power3.out', delay: 0.25 + i * 0.06 });
    });
    $$('.ahero__word').forEach(w => {
      gsap.fromTo(w, { yPercent: 18 }, { yPercent: -10, ease: 'none', scrollTrigger: { trigger: w.parentElement, start: 'top top', end: 'bottom top', scrub: true } });
      gsap.from(w, { yPercent: 60, duration: 1.5, ease: 'expo.out', immediateRender: false });
    });

    /* count up */
    $$('[data-count]').forEach(el => {
      const to = parseFloat(el.dataset.count), dec = +(el.dataset.dec || 0), o = { v: 0 };
      el.textContent = (0).toFixed(dec);
      gsap.to(o, { v: to, duration: 1.8, ease: 'power3.out', onUpdate: () => { el.textContent = o.v.toFixed(dec); },
        scrollTrigger: { trigger: el, start: 'top 88%', once: true } });
    });

    /* marquees react to scroll velocity */
    $$('[data-marquee]').forEach(m => {
      const row = $('.marquee__row', m);
      const base = row.innerHTML; row.innerHTML = base.repeat(4);
      let x = 0, w = row.scrollWidth / 4, on = false; const unit = () => w;
      new ResizeObserver(() => { w = row.scrollWidth / 4; }).observe(row);
      new IntersectionObserver(([e]) => { on = e.isIntersecting; }, { rootMargin: '100px' }).observe(m);
      gsap.ticker.add(() => {
        if (!on) return; // off screen: nothing to draw
        const v = lenis ? lenis.velocity : 0;
        x -= 0.9 + Math.abs(v) * 0.22;
        if (-x > unit()) x += unit();
        row.style.transform = `translate3d(${x}px,0,0) skewX(${gsap.utils.clamp(-9, 9, -v * 0.28)}deg)`;
      });
    });

    /* circle-reveal photo */
    $$('[data-circle-reveal]').forEach(w => {
      gsap.fromTo(w, { clipPath: 'circle(14% at 50% 70%)' }, { clipPath: 'circle(112% at 50% 50%)', ease: 'none', scrollTrigger: { trigger: w, start: 'top 85%', end: 'top 5%', scrub: true } });
      const im = $('img', w);
      gsap.fromTo(im, { yPercent: -12, scale: 1.14 }, { yPercent: 0, scale: 1, ease: 'none', scrollTrigger: { trigger: w, start: 'top bottom', end: 'bottom top', scrub: true } });
    });

    /* stacked cards: each scales back as the next arrives; artwork counter-rotates */
    const cards = $$('.scard');
    cards.forEach((c, i) => {
      const img = $('img', c);
      gsap.from(img, { y: 70, rotate: i % 2 ? 7 : -7, scale: 0.9, ease: 'none', scrollTrigger: { trigger: c, start: 'top 95%', end: 'top 25%', scrub: true } });
      // explicit start value: tweening from the default `filter: none` makes GSAP start at brightness(0), turning the card black
      if (i < cards.length - 1) gsap.fromTo(c, { scale: 1, filter: 'brightness(1)' }, { scale: 0.93, filter: 'brightness(.88)', ease: 'none', scrollTrigger: { trigger: cards[i + 1], start: 'top 90%', end: 'top 90px', scrub: true } });
    });

    /* horizontal shelf */
    ScrollTrigger.matchMedia({
      '(min-width: 700px)': () => {
        $$('[data-hscroll]').forEach(sec => {
          const track = $('[data-hscroll-track]', sec), pin = $('.shelf__pin', sec);
          const dist = () => Math.max(0, track.scrollWidth - innerWidth);
          const tw = gsap.to(track, { x: () => -dist(), ease: 'none', scrollTrigger: { trigger: pin, pin: true, start: 'top top', end: () => '+=' + dist(), scrub: 0.6, invalidateOnRefresh: true } });
          $$('figure img', track).forEach((img, i) => {
            gsap.fromTo(img, { rotate: i % 2 ? 5 : -5 }, { rotate: i % 2 ? -5 : 5, ease: 'none', scrollTrigger: { trigger: img.parentElement, containerAnimation: tw, start: 'left right', end: 'right left', scrub: true } });
          });
        });
      },
      '(max-width: 699px)': () => {
        $$('[data-hscroll]').forEach(sec => { sec.classList.add('no-pin'); });
      },
    });

    /* sizes grow in */
    $$('[data-sizes]').forEach(r => {
      gsap.from(r.children, { scaleY: 0.1, scaleX: 0.72, opacity: 0, ease: 'back.out(1.5)', duration: 1.1, stagger: 0.09, scrollTrigger: { trigger: r, start: 'top 82%', once: true } });
    });

    /* cap: the small carton drifts and turns against the close-up */
    $$('[data-cap]').forEach(m => {
      gsap.fromTo($('.cap__float', m), { y: 90, rotate: -14 }, { y: -50, rotate: 8, ease: 'none', scrollTrigger: { trigger: m, start: 'top bottom', end: 'bottom top', scrub: true } });
      gsap.from($('.cap__big', m), { clipPath: 'inset(18% 18% 18% 18% round 22px)', duration: 1.4, ease: 'expo.out', scrollTrigger: { trigger: m, start: 'top 82%', once: true } });
    });

    /* footer word slides up letter by letter */
    $$('[data-footword] span').forEach(s => {
      const t = s.textContent; s.textContent = '';
      [...t].forEach(ch => { const c = d.createElement('i'); c.style.cssText = 'display:inline-block;font-style:normal'; c.textContent = ch === ' ' ? ' ' : ch; s.append(c); });
      gsap.from(s.children, { yPercent: 105, ease: 'power3.out', stagger: 0.025, duration: 1, scrollTrigger: { trigger: s, start: 'top 98%', once: true } });
    });

    /* magnetic buttons + cursor */
    const fine = matchMedia('(hover:hover) and (pointer:fine)').matches;
    if (fine) {
      $$('[data-magnetic]').forEach(b => {
        const qx = gsap.quickTo(b, 'x', { duration: 0.5, ease: 'power3' }), qy = gsap.quickTo(b, 'y', { duration: 0.5, ease: 'power3' });
        b.addEventListener('pointermove', e => { const r = b.getBoundingClientRect(); qx((e.clientX - r.left - r.width / 2) * 0.28); qy((e.clientY - r.top - r.height / 2) * 0.32); });
        b.addEventListener('pointerleave', () => { qx(0); qy(0); });
      });
      const cur = $('.cursor');
      if (cur) {
        const cx = gsap.quickTo(cur, 'x', { duration: 0.35, ease: 'power3' }), cy = gsap.quickTo(cur, 'y', { duration: 0.35, ease: 'power3' });
        let shown = false; const label = $('.cursor__label', cur);
        addEventListener('pointermove', e => {
          cx(e.clientX); cy(e.clientY);
          const tgt = e.target.closest && e.target.closest('[data-cursor]');
          const ring = root.classList.contains('ring-hover') && !(e.target.closest && e.target.closest('a,button,input,label'));
          const on = !!tgt || ring;
          if (tgt) label.textContent = tgt.dataset.cursor; else if (ring) label.textContent = 'See this';
          if (on !== shown) { shown = on; gsap.to(cur, { scale: on ? 1 : 0, duration: 0.35, ease: 'back.out(2)' }); }
        }, { passive: true });
      }
    }

    /* anatomy list highlight follows GTP.anat, written by the 3D stage */
    const layers = $$('[data-layer]');
    let lastAnat = -1;
    if (layers.length && has3D) gsap.ticker.add(() => {
      const a = window.GTP.anat || 0;
      if (a === lastAnat) return; lastAnat = a;
      layers.forEach((l, i) => l.classList.toggle('is-on', a > 0.45 + i * 0.1 && a <= 0.55 + i * 0.1)); // matches the lift windows in stage.js
    });

    /* page wipe on internal navigation */
    const wipe = $('.wipe');
    if (wipe && innerWidth > 820) { // phones open the next page straight away
      addEventListener('pageshow', () => gsap.set(wipe, { yPercent: 100 }));
      d.addEventListener('click', e => {
        const a = e.target.closest && e.target.closest('a[href]');
        if (!a || e.defaultPrevented || e.metaKey || e.ctrlKey || e.shiftKey || a.target) return;
        const url = new URL(a.href, location.href);
        if (url.origin !== location.origin || url.hash || url.pathname === location.pathname) return;
        e.preventDefault();
        gsap.to(wipe, { yPercent: -100 + 100, startAt: { yPercent: 100 }, duration: 0.3, ease: 'expo.inOut', onComplete: () => { location.href = a.href; } });
        setTimeout(() => { location.href = a.href; }, 500);
      });
    }

    addEventListener('load', () => ScrollTrigger.refresh());
  }

  /* ---------- Configurator -> lead page link ---------- */
  function initMockLinks() {
    d.addEventListener('gtp:mock', e => {
      const s = e.detail;
      $$('[data-mock-link]').forEach(a => {
        const q = new URLSearchParams();
        if (s.brand) q.set('brand', s.brand);
        q.set('color', s.color); q.set('layout', s.layout); q.set('size', s.size); q.set('product', s.product);
        a.href = '/get-a-quote/?' + q.toString();
      });
    });
  }

  /* ---------- Click + configurator events for GTM (WhatsApp, phone, email, mock-up) ---------- */
  function initTrackingEvents() {
    // Every event goes to GTM (dataLayer) and to GA4, which is loaded directly rather than through GTM.
    // user_data holds only SHA-256 hashes (never raw email or phone). GA4 takes it through gtag('set'), GTM reads it from the dataLayer.
    const track = (event, params = {}) => {
      (window.dataLayer = window.dataLayer || []).push(Object.assign({ event }, params));
      if (window.gtag) {
        const p = Object.assign({}, params), u = p.user_data;
        delete p.user_data;
        if (u) window.gtag('set', 'user_data', { sha256_email_address: u.sha256_email_address, sha256_phone_number: u.sha256_phone_number });
        window.gtag('event', event, p);
      }
    };
    window.GTP.track = track;
    // WhatsApp chats say which page and which source they came from, so sales can tell search enquiries apart.
    // The source is set on the visit's first page and kept for that tab only.
    let src = '';
    try { src = sessionStorage.getItem('gtp-src') || ''; } catch (e) {}
    if (!src) {
      const q = new URLSearchParams(location.search), u = (q.get('utm_source') || '').slice(0, 30).replace(/[^\w .-]/g, '');
      let ref = ''; try { ref = document.referrer ? new URL(document.referrer).hostname.replace(/^www\./, '') : ''; } catch (e) {}
      src = q.get('gclid') || q.get('gbraid') || q.get('wbraid') ? 'Google ad'
        : q.get('utm_campaign') === 'business-profile' ? 'Google Business Profile'
        : u ? u + (q.get('utm_medium') === 'organic' ? '' : ' link')
        : q.get('fbclid') ? 'Facebook or Instagram'
        : /(^|\.)google\./.test(ref) ? 'Google search'
        : /(^|\.)(bing|duckduckgo|yahoo|ecosia)\./.test(ref) ? 'Other search'
        : /(chatgpt|openai|perplexity|gemini|copilot)/.test(ref) ? 'AI search'
        : ref && !/(^|\.)gabletoppak\.com$/.test(ref) ? ref : 'direct visit';
      try { sessionStorage.setItem('gtp-src', src); } catch (e) {}
    }
    const tagWhatsApp = e => {
      const a = e.target.closest && e.target.closest('a[href*="wa.me/"]');
      if (!a || a.dataset.srcTagged) return;
      const u = new URL(a.href), t = u.searchParams.get('text') || "Hi Gable Top Pak, I'd like a quote for branded carton water.";
      a.href = u.origin + u.pathname + '?text=' + encodeURIComponent(t + '\n\n(Sent from ' + location.hostname.replace(/^www\./, '') + location.pathname + ', ' + src + ')');
      a.dataset.srcTagged = '1';
    };
    d.addEventListener('click', tagWhatsApp, true);
    d.addEventListener('auxclick', tagWhatsApp, true);
    const evId = p => p + '_' + Date.now().toString(36) + Math.random().toString(36).slice(2, 8);
    d.addEventListener('click', e => {
      const a = e.target.closest && e.target.closest('a[href]');
      if (!a) return;
      const h = a.getAttribute('href'), page = location.pathname;
      if (/wa\.me|api\.whatsapp\.com/.test(h)) track('whatsapp_click', { link_url: h.split('?')[0], page, enquiry_source: src, event_id: evId('wa') });
      else if (/^tel:/.test(h)) track('phone_click', { link_url: h, page, event_id: evId('tel') });
      else if (/^mailto:/.test(h)) track('email_click', { link_url: h, page, event_id: evId('mail') });
      else if (/^https?:\/\//.test(h) && a.hostname && a.hostname.replace(/^www\./, '') !== location.hostname.replace(/^www\./, '') && !/gabletoppak\.com$/.test(a.hostname))
        track('outbound_click', { link_url: h, link_domain: a.hostname.replace(/^www\./, ''), page });
      if (a.dataset.cta) track('cta_click', { cta: a.dataset.cta, link_url: h, page });
    });
    // FAQ answers opened (toggle does not bubble, so listen in the capture phase)
    d.addEventListener('toggle', e => {
      const t = e.target;
      if (t.matches && t.matches('details.faq__item') && t.open && !t.dataset.seen) {
        t.dataset.seen = '1';
        const q = t.querySelector('summary');
        track('faq_open', { faq_question: q ? q.textContent.trim().slice(0, 100) : '', page: location.pathname });
      }
    }, true);
    // Plant map filter
    d.addEventListener('click', e => {
      const b = e.target.closest && e.target.closest('.wmap__tabs button');
      if (b) track('map_filter', { filter: b.dataset.kind, page: location.pathname });
    });
    // The lead counts only here, after the server accepted it. Same event_id as the CRM's Conversions API event, so Meta
    // counts it once. Removed once sent, so a refresh or a return visit does not count again.
    if ($('[data-thanks-page]')) {
      let lead = null;
      try { lead = JSON.parse(sessionStorage.getItem('gtp-lead')); sessionStorage.removeItem('gtp-lead'); } catch (e) {}
      if (lead && lead.event_id) track('generate_lead', lead);
    }
    const conf = $('[data-configurator]');
    if (conf) {
      let used = false;
      const once = () => { if (used) return; used = true; track('configurator_used', { page: location.pathname }); };
      conf.addEventListener('input', once);
      conf.addEventListener('click', e => { if (e.target.closest('button, input, label')) once(); });
    }
  }

  /* ---------- First-party data: SHA-256 of normalised email and phone ----------
     Google wants the phone in E.164 (+919311105047), Meta wants digits with country code (919311105047).
     Indian 10-digit numbers get +91. Returns null where hashing is unavailable (non-HTTPS). */
  async function hashUser(data) {
    try {
      if (!window.crypto || !crypto.subtle) return null;
      const sha = async v => v ? Array.from(new Uint8Array(await crypto.subtle.digest('SHA-256', new TextEncoder().encode(v)))).map(b => b.toString(16).padStart(2, '0')).join('') : undefined;
      const email = String(data.email || '').trim().toLowerCase();
      let ph = String(data.phone || '').replace(/[^\d+]/g, '');
      if (ph.startsWith('+')) ph = ph.slice(1);
      else if (/^0\d{10}$/.test(ph)) ph = '91' + ph.slice(1);
      else if (/^\d{10}$/.test(ph)) ph = '91' + ph;
      const names = String(data.name || '').trim().toLowerCase().split(/\s+/);
      const [e, g, m, fn, ln] = await Promise.all([sha(email), sha(ph ? '+' + ph : ''), sha(ph), sha(names[0]), sha(names.length > 1 ? names[names.length - 1] : '')]);
      const meta = {};
      if (e) meta.em = e; if (m) meta.ph = m; if (fn) meta.fn = fn; if (ln) meta.ln = ln;
      return { sha256_email_address: e, sha256_phone_number: g, meta };
    } catch (err) { return null; }
  }

  /* ---------- Lead form ----------
     Set window.GTP_LEAD_ENDPOINT (see /assets/js/config.js) to POST leads as JSON to your CRM or form service.
     With no endpoint set, the form falls back to a pre-filled email / WhatsApp message so no enquiry is lost. */
  function initForms() {
    // Two forms (owner, 28 Nov 2026): white label water, and contract manufacturing for an own water brand.
    const pick = $('[data-leadpick]');
    if (pick) {
      const forms = $$('[data-lead][data-kind]', pick.parentElement);
      const want = new URLSearchParams(location.search).get('service') === 'contract' ? 'contract' : 'white-label';
      const setKind = k => {
        forms.forEach(f => { f.hidden = f.dataset.kind !== k; });
        const r = pick.querySelector(`[value="${k}"]`); if (r) r.checked = true;
        if (window.ScrollTrigger) ScrollTrigger.refresh();
      };
      pick.addEventListener('change', e => { if (e.target.name === 'leadkind') { setKind(e.target.value); if (window.GTP.track) window.GTP.track('form_choice', { form_id: e.target.value, page: location.pathname }); } });
      setKind(want);
    }
    $$('[data-lead]').forEach(form => {
      const steps = $$('[data-step]', form);
      const next = $('[data-next]', form), back = $('[data-back]', form), submit = $('[data-submit]', form);
      const bar = $('.lead__progress i', form), no = $('[data-stepno]', form), done = $('[data-done]', form);
      let cur = 0;
      const qs = new URLSearchParams(location.search);
      ['product', 'size'].forEach(k => { const v = qs.get(k); if (v) { const r = form.querySelector(`[name="${k}"][value="${CSS.escape(v)}"]`); if (r) r.checked = true; } });
      if (qs.get('brand') && form.elements.brand) form.elements.brand.value = qs.get('brand');
      if (qs.get('service') === 'campaign') { const r = form.querySelector('[name=service][value^="Free water"]'); if (r) r.checked = true; if (form.elements.use) form.elements.use.value = 'Free water advertising campaign'; }

      const formId = form.dataset.gf || form.dataset.kind || 'quote';
      const ev = (name, p) => window.GTP.track && window.GTP.track(name, Object.assign({ form_id: formId, page: location.pathname }, p));
      let started = false;
      const start = () => { if (!started) { started = true; ev('form_start'); } };
      form.addEventListener('focusin', start);
      form.addEventListener('change', start);
      const show = i => {
        if (i > cur) ev('form_step', { step: i + 1 });
        cur = i;
        steps.forEach((s, n) => s.classList.toggle('is-on', n === i));
        bar.style.width = ((i + 1) / steps.length) * 100 + '%';
        no.textContent = i + 1;
        back.hidden = i === 0;
        next.hidden = i === steps.length - 1;
        submit.hidden = i !== steps.length - 1;
        if (window.gsap && root.classList.contains('motion')) gsap.from(steps[i].children, { y: 16, opacity: 0, stagger: 0.05, duration: 0.5, ease: 'power3.out', clearProps: 'all' });
        if (window.ScrollTrigger) ScrollTrigger.refresh();
      };
      // We only sell water-filled cartons: stop "Cartons only" (empty cartons) before it reaches the CRM.
      const blockMsg = $('[data-block]', form);
      const cartonsOnly = () => { const r = form.querySelector('[name=service]:checked'); return !!(r && /^Cartons only/i.test(r.value)); };
      const syncBlock = () => { if (blockMsg) blockMsg.hidden = !cartonsOnly(); };
      const blocked = () => {
        if (!blockMsg || !cartonsOnly()) return false;
        const at = steps.findIndex(s => s.contains(blockMsg));
        if (at !== -1 && at !== cur) show(at);
        syncBlock();
        blockMsg.scrollIntoView({ block: 'nearest', behavior: 'smooth' });
        return true;
      };
      form.addEventListener('change', e => { if (e.target.name === 'service') syncBlock(); });
      syncBlock();
      // Contract manufacturing / co-packing minimums (owner, 28 Nov 2026): 50,000 cartons for hotels and restaurants, 1,00,000 for others.
      const moq = $('[data-moq]', form), moqType = $('[data-moq-type]', form), moqBlock = $('[data-moq-block]', form);
      const contract = () => form.dataset.kind === 'contract';
      const VOL_MIN = { 'Under 50,000 cartons': 0, 'Under 10,000 cartons': 0, '10,000 to 50,000 cartons': 10000, '10,000 to 25,000 cartons': 10000, '25,000 to 50,000 cartons': 25000, 'Over 50,000 cartons': 50000, '50,000 to 1,00,000 cartons': 50000, '1,00,000 to 2,00,000 cartons': 100000, 'Over 2,00,000 cartons': 200000 };
      const syncMoq = () => {
        if (!moq) return;
        const on = contract();
        moq.hidden = !on;
        if (moqType) moqType.required = on;
        if (moqBlock && !on) moqBlock.hidden = true;
      };
      const belowMoq = () => {
        // White label: 10,000 cartons minimum (owner, 28 Nov 2026). Contract: by business type.
        let need;
        if (form.dataset.kind === 'white-label') {
          // Weddings: no fixed minimum, most orders 5,000 to 10,000 cartons (owner, 22 Dec 2026)
          if (form.elements.use && form.elements.use.value === 'Wedding') { if (moqBlock) moqBlock.hidden = true; return false; }
          need = 10000;
        }
        else if (moq && contract() && moqType && moqType.value) need = /^(Hotel|Restaurant)$/.test(moqType.value) ? 50000 : 100000;
        else return false;
        const vol = form.elements.volume ? form.elements.volume.value : '';
        if (!(vol in VOL_MIN) || VOL_MIN[vol] >= need) { if (moqBlock) moqBlock.hidden = true; return false; }
        if (moqBlock) {
          $('[data-moq-text]', moqBlock).textContent = need === 10000
            ? 'White label orders start at 10,000 cartons.'
            : need === 50000 ? 'Hotels and restaurants start at 50,000 cartons.' : 'Other businesses start at 1,00,000 cartons.';
          moqBlock.hidden = false;
          const at = steps.findIndex(s => s.contains(moqBlock));
          if (at !== -1 && at !== cur) show(at);
          moqBlock.scrollIntoView({ block: 'nearest', behavior: 'smooth' });
        }
        ev('moq_block', { business: moqType ? moqType.value : 'white-label', volume: vol });
        return true;
      };
      form.addEventListener('change', e => {
        if (e.target.name === 'service') syncMoq();
        if (['business', 'volume', 'service', 'use'].includes(e.target.name) && moqBlock && !moqBlock.hidden) belowMoq();
      });
      syncMoq();
      const valid = () => {
        let ok = true, first = null;
        $$('input[required], select[required]', steps[cur]).forEach(i => {
          const bad = !i.checkValidity();
          i.closest('.field').classList.toggle('has-err', bad);
          i.setAttribute('aria-invalid', bad);
          if (bad) { ok = false; first = first || i; }
        });
        if (first) first.focus();
        return ok;
      };
      next.addEventListener('click', () => { if (blocked()) return; if (!valid()) return; if (steps[cur] && form.elements.volume && steps[cur].contains(form.elements.volume) && belowMoq()) return; show(cur + 1); });
      back.addEventListener('click', () => show(cur - 1));
      form.addEventListener('change', e => {
        if (['product', 'size'].includes(e.target.name)) d.dispatchEvent(new CustomEvent('gtp:mock-set', { detail: { [e.target.name]: e.target.value } }));
      });
      if (form.elements.brand) form.elements.brand.addEventListener('input', e => d.dispatchEvent(new CustomEvent('gtp:mock-set', { detail: { brand: e.target.value } })));
      form.addEventListener('keydown', e => { if (e.key === 'Enter' && e.target.tagName === 'INPUT' && cur < steps.length - 1) { e.preventDefault(); next.click(); } });

      form.addEventListener('submit', async e => {
        e.preventDefault();
        if (blocked()) return;
        if (!valid()) return;
        if (belowMoq()) return;
        const data = Object.fromEntries(new FormData(form).entries());
        if (data.website) return; // honeypot
        delete data.website; delete data.logo;
        data.page = location.pathname;
        if (form.dataset.gf) data.form = form.dataset.gf; // Which Gravity Form receives it (default: White Labelling)
        ['utm_source', 'utm_medium', 'utm_campaign', 'utm_term', 'utm_content', 'gclid', 'fbclid'].forEach(k => { if (qs.get(k)) data[k] = qs.get(k); });
        const conf = $('[data-configurator]');
        if (conf) { ['color', 'layout'].forEach(k => { if (qs.get(k)) data['mock_' + k] = qs.get(k); }); }
        // DBS EasyCRM: attribution from crm-track.js (UTMs, click IDs, _fbp/_fbc, first touch, landing page)
        const T = window.CRMTrack;
        if (T) Object.assign(data, T.get(), { event_id: T.eventId() });
        else data.event_id = 'lead_' + Date.now().toString(36) + Math.random().toString(36).slice(2, 8);
        data.form_name = 'Quote form: ' + location.pathname;
        // First-party data for Google enhanced conversions and Meta advanced matching: hashed in the browser, raw values never leave the form this way.
        const user = await hashUser(data);

        const text = [
          'New enquiry from gabletoppak.com', '',
          `Name: ${data.name}`, `Company: ${data.company || '-'}`, `Email: ${data.email}`, `Phone: ${data.phone}`,
          `Product: ${data.product}`, `Size: ${String(data.size).replace(/\s*ml$/, '')} ml`, `Quantity: ${data.volume || '-'}`, `Brand: ${data.brand || '-'}`, `Service: ${data.service}`, `Notes: ${data.message || '-'}`, ...[['For', data.use], ['Business type', data.business], ['Water', data.water], ['Sales channels', data.channels], ['Quantity', data.quantity], ['Printing', data.printing], ['Location', data.location], ['Date', data.date]].filter(x => x[1]).map(x => x.join(': '))
        ].join('\n');
        const finish = sent => {
          $$('.lead__step, .lead__nav, .lead__progress, .lead__stepno', form).forEach(x => { x.style.display = 'none'; });
          done.hidden = false;
          const fb = $('[data-done-fallback]', done);
          if (!sent) {
            ev('lead_fallback');
            $('.lead__doneh', done).textContent = 'One last tap.';
            $('[data-done-msg]', done).textContent = 'Choose how to send your enquiry. It opens pre-filled, so all you do is press send.';
            $('[data-mailto]', fb).href = `mailto:sales@gabletoppak.com?subject=${encodeURIComponent('Quote request: ' + (data.brand || data.company || data.name))}&body=${encodeURIComponent(text)}`;
            $('[data-whatsapp]', fb).href = `https://wa.me/919311105047?text=${encodeURIComponent(text)}`;
            fb.hidden = false;
          } else {
            const lead = { event_id: data.event_id, form_id: formId, lead_product: data.product, lead_service: data.service, lead_size: data.size, lead_volume: data.volume || data.quantity, lead_page: data.page, user_data: user };
            try { sessionStorage.setItem('gtp-lead', JSON.stringify(lead)); } catch (e) { if (window.GTP.track) window.GTP.track('generate_lead', lead); }
            location.href = form.dataset.thanks || '/thank-you/';
            return;
          }
          done.focus();
          if (window.ScrollTrigger) ScrollTrigger.refresh();
        };
        const ep = window.GTP_LEAD_ENDPOINT;
        if (!ep) return finish(false);
        submit.disabled = true;
        try {
          const r = await fetch(ep, { method: 'POST', headers: { 'Content-Type': 'application/json', Accept: 'application/json' }, body: JSON.stringify(data) });
          finish(r.ok);
        } catch (err) { finish(false); }
      });
      if (next) show(0);
    });
  }
})();
