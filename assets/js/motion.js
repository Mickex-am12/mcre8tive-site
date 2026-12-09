/* M_Cre8tive motion layer: progressive enhancement, no dependencies. */
(function () {
  var reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var finePointer = window.matchMedia('(pointer: fine)').matches;
  var root = document.documentElement;

  // Scroll progress bar
  var bar = document.createElement('div');
  bar.className = 'progress'; bar.setAttribute('aria-hidden', 'true');
  document.body.prepend(bar);
  var cssScroll = window.CSS && CSS.supports && CSS.supports('animation-timeline: scroll()');

  // Glassy header + JS fallback for the progress bar
  var header = document.querySelector('.site-header');
  function onScroll() {
    var y = window.scrollY;
    if (header) header.classList.toggle('scrolled', y > 20);
    if (!cssScroll && !reduce) {
      var max = document.documentElement.scrollHeight - innerHeight;
      bar.style.transform = 'scaleX(' + (max > 0 ? y / max : 0) + ')';
    }
  }
  addEventListener('scroll', onScroll, { passive: true }); onScroll();

  if (reduce || !('IntersectionObserver' in window)) return;
  root.classList.add('js-motion');

  // Hero headline: split into words
  document.querySelectorAll('.hero h1, .page-hero h1').forEach(function (h) {
    var i = 0, nodes = Array.prototype.slice.call(h.childNodes);
    h.textContent = '';
    nodes.forEach(function (n) {
      if (n.nodeType === 3) {
        n.textContent.split(/(\s+)/).forEach(function (part) {
          if (!part) return;
          if (/^\s+$/.test(part)) { h.appendChild(document.createTextNode(' ')); return; }
          var s = document.createElement('span'); s.className = 'w'; s.textContent = part;
          s.style.setProperty('--d', (120 + i++ * 70) + 'ms'); h.appendChild(s);
        });
      } else {
        if (n.tagName === 'SPAN' && h.closest('.hero')) n.classList.add('hl');
        var wrap = document.createElement('span'); wrap.className = 'w';
        wrap.style.setProperty('--d', (120 + i++ * 70) + 'ms'); wrap.appendChild(n); h.appendChild(wrap);
      }
    });
    // Everything after the headline in the hero fades in after it
    var start = 220 + i * 70, k = 0;
    var box = h.parentElement;
    Array.prototype.forEach.call(box.children, function (el) {
      if (el === h || el.classList.contains('crumbs')) return;
      if (el.compareDocumentPosition(h) & Node.DOCUMENT_POSITION_PRECEDING) {
        el.classList.add('hero-seq'); el.style.setProperty('--d', (start + k++ * 120) + 'ms');
      } else { el.classList.add('hero-seq'); el.style.setProperty('--d', '0ms'); }
    });
    var photo = document.querySelector('.hero-photo');
    if (photo && h.closest('.hero')) { photo.classList.add('hero-seq'); photo.style.setProperty('--d', '300ms'); }
  });

  // Tag elements for scroll reveal, staggering siblings
  var groups = [
    ['.grid > *', 'up', 90], ['.checklist li', 'up', 50], ['.faq details', 'up', 60],
    ['.related .chip', 'up', 40], ['.thumbs a', 'zoom', 80]
  ];
  groups.forEach(function (g) {
    document.querySelectorAll(g[0]).forEach(function (el) {
      if (el.closest('.hero') || el.closest('.page-hero') || el.hasAttribute('data-reveal')) return;
      var idx = Array.prototype.indexOf.call(el.parentElement.children, el);
      el.setAttribute('data-reveal', g[1]); el.style.setProperty('--d', Math.min(idx, 6) * g[2] + 'ms');
    });
  });
  var singles = '.eyebrow, .h2, .head-row, .problem h2, .problem p, .lead, .about img, .about .wrap > div, .cta .wrap > div, .cta .form, .price-group-head, .price-note, .logos .wrap, .footer-grid';
  document.querySelectorAll(singles).forEach(function (el) {
    if (el.closest('.hero') || el.closest('.page-hero') || el.closest('[data-reveal]') || el.hasAttribute('data-reveal')) return;
    el.setAttribute('data-reveal', el.matches('.about img') ? 'left' : el.matches('.cta .form') ? 'right' : 'up');
  });
  document.querySelectorAll('.project').forEach(function (p, n) {
    var media = p.querySelector('.project-media'), text = p.lastElementChild;
    var flip = n % 2 === 1;
    if (media) media.setAttribute('data-reveal', flip ? 'right' : 'left');
    if (text) { text.setAttribute('data-reveal', flip ? 'left' : 'right'); text.style.setProperty('--d', '120ms'); }
  });

  var io = new IntersectionObserver(function (entries) {
    entries.forEach(function (e) {
      if (e.isIntersecting) { e.target.classList.add('is-in'); io.unobserve(e.target); }
    });
  }, { rootMargin: '0px 0px -8% 0px', threshold: 0.12 });
  document.querySelectorAll('[data-reveal]').forEach(function (el) { io.observe(el); });

  // Count-up stats (only values that start with a number, e.g. "5+")
  var counters = new IntersectionObserver(function (entries) {
    entries.forEach(function (e) {
      if (!e.isIntersecting) return;
      counters.unobserve(e.target);
      var el = e.target, m = el.textContent.trim().match(/^(\d+(?:\.\d+)?)(.*)$/);
      if (!m) return;
      var end = parseFloat(m[1]), suffix = m[2], dec = (m[1].split('.')[1] || '').length, t0 = null;
      function step(t) {
        if (!t0) t0 = t;
        var p = Math.min((t - t0) / 1400, 1), eased = 1 - Math.pow(1 - p, 3);
        el.textContent = (end * eased).toFixed(dec) + suffix;
        if (p < 1) requestAnimationFrame(step);
      }
      requestAnimationFrame(step);
    });
  }, { threshold: 0.6 });
  document.querySelectorAll('.stat-num').forEach(function (el) { counters.observe(el); });

  if (!finePointer) return;

  // Cursor spotlight on cards
  document.querySelectorAll('a.card, .pkg').forEach(function (c) {
    c.addEventListener('pointermove', function (ev) {
      var r = c.getBoundingClientRect();
      c.style.setProperty('--mx', (ev.clientX - r.left) + 'px');
      c.style.setProperty('--my', (ev.clientY - r.top) + 'px');
    });
  });

  // Magnetic main buttons
  document.querySelectorAll('.btn-lg, .site-header .btn').forEach(function (b) {
    b.addEventListener('pointermove', function (ev) {
      var r = b.getBoundingClientRect();
      var x = (ev.clientX - r.left - r.width / 2) * 0.22, y = (ev.clientY - r.top - r.height / 2) * 0.3;
      b.style.transform = 'translate(' + x + 'px,' + y + 'px)';
    });
    b.addEventListener('pointerleave', function () { b.style.transform = ''; });
  });
})();
