# Générateur du site statique VF Dépannage.
# python3 gen.py [--preview]  →  ../dist/
import sys, os, re, json, shutil, html
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__))
VF = os.path.abspath(os.path.join(HERE, '..'))  # dossier site/
sys.path.insert(0, HERE)
from parts import mark, icon, ph, chat, ARROW, dotmap, slug, COMMUNES, ICON
from communes import C
from local import LOCAL
import content as K

PREVIEW = '--preview' in sys.argv
SITE = 'https://vfdepannage.fr'
HOST_PROD = 'Hostinger International Ltd, 61 Lordou Vironos Street, 6023 Larnaca, Chypre — hostinger.fr.'
INDEXNOW = '8d4f21fbd61411946e3d9e90173db8e5'  # clé IndexNow publique (fichier /<clé>.txt)
HOST_PREVIEW = 'Cloudflare, Inc., 101 Townsend Street, San Francisco, CA 94107, États-Unis — cloudflare.com.'
TEL, TEL_H, WA = '+33743771999', '07 43 77 19 99', 'https://wa.me/33743771999'
DIST = os.path.join(HERE, '..', 'dist') + '/'
PAGES = []  # (path, title) pour le sitemap

def esc(s): return html.escape(s, quote=True)
def url(c): return f'/depannage-{slug(c)}/'
def a_c(c):  # « à Créteil », « au Kremlin-Bicêtre »
    if c.startswith('Le '): return 'au ' + c[3:]
    return 'à ' + c
CHECK = '<span class="check" aria-hidden="true"><svg width="12" height="12" viewBox="0 0 24 24" fill="none" stroke="#0B1626" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12.5l4.5 4.5L19 7.5"/></svg></span>'
TICK = '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="12" r="10" stroke-width="1.6"/><path d="M7.5 12.5l3 3 6-6.5"/></svg>'
NE = '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M7 17L17 7M9 7h8v8"/></svg>'

# ---------------------------------------------------------------- images
IMGS = {'camion': 'camion-rue', 'arrimage': 'arrimage', 'batterie': 'batterie', 'pneu': 'pneu', 'panne': 'panne', 'remorquage': 'remorquage'}
# noms de fichiers publiés : descriptifs, en minuscules, séparés par des tirets (lus par Google Images)
FN = {'camion': 'depanneuse-plateau-val-de-marne', 'arrimage': 'sangle-arrimage-voiture-plateau',
      'batterie': 'depannage-batterie-a-plat', 'pneu': 'pneu-creve-changement-roue',
      'panne': 'voiture-en-panne-depannage', 'remorquage': 'remorquage-voiture-plateau'}
WIDTHS = (640, 960, 1280)

def build_icons():
    """Favicons PNG et ICO tirés du logo (img-src/logo-carre-512.png, rendu exact de favicon.svg sans arrondi)."""
    from PIL import Image, ImageDraw
    src = Image.open(os.path.join(VF, 'img-src', 'logo-carre-512.png')).convert('RGBA')
    def arrondi(size):
        big = 4 * size
        im = src.resize((big, big), Image.LANCZOS)
        m = Image.new('L', (big, big), 0)
        ImageDraw.Draw(m).rounded_rectangle((0, 0, big - 1, big - 1), radius=round(big * 0.24), fill=255)
        im.putalpha(m)
        return im.resize((size, size), Image.LANCZOS)
    arrondi(48).save(DIST + 'favicon-48.png', optimize=True)
    # iOS applique son propre masque arrondi : icône pleine, sans transparence.
    src.convert('RGB').resize((180, 180), Image.LANCZOS).save(DIST + 'apple-touch-icon.png', optimize=True)
    arrondi(48).save(DIST + 'favicon.ico', sizes=[(16, 16), (32, 32), (48, 48)])

def build_images():
    os.makedirs(DIST + 'img', exist_ok=True)
    for k, f in IMGS.items():
        im = Image.open(os.path.join(VF, 'img-src', f + '.jpg')).convert('RGB')
        n = FN[k]
        for w in WIDTHS:
            r = im.resize((w, round(im.height * w / im.width)), Image.LANCZOS)
            r.save(f'{DIST}img/{n}-{w}.avif', 'AVIF', quality=52, speed=4)
            r.save(f'{DIST}img/{n}-{w}.webp', 'WEBP', quality=72, method=6)
            if w == 640: r.save(f'{DIST}img/{n}-{w}.jpg', 'JPEG', quality=78, optimize=True, progressive=True)  # repli très vieux navigateurs
    im = Image.open(os.path.join(VF, 'img-src', 'camion-rue.jpg')).convert('RGB')
    w, h = im.size; nh = round(w * 630 / 1200); top = (h - nh) // 2
    im.crop((0, top, w, top + nh)).resize((1200, 630), Image.LANCZOS).save(DIST + 'img/partage.jpg', 'JPEG', quality=82)

def pic(k, alt, sizes='100vw', lazy=True, cls='', pos=None, prio=False):
    st = f' style="object-position:{pos}"' if pos else ''
    ld = ' loading="lazy" decoding="async"' if lazy else (' fetchpriority="high"' if prio else '')
    n = FN[k]
    ss = lambda ext: ', '.join(f'/img/{n}-{w}.{ext} {w}w' for w in WIDTHS)
    return (f'<picture><source type="image/avif" srcset="{ss("avif")}" sizes="{sizes}">'
            f'<source type="image/webp" srcset="{ss("webp")}" sizes="{sizes}">'
            f'<img src="/img/{n}-640.jpg" width="1280" height="853" alt="{esc(alt)}"{ld}{st}{(" class=" + chr(34) + cls + chr(34)) if cls else ""}></picture>')

# ---------------------------------------------------------------- éléments communs
def seal(n=150):
    return f'''<div class="seal" data-seal aria-hidden="true"><svg class="seal__ring" viewBox="0 0 200 200"><defs><path id="sealc" d="M100,100 m-76,0 a76,76 0 1,1 152,0 a76,76 0 1,1 -152,0"/></defs><circle cx="100" cy="100" r="98" fill="#FFB21E"/><circle cx="100" cy="100" r="58" fill="none" stroke="#0B1626" stroke-width="1.5" stroke-dasharray="2 5"/><text><textPath href="#sealc" textLength="474" lengthAdjust="spacing">DÉPANNAGE · REMORQUAGE · VAL-DE-MARNE · 94 ·</textPath></text></svg><div class="seal__mark">{mark(52, bg="#0B1626", fg="#F3F0E9", beacon="#FFB21E", sw=11, radius=26)}</div></div>'''

TRUCK = '''<svg viewBox="0 0 410 132" aria-hidden="true">
<rect class="lb" x="286" y="19" width="48" height="9" rx="4.5" fill="#FFB21E"/>
<rect x="22" y="90" width="346" height="14" rx="4" fill="#0B1626"/>
<rect x="258" y="48" width="9" height="44" rx="2" fill="#0B1626"/>
<path d="M8 78 H266 V92 H18 L8 85 Z" fill="#1B416D"/>
<rect x="22" y="83" width="236" height="3" rx="1.5" fill="#FFB21E"/>
<path d="M40 72 V54 C40 48 43 45 49 44 L70 41 L96 22 C102 18 109 16 117 16 H168 C177 16 184 19 190 25 L212 45 L238 50 C246 52 250 57 250 64 V68 C250 70.5 248 72 246 72 H215 A15 15 0 0 0 185 72 H93 A15 15 0 0 0 63 72 Z" fill="#5C6675"/>
<path d="M101 25 C105 22.5 110 21 116 21 H140 V41 H76 Z" fill="#DDE5EE"/><path d="M146 21 H167 C174 21 180 24 184 29 L198 41 H146 Z" fill="#DDE5EE"/>
<rect x="40" y="49" width="5" height="9" rx="1.5" fill="#FFB21E"/><rect x="241" y="55" width="9" height="4" rx="2" fill="#F3F0E9"/>
<circle cx="78" cy="65" r="13" fill="#0B1626"/><circle cx="78" cy="65" r="5.5" fill="#F3F0E9"/><circle cx="78" cy="65" r="1.9" fill="#0B1626"/>
<circle cx="200" cy="65" r="13" fill="#0B1626"/><circle cx="200" cy="65" r="5.5" fill="#F3F0E9"/><circle cx="200" cy="65" r="1.9" fill="#0B1626"/>
<path d="M62 78 L72 68 M216 78 L206 68" stroke="#FFB21E" stroke-width="3" stroke-linecap="round"/>
<path d="M268 36 C268 31 272 28 277 28 H334 C344 28 352 33 357 41 L378 76 C381 81 388 82 394 85 C400 88 404 94 404 101 V108 C404 111 402 113 399 113 H373 A23 23 0 0 0 327 113 H268 Z" fill="#0F2E52"/>
<path d="M282 38 H330 C337 38 342 41 346 47 L362 74 H282 Z" fill="#BFD0E3"/>
<rect x="292" y="84" width="14" height="3" rx="1.5" fill="#BFD0E3" opacity=".5"/><rect x="394" y="90" width="10" height="6" rx="2" fill="#FFE7A8"/>
<circle cx="70" cy="112" r="17" fill="#0B1626"/><circle cx="70" cy="112" r="7.1" fill="#F3F0E9"/><circle cx="70" cy="112" r="2.5" fill="#0B1626"/>
<circle cx="116" cy="112" r="17" fill="#0B1626"/><circle cx="116" cy="112" r="7.1" fill="#F3F0E9"/><circle cx="116" cy="112" r="2.5" fill="#0B1626"/>
<circle cx="350" cy="112" r="17" fill="#0B1626"/><circle cx="350" cy="112" r="7.1" fill="#F3F0E9"/><circle cx="350" cy="112" r="2.5" fill="#0B1626"/>
</svg>'''

GTM = 'GTM-NQZMTQM5'
TRACK_HEAD = (
    '\n<meta name="google-site-verification" content="an1FFbL5XL5qnVZ6B8IAvees7ikBOziCJrzlKIcLumg">'
    '\n<script>window.dataLayer=window.dataLayer||[];function gtag(){dataLayer.push(arguments)}'
    "gtag('consent','default',{ad_storage:'denied',ad_user_data:'denied',ad_personalization:'denied',analytics_storage:'denied',wait_for_update:500});"
    "gtag('set','ads_data_redaction',true);"
    "try{var c=localStorage.getItem('vf-consent');if(c==='granted')gtag('consent','update',{analytics_storage:'granted'})}catch(e){}"
    "(function(w,d,s,l,i){w[l]=w[l]||[];w[l].push({'gtm.start':new Date().getTime(),event:'gtm.js'});var f=d.getElementsByTagName(s)[0],j=d.createElement(s),dl=l!='dataLayer'?'&l='+l:'';j.async=true;j.src='https://www.googletagmanager.com/gtm.js?id='+i+dl;f.parentNode.insertBefore(j,f);})(window,document,'script','dataLayer','" + GTM + "');</script>")
TRACK_BODY = ('<noscript><iframe src="https://www.googletagmanager.com/ns.html?id=' + GTM + '" height="0" width="0" style="display:none;visibility:hidden"></iframe></noscript>')
COOKIES = '''<div class="cookies" role="dialog" aria-live="polite" aria-label="Cookies de mesure d’audience" data-cookies hidden>
<p>On aimerait mesurer la fréquentation du site (Google Analytics) pour l’améliorer. Aucune publicité, aucune revente. <a href="/mentions-legales/#cookies">En savoir plus</a></p>
<div><button type="button" class="btn btn--ghost" data-consent="denied">Refuser</button><button type="button" class="btn btn--ghost" data-consent="granted">Accepter</button></div>
</div>'''

def head(path, title, desc, ld=None, og='/img/partage.jpg'):
    PAGES.append((path, title))
    robots = '<meta name="robots" content="noindex, nofollow">' if PREVIEW else '<meta name="robots" content="index, follow, max-image-preview:large">'
    lds = ''.join(f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>' for x in (ld or []))
    return f'''<!doctype html>
<html lang="fr" class="no-js">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<link rel="canonical" href="{SITE}{path}">
{robots}{TRACK_HEAD if not PREVIEW else ''}
<meta name="theme-color" content="#0F2E52">
<meta property="og:type" content="website"><meta property="og:locale" content="fr_FR"><meta property="og:site_name" content="VF Dépannage">
<meta property="og:title" content="{esc(title)}"><meta property="og:description" content="{esc(desc)}"><meta property="og:url" content="{SITE}{path}"><meta property="og:image" content="{SITE}{og}">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/favicon.ico" sizes="48x48">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="icon" href="/favicon-48.png" type="image/png" sizes="48x48">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="preload" href="/fonts/funnel-display.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="/fonts/funnel-sans.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/site.css?v={VER}">
<script src="/site.js?v={VER}" defer></script>
{lds}
</head>
<body>
{TRACK_BODY if not PREVIEW else ''}<a class="skip" href="#contenu">Aller au contenu</a>
<div class="progress" aria-hidden="true"><span></span></div>'''

NAV = [('/#services', 'Services', 'services'), ('/depannage-94/', 'Zone 94', 'zone'), ('/faq/', 'Questions', 'faq'), ('/contact/', 'Contact', 'contact')]
def header(cur=''):
    nav = ''.join(f'<a href="{u}"{" aria-current=page" if k == cur else ""}>{t}</a>' for u, t, k in NAV)
    menu_links = [('/', 'Accueil', '00')] + [(s[2], s[1], f'0{i+1}') for i, s in enumerate(K.SERVICES)] + [('/depannage-94/', 'Zone d’intervention', '05'), ('/faq/', 'Questions', '06'), ('/contact/', 'Contact', '07')]
    ml = ''.join(f'<a href="{u}" style="--i:{i}">{t}<span>{n}</span></a>' for i, (u, t, n) in enumerate(menu_links))
    return f'''<header class="hdr">
<div class="wrap hdr__in">
<a class="brand" href="/" aria-label="VF Dépannage, accueil">{mark(38, bg="#FFB21E", fg="#0B1626", beacon=None)}<span>VF Dépannage</span></a>
<nav class="nav" aria-label="Navigation principale">{nav}</nav>
<div class="hdr__act">
<a class="btn btn--ghost btn--sm" href="{WA}">WhatsApp</a>
<a class="btn btn--amber btn--sm" href="tel:{TEL}" data-magnetic>{ph(16)}Appeler</a>
<button class="burger" type="button" aria-label="Ouvrir le menu" aria-expanded="false" aria-controls="menu"><i></i><i></i></button>
</div>
</div>
</header>
<div class="menu" id="menu" aria-hidden="true">
<nav class="menu__nav" aria-label="Menu">{ml}</nav>
<div class="menu__foot">
<a class="call" style="display:flex" href="tel:{TEL}"><span class="call__ic">{ph(21)}</span><span class="call__t"><strong>Appeler</strong><span>{TEL_H}</span></span><span class="call__go">{ARROW}</span></a>
<a class="wa" style="display:flex" href="{WA}">{chat(18)}Écrire sur WhatsApp</a>
</div>
</div>'''

def call_block(label='Appeler maintenant'):
    return f'''<a class="call" href="tel:{TEL}"><span class="call__ic">{ph(21)}</span><span class="call__t"><strong>{label}</strong><span>{TEL_H}</span></span><span class="call__go">{ARROW}</span></a>
<a class="wa" href="{WA}">{chat(18)}Décrire la panne sur WhatsApp</a>'''

def ctas():
    return f'''<div class="ctas"><a class="btn btn--amber btn--lg" href="tel:{TEL}" data-magnetic>{ph(18)}Appeler le {TEL_H}</a><a class="btn btn--ghost btn--lg" href="{WA}">{chat(18)}Écrire sur WhatsApp</a></div>'''

def crumbs(items):
    li = ''.join(f'<li><a href="{u}">{t}</a></li>' if u else f'<li aria-current="page">{t}</li>' for t, u in items)
    return f'<nav aria-label="Fil d’Ariane"><ol class="crumbs">{li}</ol></nav>'

def ld_crumbs(items):
    return {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "name": t, **({"item": SITE + u} if u else {})} for i, (t, u) in enumerate(items)]}

def marquee(names, dark=False, direction='left'):
    g = ''.join(f'<span>{n}</span><i></i>' for n in names)
    return f'<div class="marquee" aria-hidden="true"><div class="marquee__track" data-dir="{direction}"><div class="marquee__group">{g}</div></div></div>'

def road():
    return f'<div class="road" aria-hidden="true"><div class="road__truck" data-truck>{TRUCK}</div></div>'

def statement(txt, eyebrow='NOTRE FAÇON DE FAIRE'):
    return f'''<section class="wrap sec" aria-label="Notre engagement"><p class="eyebrow" data-reveal>{eyebrow}</p><p class="statement" data-statement>{txt}</p></section>'''

def services_grid(suffix='', exclude=None, heading=True, commune=None):
    li = []
    for i, (k, t, u, d, short) in enumerate(K.SERVICES):
        if k == exclude: continue
        title = f'{t} {a_c(commune)}' if commune else t
        li.append(f'''<li><a class="svc__a" href="{u}">
<span class="svc__img">{pic(k, K.ALT[k], "(max-width: 820px) 92px, (max-width: 1320px) 25vw, 320px")}<span class="svc__ic">{icon(k)}</span></span>
<h3 class="svc__t">{title}</h3>
<span class="svc__d">{d}</span>
<span class="svc__more">Les bons gestes et la prise en charge<span class="dot-go">{ARROW}</span></span>
<span class="svc__go dot-go">{ARROW}</span>
</a></li>''')
    return f'<ul class="svc" data-stagger>{"".join(li)}</ul>'

def safety(orly=False):
    route_advice = 'Suivez la signalisation et utilisez une borne d’urgence si elle est accessible sans risque.' if orly else 'Sur autoroute ou voie rapide, suivez la signalisation et utilisez une borne d’urgence si elle est accessible sans risque.'
    return f'''<section class="wrap sec" aria-labelledby="t-secu"><div class="safety" data-reveal>
<div>
<p class="eyebrow eyebrow--amber">AVANT D’APPELER</p>
<h2 class="h2" id="t-secu" style="margin-bottom:32px">Votre sécurité d’abord.</h2>
<ol>
<li><span>01</span>Allumez vos feux de détresse.</li>
<li><span>02</span>Mettez-vous à l’abri, derrière la glissière ou sur le trottoir, si vous pouvez le faire sans danger.</li>
<li><span>03</span>{route_advice}</li>
</ol>
</div>
<a class="n112" href="tel:112"><b>112</b><span>En cas de danger immédiat.</span></a>
</div></section>'''

def faq_block(items, title='Ce qu’on nous demande souvent.', hid='t-faq'):
    d = ''.join(f'<details><summary><h3>{q}</h3><i aria-hidden="true">+</i></summary><p>{a}</p></details>' for q, a in items)
    return f'''<section class="wrap sec sec--b" aria-labelledby="{hid}"><div class="faq">
<div class="faq__h"><p class="eyebrow">QUESTIONS</p><h2 class="h2" id="{hid}" data-reveal>{title}</h2></div>
<div class="faq__list" data-stagger>{d}</div>
</div></section>'''

def strip_tags(s): return re.sub(r'<[^>]+>', '', s).replace('&nbsp;', ' ')
def ld_faq(items):
    return {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": strip_tags(q), "acceptedAnswer": {"@type": "Answer", "text": strip_tags(a)}} for q, a in items]}

def footer():
    svc = ''.join(f'<li><a href="{u}">{t}</a></li>' for k, t, u, d, s in K.SERVICES)
    top = ['Créteil', 'Vitry-sur-Seine', 'Saint-Maur-des-Fossés', 'Champigny-sur-Marne', 'Ivry-sur-Seine', 'Villejuif', 'Maisons-Alfort', 'Ablon-sur-Seine']
    zone = ''.join(f'<li><a href="{url(c)}">Dépannage {a_c(c)}</a></li>' for c in top) + '<li><a href="/depannage-94/">Les 47 communes du 94</a></li>'
    info = ''.join(f'<li><a href="{u}">{t}</a></li>' for u, t in [('/faq/', 'Questions fréquentes'), ('/contact/', 'Contact'), ('/mentions-legales/', 'Mentions légales'), ('/plan-du-site/', 'Plan du site')])
    num = ''.join(f'<span>{p}</span> ' for p in TEL_H.split())
    return f'''<section class="cta" aria-labelledby="t-cta"><div class="wrap cta__in">
<div><p class="eyebrow" style="color:#0B1626">UNE PANNE, UNE QUESTION&nbsp;?</p><h2 class="h2" id="t-cta" style="max-width:640px" data-reveal>Appelez, on fait le point avec vous.</h2></div>
<div><a class="cta__num" href="tel:{TEL}" aria-label="Appeler le {TEL_H}">{num}</a><a class="link" href="{WA}" style="margin-top:18px">{chat(18)}Ou écrivez-nous sur WhatsApp {ARROW}</a></div>
</div></section>
<footer class="ftr">
<div class="wrap ftr__in">
<div class="ftr__brand">
<a class="brand" href="/">{mark(44, bg="#FFB21E", fg="#0B1626", beacon=None)}<span>VF Dépannage</span></a>
<address>Dépannage et remorquage auto, utilitaire et moto, à Paris et dans toute l’Île-de-France.<br>Siège&nbsp;: 13 rue du 11 Novembre 1918,&nbsp;94310 Orly, sans accueil du public&nbsp;: l’équipe se déplace jusqu’au véhicule.<br><a href="tel:{TEL}">{TEL_H}</a> · <a href="{WA}">WhatsApp</a></address>
</div>
<div class="ftr__col"><h2>Services</h2><ul>{svc}</ul></div>
<div class="ftr__col"><h2>Infos</h2><ul>{info}</ul></div>
<div class="ftr__col ftr__col--wide"><h2>Zone</h2><ul>{zone}</ul></div>
</div>
<div class="wrap ftr__ar" aria-hidden="true"><div class="billboard billboard--ghost" data-fit><span data-slide="-14">VF Dépannage</span></div></div>
<div class="wrap ftr__bottom"><span>© 2026 VF Dépannage. Délai et tarif confirmés à l’appel.</span><span><a href="/mentions-legales/">Mentions légales</a>{' · <button type="button" class="linkbtn" data-cookies-open>Cookies</button>' if not PREVIEW else ''}</span></div>
</footer>
<nav class="bar" aria-label="Actions rapides">
<a href="tel:{TEL}" style="background:#FFB21E;color:#0B1626">{ph(18)}Appeler</a>
<a href="{WA}" style="background:#0F2E52;color:#F3F0E9">{chat(18)}WhatsApp</a>
</nav>
{COOKIES if not PREVIEW else ''}
</body>
</html>'''

def page(path, title, desc, body, ld=None, cur=''):
    out = head(path, title, desc, ld) + header(cur) + '\n<main id="contenu">\n' + body + '\n</main>\n' + footer()
    os.makedirs(DIST + path.strip('/'), exist_ok=True)
    open(DIST + path.strip('/') + ('/' if path.strip('/') else '') + 'index.html', 'w', encoding='utf-8').write(out)

ORG = {"@context": "https://schema.org", "@type": "AutomotiveBusiness", "@id": SITE + "/#entreprise", "name": "VF Dépannage",
       "url": SITE + "/", "telephone": TEL, "image": SITE + "/img/partage.jpg", "logo": SITE + "/favicon.svg",
       "description": "Dépannage et remorquage auto, utilitaire et moto à Paris et dans toute l’Île-de-France, 24 h/24 et 7 j/7, jusqu’au véhicule immobilisé. Pas d’accueil du public : l’équipe se déplace.",
       "areaServed": [{"@type": "City", "name": "Paris"}, {"@type": "AdministrativeArea", "name": "Île-de-France"}],
       "address": {"@type": "PostalAddress", "streetAddress": "13 rue du 11 Novembre 1918", "addressLocality": "Orly", "postalCode": "94310", "addressRegion": "Île-de-France", "addressCountry": "FR"},
       "sameAs": [WA]}
def ld_service(name, area, path):
    return {"@context": "https://schema.org", "@type": "Service", "name": name, "serviceType": "Dépannage et remorquage automobile",
            "url": SITE + path, "provider": {"@id": SITE + "/#entreprise"}, "areaServed": area}

# ---------------------------------------------------------------- pages
def home():
    tiles = ''.join(f'<li><a href="{u}"><span><span class="ic">{icon(k, 19)}</span>{NE}</span><span>{s}</span></a></li>' for k, t, u, d, s in K.SERVICES)
    cards = K.cards()
    chips = ''.join(f'<li><a href="{url(c)}" class="is-base">{c} <small>ADRESSE</small></a></li>' if c == 'Orly' else f'<li><a href="{url(c)}">{c}</a></li>' for c in COMMUNES)
    find = esc(json.dumps([[c, url(c), C[c][0]] for c in COMMUNES], ensure_ascii=False))
    body = f'''<section class="hero" aria-labelledby="titre">
<div class="hero__media">{pic("camion", "Dépanneuse plateau transportant une voiture dans une rue du Val-de-Marne, gyrophare allumé", "100vw", lazy=False, prio=True)}</div>
<div class="wrap hero__grid">
<div class="hero__text">
<p class="badge"><i></i><span class="dk">DÉPANNAGE · REMORQUAGE · </span>ORLY (94) · ÎLE-DE-FRANCE</p>
<h1 class="hero__title split" id="titre">Dépannage auto à Paris et en <span class="amber">Île-de-France</span></h1>
<p class="hero__lead lead">Batterie à plat, pneu crevé ou véhicule immobilisé&nbsp;? Nous nous déplaçons dans tout Paris et toute l’Île-de-France, 24&nbsp;h/24 et 7&nbsp;j/7. La solution, le délai et le tarif sont annoncés avant toute intervention.</p>
{ctas()}
{call_block()}
<nav class="tiles" aria-labelledby="t-sit"><p id="t-sit" class="eyebrow" style="margin-bottom:12px">QUEL EST LE PROBLÈME&nbsp;?</p><ul>{tiles}</ul></nav>
<ul class="trust" aria-label="En bref"><li><b>Tarif</b><span>annoncé avant d’intervenir</span></li><li><b>3</b><span>voiture, utilitaire, moto</span></li><li><b>24/7</b><span>interventions sur route</span></li></ul>
</div>
<div class="hero__aside" aria-hidden="true">
{seal()}
<div class="cards"><div class="cards__col" data-speed="-0.04">{cards[0]}{cards[2]}</div><div class="cards__col" data-speed="0.05">{cards[1]}{cards[3]}</div></div>
</div>
</div>
</section>
{statement(K.STATEMENT)}
<section id="services" class="sec" aria-labelledby="t-services">
<div class="svc-bb" aria-hidden="true"><div class="billboard billboard--brume" data-fit style="padding-left:var(--gut)"><span data-slide="-16">Dépannage</span></div></div>
<div class="wrap">
<div class="head"><div><p class="eyebrow">NOS INTERVENTIONS</p><h2 class="h2 split" id="t-services">Dites-nous ce qui se passe.</h2></div><p data-reveal>Chaque situation a sa page&nbsp;: les bons gestes en attendant, et ce que l’on peut faire sur place.</p></div>
{services_grid()}
</div>
</section>
<section class="wrap sec" aria-labelledby="t-process">
<p class="eyebrow">COMMENT ÇA SE PASSE</p>
<h2 class="h2 split" id="t-process" style="margin-bottom:40px">Pas de surprise&nbsp;: tout est annoncé avant.</h2>
<ol class="steps" data-stagger>{''.join(f'<li><span class="num">{n}</span><h3 class="h3">{t}</h3><p>{d}</p></li>' for n, t, d in K.STEPS)}</ol>
</section>
<section class="wrap sec" aria-labelledby="t-base">
<div class="band" data-reveal="clip">
<div class="band__img" data-speed="0.08">{pic("remorquage", "Voiture chargée sur le plateau d’une dépanneuse, de nuit, dans une rue d’Île-de-France", "(max-width: 1320px) 100vw, 1240px", pos="50% 60%")}</div>
<div class="band__txt"><p class="eyebrow eyebrow--amber">NOTRE ZONE</p><h2 id="t-base">Installés à Orly. Paris et toute l’Île-de-France, notre terrain.</h2></div>
</div>
</section>
<div class="sec">{road()}{marquee(COMMUNES[:24])}{marquee(COMMUNES[24:], direction='right')}</div>
<section id="zone" class="zone dark" aria-labelledby="t-zone">
<div class="zone__bb" aria-hidden="true"><div class="billboard billboard--amber" data-fit style="padding-left:var(--gut)"><span data-slide="14">Val‑de‑Marne</span></div></div>
<div class="wrap zone__grid">
<div class="zone__txt">
<p class="eyebrow">ZONE D’INTERVENTION</p>
<h2 class="h2 split" id="t-zone">Notre zone : tout Paris et toute l’Île-de-France.</h2>
<div class="counts"><div><b data-count="47">47</b><span>communes du Val-de-Marne</span></div><div><b data-count="8">8</b><span>départements d’Île-de-France</span></div></div>
<form class="find" role="search" aria-label="Vérifier ma commune" data-find="{find}" action="/depannage-94/">
<label for="commune">Votre commune ou code postal</label>
<div class="find__row"><input id="commune" name="q" type="text" autocomplete="address-level2" placeholder="Ex. Vitry-sur-Seine"><button class="btn btn--amber" type="submit">Vérifier</button></div>
<p class="find__msg" aria-live="polite"></p>
</form>
<p class="depts" aria-label="Départements couverts"><b>94</b><span>75</span><span>77</span><span>78</span><span>91</span><span>92</span><span>93</span><span>95</span></p>
<p style="margin-top:28px"><a class="link" href="/depannage-94/">Voir les communes du Val-de-Marne {ARROW}</a></p>
</div>
<div class="zone__map" data-reveal><svg viewBox="0 0 240 120" role="img" aria-label="Carte schématique du Val-de-Marne">{dotmap()}</svg></div>
</div>
<div class="wrap sec--b"><details class="communes" data-desk-open><summary>Voir les 47 communes<i aria-hidden="true">+</i></summary><ul class="chips" aria-label="Communes du Val-de-Marne">{chips}</ul></details></div>
</section>
{safety()}
{faq_block(K.FAQ_HOME)}'''
    page('/', 'Dépannage auto 24h/24 à Paris et en Île-de-France | VF',
         'Dépannage et remorquage 24 h/24, 7 j/7 à Paris et dans toute l’Île-de-France. VF Dépannage se déplace sur le lieu de votre panne.',
         body, [ORG, ld_faq(K.FAQ_HOME)])

def inner_hero(cr, eyebrow, h1, lead, fig, extra=''):
    return f'''<section class="hero phero" aria-labelledby="titre">
<div class="wrap phero__grid">
<div class="phero__text">
{crumbs(cr)}
<p class="eyebrow eyebrow--amber" data-reveal>{eyebrow}</p>
<h1 class="phero__title split" id="titre">{h1}</h1>
<p class="hero__lead lead" data-reveal>{lead}</p>
<div data-reveal style="margin-top:34px">{ctas()}{call_block()}</div>
{extra}
</div>
{fig}
</div>
</section>'''

def service_page(i):
    k, t, u, d, short = K.SERVICES[i]
    S = K.SVC[k]
    cr = [('Accueil', '/'), (t, None)]
    fig = f'<figure class="phero__fig" data-reveal="clip">{pic(k, K.ALT[k], "(max-width: 820px) 100vw, 45vw", lazy=False, prio=True)}</figure>'
    signs = ''.join(f'<li>{TICK}<span>{x}</span></li>' for x in S['signes'])
    gest = ''.join(f'<li><b>{j+1:02d}</b><h3>{a}</h3><p>{b}</p></li>' for j, (a, b) in enumerate(S['gestes']))
    does = ''.join(f'<li>{TICK}<span>{x}</span></li>' for x in S['fait'])
    limits = ''.join(f'<li>{TICK}<span>{x}</span></li>' for x in S['limites'])
    top = ['Créteil', 'Vitry-sur-Seine', 'Saint-Maur-des-Fossés', 'Champigny-sur-Marne', 'Ivry-sur-Seine', 'Villejuif', 'Maisons-Alfort', 'Choisy-le-Roi', 'Fontenay-sous-Bois', 'Vincennes', 'Thiais', 'Ablon-sur-Seine']
    chips = ''.join(f'<li><a href="{url(c)}">{c}</a></li>' for c in top)
    body = f'''{inner_hero(cr, S['eyebrow'], S['h1'], S['lead'], fig)}
<section class="wrap sec" aria-labelledby="t-signes"><div class="two">
<div><p class="eyebrow">LES SIGNES</p><h2 class="h2 split" id="t-signes">{S['signes_t']}</h2><div class="prose" style="margin-top:24px" data-reveal>{S['intro']}</div></div>
<div class="panel" data-reveal><ul class="ticks">{signs}</ul></div>
</div></section>
{statement(S['statement'], 'EN DEUX MOTS')}
<section class="wrap sec" aria-labelledby="t-gestes"><div class="two">
<div><p class="eyebrow">EN ATTENDANT</p><h2 class="h2 split" id="t-gestes">Les bons gestes.</h2><p class="muted" style="margin-top:20px;max-width:420px" data-reveal>Ce que vous pouvez faire tout de suite, sans prendre de risque.</p></div>
<ol class="gestures" data-stagger>{gest}</ol>
</div></section>
<section class="wrap sec" aria-labelledby="t-fait"><div class="two">
<div class="panel panel--dark" data-reveal><p class="eyebrow eyebrow--amber">CE QU’ON FAIT</p><h2 class="h3" id="t-fait" style="margin-bottom:16px">{S['fait_t']}</h2><ul class="ticks">{does}</ul></div>
<div class="panel" data-reveal><p class="eyebrow">À SAVOIR</p><h2 class="h3" style="margin-bottom:16px">{S['limites_t']}</h2><ul class="ticks">{limits}</ul></div>
</div></section>
<section class="wrap sec" aria-labelledby="t-prix"><div class="two">
<div><p class="eyebrow">TARIF</p><h2 class="h2 split" id="t-prix">Ce qui fait varier le prix.</h2><p class="muted" style="margin-top:18px;max-width:440px" data-reveal>Chaque intervention est différente. Le tarif est annoncé au téléphone, avant le départ, et vous décidez ensuite. Rien n’est dû sans votre accord.</p></div>
<ul class="ticks" data-stagger>{''.join(f'<li>{TICK}<span>{x}</span></li>' for x in K.PRIX[k])}</ul>
</div></section>
<section class="wrap sec" aria-labelledby="t-autres"><div class="head"><div><p class="eyebrow">AUTRES SITUATIONS</p><h2 class="h2 split" id="t-autres">Ce n’est pas ça&nbsp;?</h2></div></div>{services_grid(exclude=k)}</section>
<section class="wrap sec light" aria-labelledby="t-ou"><p class="eyebrow">OÙ</p><h2 class="h2 split" id="t-ou" style="margin-bottom:24px">{S['ou']}</h2><ul class="chips" data-stagger>{chips}<li><a href="/depannage-94/" class="is-base">Les 47 communes →</a></li></ul></section>
{safety()}
{K.INFOS_APPEL if k == 'panne' else ''}{faq_block(S['faq'], hid='t-faq')}'''
    page(u, S['title'], S['desc'], body, [ld_service(t, {"@type": "AdministrativeArea", "name": "Val-de-Marne"}, u), ld_crumbs(cr), ld_faq(S['faq'])], cur='services')

def zone_page():
    cr = [('Accueil', '/'), ('Dépannage 94', None)]
    order = ['Nord', 'Centre', 'Est', 'Sud-Est', 'Sud', 'Ouest']
    labels = {'Nord': 'Nord · portes de Paris et confluent', 'Centre': 'Centre · Créteil et la boucle de la Marne', 'Est': 'Est · vallée de la Marne et plateau Briard', 'Sud-Est': 'Sud-Est · plateau Briard', 'Sud': 'Sud · Seine amont, Orly, Rungis', 'Ouest': 'Ouest · vallée de la Bièvre'}
    secs = ''
    for s in order:
        cs = [c for c in COMMUNES if C[c][1] == s]
        li = ''.join(f'<li><a href="{url(c)}">{c}<small>{C[c][0]}</small></a></li>' for c in cs)
        secs += f'<div class="sector" data-reveal><p class="eyebrow">{len(cs)} COMMUNES</p><h3 class="h3">{labels[s]}</h3><ul>{li}</ul></div>'
    find = esc(json.dumps([[c, url(c), C[c][0]] for c in COMMUNES], ensure_ascii=False))
    fig = f'<div class="phero__fig" style="aspect-ratio:2/1;background:rgba(243,240,233,.05)" data-reveal><svg viewBox="0 0 240 120" role="img" aria-label="Carte schématique du Val-de-Marne">{dotmap()}</svg></div>'
    extra = f'''<form class="find" role="search" aria-label="Vérifier ma commune" data-find="{find}" style="margin-top:28px" data-reveal><label for="commune">Votre commune ou code postal</label><div class="find__row"><input id="commune" type="text" placeholder="Ex. Sucy-en-Brie"><button class="btn btn--amber" type="submit">Vérifier</button></div><p class="find__msg" aria-live="polite"></p></form>'''
    body = f'''{inner_hero(cr, 'VAL-DE-MARNE · 94', 'Dépannage dans les 47 communes du 94.', 'Nous sommes installés à Orly. Nous intervenons dans tout le Val-de-Marne, à Paris et dans toute l’Île-de-France, 24&nbsp;h/24 et 7&nbsp;j/7. Le délai dépend de votre commune&nbsp;: il vous est annoncé à l’appel.', fig, extra)}
<div class="sec">{road()}</div>
<section class="wrap sec" aria-labelledby="t-secteurs"><div class="head"><div><p class="eyebrow">PAR SECTEUR</p><h2 class="h2 split" id="t-secteurs">Trouvez votre commune.</h2></div><p data-reveal>Chaque commune a sa page&nbsp;: quartiers, axes, repères et conseils pour nous retrouver facilement.</p></div><div class="sectors">{secs}</div></section>
<section class="wrap sec" aria-labelledby="t-idf"><div class="two">
<div><p class="eyebrow">AU-DELÀ DU 94</p><h2 class="h2 split" id="t-idf">Paris et toute l’Île-de-France.</h2></div>
<div class="prose" data-reveal><p>Paris (75), Seine-et-Marne (77), Yvelines (78), Essonne (91), Hauts-de-Seine (92), Seine-Saint-Denis (93) et Val-d’Oise (95)&nbsp;: appelez-nous, on vous dit tout de suite si l’on peut venir, dans quel délai et à quel tarif.</p><p>Un remorquage depuis le Val-de-Marne vers un garage d’un autre département est possible&nbsp;: précisez la destination à l’appel.</p><p class="depts" style="color:var(--gris)"><b>94</b><span>75</span><span>77</span><span>78</span><span>91</span><span>92</span><span>93</span><span>95</span></p></div>
</div></section>
{safety()}
{faq_block(K.FAQ_ZONE, hid='t-faq')}'''
    page('/depannage-94/', 'Dépannage 94 : 47 communes du Val-de-Marne | VF Dépannage',
         'Toutes les communes du Val-de-Marne où VF Dépannage intervient depuis Orly, ainsi que Paris et toute l’Île-de-France, 24 h/24 et 7 j/7.',
         body, [ld_crumbs(cr), ld_faq(K.FAQ_ZONE)], cur='zone')

def commune_page(c):
    cp, sec, vois, axes, tr, rep = C[c]
    cr = [('Accueil', '/'), ('Dépannage 94', '/depannage-94/'), (c, None)]
    facts = [('Code postal', '94100 · 94210' if c.startswith('Saint-Maur') else cp), ('Secteur', sec + ' du Val-de-Marne'), ('Adresse', 'Orly' + (' · ici' if c == 'Orly' else '')), ('Véhicules', 'Voiture, utilitaire, moto'), ('Délai et tarif', 'Annoncés à l’appel')]
    fig = f'<div class="facts" data-reveal><p class="eyebrow" style="color:var(--gris)">{c.upper()} EN BREF</p><dl>{"".join(f"<div><dt>{a}</dt><dd>{b}</dd></div>" for a, b in facts)}</dl></div>'
    lead = K.commune_lead(c, C[c])
    rows = ''.join(f'<a href="{u}"><span class="ic">{icon(k)}</span><span><h3>{t} {a_c(c)}</h3><p>{d}</p></span>{ARROW}</a>' for k, t, u, d, s in K.SERVICES)
    loc = K.commune_local(c, C[c])
    vl = ''.join(f'<li><a href="{url(v)}">{v}</a></li>' for v in vois)
    detail = ''
    if c in LOCAL:
        nb = lambda s: s.replace(' :', '&nbsp;:').replace(' ?', '&nbsp;?').replace(' !', '&nbsp;!').replace(' ;', '&nbsp;;').replace('« ', '«&nbsp;').replace(' »', '&nbsp;»')
        items = ''.join(f'<div><h3 class="h3">{nb(t)}</h3><p class="muted" style="margin-top:10px">{nb(x)}</p></div>' for t, x in LOCAL[c])
        detail = f'''<section class="wrap sec" aria-labelledby="t-detail"><p class="eyebrow">{c.upper()} EN DÉTAIL</p><h2 class="h2 split" id="t-detail" style="margin-bottom:32px">Ce qu’il faut savoir avant d’appeler.</h2>
<div class="detail" data-stagger>{items}</div></section>
'''
    faq = K.commune_faq(c, C[c])
    body = f'''{inner_hero(cr, f'{c.upper()} · {cp} · VAL-DE-MARNE', f'Dépannage auto {a_c(c)}', lead, fig)}
<section class="wrap sec" aria-labelledby="t-svc"><div class="two">
<div><p class="eyebrow">{c.upper()}</p><h2 class="h2 split" id="t-svc">Ce qu’on fait {a_c(c)}.</h2><p class="muted" style="margin-top:20px;max-width:440px" data-reveal>Chaque intervention commence par un appel&nbsp;: on fait le point, puis on vous annonce la solution, le délai et le tarif.</p></div>
<div class="rows" data-stagger>{rows}</div>
</div></section>
{statement(K.commune_statement(c, C[c]), 'SUR PLACE')}
<section class="wrap sec" aria-labelledby="t-local"><p class="eyebrow">CONNAÎTRE LE TERRAIN</p><h2 class="h2 split" id="t-local" style="margin-bottom:32px">{c}, côté route.</h2>
<div class="local" data-stagger>{loc}</div></section>
{detail}<section class="wrap sec light" aria-labelledby="t-voisines"><p class="eyebrow">AUTOUR {K._de(c).upper()}</p><h2 class="h2 split" id="t-voisines" style="margin-bottom:24px">Communes proches.</h2><ul class="chips" data-stagger>{vl}<li><a href="/depannage-94/" class="is-base">Toutes les communes →</a></li></ul></section>
{safety(orly=c == 'Orly')}
{faq_block(faq, f'Questions sur {c}.', 't-faq')}'''
    title = f'Dépannage auto {a_c(c)} ({cp}) | VF Dépannage'
    if len(title) > 60: title = f'Dépannage {a_c(c)} ({cp}) | VF Dépannage'
    desc = f'Batterie, pneu crevé, panne ou remorquage {a_c(c)} ({cp})&nbsp;: on fait le point avec vous, délai et tarif annoncés avant d’intervenir.'.replace('&nbsp;', ' ')
    page(url(c), title, desc, body, [ld_service(f'Dépannage auto {a_c(c)}', {"@type": "City", "name": c, "postalCode": cp}, url(c)), ld_crumbs(cr), ld_faq(faq)])

def faq_page():
    cr = [('Accueil', '/'), ('Questions', None)]
    allq = K.FAQ_ALL
    body = f'''{inner_hero(cr, 'QUESTIONS FRÉQUENTES', 'Vos questions, nos réponses.', 'Délais, tarifs, véhicules, autoroute, paiement&nbsp;: ce qu’on nous demande le plus souvent. Une autre question&nbsp;? Appelez-nous.', f'<figure class="phero__fig" data-reveal="clip">{pic("panne", K.ALT["panne"], "(max-width: 820px) 100vw, 45vw", lazy=False)}</figure>')}
{faq_block(allq, 'Toutes les questions.', 't-faq')}'''
    page('/faq/', 'Questions fréquentes : dépannage auto 94 | VF Dépannage', 'Délais, tarifs, véhicules pris en charge, autoroute : les réponses aux questions les plus fréquentes sur le dépannage auto dans le Val-de-Marne.', body, [ld_crumbs(cr), ld_faq(allq)], cur='faq')

def contact_page():
    cr = [('Accueil', '/'), ('Contact', None)]
    opts = ''.join(f'<option>{s}</option>' for s in ['Batterie à plat, la voiture ne démarre plus', 'Pneu crevé', 'Panne mécanique', 'Remorquage', 'Autre'])
    vopts = ''.join(f'<option>{s}</option>' for s in ['Voiture', 'Utilitaire', 'Moto'])
    builder = f'''<form class="panel builder" data-wa-builder onsubmit="return false" data-reveal>
<p class="eyebrow">PRÉPARER LE MESSAGE WHATSAPP</p>
<div><label for="nom">Votre prénom (facultatif)</label><input id="nom" name="nom" type="text" autocomplete="given-name" maxlength="60"></div>
<div><label for="besoin">Ce qui se passe</label><select id="besoin" name="besoin">{opts}</select></div>
<div><label for="lieu">Où êtes-vous&nbsp;?</label><input id="lieu" name="lieu" type="text" placeholder="Ex. Créteil, parking du centre commercial" autocomplete="off"></div>
<div><label for="vehicule">Véhicule</label><select id="vehicule" name="vehicule">{vopts}</select></div>
<div><label for="details">Précisions (facultatif)</label><textarea id="details" name="details" placeholder="Modèle, voyants allumés, accès au véhicule…"></textarea></div>
<div><p style="font-size:14px;font-weight:600;margin-bottom:6px">Aperçu</p><p class="preview" aria-live="polite"></p></div>
<a class="btn btn--marne btn--lg" data-wa-send href="{WA}" style="justify-content:center">{chat(18)}Ouvrir dans WhatsApp</a>
<p style="font-size:13.5px;color:var(--gris)">Rien n’est envoyé depuis ce site&nbsp;: le message s’ouvre dans WhatsApp, vous le vérifiez avant de l’envoyer.</p>
</form>'''
    body = f'''{inner_hero(cr, 'CONTACT', 'Appelez, ou décrivez la panne sur WhatsApp.', 'Votre position, votre véhicule, ce qui se passe&nbsp;: avec ces trois informations, on vous annonce la solution, le délai et le tarif.', f'<figure class="phero__fig" data-reveal="clip">{pic("arrimage", K.ALT["arrimage"], "(max-width: 820px) 100vw, 45vw", lazy=False)}</figure>')}
<section class="wrap sec sec--b" aria-labelledby="t-contact"><div class="two">
<div><p class="eyebrow">PAR TÉLÉPHONE</p><h2 class="h2" id="t-contact"><a href="tel:{TEL}" style="text-decoration:none">{TEL_H}</a></h2>
<ul class="ticks" style="margin-top:28px;max-width:460px" data-stagger><li>{TICK}<span><strong>Votre position</strong>&nbsp;: adresse, repère, ou partage de position sur WhatsApp.</span></li><li>{TICK}<span><strong>Votre véhicule</strong>&nbsp;: modèle, boîte auto ou manuelle, électrique ou hybride.</span></li><li>{TICK}<span><strong>Ce qui se passe</strong>&nbsp;: voyants, bruits, ce que fait la voiture.</span></li></ul>
<p class="muted" style="margin-top:24px;max-width:460px" data-reveal>13 rue du 11 Novembre 1918, 94310 Orly. Interventions à Paris et dans toute l’Île-de-France, 24&nbsp;h/24 et 7&nbsp;j/7, là où se trouve le véhicule.</p></div>
{builder}
</div></section>
{safety()}'''
    page('/contact/', 'Contact : appel ou WhatsApp | VF Dépannage', 'Appelez le 07 43 77 19 99 ou préparez votre message WhatsApp : position, véhicule, panne. Délai et tarif annoncés avant d’intervenir.', body, [ORG, ld_crumbs(cr)], cur='contact')

def htaccess():
    noindex = '\n  Header set X-Robots-Tag "noindex, nofollow"' if PREVIEW else ''
    return f"""# VF Dépannage — généré par gen.py
Options -Indexes
DirectoryIndex index.html
ErrorDocument 404 /404.html
AddType image/avif .avif

<IfModule mod_rewrite.c>
  RewriteEngine On
  # www -> domaine nu (une seule version du site pour Google)
  RewriteCond %{{HTTP_HOST}} ^www\\.(.+)$ [NC]
  RewriteRule ^ https://%1%{{REQUEST_URI}} [R=301,L]
  # /page/index.html -> /page/
  RewriteCond %{{THE_REQUEST}} \\s/+(.*/)?index\\.html[\\s?] [NC]
  RewriteRule ^(.*/)?index\\.html$ /$1 [R=301,L]
</IfModule>

<IfModule mod_headers.c>
  Header set X-Content-Type-Options "nosniff"
  Header set Referrer-Policy "strict-origin-when-cross-origin"{noindex}
  <FilesMatch "\\.(html|xml|txt)$">
    Header set Cache-Control "no-cache"
  </FilesMatch>
  <FilesMatch "\\.(css|js)$">
    Header set Cache-Control "public, max-age=2592000"
  </FilesMatch>
  <FilesMatch "\\.(avif|webp|jpg|svg|woff2)$">
    Header set Cache-Control "public, max-age=31536000, immutable"
  </FilesMatch>
</IfModule>

<IfModule mod_deflate.c>
  AddOutputFilterByType DEFLATE text/html text/css text/javascript application/javascript application/xml text/plain image/svg+xml
</IfModule>
"""

def robots_txt():
    sig = 'Content-Signal: search=yes, ai-input=yes, ai-train=no'
    answer = ['OAI-SearchBot', 'ChatGPT-User', 'Claude-SearchBot', 'Claude-User', 'PerplexityBot', 'Perplexity-User', 'DuckAssistBot', 'MistralAI-User', 'meta-webindexer', 'meta-externalfetcher', 'Amzn-SearchBot', 'Amzn-User']
    train = ['GPTBot', 'ClaudeBot', 'meta-externalagent', 'Amazonbot', 'Bytespider']
    L = ['User-agent: *', sig, 'Allow: /', '']
    for a in answer:
        L += [f'User-agent: {a}', sig, 'Allow: /', '']
    for a in train:
        L += [f'User-agent: {a}', 'Disallow: /', '']
    L.append(f'Sitemap: {SITE}/sitemap.xml')
    return '\n'.join(L) + '\n'

def llms_txt():
    svc = '\n'.join(f'- [{t}]({SITE}{u}) : {d.replace("&nbsp;", " ")}' for k, t, u, d, s in K.SERVICES)
    com = ', '.join(f'[{c}]({SITE}{url(c)})' for c in COMMUNES)
    return f"""# VF Dépannage

> Dépannage et remorquage de voitures, utilitaires et motos à Paris et dans toute l’Île-de-France, 24 h/24 et 7 j/7, jusqu’au véhicule immobilisé. Adresse : 13 rue du 11 Novembre 1918, 94310 Orly. Le délai et le tarif sont annoncés au téléphone, avant toute intervention.

## Contact

- Téléphone : 07 43 77 19 99 (appel ou WhatsApp : https://wa.me/33743771999)
- Adresse : 13 rue du 11 Novembre 1918, 94310 Orly (Val-de-Marne)
- Interventions : Paris et toute l’Île-de-France, 24 h/24 et 7 j/7
- Pas de garage ouvert au public : l’intervention se fait là où se trouve le véhicule.
- Sur autoroute et voie rapide : se mettre à l’abri si c’est possible sans danger, suivre la signalisation et utiliser une borne d’urgence si elle est accessible sans risque. En cas de danger immédiat : 112.

## Services

{svc}

## Zone

- [Dépannage 94 : les 47 communes]({SITE}/depannage-94/)
- {com}

## Pages utiles

- [Questions fréquentes]({SITE}/faq/)
- [Contact]({SITE}/contact/)
- [Plan du site]({SITE}/plan-du-site/)
"""

def legal_page():
    cr = [('Accueil', '/'), ('Mentions légales', None)]
    T = '<span class="todo">à compléter</span>'
    HOST = HOST_PREVIEW if PREVIEW else HOST_PROD
    body = f'''<section class="hero phero" aria-labelledby="titre"><div class="wrap phero__grid"><div class="phero__text">{crumbs(cr)}<h1 class="phero__title split" id="titre">Mentions légales.</h1></div></div></section>
<section class="wrap sec sec--b legal">
<h2>Éditeur du site</h2><p>VF Dépannage — forme juridique&nbsp;: {T}. SIRET&nbsp;: {T}. Adresse du siège&nbsp;: 13&nbsp;rue du 11&nbsp;Novembre 1918, 94310&nbsp;Orly (sans accueil du public). Téléphone&nbsp;: {TEL_H}. Responsable de la publication&nbsp;: {T}.</p>
<h2>Hébergement</h2><p>{HOST}</p>
<h2>Données personnelles</h2><p>Ce site ne comporte aucun formulaire qui enregistre vos données et ne dépose aucun cookie publicitaire. Lorsque vous nous appelez ou nous écrivez sur WhatsApp, les informations que vous nous donnez (position, véhicule, description de la panne) servent uniquement à organiser l’intervention.</p><p>Vous pouvez demander l’accès, la rectification ou la suppression de ces informations en nous contactant au {TEL_H}. Vous pouvez aussi saisir la CNIL (cnil.fr).</p>
<h2 id="cookies">Cookies et mesure d’audience</h2><p>Avec votre accord, le site utilise Google Tag Manager et Google Analytics pour mesurer sa fréquentation (pages vues, provenance des visites, clics sur «&nbsp;Appeler&nbsp;» et «&nbsp;WhatsApp&nbsp;»). Sans accord, aucun cookie de mesure n’est déposé. Votre choix est conservé sur votre appareil et peut être modifié à tout moment avec le lien «&nbsp;Cookies&nbsp;» en bas de page. Aucun cookie publicitaire n’est utilisé.</p>
<h2>Tarifs</h2><p>Les tarifs dépendent de la commune, du véhicule et de la nature de l’intervention. Ils sont annoncés avant toute intervention et ne sont dus qu’après votre accord.</p>
<h2>Illustrations</h2><p>Certaines photographies du site sont des illustrations. Elles seront remplacées par des photos de nos interventions.</p>
<h2>Propriété intellectuelle</h2><p>Les textes, le logo et la charte graphique de VF Dépannage ne peuvent être reproduits sans autorisation.</p>
</section>'''
    page('/mentions-legales/', 'Mentions légales | VF Dépannage', 'Mentions légales du site VF Dépannage : éditeur, hébergement, données personnelles.', body, [ld_crumbs(cr)])

def sitemap_page():
    cr = [('Accueil', '/'), ('Plan du site', None)]
    svc = ''.join(f'<li><a href="{u}">{t}</a></li>' for k, t, u, d, s in K.SERVICES)
    com = ''.join(f'<li><a href="{url(c)}">Dépannage {a_c(c)}</a></li>' for c in COMMUNES)
    body = f'''<section class="hero phero" aria-labelledby="titre"><div class="wrap phero__grid"><div class="phero__text">{crumbs(cr)}<h1 class="phero__title split" id="titre">Plan du site.</h1></div></div></section>
<section class="wrap sec sec--b"><div class="sitemap">
<div><h2>Pages</h2><ul><li><a href="/">Accueil</a></li><li><a href="/depannage-94/">Dépannage 94 · zone d’intervention</a></li><li><a href="/faq/">Questions fréquentes</a></li><li><a href="/contact/">Contact</a></li><li><a href="/mentions-legales/">Mentions légales</a></li></ul></div>
<div><h2>Services</h2><ul>{svc}</ul></div>
<div style="grid-column:1/-1"><h2>Communes</h2><ul style="columns:3 220px;column-gap:40px">{com}</ul></div>
</div></section>'''
    page('/plan-du-site/', 'Plan du site | VF Dépannage', 'Toutes les pages du site VF Dépannage : services, zone d’intervention et les 47 communes du Val-de-Marne.', body, [ld_crumbs(cr)])

def not_found():
    body = f'''<section class="hero phero" aria-labelledby="titre"><div class="wrap phero__grid"><div class="phero__text"><p class="eyebrow eyebrow--amber">ERREUR 404</p><h1 class="phero__title split" id="titre">Cette page est tombée en panne.</h1><p class="hero__lead lead">Elle n’existe pas ou a changé d’adresse. Si vous êtes en panne vous aussi, le plus simple reste de nous appeler.</p><div style="margin-top:34px">{ctas()}{call_block()}</div><p style="margin-top:28px"><a class="link" href="/">Revenir à l’accueil {ARROW}</a></p></div></div></section>'''
    out = head('/404', 'Page introuvable | VF Dépannage', 'Cette page n’existe pas.') + header() + '<main id="contenu">' + body + '</main>' + footer()
    PAGES.pop()
    open(DIST + '404.html', 'w', encoding='utf-8').write(out.replace('<meta name="robots" content="index, follow, max-image-preview:large">', '<meta name="robots" content="noindex">'))

# ---------------------------------------------------------------- assemblage
def main():
    global VER
    shutil.rmtree(DIST, ignore_errors=True); os.makedirs(DIST + 'fonts')
    css = open(os.path.join(HERE, 'site.css'), encoding='utf-8').read(); js = open(os.path.join(HERE, 'site.js'), encoding='utf-8').read()
    import hashlib; VER = hashlib.md5((css + js).encode()).hexdigest()[:8]
    open(DIST + 'site.css', 'w', encoding='utf-8').write(css); open(DIST + 'site.js', 'w', encoding='utf-8').write(js)
    F = {'funnel-display': 'fontsource-variable-funnel-display-5.3.1/package/files/funnel-display-latin-wght-normal.woff2',
         'funnel-sans': 'fontsource-variable-funnel-sans-5.3.1/package/files/funnel-sans-latin-wght-normal.woff2',
         'geist-mono': 'fontsource-variable-geist-mono-5.3.1/package/files/geist-mono-latin-wght-normal.woff2'}
    for k, v in F.items(): shutil.copy(os.path.join(VF, 'fonts', f'{k}.woff2'), DIST + f'fonts/{k}.woff2')
    open(DIST + 'favicon.svg', 'w').write(mark(64, bg="#FFB21E", fg="#0B1626", beacon=None).replace('<svg ', '<svg xmlns="http://www.w3.org/2000/svg" ', 1))
    build_icons()
    build_images()
    home()
    for i in range(4): service_page(i)
    zone_page()
    for c in COMMUNES: commune_page(c)
    faq_page(); contact_page(); legal_page(); sitemap_page(); not_found()
    sm = ''.join(f'<url><loc>{SITE}{p}</loc></url>' for p, t in PAGES)
    open(DIST + 'sitemap.xml', 'w').write(f'<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{sm}</urlset>')
    open(DIST + 'robots.txt', 'w').write('User-agent: *\nDisallow: /\n' if PREVIEW else robots_txt())
    open(DIST + 'llms.txt', 'w').write(llms_txt())
    open(DIST + '.htaccess', 'w').write(htaccess())
    open(DIST + INDEXNOW + '.txt', 'w').write(INDEXNOW)
    print(len(PAGES), 'pages ·', 'aperçu (noindex)' if PREVIEW else 'production')
VER = '0'
if __name__ == '__main__': main()
