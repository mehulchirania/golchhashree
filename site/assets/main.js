/* Golchhashree: menu, sticky nav shadow, hero carousel, reveal-on-scroll, contact form (mailto). */
(function () {
  'use strict';
  var reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  /* mobile menu */
  var btn = document.querySelector('.menu-btn'), list = document.getElementById('nav-list');
  if (btn && list) btn.addEventListener('click', function () {
    var open = list.classList.toggle('open');
    btn.setAttribute('aria-expanded', open ? 'true' : 'false');
  });

  /* sticky nav shadow */
  var nav = document.querySelector('.mainnav');
  if (nav && 'IntersectionObserver' in window) {
    var s = document.createElement('div'); nav.parentNode.insertBefore(s, nav);
    new IntersectionObserver(function (e) { nav.classList.toggle('stuck', !e[0].isIntersecting); }).observe(s);
  }

  /* hero carousel */
  var hero = document.querySelector('.hero');
  if (hero) {
    var slides = hero.querySelectorAll('.slide'), dots = hero.querySelectorAll('.hero-dots button'), i = 0;
    var go = function (n) {
      i = (n + slides.length) % slides.length;
      slides.forEach(function (el, k) { el.classList.toggle('is-active', k === i); el.setAttribute('aria-hidden', k === i ? 'false' : 'true'); });
      dots.forEach(function (d, k) { if (k === i) d.setAttribute('aria-current', 'true'); else d.removeAttribute('aria-current'); });
    };
    /* autoplay is driven by the active dot's fill animation, so pause/resume never desyncs */
    hero.querySelector('.hero-dots').addEventListener('animationend', function (e) { if (e.target.hasAttribute('aria-current')) go(i + 1); });
    var restart = function () { var d = dots[i]; d.removeAttribute('aria-current'); void d.offsetWidth; d.setAttribute('aria-current', 'true'); };
    hero.querySelector('.next').addEventListener('click', function () { go(i + 1); });
    hero.querySelector('.prev').addEventListener('click', function () { go(i - 1); });
    dots.forEach(function (d, k) { d.addEventListener('click', function () { if (k === i) restart(); else go(k); }); });
    var pause = function (on) { hero.classList.toggle('paused', on); };
    hero.addEventListener('mouseenter', function () { pause(true); });
    hero.addEventListener('mouseleave', function () { pause(false); });
    hero.addEventListener('focusin', function () { pause(true); });
    hero.addEventListener('focusout', function () { pause(false); });
    var x0 = null;
    hero.addEventListener('touchstart', function (e) { x0 = e.touches[0].clientX; }, { passive: true });
    hero.addEventListener('touchend', function (e) { if (x0 === null) return; var dx = e.changedTouches[0].clientX - x0; if (Math.abs(dx) > 40) go(i + (dx < 0 ? 1 : -1)); x0 = null; });
  }

  /* reveal on scroll, staggered within a row */
  var els = document.querySelectorAll('.reveal');
  if ('IntersectionObserver' in window && !reduce) {
    var io = new IntersectionObserver(function (es) {
      es.forEach(function (e) {
        if (!e.isIntersecting) return;
        var sib = Array.prototype.indexOf.call(e.target.parentNode.children, e.target);
        e.target.style.transitionDelay = Math.min(sib, 5) * 70 + 'ms';
        e.target.classList.add('in'); io.unobserve(e.target);
      });
    }, { rootMargin: '0px 0px -8% 0px' });
    els.forEach(function (el) { io.observe(el); });
  } else els.forEach(function (el) { el.classList.add('in'); });

  /* home product tabs */
  var tabs = document.querySelector('.ptabs');
  if (tabs) tabs.addEventListener('click', function (e) {
    var b = e.target.closest('button'); if (!b) return;
    tabs.querySelectorAll('button').forEach(function (x) { x.setAttribute('aria-selected', x === b ? 'true' : 'false'); });
    var f = b.dataset.f;
    document.querySelectorAll('#pcards .pcard').forEach(function (c) {
      var show = f === 'all' || c.dataset.g === f;
      c.hidden = !show; c.classList.remove('pop');
      if (show && !reduce) { void c.offsetWidth; c.classList.add('pop'); }
    });
  });

  /* enquiry sending, shared by the quick picker and the plain form */
  var SEND_URL = 'https://formsubmit.co/ajax/sales@golchhashree.com';
  function send(data, note, onOk, onDone) {
    data._template = 'table';
    fetch(SEND_URL, { method: 'POST', headers: { 'Content-Type': 'application/json', Accept: 'application/json' }, body: JSON.stringify(data) })
      .then(function (r) { return r.json().then(function (j) { if (!r.ok || String(j.success) !== 'true') throw 0; }); })
      .then(onOk)
      .catch(function () {
        var body = Object.keys(data).filter(function (k) { return k.charAt(0) !== '_'; }).map(function (k) { return k + ': ' + data[k]; }).join('\n');
        location.href = 'mailto:sales@golchhashree.com?subject=' + encodeURIComponent(data._subject) + '&body=' + encodeURIComponent(body);
        note.textContent = 'We could not send it from here, so your email app should open with the message ready. Or call +91 98317 22083.';
      })
      .then(onDone);
  }
  var q = new URLSearchParams(location.search).get('product');

  /* switch between quick picker and plain form */
  var wrap = document.getElementById('form');
  if (wrap) {
    var wz = wrap.querySelector('.wizard'), plain = document.getElementById('form-plain');
    wrap.addEventListener('click', function (e) {
      var m = e.target.closest('[data-mode]'); if (!m) return;
      var toPlain = m.dataset.mode === 'plain';
      wz.hidden = toPlain; plain.hidden = !toPlain;
      (toPlain ? plain.querySelector('input:not([type=hidden]):not(.hp)') : wz.querySelector('.wz-step:not([hidden]) input')).focus();
    });
  }

  /* quick picker */
  if (wz) {
    var steps = wz.querySelectorAll('.wz-step'), n = steps.length, cur = 0;
    var bar = wz.querySelector('.wz-bar span'), back = wz.querySelector('.wz-back'), next = wz.querySelector('.wz-next'), wnote = wz.querySelector('.wz-note');
    if (q) { var pre = wz.querySelector('input[data-slug="' + q + '"]'); if (pre) pre.checked = true; }
    var picked = function (name) { return Array.prototype.map.call(wz.querySelectorAll('input[name="' + name + '"]:checked'), function (i) { return i.value; }); };
    var show = function (i) {
      cur = i;
      steps.forEach(function (s, k) { s.hidden = k !== i; });
      bar.style.width = ((i + 1) / n * 100) + '%';
      back.hidden = i === 0;
      next.textContent = i === n - 1 ? 'Send enquiry' : 'Next';
      wnote.textContent = '';
    };
    var valid = function () {
      var s = steps[cur], radios = s.querySelectorAll('input[type=radio], input[type=checkbox]');
      if (radios.length && !s.querySelector('input:checked')) { wnote.textContent = 'Please pick an option to continue.'; return false; }
      if (cur === n - 1) {
        var ok = true;
        s.querySelectorAll('input[required], .wz-email:not([hidden]) input').forEach(function (el) { var bad = !el.value.trim(); el.classList.toggle('invalid', bad); if (bad && ok) { el.focus(); ok = false; } });
        if (!ok) { wnote.textContent = 'Please add your details so we can reach you.'; return false; }
      }
      return true;
    };
    /* single-choice steps move on by themselves */
    wz.addEventListener('change', function (e) {
      if (e.target.name === 'w-via') wz.querySelector('.wz-email').hidden = e.target.value !== 'Email';
      if (e.target.type === 'radio' && cur < n - 1) setTimeout(function () { show(cur + 1); }, 220);
    });
    back.addEventListener('click', function () { show(cur - 1); });
    next.addEventListener('click', function () {
      if (!valid()) return;
      if (cur < n - 1) return show(cur + 1);
      var v = function (id) { return wz.querySelector(id).value.trim(); };
      var prods = picked('w-product').join(', ');
      var data = { Products: prods, 'Monthly quantity': picked('w-qty')[0], 'Buying frequency': picked('w-freq')[0], Delivery: picked('w-city')[0],
        'Contact via': picked('w-via')[0], Name: v('#w-name'), Phone: v('#w-phone'), Email: v('#w-email'), Company: v('#w-company'), _subject: 'Quote request: ' + prods };
      next.disabled = true; next.textContent = 'Sending…';
      send(data, wnote, function () {
        var dl = wz.querySelector('.wz-summary');
        ['Products', 'Monthly quantity', 'Buying frequency', 'Delivery', 'Contact via'].forEach(function (k) { var dt = document.createElement('dt'), dd = document.createElement('dd'); dt.textContent = k; dd.textContent = data[k]; dl.appendChild(dt); dl.appendChild(dd); });
        steps.forEach(function (s) { s.hidden = true; });
        wz.querySelector('.wz-nav').hidden = true; wz.querySelector('.mode-switch').hidden = true; bar.style.width = '100%';
        var done = wz.querySelector('.wz-done'); done.hidden = false; done.focus();
      }, function () { next.disabled = false; next.textContent = 'Send enquiry'; });
    });
    show(0);
  }

  /* plain form */
  var f = document.getElementById('form-plain');
  if (f) {
    var sel = f.querySelector('#f-product');
    if (q && sel.querySelector('option[value="' + q + '"]')) sel.value = q;
    f.addEventListener('submit', function (e) {
      e.preventDefault();
      var ok = true, note = f.querySelector('.form-note');
      f.querySelectorAll('[required]').forEach(function (el) { var bad = !el.value.trim(); el.classList.toggle('invalid', bad); if (bad && ok) { el.focus(); ok = false; } });
      if (!ok) { note.textContent = 'Please fill in your name and phone number.'; return; }
      if (f.querySelector('[name=_honey]').value) return;
      var v = function (id) { return f.querySelector(id).value.trim(); };
      var prod = sel.value ? sel.options[sel.selectedIndex].text : 'General enquiry';
      var sb = f.querySelector('button[type=submit]'), label = sb.querySelector('.btn-label');
      sb.disabled = true; label.textContent = 'Sending…'; note.textContent = '';
      send({ Name: v('#f-name'), Phone: v('#f-phone'), Email: v('#f-email'), Product: prod, Message: v('#f-msg'), _subject: 'Website enquiry: ' + prod }, note,
        function () { f.reset(); note.textContent = 'Thank you. Your message has been sent and we will get back to you shortly.'; f.classList.add('sent'); },
        function () { sb.disabled = false; label.textContent = 'Send message'; });
    });
  }

  /* products page: filter products by application (#app=<id>) */
  var pg = document.getElementById('pgroups'), appBtns = document.querySelectorAll('.app-btn');
  if (pg && appBtns.length) {
    var bar = document.getElementById('pfilter'), none = document.querySelector('.pfilter-none');
    var label = bar.querySelector('strong'), head = bar.querySelector('.pfilter-t');
    var apply = function (id, scroll) {
      var name = '';
      appBtns.forEach(function (b) { var on = b.getAttribute('data-app') === id; b.setAttribute('aria-pressed', on ? 'true' : 'false'); if (on) name = b.getAttribute('data-name'); });
      if (!name) id = '';
      var shown = 0;
      pg.querySelectorAll('.ptile').forEach(function (t) {
        var ok = !id || (' ' + t.getAttribute('data-apps') + ' ').indexOf(' ' + id + ' ') > -1;
        t.hidden = !ok; if (ok) shown++;
      });
      pg.querySelectorAll('.pgroup').forEach(function (g) { g.hidden = !g.querySelector('.ptile:not([hidden])'); });
      bar.hidden = !id; none.hidden = !(id && !shown);
      label.textContent = name;
      if (scroll && id) {
        pg.scrollIntoView({ behavior: reduce ? 'auto' : 'smooth', block: 'start' });
        head.focus({ preventScroll: true });
      }
    };
    var fromHash = function () { var m = /(?:^|[#&])app=([\w-]+)/.exec(location.hash); apply(m ? m[1] : '', !!m); };
    appBtns.forEach(function (b) {
      b.addEventListener('click', function () {
        var id = b.getAttribute('data-app');
        if (b.getAttribute('aria-pressed') === 'true') { history.replaceState(null, '', location.pathname + location.search); apply('', false); return; }
        history.replaceState(null, '', '#app=' + id); apply(id, true);
      });
    });
    bar.querySelector('.pfilter-x').addEventListener('click', function () {
      history.replaceState(null, '', location.pathname + location.search); apply('', false);
      pg.scrollIntoView({ behavior: reduce ? 'auto' : 'smooth', block: 'start' });
    });
    window.addEventListener('hashchange', fromHash);
    fromHash();
  }
})();
