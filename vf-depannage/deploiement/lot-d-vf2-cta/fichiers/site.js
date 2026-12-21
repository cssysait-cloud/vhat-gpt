/* VF Dépannage — animations et interactions (JavaScript natif, sans dépendance).
   La boucle d'animation ne tourne que pendant le défilement ; tout est désactivé
   si l'utilisateur a demandé moins d'animations. */
(() => {
  'use strict';
  const doc = document.documentElement;
  doc.classList.remove('no-js'); doc.classList.add('js');
  const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const fine = matchMedia('(hover: hover) and (pointer: fine)').matches;
  const $ = (s, c = document) => c.querySelector(s);
  const $$ = (s, c = document) => Array.from(c.querySelectorAll(s));
  const clamp = (v, a, b) => Math.min(b, Math.max(a, v));
  const lerp = (a, b, t) => a + (b - a) * t;
  let vw = innerWidth, vh = innerHeight;

  /* Titres découpés en mots (chaque mot monte depuis un masque) */
  $$('.split').forEach((el) => {
    let i = 0;
    const walk = (node) => {
      Array.from(node.childNodes).forEach((n) => {
        if (n.nodeType === 3) {
          const parts = n.textContent.split(/(\s+)/);
          const frag = document.createDocumentFragment();
          parts.forEach((p) => {
            if (!p) return;
            if (/^\s+$/.test(p)) { frag.appendChild(document.createTextNode(' ')); return; }
            const w = document.createElement('span'); w.className = 'wd';
            const inner = document.createElement('span'); inner.className = 'wd__in';
            inner.style.setProperty('--i', i++); inner.textContent = p;
            w.appendChild(inner); frag.appendChild(w);
          });
          n.replaceWith(frag);
        } else if (n.nodeType === 1) walk(n);
      });
    };
    walk(el);
  });

  /* Phrase dont les mots s'allument au défilement */
  const statements = $$('[data-statement]').map((el) => {
    const walk = (node, hl) => {
      Array.from(node.childNodes).forEach((n) => {
        if (n.nodeType === 3) {
          const frag = document.createDocumentFragment();
          n.textContent.split(/(\s+)/).forEach((p) => {
            if (!p) return;
            if (/^\s+$/.test(p)) { frag.appendChild(document.createTextNode(' ')); return; }
            const s = document.createElement('span'); s.className = 'w' + (hl ? ' hl' : ''); s.textContent = p; frag.appendChild(s);
          });
          n.replaceWith(frag);
        } else if (n.nodeType === 1) { const isHl = n.tagName === 'MARK'; if (isHl) { const t = document.createTextNode(n.textContent); n.replaceWith(t); walk({ childNodes: [t] }, true); } else walk(n, hl); }
      });
    };
    walk(el, false);
    return { el, words: $$('.w', el), lit: -1, top: 0, h: 0 };
  });

  /* Héros : entrée au chargement */
  const hero = $('.hero');
  requestAnimationFrame(() => setTimeout(() => { hero && hero.classList.add('is-in'); $$('.hero .split').forEach((e) => e.classList.add('is-in')); }, 60));

  /* Apparitions au défilement, avec décalage pour les listes [data-stagger] */
  $$('[data-stagger]').forEach((p) => Array.from(p.children).forEach((c, i) => { c.setAttribute('data-reveal', c.getAttribute('data-reveal') || ''); c.style.setProperty('--d', i * 90); }));
  const reveals = $$('[data-reveal], .split:not(.hero .split)');
  if (reduce || !('IntersectionObserver' in window)) reveals.forEach((e) => e.classList.add('is-in'));
  else {
    const io = new IntersectionObserver((es) => es.forEach((e) => { if (e.isIntersecting) { e.target.classList.add('is-in'); io.unobserve(e.target); } }), { rootMargin: '0px 0px -8% 0px', threshold: 0.08 });
    reveals.forEach((e) => io.observe(e));
  }

  /* Compteurs */
  const runCount = (el) => {
    const to = parseFloat(el.dataset.count);
    if (reduce) { el.textContent = to; return; }
    const t0 = performance.now();
    const tick = (now) => { const k = clamp((now - t0) / 1400, 0, 1); el.textContent = Math.round(to * (1 - Math.pow(1 - k, 3))); if (k < 1) requestAnimationFrame(tick); };
    requestAnimationFrame(tick);
  };
  if ('IntersectionObserver' in window) {
    const cio = new IntersectionObserver((es) => es.forEach((e) => { if (e.isIntersecting) { cio.unobserve(e.target); runCount(e.target); } }), { threshold: 0.6 });
    $$('[data-count]').forEach((e) => { if (!reduce) e.textContent = '0'; cio.observe(e); });
  }

  /* Menu plein écran */
  const burger = $('.burger'), menu = $('#menu');
  const setMenu = (open) => {
    doc.classList.toggle('is-menu-open', open);
    burger.setAttribute('aria-expanded', String(open));
    burger.setAttribute('aria-label', open ? 'Fermer le menu' : 'Ouvrir le menu');
    menu.inert = !open; menu.setAttribute('aria-hidden', String(!open));
    if (open) header.classList.remove('is-hidden');
  };
  if (burger && menu) {
    menu.inert = true;
    burger.addEventListener('click', () => setMenu(!doc.classList.contains('is-menu-open')));
    $$('a', menu).forEach((a) => a.addEventListener('click', () => setMenu(false)));
    addEventListener('keydown', (e) => { if (e.key === 'Escape' && doc.classList.contains('is-menu-open')) { setMenu(false); burger.focus(); } });
  }

  /* Liste des communes : ouverte d'office sur grand écran */
  const deskOpen = () => $$('details[data-desk-open]').forEach((d) => { const big = innerWidth > 820; d.classList.toggle('desk-open', big); if (big) d.open = true; });
  deskOpen();

  /* Recherche de commune */
  $$('[data-find]').forEach((form) => {
    const input = $('input', form), msg = $('.find__msg', form);
    const list = JSON.parse(form.dataset.find);
    const norm = (s) => s.toLowerCase().normalize('NFD').replace(/[̀-ͯ]/g, '').replace(/[’']/g, '').replace(/[^a-z0-9]+/g, ' ').trim();
    const go = (e) => {
      e && e.preventDefault();
      const q = norm(input.value);
      if (!q) { msg.textContent = 'Tapez le nom de votre commune.'; return; }
      const hit = list.find((c) => norm(c[0]) === q) || list.find((c) => norm(c[0]).startsWith(q)) || list.find((c) => norm(c[0]).includes(q) || c[2] === q);
      msg.innerHTML = '';
      if (hit) { const a = document.createElement('a'); a.href = hit[1]; a.textContent = `Oui, on intervient à ${hit[0]} → voir la page`; msg.append(a); if (e && e.type === 'submit') location.href = hit[1]; }
      else msg.textContent = 'Hors Val-de-Marne ? Appelez-nous : on vous dit si on peut venir.';
    };
    form.addEventListener('submit', go);
    input.addEventListener('input', () => { if (input.value.length > 2) go(); else msg.textContent = ''; });
  });

  /* Constructeur de message WhatsApp (page contact) */
  const wb = $('[data-wa-builder]');
  if (wb) {
    const out = $('.preview', wb), link = $('[data-wa-send]', wb);
    const upd = () => {
      const v = (n) => (wb.elements[n] && wb.elements[n].value.trim()) || '';
      const lines = [v('nom') ? `Bonjour VF Dépannage, c’est ${v('nom')}.` : 'Bonjour VF Dépannage,', `J’ai besoin d’aide : ${v('besoin') || '…'}.`, `Où : ${v('lieu') || '…'}.`, `Véhicule : ${v('vehicule') || '…'}.`];
      if (v('details')) lines.push(v('details'));
      const txt = lines.join('\n');
      out.textContent = txt;
      link.href = 'https://wa.me/33743771999?text=' + encodeURIComponent(txt);
    };
    wb.addEventListener('input', upd); upd();
  }

  /* Consentement cookies (mesure d’audience) */
  const ck = $('[data-cookies]');
  if (ck) {
    let saved = null; try { saved = localStorage.getItem('vf-consent'); } catch (e) {}
    const show = () => { ck.hidden = false; requestAnimationFrame(() => ck.classList.add('is-on')); };
    if (!saved) setTimeout(show, 1200);
    $$('[data-consent]', ck).forEach((b) => b.addEventListener('click', () => {
      const val = b.dataset.consent;
      try { localStorage.setItem('vf-consent', val); } catch (e) {}
      if (window.gtag) gtag('consent', 'update', { analytics_storage: val });
      ck.classList.remove('is-on'); setTimeout(() => { ck.hidden = true; }, 400);
    }));
    $$('[data-cookies-open]').forEach((b) => b.addEventListener('click', show));
  }

  /* Événements de conversion pour Google Tag Manager */
  document.addEventListener('click', (e) => {
    const a = e.target.closest && e.target.closest('a[href^="tel:"], a[href*="wa.me/"]');
    if (!a || !window.dataLayer) return;
    dataLayer.push({ event: a.href.startsWith('tel:') ? 'clic_appel' : 'clic_whatsapp', emplacement: a.closest('[data-wa-builder]') ? 'formulaire' : (a.closest('.bar') ? 'barre_mobile' : (a.closest('header') ? 'entete' : 'page')) });
  });

  /* ---------- Effets liés au défilement ---------- */
  const header = $('.hdr'), progress = $('.progress span'), bar = $('.bar');
  const parallax = $$('[data-speed]').map((el) => ({ el, ref: el.parentElement, speed: parseFloat(el.dataset.speed), top: 0, h: 0 }));
  const slides = $$('[data-slide]').map((el) => ({ el, ref: el.parentElement, amt: parseFloat(el.dataset.slide), top: 0, h: 0 }));
  const trucks = $$('[data-truck]').map((el) => ({ el, ref: el.parentElement, top: 0, h: 0 }));
  const seals = $$('[data-seal]').map((el) => ({ el, angle: 0, hover: false }));
  seals.forEach((s) => { s.el.addEventListener('pointerenter', () => { s.hover = true; kick(); }); s.el.addEventListener('pointerleave', () => { s.hover = false; }); });
  const mq = $$('.marquee__track').map((t) => { t.appendChild(t.firstElementChild.cloneNode(true)); t.appendChild(t.firstElementChild.cloneNode(true)); return { t, w: 0, x: 0, top: 0, h: 0, dir: t.dataset.dir === 'right' ? 1 : -1 }; });
  const fits = $$('[data-fit]');
  let heroH = 1, docMax = 1, callEnd = 0;
  // Bouton d’appel du héros : tant qu’il n’est pas entièrement à l’écran (petits téléphones), la barre Appeler/WhatsApp reste affichée.
  const heroCall = hero ? $('.call', hero) : null;
  const absTop = (el) => el.getBoundingClientRect().top + scrollY;

  function fit() {
    fits.forEach((box) => {
      box.style.fontSize = '';
      if (vw > 900) return;
      const inner = box.firstElementChild; const css = parseFloat(getComputedStyle(box).fontSize);
      box.style.fontSize = '100px'; const w = inner.offsetWidth; if (!w) { box.style.fontSize = ''; return; }
      const cs = getComputedStyle(box); const avail = box.clientWidth - parseFloat(cs.paddingLeft) - parseFloat(cs.paddingRight) - 2; box.style.fontSize = Math.min(css, Math.floor(100 * avail / w * 10) / 10) + 'px';
    });
  }
  function measure() {
    vw = innerWidth; vh = innerHeight; fit(); deskOpen();
    const set = (o) => { o.top = absTop(o.ref); o.h = o.ref.offsetHeight; };
    parallax.forEach(set); slides.forEach(set); trucks.forEach(set); statements.forEach((s) => { s.top = absTop(s.el); s.h = s.el.offsetHeight; });
    mq.forEach((m) => { m.w = m.t.firstElementChild.offsetWidth; m.top = absTop(m.t); m.h = m.t.offsetHeight; });
    if (vw <= 900) slides.forEach((s) => { s.el.style.transform = ''; });
    heroH = hero ? hero.offsetHeight : 600; callEnd = heroCall && heroCall.offsetHeight ? absTop(heroCall) + heroCall.offsetHeight : 0; docMax = Math.max(1, doc.scrollHeight - vh); kick();
  }

  let running = false, lastY = scrollY, vel = 0, lastT = 0;
  const visible = (top, h, m = 0) => top + h > -m && top < vh + m;
  function frame(now) {
    const dt = lastT ? Math.min(64, now - lastT) / 16.667 : 1; lastT = now;
    const y = scrollY, dy = y - lastY; lastY = y; vel = lerp(vel, dy, 0.1);
    if (progress) progress.style.transform = `scaleX(${clamp(y / docMax, 0, 1).toFixed(4)})`;
    if (header && !doc.classList.contains('is-menu-open')) {
      header.classList.toggle('is-scrolled', y > 30);
      if (dy > 4 && y > 360) header.classList.add('is-hidden'); else if (dy < -4 || y < 120) header.classList.remove('is-hidden');
    }
    if (bar) bar.classList.toggle('is-visible', (y > heroH * 0.75 || y + vh < callEnd) && y < docMax - 60);
    let busy = false;
    if (!reduce) {
      parallax.forEach((p) => { const top = p.top - y; if (!visible(top, p.h, 200)) return; const c = top + p.h / 2 - vh / 2; p.el.style.transform = `translate3d(0,${(c * p.speed).toFixed(1)}px,0)`; });
      if (vw > 900) slides.forEach((s) => { const top = s.top - y; if (!visible(top, s.h)) return; const k = (vh - top) / (vh + s.h); s.el.style.transform = `translate3d(${((k - 0.5) * s.amt * vw / 100).toFixed(1)}px,0,0)`; });
      trucks.forEach((t) => { const top = t.top - y; if (!visible(top, t.h, 100)) return; const k = clamp((vh - top) / (vh + t.h), 0, 1); t.el.style.transform = `translate3d(${((k - 0.5) * vw * 1.05).toFixed(1)}px,0,0)`; });
      statements.forEach((s) => { const top = s.top - y; if (!visible(top, s.h, 100)) return; const n = Math.round(clamp((vh * 0.85 - top) / (s.h + vh * 0.2), 0, 1) * s.words.length); if (n !== s.lit) { s.words.forEach((w, i) => w.classList.toggle('on', i < n)); s.lit = n; } });
      seals.forEach((s) => { const r = s.el.getBoundingClientRect(); if (r.bottom < 0 || r.top > vh) return; busy = true; s.angle += dt * (s.hover ? 1.4 : 0.16) + dy * 0.14; s.el.querySelector('.seal__ring').style.transform = `rotate(${s.angle.toFixed(2)}deg)`; });
      mq.forEach((m) => { const top = m.top - y; if (!m.w || !visible(top, m.h)) return; busy = true; m.x += m.dir * (0.6 + Math.abs(vel) * 0.3) * dt; if (m.x <= -m.w) m.x += m.w; if (m.x > 0) m.x -= m.w; m.t.style.transform = `translate3d(${m.x.toFixed(1)}px,0,0) skewX(${clamp(-vel * 0.22, -9, 9).toFixed(2)}deg)`; });
    }
    if (dy !== 0 || Math.abs(vel) > 0.05 || busy) requestAnimationFrame(frame); else { running = false; lastT = 0; }
  }
  function kick() { if (running) return; running = true; requestAnimationFrame(frame); }
  addEventListener('scroll', kick, { passive: true });
  let rq = false; const queue = () => { if (rq) return; rq = true; requestAnimationFrame(() => { rq = false; measure(); }); };
  addEventListener('resize', queue); addEventListener('load', queue);
  if (document.fonts && document.fonts.ready) document.fonts.ready.then(queue);
  measure();

  /* Boutons « aimantés » à la souris */
  if (fine && !reduce) $$('[data-magnetic]').forEach((el) => {
    let r; el.addEventListener('pointerenter', () => { r = el.getBoundingClientRect(); });
    el.addEventListener('pointermove', (e) => { if (!r) return; el.style.transform = `translate(${((e.clientX - r.left - r.width / 2) * 0.22).toFixed(1)}px,${((e.clientY - r.top - r.height / 2) * 0.3).toFixed(1)}px)`; });
    el.addEventListener('pointerleave', () => { el.style.transform = ''; });
  });
})();
