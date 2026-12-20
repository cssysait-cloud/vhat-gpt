// VF-2 : parcours Appel / WhatsApp sur téléphone (lecture seule : aucun clic, aucun envoi).
// Usage : node mobile.js <dossier_sortie>
const { chromium, devices } = require('playwright');
const fs = require('fs');
const OUT = process.argv[2] || 'out';
fs.mkdirSync(OUT, { recursive: true });
const BASE = process.env.BASE || 'https://vfdepannage.fr';
const PAGES = ['/', '/depannage-orly/', '/remorquage/', '/panne-voiture/', '/depannage-batterie/', '/contact/'];
const PROFILES = {
  iphone: devices['iPhone 13'],
  android: devices['Pixel 7'],
  desktop1280: { viewport: { width: 1280, height: 800 }, deviceScaleFactor: 1 },
};
(async () => {
  const browser = await chromium.launch();
  const report = [];
  for (const [name, dev] of Object.entries(PROFILES)) {
    const ctx = await browser.newContext({ ...dev, locale: 'fr-FR' });
    // Bloque toute navigation hors du site (sécurité : rien n'est envoyé à WhatsApp).
    await ctx.route(u => !u.href.startsWith(BASE) && /wa\.me|whatsapp/.test(u.href), r => r.abort());
    for (const p of PAGES) {
      const page = await ctx.newPage();
      const consoleErr = [], pageErr = [], failed = [];
      page.on('console', m => { if (m.type() === 'error') consoleErr.push(m.text()); });
      page.on('pageerror', e => pageErr.push(String(e)));
      page.on('requestfailed', r => failed.push(r.url() + ' ' + (r.failure() || {}).errorText));
      let resp;
      for (let i = 0; i < 5; i++) {
        await new Promise(r => setTimeout(r, 4000 + 15000 * i));
        resp = await page.goto(BASE + p, { waitUntil: 'networkidle' });
        if (resp && resp.status() !== 429) break;
      }
      await page.waitForTimeout(800);
      const vh = page.viewportSize().height;
      const links = await page.$$eval('a[href^="tel:"], a[href*="wa.me"], a[href*="whatsapp"]', (as, vh) => as.map(a => {
        const r = a.getBoundingClientRect();
        const cs = getComputedStyle(a);
        const visible = r.width > 0 && r.height > 0 && cs.visibility !== 'hidden' && cs.display !== 'none' && +cs.opacity > 0;
        return { href: a.getAttribute('href'), text: (a.innerText || a.getAttribute('aria-label') || '').trim().slice(0, 60),
          visible, aboveFold: visible && r.top >= 0 && r.bottom <= vh, top: Math.round(r.top), h: Math.round(r.height), w: Math.round(r.width) };
      }), vh);
      // Formulaire WhatsApp éventuel : on lit le gabarit sans le soumettre.
      const forms = await page.$$eval('form', fs => fs.map(f => ({ action: f.getAttribute('action'), fields: [...f.elements].map(e => e.name || e.id).filter(Boolean) })));
      report.push({ profile: name, path: p, status: resp && resp.status(), viewportH: vh, links, forms, consoleErr, pageErr, failed });
      if (['/', '/depannage-orly/', '/contact/'].includes(p)) {
        const slug = p === '/' ? 'accueil' : p.replace(/\//g, '');
        await page.screenshot({ path: `${OUT}/${name}-${slug}.png` });
      }
      await page.close();
    }
    await ctx.close();
  }
  await browser.close();
  fs.writeFileSync(`${OUT}/mobile.json`, JSON.stringify(report, null, 1));
  // Résumé
  for (const r of report) {
    const tel = r.links.filter(l => l.href.startsWith('tel:')), wa = r.links.filter(l => /wa\.me|whatsapp/.test(l.href));
    console.log([r.profile, r.path, r.status, 'tel:' + [...new Set(tel.map(l => l.href))].join('|'), 'telAboveFold=' + tel.some(l => l.aboveFold),
      'wa:' + [...new Set(wa.map(l => l.href))].join('|'), 'waAboveFold=' + wa.some(l => l.aboveFold),
      'consoleErr=' + r.consoleErr.length, 'pageErr=' + r.pageErr.length, 'failed=' + r.failed.length].join(' '));
  }
})();
