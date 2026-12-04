/* Golchhashree demo site: menu, reveal-on-scroll, guided quote form (mailto, frontend only). */
(function () {
  'use strict';
  var SALES = 'sales@golchhashree.com';

  /* mobile menu */
  var btn = document.querySelector('.menu-btn');
  var panel = document.getElementById('mobile-nav');
  if (btn && panel) {
    btn.addEventListener('click', function () {
      var open = panel.classList.toggle('open');
      btn.setAttribute('aria-expanded', open ? 'true' : 'false');
    });
  }

  /* scroll fade: hidden state only exists in CSS under .js + no-preference; content stays visible otherwise */
  var calm = window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches;
  var items = document.querySelectorAll('.sec-head, .page-title h1, .pcard, .chips-row li, .why > div, .why-list > div, .facts-strip > div, .enq tbody tr, .spec-table tbody tr, .card, .acard, .app-grid > *, .values > *, .ind-list > li, .cta-card, .duo > *, .related, .grades > *');
  if (!calm && 'IntersectionObserver' in window && items.length) {
    var seen = new Map();
    items.forEach(function (el) {
      if (el.closest('.hero, .wz')) return;
      var p = el.parentNode, n = seen.get(p) || 0;
      seen.set(p, n + 1);
      el.style.setProperty('--d', Math.min(n, 5) * 70 + 'ms');
      el.classList.add('rv');
    });
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (e) {
        if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); }
      });
    }, { rootMargin: '0px 0px -6% 0px', threshold: 0.05 });
    document.querySelectorAll('.rv').forEach(function (el) { io.observe(el); });
  }

  /* guided quote form: one question per screen, tap to choose, mailto on submit */
  var root = document.getElementById('quote');
  if (!root || !root.classList.contains('wz')) return;
  var PRODUCTS, INDUSTRIES;
  try { PRODUCTS = JSON.parse(root.dataset.products); INDUSTRIES = JSON.parse(root.dataset.industries); } catch (e) { return; }
  var PHONE = root.dataset.phone, PHONE_T = root.dataset.phoneT, WA = root.dataset.wa;
  var KEY = 'gq-quote-v1';
  var reduce = window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches;

  var QTY = ['Under 1 tonne', '1 to 5 tonnes', '5 to 20 tonnes', '20 tonnes or more', 'One-time trial lot'];
  var WHERE = [
    ['Kolkata', 'Pickup or local delivery'],
    ['Rest of West Bengal', ''],
    ['Eastern India', 'Odisha, Bihar, Jharkhand, Assam and the North East'],
    ['Elsewhere in India', '']
  ];
  var WHEN = [['Urgent, this week', ''], ['This month', ''], ['Planning or price check', 'No immediate order']];
  var TYPES = [['quote', 'A price quote', 'Availability and current rates'], ['datasheet', 'A datasheet', 'Specifications and packing details'], ['sample', 'A sample', 'For trial or approval']];
  var PREF = [['call', 'Call me'], ['whatsapp', 'WhatsApp'], ['email', 'Email']];
  var NOTSURE = 'not-sure';
  var STEPS = ['products', 'qty', 'industry', 'where', 'when', 'type', 'contact', 'review'];
  var LAST = STEPS.length - 1;

  function labelOf(slug) {
    if (slug === NOTSURE) return 'Not sure, please suggest';
    for (var i = 0; i < PRODUCTS.length; i++) if (PRODUCTS[i][0] === slug) return PRODUCTS[i][1];
    return slug;
  }

  /* ---- state, kept in sessionStorage so a reload does not lose answers ---- */
  var qs = location.search;
  var params = new URLSearchParams(qs);
  var urlProducts = (params.get('product') || '').split(',').filter(function (p) { return PRODUCTS.some(function (x) { return x[0] === p; }); });
  var urlType = params.get('type') === 'datasheet' ? 'datasheet' : params.get('type') === 'sample' ? 'sample' : '';
  var state = null;
  try { state = JSON.parse(sessionStorage.getItem(KEY)); } catch (e) {}
  if (!state || state.qs !== qs || typeof state.s !== 'number') {
    state = { qs: qs, s: 0, a: { products: urlProducts, type: urlType || 'quote', pref: 'call' } };
    if (urlProducts.length) state.s = 1;           // product already known: skip question 1
  }
  var a = state.a;
  var step = Math.min(Math.max(state.s, 0), LAST);
  var editing = false;
  var timer = null;
  var inputMode = 'pointer';
  var first = true;

  function save() { state.a = a; state.s = step; try { sessionStorage.setItem(KEY, JSON.stringify(state)); } catch (e) {} }
  function wipe() { try { sessionStorage.removeItem(KEY); } catch (e) {} }

  /* ---- datasheet wording on the page chrome ---- */
  function pageWording() {
    var sheet = a.type === 'datasheet';
    var h1 = document.querySelector('h1');
    if (h1) h1.textContent = sheet ? 'Request a datasheet' : a.type === 'sample' ? 'Request a sample' : 'Request a quote';
    var lead = document.querySelector('.page-title .lead');
    if (lead) lead.textContent = sheet ? 'Tell us what you need and how to reach you. We send the datasheet and current rates.' : 'Answer a few quick questions, tap to choose. We reply with availability and rates.';
    document.title = document.title.replace(/Request a (quote|datasheet|sample)/, sheet ? 'Request a datasheet' : a.type === 'sample' ? 'Request a sample' : 'Request a quote');
  }

  /* ---- tiny DOM helper ---- */
  function el(tag, attrs, kids) {
    var n = document.createElement(tag);
    if (attrs) for (var k in attrs) {
      if (k === 'text') n.textContent = attrs[k];
      else if (attrs[k] === true) n.setAttribute(k, '');
      else if (attrs[k] !== false && attrs[k] != null) n.setAttribute(k, attrs[k]);
    }
    (kids || []).forEach(function (c) { if (c) n.appendChild(typeof c === 'string' ? document.createTextNode(c) : c); });
    return n;
  }
  function icon(d) {
    var ns = 'http://www.w3.org/2000/svg';
    var s = document.createElementNS(ns, 'svg');
    s.setAttribute('viewBox', '0 0 24 24'); s.setAttribute('width', '18'); s.setAttribute('height', '18'); s.setAttribute('fill', 'none');
    s.setAttribute('stroke', 'currentColor'); s.setAttribute('stroke-width', '2'); s.setAttribute('stroke-linecap', 'round'); s.setAttribute('stroke-linejoin', 'round'); s.setAttribute('aria-hidden', 'true');
    var p = document.createElementNS(ns, 'path'); p.setAttribute('d', d); s.appendChild(p); return s;
  }

  /* ---- shell: progress + live count are created once ---- */
  root.innerHTML = '';
  root.classList.add('wz-on');
  var back = el('button', { type: 'button', 'class': 'wz-back', 'aria-label': 'Back' }, [icon('M15 18l-6-6 6-6'), el('span', { text: 'Back' })]);
  var segs = el('div', { 'class': 'wz-bar', 'aria-hidden': 'true' });
  STEPS.forEach(function () { segs.appendChild(el('span')); });
  var count = el('p', { 'class': 'wz-count', 'aria-live': 'polite', 'aria-atomic': 'true' });
  var top = el('div', { 'class': 'wz-top' }, [back, segs, count]);
  var stage = el('div', { 'class': 'wz-stage' });
  root.appendChild(top); root.appendChild(stage);

  back.addEventListener('click', function () { clearTimeout(timer); if (step > 0) go(editing ? LAST : step - 1); });
  root.addEventListener('keydown', function () { inputMode = 'key'; }, true);
  root.addEventListener('pointerdown', function () { inputMode = 'pointer'; }, true);

  function go(n) {
    clearTimeout(timer);
    step = n; if (n === LAST) editing = false;
    save(); render();
  }
  function next() { go(editing ? LAST : step + 1); }
  function edit(n) { editing = true; go(n); }

  function render() {
    var id = STEPS[step];
    back.hidden = step === 0;
    top.classList.toggle('no-back', step === 0);
    Array.prototype.forEach.call(segs.children, function (s, i) { s.classList.toggle('on', i <= step); });
    count.textContent = 'Step ' + (step + 1) + ' of ' + STEPS.length;
    stage.innerHTML = '';
    var view = el('div', { 'class': 'wz-step' });
    var build = BUILD[id](view);
    stage.appendChild(view);
    if (id === 'products' || id === 'contact' || id === 'review') pageWording();
    if (first) first = false;
    else if (build !== false) { var h = view.querySelector('.wz-q'); if (h) h.focus(); }
  }

  function heading(text, hint) {
    var f = document.createDocumentFragment();
    f.appendChild(el('h2', { 'class': 'wz-q', tabindex: '-1', text: text }));
    if (hint) f.appendChild(el('p', { 'class': 'wz-hint', text: hint }));
    return f;
  }
  function actions(view, label, onClick, hidden) {
    var b = el('button', { type: 'button', 'class': 'btn btn-primary wz-next', text: label });
    if (hidden) b.hidden = true;
    b.addEventListener('click', onClick);
    view.appendChild(el('div', { 'class': 'wz-actions' }, [b]));
    return b;
  }

  /* single choice as radio rows (or chips). Pointer taps advance by themselves; keyboard users get a Continue button. */
  function single(view, q, hint, name, opts, key, chips, onDone) {
    view.appendChild(heading(q, hint));
    var fs = el('fieldset', { 'class': 'wz-set' }, [el('legend', { 'class': 'sr', text: q })]);
    var box = el('div', { 'class': chips ? 'chips wz-chips' : 'wz-opts' });
    opts.forEach(function (o, i) {
      var v = typeof o === 'string' ? o : o[0];
      var t = typeof o === 'string' ? o : (o.length > 2 ? o[1] : o[0]);
      var sub = typeof o === 'string' ? '' : (o.length > 2 ? o[2] : o[1]);
      var inp = el('input', { type: 'radio', name: name, value: v });
      if (a[key] === v) inp.checked = true;
      var span = chips ? el('span', { text: t }) : el('span', { 'class': 'wz-t' }, [el('b', { text: t }), sub ? el('small', { text: sub }) : null]);
      box.appendChild(el('label', { 'class': chips ? 'chip' : 'wz-opt' }, [inp, span]));
      inp.addEventListener('change', function () {
        a[key] = v; save(); btn.hidden = false;
        if (onDone) onDone();
        if (inputMode === 'pointer') { clearTimeout(timer); timer = setTimeout(next, reduce ? 0 : 220); }
      });
    });
    fs.appendChild(box); view.appendChild(fs);
    var btn = actions(view, editing ? 'Save and review' : 'Continue', function () { next(); }, !a[key]);
  }

  var BUILD = {
    products: function (view) {
      var q = 'What do you need?';
      view.appendChild(heading(q, 'Choose all that apply.'));
      var fs = el('fieldset', { 'class': 'wz-set' }, [el('legend', { 'class': 'sr', text: q })]);
      var box = el('div', { 'class': 'chips wz-chips' });
      var all = PRODUCTS.concat([[NOTSURE, 'Not sure, suggest for me']]);
      var err = el('p', { 'class': 'wz-err', role: 'alert', hidden: true, text: 'Choose at least one, or pick "Not sure".' });
      all.forEach(function (p) {
        var inp = el('input', { type: 'checkbox', name: 'product', value: p[0] });
        if (a.products.indexOf(p[0]) > -1) inp.checked = true;
        box.appendChild(el('label', { 'class': 'chip' + (p[0] === NOTSURE ? ' chip-alt' : '') }, [inp, el('span', { text: p[1] })]));
      });
      box.addEventListener('change', function (e) {
        var t = e.target;
        if (t.value === NOTSURE && t.checked) box.querySelectorAll('input').forEach(function (i) { if (i !== t) i.checked = false; });
        else if (t.checked) { var ns = box.querySelector('input[value="' + NOTSURE + '"]'); if (ns) ns.checked = false; }
        a.products = Array.prototype.filter.call(box.querySelectorAll('input'), function (i) { return i.checked; }).map(function (i) { return i.value; });
        err.hidden = true; save();
      });
      fs.appendChild(box); view.appendChild(fs); view.appendChild(err);
      actions(view, editing ? 'Save and review' : 'Continue', function () {
        if (!a.products.length) { err.hidden = false; box.querySelector('input').focus(); return; }
        next();
      });
    },
    qty: function (view) { single(view, 'About how much do you need each month?', 'A rough range is fine.', 'qty', QTY, 'qty'); },
    industry: function (view) {
      single(view, 'What do you make?', 'Choose the nearest industry.', 'industry', INDUSTRIES.concat(['Other, not listed']), 'industry', true);
    },
    where: function (view) { single(view, 'Where should we deliver?', '', 'where', WHERE, 'where'); },
    when: function (view) { single(view, 'When do you need it?', '', 'when', WHEN, 'when'); },
    type: function (view) {
      single(view, 'What should we send you?', '', 'type', TYPES.map(function (t) { return [t[0], t[1], t[2]]; }), 'type', false, pageWording);
    },
    contact: function (view) {
      view.appendChild(heading('Where should we send it?', 'Name and phone are enough. We will not share your details.'));
      var form = el('form', { novalidate: true, 'class': 'wz-form' });
      function fld(id, label, type, attrs, req, errText) {
        var inp = el('input', { id: 'wz-' + id, name: id, type: type, value: a[id] || '' });
        for (var k in attrs) inp.setAttribute(k, attrs[k]);
        var er = el('p', { 'class': 'err', id: 'wz-' + id + '-err', text: errText });
        var wrap = el('div', { 'class': 'field' }, [el('label', { 'for': 'wz-' + id }, [label, req ? el('span', { 'class': 'req', 'aria-hidden': 'true', text: ' *' }) : el('span', { 'class': 'opt', text: ' (optional)' })]), inp, er]);
        inp.addEventListener('input', function () { a[id] = inp.value; save(); if (wrap.classList.contains('bad')) check(id); });
        inp.addEventListener('blur', function () { if (inp.value || wrap.classList.contains('bad')) check(id); });
        form.appendChild(wrap);
        return inp;
      }
      var iName = fld('name', 'Your name', 'text', { autocomplete: 'name', required: '' }, true, 'Enter your name.');
      var iCo = fld('company', 'Company', 'text', { autocomplete: 'organization' }, false, '');
      var iPhone = fld('phone', 'Phone', 'tel', { autocomplete: 'tel', inputmode: 'tel', required: '' }, true, 'Enter a phone number we can call, with at least 8 digits.');
      var iMail = fld('email', 'Email', 'email', { autocomplete: 'email' }, false, 'Enter a valid email address.');
      var prefLegend = el('legend', { text: 'How should we reach you?' });
      var prefBox = el('div', { 'class': 'chips wz-chips' });
      PREF.forEach(function (p) {
        var inp = el('input', { type: 'radio', name: 'pref', value: p[0] });
        if (a.pref === p[0]) inp.checked = true;
        inp.addEventListener('change', function () { a.pref = p[0]; save(); if (a.email || p[0] !== 'email') clearBad(iMail); else check('email'); });
        prefBox.appendChild(el('label', { 'class': 'chip' }, [inp, el('span', { text: p[1] })]));
      });
      form.appendChild(el('fieldset', { 'class': 'wz-set wz-pref' }, [prefLegend, prefBox]));

      function clearBad(inp) { var w = inp.closest('.field'); if (w) w.classList.remove('bad'); inp.removeAttribute('aria-invalid'); inp.removeAttribute('aria-describedby'); }
      function setBad(inp, bad) {
        var w = inp.closest('.field'); w.classList.toggle('bad', bad);
        if (bad) { inp.setAttribute('aria-invalid', 'true'); inp.setAttribute('aria-describedby', inp.id + '-err'); } else clearBad(inp);
      }
      function check(id) {
        var ok = true, v = (a[id] || '').trim();
        if (id === 'name') { ok = !!v; setBad(iName, !ok); }
        if (id === 'phone') { ok = v.replace(/\D/g, '').length >= 8; setBad(iPhone, !ok); }
        if (id === 'email') {
          ok = v ? /^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(v) : a.pref !== 'email';
          iMail.closest('.field').querySelector('.err').textContent = v || a.pref !== 'email' ? 'Enter a valid email address.' : 'Add an email address, or choose another way to reach you.';
          setBad(iMail, !ok);
        }
        return ok;
      }
      form.addEventListener('submit', function (ev) { ev.preventDefault(); proceed(); });
      function proceed() {
        var bad = null;
        ['name', 'phone', 'email'].forEach(function (id) { if (!check(id) && !bad) bad = { name: iName, phone: iPhone, email: iMail }[id]; });
        if (bad) { bad.focus(); return; }
        next();
      }
      view.appendChild(form);
      var b = el('button', { type: 'submit', 'class': 'btn btn-primary wz-next', text: editing ? 'Save and review' : 'Review request' });
      form.appendChild(el('div', { 'class': 'wz-actions' }, [b]));
      iName.autocomplete = 'name';
    },
    review: function (view) {
      view.appendChild(heading('Check and send', 'Everything look right? Change anything with one tap.'));
      var rows = [
        ['Products', a.products.map(labelOf).join(', '), 0],
        ['Monthly quantity', a.qty, 1],
        ['Industry', a.industry, 2],
        ['Delivery', a.where, 3],
        ['Timeline', a.when, 4],
        ['Sending you', (TYPES.filter(function (t) { return t[0] === a.type; })[0] || [0, ''])[1].replace(/^A /, 'A '), 5],
        ['Contact', [a.name, a.company, a.phone, a.email].filter(Boolean).join(', ') + ' (' + (PREF.filter(function (p) { return p[0] === a.pref; })[0] || [0, ''])[1].toLowerCase() + ')', 6]
      ];
      var dl = el('dl', { 'class': 'wz-sum' });
      rows.forEach(function (r) {
        var b = el('button', { type: 'button', 'class': 'wz-change', 'aria-label': 'Change ' + r[0].toLowerCase() }, [el('span', { text: 'Change' })]);
        b.addEventListener('click', function () { edit(r[2]); });
        dl.appendChild(el('div', null, [el('dt', { text: r[0] }), el('dd', { text: r[1] || 'Not given' }), b]));
      });
      view.appendChild(dl);
      actions(view, 'Prepare quote email', submit);
      view.appendChild(el('p', { 'class': 'fine', text: 'This opens your email app with the request ready to send to ' + SALES + '. Nothing is sent until you press Send. Prefer to talk? Call ' + PHONE + '.' }));
    }
  };

  /* ---- submit: same mailto behaviour as before, plus confirmation screen ---- */
  function build() {
    var names = a.products.map(labelOf);
    var kind = a.type === 'datasheet' ? 'Datasheet request' : a.type === 'sample' ? 'Sample request' : 'Quote request';
    var pref = (PREF.filter(function (p) { return p[0] === a.pref; })[0] || [0, ''])[1];
    var lines = [
      kind + ' from the website', '',
      'Products: ' + names.join(', '),
      'Monthly quantity: ' + (a.qty || 'not specified'),
      'Industry: ' + (a.industry || 'not specified'),
      'Delivery: ' + (a.where || 'not specified'),
      'Timeline: ' + (a.when || 'not specified'),
      'Request type: ' + kind.replace(' request', ''), '',
      'Name: ' + (a.name || '').trim(),
      'Company: ' + ((a.company || '').trim() || 'not specified'),
      'Phone: ' + (a.phone || '').trim(),
      'Email: ' + ((a.email || '').trim() || 'not specified'),
      'Preferred contact: ' + pref
    ];
    return { subject: kind + ': ' + names.join(', ') + ' (' + ((a.company || '').trim() || (a.name || '').trim()) + ')', body: lines.join('\r\n') };
  }

  function submit() {
    var m = build();
    var href = 'mailto:' + SALES + '?subject=' + encodeURIComponent(m.subject) + '&body=' + encodeURIComponent(m.body);
    wipe();
    stage.innerHTML = ''; top.hidden = true;
    var h = el('h2', { 'class': 'wz-q', tabindex: '-1', text: 'Your ' + (a.type === 'datasheet' ? 'datasheet' : a.type === 'sample' ? 'sample' : 'quote') + ' email is ready' });
    var pre = el('pre', { text: 'To: ' + SALES + '\nSubject: ' + m.subject + '\n\n' + m.body.replace(/\r\n/g, '\n') });
    var again = el('a', { 'class': 'btn btn-primary', href: href, text: 'Open email again' });
    var wa = el('a', { 'class': 'btn btn-ghost', href: 'https://wa.me/' + WA + '?text=' + encodeURIComponent(m.body), rel: 'noopener', text: 'Send on WhatsApp' });
    var tel = el('a', { 'class': 'btn btn-ghost', href: 'tel:' + PHONE_T }, ['Call ', el('span', { 'class': 'num', text: PHONE })]);
    var redo = el('button', { type: 'button', 'class': 'wz-link', text: 'Start a new request' });
    var edit2 = el('button', { type: 'button', 'class': 'wz-link', text: 'Edit this request' });
    var done = el('div', { 'class': 'wz-step wz-done', role: 'status' }, [h,
      el('p', { text: 'Your email app should have opened with this request. If it did not, use the buttons below.' }), pre,
      el('div', { 'class': 'btn-row wz-done-act' }, [again, wa, tel]), el('div', { 'class': 'wz-links' }, [edit2, redo])]);
    stage.appendChild(done); h.focus();
    redo.addEventListener('click', function () { a = { products: [], type: 'quote', pref: 'call' }; state.qs = ''; top.hidden = false; editing = false; step = 0; save(); render(); });
    edit2.addEventListener('click', function () { top.hidden = false; step = LAST; save(); render(); });
    window.location.href = href;
  }

  /* Arriving with a stored state that was past the end (e.g. review): ensure answers exist. */
  if (!a.products) a.products = [];
  render();
  pageWording();
})();
