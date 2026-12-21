const { chromium } = require('playwright');
const pages = [
  ['vf-orly', 'http://localhost:3200/depannage-orly/'],
  ['vm-volt', 'http://localhost:3300/volt/'],
  ['sp-accueil', 'http://localhost:3100/'],
];
(async () => {
  const b = await chromium.launch();
  const out = {};
  for (const [name, url] of pages) for (const w of [390, 1280]) {
    const ctx = await b.newContext({ viewport: { width: w, height: w === 390 ? 844 : 900 }, reducedMotion: 'reduce' });
    const p = await ctx.newPage(); const errs = [];
    p.on('pageerror', e => errs.push(String(e).slice(0, 150)));
    await p.route(/googletagmanager|google-analytics|supabase|posthog|sentry/, r => r.abort());
    await p.goto(url, { waitUntil: 'load' }); await p.waitForTimeout(1200);
    const r = await p.evaluate(() => {
      const vis = el => { const s = getComputedStyle(el); const r = el.getBoundingClientRect(); return s.visibility !== 'hidden' && s.display !== 'none' && r.width > 0 && r.height > 0; };
      const small = [...document.querySelectorAll('a[href^="tel:"],a[href*="wa.me"],button')].filter(vis).map(e => { const r = e.getBoundingClientRect(); return { t: (e.textContent || e.getAttribute('aria-label') || '').trim().slice(0, 30), w: Math.round(r.width), h: Math.round(r.height) }; }).filter(x => x.h < 44 || x.w < 44);
      return { h1: [...document.querySelectorAll('h1')].map(h => h.textContent.trim()), mains: document.querySelectorAll('main').length, overflow: document.documentElement.scrollWidth > innerWidth, small: small.slice(0, 8) };
    });
    // focus visible on first focusable after skip
    await p.keyboard.press('Tab'); await p.keyboard.press('Tab');
    r.focus = await p.evaluate(() => { const e = document.activeElement; if (!e || e === document.body) return null; const s = getComputedStyle(e); return { tag: e.tagName, txt: (e.textContent||'').trim().slice(0,25), outline: s.outlineStyle + ' ' + s.outlineWidth, shadow: s.boxShadow !== 'none' }; });
    await p.screenshot({ path: `/tmp/claude-0/s/278542939693/scratchpad/cap/${name}-${w}.png`, fullPage: false });
    if (name === 'vf-orly') { const el = await p.$('.panel--dark'); if (el) { await el.scrollIntoViewIfNeeded(); await p.waitForTimeout(500); await el.screenshot({ path: `/tmp/claude-0/s/278542939693/scratchpad/cap/vf-orly-aeroport-${w}.png` }); } }
    out[`${name}-${w}`] = { ...r, errs };
    await ctx.close();
  }
  await b.close(); console.log(JSON.stringify(out, null, 1));
})();
