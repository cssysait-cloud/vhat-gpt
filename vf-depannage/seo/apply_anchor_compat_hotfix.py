#!/usr/bin/env python3
# Run only in a clean, disposable checkout: python3 vf-depannage/seo/apply_anchor_compat_hotfix.py .
# Rebuild release ZIP from the current branch output; never reads an older ZIP as source.
from pathlib import Path
import hashlib, re, sys, zipfile

root = Path(sys.argv[1]) / 'vf-depannage'
src, out = root/'site/src', root/'livraison/site'
def once(s, old, new):
    if s.count(old) != 1:
        raise ValueError(f'expected exactly one {old!r}, found {s.count(old)}')
    return s.replace(old,new,1)
def patch_gen(s):
    pairs=[
      ("def faq_block(items, title='Ce qu’on nous demande souvent.', hid='t-faq'):",
       "def faq_block(items, title='Ce qu’on nous demande souvent.', hid='t-faq', anchor=''):\n    fragment = f' id=\"{anchor}\"' if anchor else ''"),
      ('<section class="wrap sec sec--b" aria-labelledby="{hid}"><div class="faq">',
       '<section{fragment} class="wrap sec sec--b" aria-labelledby="{hid}"><div class="faq">'),
      ('def footer():', '''def footer(home=False):
    fragment = ' id="contact"' if home else ''
    privacy = ('<a id="confidentialite" href="/mentions-legales/#confidentialite">Confidentialité et mentions légales</a>' if home
               else '<a href="/mentions-legales/">Mentions légales</a>')'''),
      ('<section class="cta" aria-labelledby="t-cta">',
       '<section{fragment} class="cta" aria-labelledby="t-cta">'),
      ('</span><span><a href="/mentions-legales/">Mentions légales</a>{',
       '</span><span>{privacy}{'),
      ("+ '\\n</main>\\n' + footer()", "+ '\\n</main>\\n' + footer(home=path == '/')"),
      ('<section class="hero" aria-labelledby="titre">','<section id="accueil" class="hero" aria-labelledby="titre">'),
      ('<section class="wrap sec" aria-labelledby="t-process">','<section id="entreprise" class="wrap sec" aria-labelledby="t-process">'),
      ('{faq_block(K.FAQ_HOME)}','{faq_block(K.FAQ_HOME, anchor="faq")}'),
      ('<h2>Données personnelles</h2>','<h2 id="confidentialite">Données personnelles</h2>')]
    for old,new in pairs: s=once(s,old,new)
    compile(s,'gen.py','exec')
    return s
def patch_js(s):
    old="    dataLayer.push({ event: a.href.startsWith('tel:') ? 'clic_appel' : 'clic_whatsapp'"
    new="""    const isCall = a.href.startsWith('tel:');
    // Le 112 reste accessible, sans être compté comme appel à VF Dépannage.
    if (isCall && a.href !== 'tel:+33743771999') return;
    dataLayer.push({ event: isCall ? 'clic_appel' : 'clic_whatsapp'"""
    return once(s,old,new)
def patch_home(s):
    pairs=[
      ('<section class="hero" aria-labelledby="titre">','<section id="accueil" class="hero" aria-labelledby="titre">'),
      ('<section class="wrap sec" aria-labelledby="t-process">','<section id="entreprise" class="wrap sec" aria-labelledby="t-process">'),
      ('<section class="wrap sec sec--b" aria-labelledby="t-faq"><div class="faq">',
       '<section id="faq" class="wrap sec sec--b" aria-labelledby="t-faq"><div class="faq">'),
      ('<section class="cta" aria-labelledby="t-cta">','<section id="contact" class="cta" aria-labelledby="t-cta">'),
      ('</span><span><a href="/mentions-legales/">Mentions légales</a>','</span><span><a id="confidentialite" href="/mentions-legales/#confidentialite">Confidentialité et mentions légales</a>')]
    for old,new in pairs: s=once(s,old,new)
    return s
def patch_legal(s):
    return once(s,'<h2>Données personnelles</h2>','<h2 id="confidentialite">Données personnelles</h2>')
def cache(s, oldver, newver):
    for name in ('site.css','site.js'):
        s=once(s,f'/{name}?v={oldver}',f'/{name}?v={newver}')
    return s
def plan(src, out):
    css = (src/'site.css').read_text(encoding='utf-8')
    js_old = (src/'site.js').read_text(encoding='utf-8')
    assert css == (out/'site.css').read_text(encoding='utf-8')
    assert js_old == (out/'site.js').read_text(encoding='utf-8')
    js = patch_js(js_old)
    newver = hashlib.md5((css+js).encode()).hexdigest()[:8]
    root_html = (out/'index.html').read_text(encoding='utf-8')
    oldver = re.search(r'/site\.js\?v=([a-f0-9]{8})',root_html)[1]
    files = {src/'gen.py': patch_gen((src/'gen.py').read_text(encoding='utf-8')), src/'site.js': js, out/'site.js': js}
    pages=list(out.rglob('*.html'))
    assert len(pages)==58, len(pages)
    for page in pages:
        s=page.read_text(encoding='utf-8')
        if page == out/'index.html': s=patch_home(s)
        if page == out/'mentions-legales/index.html': s=patch_legal(s)
        files[page]=cache(s,oldver,newver)
    return files, oldver, newver
if __name__ == '__main__':
    files,oldver,newver=plan(src,out)
    for p,s in files.items(): p.write_text(s,encoding='utf-8')
    zpath=root/'livraison/vfdepannage-site-production.zip'
    with zipfile.ZipFile(zpath,'w',compression=zipfile.ZIP_DEFLATED) as z:
        for p in sorted(out.rglob('*')):
            if p.is_file(): z.write(p,p.relative_to(out).as_posix())
    with zipfile.ZipFile(zpath) as z:
        assert z.testzip() is None
        assert z.read('index.html')==(out/'index.html').read_bytes()
        assert z.read('site.js')==(out/'site.js').read_bytes()
    print(f'{len(files)} text files; cache {oldver} → {newver}; ZIP verified')
