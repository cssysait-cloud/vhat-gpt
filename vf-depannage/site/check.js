const { chromium } = require('playwright');
const fs = require('fs');
(async () => {
  const b = await chromium.launch();
  const pages = ['/', '/depannage-batterie/', '/pneu-creve/', '/panne-voiture/', '/remorquage/', '/depannage-94/', '/depannage-creteil/', '/depannage-le-kremlin-bicetre/', '/depannage-ablon-sur-seine/', '/faq/', '/contact/', '/mentions-legales/', '/plan-du-site/', '/404.html'];
  const links = new Set();
  for (const [name, opts] of [['d', { viewport: { width: 1440, height: 900 } }], ['m', { viewport: { width: 390, height: 844 }, isMobile: true, hasTouch: true }]]) {
    const ctx = await b.newContext(opts); const p = await ctx.newPage();
    const errs = []; p.on('pageerror', e => errs.push(e.message)); p.on('console', m => { if (m.type() === 'error') errs.push(m.text()); });
    for (const u of pages) {
      await p.goto((process.env.BASE || 'http://localhost:8766') + u); await p.waitForTimeout(400);
      const r = await p.evaluate(() => {
        const over = [...document.querySelectorAll('body *')].filter(e => { const r = e.getBoundingClientRect(); return r.width && r.right > innerWidth + 1 && !e.closest('.billboard,.marquee,.road,.svc-bb,.zone__bb,.ftr__ar,.menu,.bar,.hero__media'); }).map(e => e.className || e.tagName).slice(0, 5);
        return { h: document.body.scrollHeight, sw: document.documentElement.scrollWidth, over, h1: document.querySelectorAll('h1').length, links: [...document.querySelectorAll('a[href^="/"]')].map(a => a.getAttribute('href')) };
      });
      r.links.forEach(l => links.add(l.split('#')[0].split('?')[0]));
      console.log(name, u, r.h, 'sw', r.sw, 'h1', r.h1, r.over.length ? 'OVER ' + JSON.stringify(r.over) : '');
    }
    if (errs.length) console.log('ERRORS', name, [...new Set(errs)].slice(0, 10));
    await ctx.close();
  }
  const missing = [...links].filter(l => { const f = 'dist' + l + (l.endsWith('/') ? 'index.html' : ''); return !fs.existsSync(f); });
  console.log('links', links.size, 'missing', missing);
  await b.close();
})();
