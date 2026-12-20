// VF-2 : bandeau cookies vs boutons Appeler/WhatsApp, premier chargement sans cookie. Aucun clic hors bandeau.
const { chromium } = require('playwright');
(async () => {
  const [out, base, tag] = process.argv.slice(2);
  const b = await chromium.launch();
  for (const [w, h] of [[375, 812], [390, 844]]) {
    const ctx = await b.newContext({ viewport: { width: w, height: h }, deviceScaleFactor: 2, isMobile: true, hasTouch: true, locale: 'fr-FR' });
    const p = await ctx.newPage(); const errs = []; p.on('pageerror', e => errs.push(String(e)));
    await p.goto(base + '/', { waitUntil: 'load' }); await p.waitForTimeout(2600);
    const r = await p.evaluate(() => {
      const box = (el) => { const x = el.getBoundingClientRect(); return [Math.round(x.top), Math.round(x.bottom)]; };
      const ck = document.querySelector('[data-cookies]');
      const ctas = [...document.querySelectorAll('.hero a[href^="tel:+33"], .hero a[href*="wa.me"], .bar a')].filter(a => a.offsetWidth && getComputedStyle(a).visibility !== 'hidden');
      return { banner: ck && !ck.hidden ? box(ck) : null, ctas: ctas.map(a => {
        const x = a.getBoundingClientRect(); const cx = x.left + x.width / 2, cy = x.top + x.height / 2;
        const hit = cy > 0 && cy < innerHeight ? document.elementFromPoint(cx, cy) : null;
        return { href: a.getAttribute('href').slice(0, 16), box: box(a), cliquable: !!(hit && a.contains(hit)), dansEcran: x.top >= 0 && x.bottom <= innerHeight };
      }) };
    });
    await p.screenshot({ path: `${out}/${tag}-${w}x${h}.png` });
    // Clavier : ordre de focus jusqu'au bandeau
    const order = [];
    for (let i = 0; i < 80; i++) {
      await p.keyboard.press('Tab');
      const f = await p.evaluate(() => { const a = document.activeElement; return a ? (a.getAttribute('href') || a.dataset.consent || a.textContent.trim().slice(0, 20)) : ''; });
      if (/^tel:\+33|wa\.me|^denied$|^granted$/.test(f) && !order.includes(f)) order.push(`${i + 1}:${f.slice(0, 16)}`);
      if (/^denied$/.test(f)) break;
    }
    console.log(tag, `${w}x${h}`, JSON.stringify(r), 'Tab→', order.join(' '), errs.length ? errs : '');
    await ctx.close();
  }
  // Fonctionnement du bandeau (Refuser puis Accepter, chacun dans un contexte neuf)
  for (const choix of ['denied', 'granted']) {
    const ctx = await b.newContext({ viewport: { width: 390, height: 844 }, isMobile: true, hasTouch: true });
    const p = await ctx.newPage(); await p.goto(base + '/', { waitUntil: 'load' }); await p.waitForTimeout(2600);
    await p.click(`[data-consent="${choix}"]`); await p.waitForTimeout(700);
    const s = await p.evaluate(() => ({ stocke: localStorage.getItem('vf-consent'), cache: document.querySelector('[data-cookies]').hidden,
      maj: (window.dataLayer || []).filter(x => x && x[0] === 'consent' && x[1] === 'update').map(x => JSON.stringify(x[2])) }));
    await p.reload({ waitUntil: 'load' }); await p.waitForTimeout(2600);
    const reapparait = await p.evaluate(() => !document.querySelector('[data-cookies]').hidden);
    console.log(tag, 'choix', choix, JSON.stringify(s), 'réaffiché après rechargement:', reapparait);
    await ctx.close();
  }
  await b.close();
})();
