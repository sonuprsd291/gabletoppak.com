/* Article contents list and reading progress for the sidebar. */
(function () {
  var toc = document.querySelector('[data-toc]'), src = document.querySelector('[data-toc-src]');
  if (!toc || !src) return;
  var hs = [].slice.call(src.querySelectorAll('h2'));
  var list = toc.querySelector('ol'), bar = toc.querySelector('[data-read-bar]');
  if (hs.length >= 2) {
    hs.forEach(function (h, i) {
      if (!h.id) h.id = 's-' + (i + 1) + '-' + h.textContent.trim().toLowerCase().replace(/[^a-z0-9]+/g, '-').slice(0, 40);
      var li = document.createElement('li'), a = document.createElement('a');
      a.href = '#' + h.id; a.textContent = h.textContent.trim();
      a.addEventListener('click', function (e) {
        e.preventDefault();
        var y = h.getBoundingClientRect().top + scrollY - 100;
        if (window.GTP && GTP.lenis) GTP.lenis.scrollTo(y); else scrollTo({ top: y, behavior: 'smooth' });
        history.replaceState(null, '', '#' + h.id);
      });
      li.appendChild(a); list.appendChild(li);
    });
    toc.hidden = false;
  }
  var links = [].slice.call(list.querySelectorAll('a')), raf = 0;
  function upd() {
    raf = 0;
    var r = src.getBoundingClientRect(), p = Math.min(1, Math.max(0, (innerHeight * 0.3 - r.top) / r.height));
    if (bar) bar.style.height = (p * 100).toFixed(1) + '%';
    var cur = -1;
    hs.forEach(function (h, i) { if (h.getBoundingClientRect().top < 140) cur = i; });
    links.forEach(function (a, i) { a.classList.toggle('is-on', i === cur); });
  }
  addEventListener('scroll', function () { if (!raf) raf = requestAnimationFrame(upd); }, { passive: true });
  upd();
})();
