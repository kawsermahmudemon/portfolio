(function () {
  'use strict';
  var root = document.documentElement;
  var $ = function (s, c) { return (c || document).querySelector(s); };
  var $$ = function (s, c) { return Array.prototype.slice.call((c || document).querySelectorAll(s)); };
  var calm = window.matchMedia('(prefers-reduced-motion: reduce)');
  var bn = function () { return root.dataset.lang === 'bn'; };
  var t = function (en, b) { return bn() ? b : en; };
  var save = function (k, v) { try { localStorage.setItem(k, v); } catch (e) { /* storage is blocked */ } };
  var EMAIL = 'emonsarker.personal@gmail.com';

  /* Messages */
  var toast = $('#toast'), toastTimer;
  function say(msg) {
    ($('dialog[open]') || document.body).appendChild(toast);
    toast.textContent = msg;
    void toast.offsetWidth;
    toast.classList.add('on');
    clearTimeout(toastTimer);
    toastTimer = setTimeout(function () { toast.classList.remove('on'); }, 2600);
  }

  /* Theme and language */
  function labels() {
    $$('[data-en]').forEach(function (el) {
      var v = bn() ? el.dataset.bn : el.dataset.en;
      if (el.dataset.attr) el.setAttribute(el.dataset.attr, v); else el.textContent = v;
    });
  }
  function setTheme(v) {
    root.dataset.theme = v;
    save('theme', v);
    var m = $('meta[name="theme-color"]');
    if (m) m.content = v === 'dark' ? '#12163a' : '#edf0f1';
  }
  function flipTheme() { setTheme(root.dataset.theme === 'dark' ? 'light' : 'dark'); }
  function flipLang() {
    root.dataset.lang = root.lang = bn() ? 'en' : 'bn';
    save('lang', root.dataset.lang);
    labels();
    clock();
    paintRepos();
    drawVisible();
  }
  $$('[data-do="theme"]').forEach(function (b) { b.addEventListener('click', flipTheme); });
  $$('[data-do="lang"]').forEach(function (b) { b.addEventListener('click', flipLang); });
  labels();
  setTheme(root.dataset.theme);

  /* Email address */
  function copyEmail() {
    var ok = function () { say(t('Address copied', 'ঠিকানা কপি হয়েছে')); };
    var no = function () { say(EMAIL); };
    if (navigator.clipboard) navigator.clipboard.writeText(EMAIL).then(ok, no); else no();
  }
  $$('[data-do="copy"]').forEach(function (b) { b.addEventListener('click', copyEmail); });

  /* Share a certificate */
  $$('[data-share]').forEach(function (b) {
    b.addEventListener('click', function () {
      var url = b.dataset.share ? location.origin + b.dataset.share : location.origin + location.pathname;
      var ok = function () { say(t('Link copied', 'লিংক কপি হয়েছে')); };
      if (navigator.clipboard) navigator.clipboard.writeText(url).then(ok, function () { say(url); }); else say(url);
    });
  });

  /* Loom */
  var loom = $('#loom'), loomForm = $('#loom-form'), loomText = loom ? loom.dataset.text : '';
  function start() {
    if (!loom) return;
    var seen = false;
    new IntersectionObserver(function (e, o) {
      if (!e[0].isIntersecting || seen) return;
      seen = true; o.disconnect();
      window.Loom.weave(loom, loomText, !calm.matches);
    }, { threshold: 0.15 }).observe(loom);
  }
  if (loom) {
    var fonts = document.fonts ? Promise.all([
      document.fonts.load('800 40px "Anek"', 'EMON'),
      document.fonts.load('800 40px "Anek Emon"', 'ইমন')
    ]).catch(function () { /* fall back to the system font */ }) : Promise.resolve();
    fonts.then(start);
  }
  if (loomForm) {
    loomForm.addEventListener('submit', function (e) {
      e.preventDefault();
      var v = $('#loom-name').value.trim();
      if (!v) { $('#loom-name').focus(); return; }
      loomText = v;
      loom.setAttribute('aria-label', t('Cloth with the name ' + v + ' woven in', 'কাপড়ে বোনা নাম: ' + v));
      $('#loom-save').hidden = false;
      var go = function () { window.Loom.weave(loom, v, !calm.matches); };
      if (document.fonts) document.fonts.load('800 40px "Anek Bangla"', v).then(go, go); else go();
    });
    $('#loom-save').addEventListener('click', function () {
      loom.toBlob(function (b) {
        var a = document.createElement('a');
        a.href = URL.createObjectURL(b);
        a.download = 'woven-name.png';
        a.click();
        setTimeout(function () { URL.revokeObjectURL(a.href); }, 4000);
        say(t('Cloth saved', 'কাপড় সেভ হয়েছে'));
      });
    });
  }

  /* Cloth swatches are drawn only when they come near the screen */
  var near = new IntersectionObserver(function (list) {
    list.forEach(function (e) {
      if (e.isIntersecting) { window.Loom.swatch(e.target); e.target.dataset.drawn = '1'; near.unobserve(e.target); }
    });
  }, { rootMargin: '500px' });
  $$('canvas[data-motif]').forEach(function (c) { near.observe(c); });
  function drawVisible() { $$('canvas[data-drawn]').forEach(function (c) { window.Loom.swatch(c); }); }
  var width = window.innerWidth, resizeTimer;
  window.addEventListener('resize', function () {
    if (window.innerWidth === width) return;
    width = window.innerWidth;
    clearTimeout(resizeTimer);
    resizeTimer = setTimeout(function () { drawVisible(); if (loom) window.Loom.weave(loom, loomText, false); }, 180);
  });

  /* Filters */
  $$('[data-filters]').forEach(function (group) {
    var box = document.getElementById(group.dataset.filters);
    $$('button', group).forEach(function (b) {
      b.addEventListener('click', function () {
        $$('button', group).forEach(function (o) { o.setAttribute('aria-pressed', String(o === b)); });
        var f = b.dataset.filter;
        box.classList.toggle('filtered', f !== 'all');
        box.classList.add('open');
        $$('[data-cat]', box).forEach(function (el) { el.hidden = f !== 'all' && el.dataset.cat !== f; });
        $$('canvas[data-motif]', box).forEach(function (c) { if (c.dataset.drawn) window.Loom.swatch(c); });
        var more = $('[data-more="' + box.id + '"]');
        if (more) more.hidden = true;
      });
    });
  });
  $$('[data-more]').forEach(function (b) {
    b.addEventListener('click', function () {
      var box = document.getElementById(b.dataset.more);
      var first = $$('.extra', box)[0];
      box.classList.add('open');
      b.hidden = true;
      if (first) $('button', first).focus({ preventScroll: true });
    });
  });

  /* Dialogs */
  function openDialog(d) { if (d && !d.open) { d.showModal(); root.classList.add('locked'); } }
  $$('dialog').forEach(function (d) {
    d.addEventListener('close', function () {
      root.classList.remove('locked');
      if (d.classList.contains('project') && location.hash) history.replaceState(null, '', location.pathname + location.search);
    });
    d.addEventListener('click', function (e) {
      if (e.target === d || e.target.closest('[data-close]')) d.close();
    });
  });
  function openProject(id) {
    var d = document.getElementById('p-' + id);
    if (!d) return false;
    openDialog(d);
    $$('canvas[data-motif]', d).forEach(function (c) { window.Loom.swatch(c); c.dataset.drawn = '1'; });
    history.replaceState(null, '', '#' + id);
    return true;
  }
  $$('[data-project]').forEach(function (b) { b.addEventListener('click', function () { openProject(b.dataset.project); }); });
  function fromHash() { var h = decodeURIComponent(location.hash.slice(1)); if (h) openProject(h); }
  window.addEventListener('hashchange', fromHash);
  fromHash();

  /* Picture viewer for certificates and photos */
  var viewer = $('#viewer'), set = [], at = 0;
  function show(i) {
    at = (i + set.length) % set.length;
    var d = set[at].dataset, img = $('img', viewer), cloth = $('canvas', viewer);
    img.hidden = !d.view; cloth.hidden = !!d.view;
    if (d.view) { img.src = d.view; img.alt = d.alt || d.title; } else { img.removeAttribute('src'); img.alt = ''; window.Loom.swatch(cloth); }
    $('h2', viewer).textContent = bn() && d.titleBn ? d.titleBn : d.title;
    $('.v-org', viewer).textContent = d.org || '';
    $('.v-date', viewer).textContent = d.date || '';
    $('.v-about', viewer).textContent = d.about || '';
    var f = $('.v-file', viewer);
    f.hidden = !d.file;
    if (d.file) f.href = d.file;
    var l = $('.v-link', viewer);
    l.hidden = !d.link;
    l.dataset.share = d.link || '';
    $('.v-count', viewer).textContent = (at + 1) + ' / ' + set.length;
  }
  $$('[data-viewer]').forEach(function (b) {
    b.addEventListener('click', function () {
      set = $$('[data-viewer="' + b.dataset.viewer + '"]').filter(function (x) { return x.offsetParent !== null; });
      openDialog(viewer);
      show(set.indexOf(b));
    });
  });
  if (viewer) {
    $('[data-step="-1"]', viewer).addEventListener('click', function () { show(at - 1); });
    $('[data-step="1"]', viewer).addEventListener('click', function () { show(at + 1); });
    viewer.addEventListener('keydown', function (e) {
      if (e.key === 'ArrowLeft') show(at - 1);
      if (e.key === 'ArrowRight') show(at + 1);
    });
  }

  /* Search and menu */
  var finder = $('#finder');
  if (finder) {
    var input = $('#find-input'), list = $('#find-list'), picked = 0, shown = [];
    var items = JSON.parse($('#find-data').textContent);
    var actions = { theme: flipTheme, lang: flipLang, copy: copyEmail };
    var pick = function (i) {
      if (!shown.length) { input.removeAttribute('aria-activedescendant'); return; }
      picked = (i + shown.length) % shown.length;
      $$('[role="option"]', list).forEach(function (li, n) {
        li.setAttribute('aria-selected', String(n === picked));
        if (n === picked) { input.setAttribute('aria-activedescendant', li.id); li.scrollIntoView({ block: 'nearest' }); }
      });
    };
    var run = function (it) {
      finder.close();
      if (it.do) actions[it.do]();
      else if (it.project) openProject(it.project);
      else if (it.cert) {
        var el = document.getElementById(it.cert), box = $('#cert-grid');
        $('[data-filters="cert-grid"] button').click();
        box.classList.add('open');
        $('button', el).click();
      } else location.href = it.href;
    };
    var search = function () {
      var q = input.value.trim().toLowerCase();
      shown = items.filter(function (it) {
        return q ? (it.en + ' ' + it.bn + ' ' + (it.more || '')).toLowerCase().indexOf(q) > -1 : it.top;
      }).slice(0, 12);
      list.textContent = '';
      shown.forEach(function (it, n) {
        var li = document.createElement('li'), k = document.createElement('span');
        li.id = 'f' + n; li.setAttribute('role', 'option');
        li.textContent = t(it.en, it.bn);
        k.textContent = t(it.kind[0], it.kind[1]);
        li.appendChild(k);
        li.addEventListener('click', function () { run(it); });
        li.addEventListener('mousemove', function () { if (picked !== n) pick(n); });
        list.appendChild(li);
      });
      $('#find-none').hidden = shown.length > 0;
      pick(0);
    };
    var openFinder = function () { input.value = ''; openDialog(finder); search(); input.focus(); };
    $$('[data-do="find"]').forEach(function (b) { b.addEventListener('click', openFinder); });
    input.addEventListener('input', search);
    input.addEventListener('keydown', function (e) {
      if (e.key === 'ArrowDown') { e.preventDefault(); pick(picked + 1); }
      if (e.key === 'ArrowUp') { e.preventDefault(); pick(picked - 1); }
      if (e.key === 'Enter' && shown[picked]) { e.preventDefault(); run(shown[picked]); }
    });
    document.addEventListener('keydown', function (e) {
      if ((e.ctrlKey || e.metaKey) && e.key.toLowerCase() === 'k') { e.preventDefault(); if (!$('dialog[open]')) openFinder(); }
    });
  }

  /* My local time */
  var clockEl = $('#clock');
  function clock() {
    if (!clockEl) return;
    clockEl.textContent = new Intl.DateTimeFormat(bn() ? 'bn-BD' : 'en-GB', { timeZone: 'Asia/Dhaka', weekday: 'long', hour: 'numeric', minute: '2-digit', hour12: true }).format(new Date());
  }
  clock();
  setInterval(clock, 20000);

  /* Current section in the menu */
  var links = $$('.nav a[href*="#"]');
  if (links.length && $('main.home')) {
    var spy = new IntersectionObserver(function (l) {
      l.forEach(function (e) {
        if (!e.isIntersecting) return;
        links.forEach(function (a) {
          if (e.target.id && a.hash === '#' + e.target.id) a.setAttribute('aria-current', 'true'); else a.removeAttribute('aria-current');
        });
      });
    }, { rootMargin: '-30% 0px -65% 0px' });
    $$('main > section').forEach(function (s) { spy.observe(s); });
  }

  /* GitHub: adds the language and the last update to each project, and lists new ones */
  var repoBox = $('#repos'), repos = [];
  function paintRepos() {
    repos.forEach(function (r) {
      var li = $('[data-repo="' + r.full_name + '"]', repoBox);
      if (!li) {
        li = document.createElement('li'); li.dataset.repo = r.full_name;
        var a = document.createElement('a'), p = document.createElement('p'), m = document.createElement('p');
        a.href = 'https://github.com/' + r.full_name; a.textContent = r.name; p.textContent = r.description || ''; m.className = 'meta';
        li.appendChild(a); li.appendChild(p); li.appendChild(m); repoBox.appendChild(li);
      }
      var day = new Intl.DateTimeFormat(bn() ? 'bn-BD' : 'en-GB', { day: 'numeric', month: 'long', year: 'numeric' }).format(new Date(r.pushed_at));
      $('.meta', li).textContent = r.language + ', ' + t('updated ' + day, 'আপডেট ' + day);
    });
  }
  if (repoBox) {
    new IntersectionObserver(function (e, o) {
      if (!e[0].isIntersecting) return;
      o.disconnect();
      fetch('https://api.github.com/users/kawsermahmudemon/repos?sort=pushed&per_page=30')
        .then(function (r) { if (!r.ok) throw new Error(r.status); return r.json(); })
        .then(function (d) { repos = d.filter(function (r) { return !r.fork && !r.archived && r.language; }).slice(0, 8); paintRepos(); })
        .catch(function () { /* the written list stays */ });
    }, { rootMargin: '600px' }).observe(repoBox);
  }

  /* Contact: opens the visitor's own email app */
  var form = $('#contact-form');
  if (form) form.addEventListener('submit', function (e) {
    e.preventDefault();
    var name = $('#c-name').value.trim(), msg = $('#c-msg').value.trim();
    if (!msg) { $('#c-msg').focus(); say(t('Write a short message first', 'আগে একটু মেসেজ লিখুন')); return; }
    location.href = 'mailto:' + EMAIL + '?subject=' + encodeURIComponent('From your website' + (name ? ', ' + name : '')) +
      '&body=' + encodeURIComponent(msg + (name ? '\n\n' + name : ''));
    say(t('Opening your email app', 'ইমেইল অ্যাপ খুলছে'));
  });

  if ('serviceWorker' in navigator && location.protocol === 'https:') navigator.serviceWorker.register('/sw.js').catch(function () { /* works online without it */ });
})();
