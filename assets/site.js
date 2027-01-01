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
    big.src = img.currentSrc || img.src;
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
      img.parentNode.insertBefore(trigger, img);
      trigger.appendChild(img);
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
