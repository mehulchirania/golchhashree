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

  /* contact form: prefill product from ?product=, compose a mailto */
  var f = document.getElementById('form');
  if (f) {
    var q = new URLSearchParams(location.search).get('product'), sel = f.querySelector('#f-product');
    if (q && sel.querySelector('option[value="' + q + '"]')) sel.value = q;
    f.addEventListener('submit', function (e) {
      e.preventDefault();
      var ok = true;
      f.querySelectorAll('[required]').forEach(function (el) { var bad = !el.value.trim(); el.classList.toggle('invalid', bad); if (bad && ok) { el.focus(); ok = false; } });
      var note = f.querySelector('.form-note');
      if (!ok) { note.textContent = 'Please fill in your name and phone number.'; return; }
      var v = function (id) { return f.querySelector(id).value.trim(); };
      var prod = sel.value ? sel.options[sel.selectedIndex].text : 'General enquiry';
      var data = { Name: v('#f-name'), Phone: v('#f-phone'), Email: v('#f-email'), Product: prod, Message: v('#f-msg'), _subject: 'Website enquiry: ' + prod, _template: 'table', _honey: f.querySelector('[name=_honey]').value };
      var mailto = function () {
        var body = 'Name: ' + data.Name + '\nPhone: ' + data.Phone + '\nEmail: ' + data.Email + '\nProduct: ' + prod + '\n\n' + data.Message;
        location.href = 'mailto:sales@golchhashree.com?subject=' + encodeURIComponent(data._subject) + '&body=' + encodeURIComponent(body);
        note.textContent = 'We could not send it from here, so your email app should open with the message ready. Or call +91 98317 22083.';
      };
      var sb = f.querySelector('button[type=submit]'), label = sb.querySelector('.btn-label');
      sb.disabled = true; label.textContent = 'Sending…'; note.textContent = '';
      fetch('https://formsubmit.co/ajax/sales@golchhashree.com', { method: 'POST', headers: { 'Content-Type': 'application/json', Accept: 'application/json' }, body: JSON.stringify(data) })
        .then(function (r) { return r.json().then(function (j) { if (!r.ok || String(j.success) !== 'true') throw 0; }); })
        .then(function () { f.reset(); note.textContent = 'Thank you. Your message has been sent and we will get back to you shortly.'; f.classList.add('sent'); })
        .catch(mailto)
        .then(function () { sb.disabled = false; label.textContent = 'Send message'; });
    });
  }
})();
