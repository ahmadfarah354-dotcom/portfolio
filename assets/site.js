/* abufarah.com: lightbox for evidence screenshots (Search Console, Google Business Profile, blog figures).
   Uses a native modal <dialog>: Esc closes, the page behind is inert, focus is trapped and returned.
   No text of its own: the close button reuses the menu's "Close" label, the image keeps its alt. */
(function () {
  var imgs = document.querySelectorAll('.f-media img, .shots img, .post-img img');
  if (!imgs.length || typeof HTMLDialogElement !== 'function') return;

  var menu = document.querySelector('.menu-btn');
  var closeLabel = (menu && menu.dataset.close) || 'Close';
  var X = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 5l14 14M19 5L5 19" fill="none" stroke="currentColor" stroke-width="1.5"/></svg>';

  var dlg = document.createElement('dialog');
  dlg.className = 'lightbox';
  dlg.innerHTML = '<button class="lb-close" type="button" aria-label="' + closeLabel + '">' + X + '</button><img class="lb-img" alt="">';
  document.body.appendChild(dlg);
  var big = dlg.querySelector('.lb-img');
  var btn = dlg.querySelector('.lb-close');
  var opener = null;

  function open(img, trigger) {
    opener = trigger;
    big.src = img.src; // the full-size original, not the lighter copy shown on the page
    big.alt = img.alt;
    dlg.setAttribute('aria-label', img.alt);
    dlg.showModal();
    document.documentElement.classList.add('lb-open');
    btn.focus();
  }
  function close() { if (dlg.open) dlg.close(); }

  dlg.addEventListener('close', function () {
    document.documentElement.classList.remove('lb-open');
    big.removeAttribute('src');
    if (opener) opener.focus();
  });
  btn.addEventListener('click', close);
  // click on the backdrop or anywhere outside the picture closes it
  dlg.addEventListener('click', function (e) { if (e.target === dlg) close(); });
  // focus trap: the close button is the only focusable control
  dlg.addEventListener('keydown', function (e) { if (e.key === 'Tab') { e.preventDefault(); btn.focus(); } });

  imgs.forEach(function (img) {
    var a = img.closest('a');
    var trigger;
    if (a) {
      trigger = a;
      a.removeAttribute('tabindex');
      a.removeAttribute('aria-hidden');
    } else {
      trigger = document.createElement('button');
      trigger.type = 'button';
      var box = img.closest('picture') || img;
      box.parentNode.insertBefore(trigger, box);
      trigger.appendChild(box);
    }
    trigger.classList.add('zoom');
    trigger.setAttribute('aria-haspopup', 'dialog');
    trigger.addEventListener('click', function (e) { e.preventDefault(); open(img, trigger); });
  });
})();

/* article contents list: open beside the text on wide screens, collapsed on small ones; marks the current section */
(function () {
  var toc = document.querySelector('.toc');
  if (!toc) return;
  var wide = matchMedia('(min-width:1380px)');
  function fit() { toc.open = wide.matches; }
  fit();
  wide.addEventListener('change', fit);
  if (!('IntersectionObserver' in window)) return;
  var links = {};
  toc.querySelectorAll('a').forEach(function (a) { links[a.hash.slice(1)] = a; });
  var io = new IntersectionObserver(function (entries) {
    entries.forEach(function (e) {
      if (!e.isIntersecting) return;
      for (var id in links) links[id].removeAttribute('aria-current');
      links[e.target.id].setAttribute('aria-current', 'location');
    });
  }, { rootMargin: '-15% 0px -70% 0px' });
  for (var id in links) io.observe(document.getElementById(id));
})();

/* Services mega menu: hover (mouse), the arrow button (keyboard, touch), Esc and outside click close it. */
(function () {
  var li = document.querySelector('.has-mega');
  if (!li) return;
  var btn = li.querySelector('.mega-btn'), panel = li.querySelector('.mega');
  var nav = document.getElementById('site-nav'), menu = document.querySelector('.menu-btn');
  var wide = matchMedia('(min-width:961px)'), timer, hovered = false;

  function set(o) {
    clearTimeout(timer);
    btn.setAttribute('aria-expanded', o);
    panel.classList.toggle('open', o);
    if (!o) hovered = false;
  }
  function isOpen() { return panel.classList.contains('open'); }
  function later(o, ms) { clearTimeout(timer); timer = setTimeout(function () { set(o); hovered = o; }, ms); }

  li.addEventListener('pointerenter', function (e) { if (wide.matches && e.pointerType === 'mouse') isOpen() ? clearTimeout(timer) : later(true, 90); });
  li.addEventListener('pointerleave', function (e) { if (wide.matches && e.pointerType === 'mouse') later(false, 220); });
  // a mouse click right after hover opened the panel must not close it again
  btn.addEventListener('click', function (e) { if (hovered && e.detail) return; set(!isOpen()); });
  li.addEventListener('focusout', function (e) { if (wide.matches && e.relatedTarget && !li.contains(e.relatedTarget)) set(false); });
  document.addEventListener('click', function (e) { if (wide.matches && !li.contains(e.target)) set(false); });
  document.addEventListener('keydown', function (e) {
    if (e.key !== 'Escape' || !wide.matches || !isOpen()) return;
    if (panel.contains(document.activeElement)) btn.focus();
    set(false);
  });
  // links to a section of the current page do not reload, so close the menus here
  panel.addEventListener('click', function (e) {
    if (!e.target.closest('a')) return;
    set(false);
    if (nav.classList.contains('open')) menu.click();
  });
  wide.addEventListener('change', function () { set(false); });
})();

/* Search pulse under the contact heading: a short wave that settles into a climbing chart.
   Moving the mouse over it (or tapping) wakes it up again. Never loops on its own; still with reduced motion. */
(function () {
  var N = 14, still = matchMedia('(prefers-reduced-motion:reduce)');
  document.querySelectorAll('.pulse').forEach(function (el) {
    var bars = [], v = [], raf = 0, until = 0, over = false, near = -1;
    for (var i = 0; i < N; i++) { bars.push(el.appendChild(document.createElement('i'))); v.push(.12); }
    // rises overall with small dips, like a real Search Console line
    function climb(i) { var t = i / (N - 1); return .14 + .86 * Math.pow(t, 1.5) - (i % 3 === 2 ? .06 : 0); }
    function draw() { bars.forEach(function (b, i) { b.style.transform = 'scaleY(' + v[i].toFixed(3) + ')'; }); }
    function settle() { el.classList.add('up'); }
    function frame(t) {
      var wave = over || t < until, moving = false;
      el.classList.toggle('up', !wave);
      for (var i = 0; i < N; i++) {
        var to = climb(i);
        if (wave) {
          to = .2 + .5 * Math.abs(Math.sin(t / 260 + i * .75) * Math.sin(t / 610 + i * .3));
          if (near >= 0) to += .55 * Math.exp(-Math.pow(i - near, 2) / 5);
          to = Math.min(1, to);
        }
        v[i] += (to - v[i]) * (wave ? .2 : .09);
        if (Math.abs(to - v[i]) > .002) moving = true;
      }
      draw();
      raf = wave || moving ? requestAnimationFrame(frame) : 0;
    }
    function wake(ms) {
      if (still.matches) return;
      until = performance.now() + ms;
      if (!raf) raf = requestAnimationFrame(frame);
    }
    if (still.matches || !('IntersectionObserver' in window)) { v = v.map(function (_, i) { return climb(i); }); draw(); settle(); return; }
    new IntersectionObserver(function (es, ob) { if (es[0].isIntersecting) { ob.disconnect(); wake(2200); } }, { threshold: 1 }).observe(el);
    el.addEventListener('pointerenter', function (e) { over = e.pointerType === 'mouse'; wake(over ? 0 : 1800); });
    el.addEventListener('pointermove', function (e) {
      if (e.pointerType !== 'mouse') return;
      var r = el.getBoundingClientRect(), x = (e.clientX - r.left) / r.width;
      near = (document.dir === 'rtl' ? 1 - x : x) * (N - 1);
    });
    el.addEventListener('pointerleave', function () { over = false; near = -1; });
  });
})();
