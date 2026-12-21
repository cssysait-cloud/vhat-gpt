const { chromium, devices } = require('playwright');
(async () => {
  const b = await chromium.launch(); const out = process.argv[2], base = process.argv[3];
  for (const [n, d] of [['iphone-se', devices['iPhone SE']], ['m390', { viewport: { width: 390, height: 844 }, deviceScaleFactor: 2, isMobile: true, hasTouch: true }], ['d1280', { viewport: { width: 1280, height: 800 }, deviceScaleFactor: 2 }]]) {
    const c = await b.newContext({ ...d, locale: 'fr-FR' });
    await c.addCookies([]); const p = await c.newPage();
    await p.goto(base + '/', { waitUntil: 'load' }); await p.waitForTimeout(2500);
    const r = await p.$$eval('.hero a[href^="tel:"], .hero a[href*="wa.me"]', (as) => as.filter(a => a.offsetWidth).map(a => { const x = a.getBoundingClientRect(); return [a.href.slice(0, 12), Math.round(x.top), Math.round(x.bottom)]; }));
    console.log(n, p.viewportSize().height, JSON.stringify(r));
    await p.screenshot({ path: `${out}/${n}-accueil.png` }); await c.close();
  }
  await b.close();
})();
