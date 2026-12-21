const { chromium, devices } = require('playwright');
(async () => {
  const b = await chromium.launch(); const base = process.argv[2];
  for (const [n, d] of [['iphone-se', devices['iPhone SE']], ['iphone13', devices['iPhone 13']], ['pixel7', devices['Pixel 7']]]) {
    const c = await b.newContext({ ...d, locale: 'fr-FR' });
    for (const path of ['/', '/depannage-orly/', '/contact/']) {
      const p = await c.newPage(); const errs = []; p.on('pageerror', e => errs.push(String(e)));
      await p.goto(base + path, { waitUntil: 'load' }); await p.waitForTimeout(1500);
      const vh = p.viewportSize().height;
      const st = await p.evaluate((vh) => {
        const inView = (a) => { const r = a.getBoundingClientRect(); return a.offsetWidth > 0 && r.top >= 0 && r.bottom <= vh; };
        const bar = document.querySelector('.bar'); const br = bar.getBoundingClientRect();
        const barShown = bar.classList.contains('is-visible');
        const telVis = [...document.querySelectorAll('a[href^="tel:+33"]')].some(a => inView(a) && (!a.closest('.bar') || barShown));
        const waVis = [...document.querySelectorAll('a[href*="wa.me"]')].some(a => inView(a) && (!a.closest('.bar') || barShown));
        return { barShown, telVis, waVis };
      }, vh);
      // après la transition de la barre
      await p.waitForTimeout(800);
      if (n === 'iphone-se' && path === '/') await p.screenshot({ path: process.argv[3] + '/iphone-se-accueil.png' });
      console.log(n, path, vh, JSON.stringify(st), errs.length ? errs : '');
      await p.close();
    }
    await c.close();
  }
  await b.close();
})();
