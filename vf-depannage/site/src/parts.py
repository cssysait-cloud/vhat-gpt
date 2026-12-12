# Shared V4 "Bleu Marne" pieces
import math, unicodedata, re

NUIT="#0B1626"; MARNE="#0F2E52"; MARNE2="#1B416D"; AMBRE="#FFB21E"; AMBRE_T="#FFE9B8"
PAPIER="#F3F0E9"; BRUME="#DDE5EE"; ARDOISE="#4A5565"; GRIS="#5C6675"; LIGNE="#E2DED5"; LIGNE2="#D3CEC3"

IMG={"camion":"daa32d5e88dee684539cf9856cf3f995","arrimage":"19ab32fd4be74b19e7f04387eb9e901a",
"batterie":"7b6ca76c514947ddda7a0fdb948b29c0","pneu":"8db7bd5bc80d94190ae82ee9bce4b7a2",
"panne":"bd745e589c048439d286d133df80e1c9","remorquage":"4ea26bd1506044882318a0d63b0c54c6"}

COMMUNES="Ablon-sur-Seine|Alfortville|Arcueil|Boissy-Saint-Léger|Bonneuil-sur-Marne|Bry-sur-Marne|Cachan|Champigny-sur-Marne|Charenton-le-Pont|Chennevières-sur-Marne|Chevilly-Larue|Choisy-le-Roi|Créteil|Fontenay-sous-Bois|Fresnes|Gentilly|Ivry-sur-Seine|Joinville-le-Pont|La Queue-en-Brie|Le Kremlin-Bicêtre|Le Perreux-sur-Marne|Le Plessis-Trévise|L’Haÿ-les-Roses|Limeil-Brévannes|Maisons-Alfort|Mandres-les-Roses|Marolles-en-Brie|Nogent-sur-Marne|Noiseau|Orly|Ormesson-sur-Marne|Périgny|Rungis|Saint-Mandé|Saint-Maur-des-Fossés|Saint-Maurice|Santeny|Sucy-en-Brie|Thiais|Valenton|Villecresnes|Villejuif|Villeneuve-le-Roi|Villeneuve-Saint-Georges|Villiers-sur-Marne|Vincennes|Vitry-sur-Seine".split("|")
assert len(COMMUNES)==47

def slug(s):
    s=unicodedata.normalize("NFKD",s.replace("’","").replace("'","")).encode("ascii","ignore").decode().lower()
    return re.sub(r"[^a-z0-9]+","-",s).strip("-")

SERVICES=[("batterie","Dépannage batterie","/depannage-batterie/","La voiture ne démarre plus. Une assistance au démarrage suffit souvent pour reprendre la route."),
("pneu","Pneu crevé","/pneu-creve/","Pas de roue de secours, écrou bloqué ou véhicule immobilisé : on évalue avec vous la prise en charge."),
("panne","Panne mécanique","/panne-voiture/","Démarrage difficile, voyant allumé, bruit anormal : dépannage sur place quand c’est possible."),
("remorquage","Remorquage","/remorquage/","Le véhicule ne peut plus rouler : transport vers votre garage ou la destination convenue.")]
ICON={"batterie":'<rect x="3" y="7" width="16" height="11" rx="2"></rect><path d="M21 11v3M8 12.5h5M10.5 10v5"></path>',
"pneu":'<circle cx="12" cy="12" r="9"></circle><circle cx="12" cy="12" r="3.5"></circle><path d="M12 3v5.5M12 15.5V21M3 12h5.5M15.5 12H21"></path>',
"panne":'<path d="M14.7 6.3a4 4 0 0 0-5.4 5.4L3 18l3 3 6.3-6.3a4 4 0 0 0 5.4-5.4l-2.6 2.6-2.4-.6-.6-2.4z"></path>',
"remorquage":'<path d="M3 16V8h9v8M12 11h4l3 3v2M3 16h2.5M9 16h5M18.5 16H21"></path><circle cx="7" cy="17" r="2"></circle><circle cx="16.5" cy="17" r="2"></circle>'}
def icon(k,n=21,col=NUIT): return f'<svg width="{n}" height="{n}" viewBox="0 0 24 24" fill="none" stroke="{col}" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{ICON[k]}</svg>'

PH='<path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1.9.4 1.8.7 2.7a2 2 0 0 1-.5 2.1L8 9.8a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.5c.9.3 1.8.6 2.7.7a2 2 0 0 1 1.7 2z"></path>'
def ph(n): return f'<svg width="{n}" height="{n}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{PH}</svg>'
def chat(n): return f'<svg width="{n}" height="{n}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M21 11.5a8.4 8.4 0 0 1-12.3 7.5L3 21l2-5.5A8.4 8.4 0 1 1 21 11.5z"></path></svg>'
ARROW='<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"></path></svg>'

# --- logo: italic V+F ligature sharing one stroke, beacon on the F
VF_PATH="M17 27 L40 77 L63 27 H88 M51.5 52 H78"
def mark(n, bg=MARNE, fg=PAPIER, beacon=AMBRE, sw=11, title=None, radius=24):
    lab=f' role="img" aria-label="{title}"' if title else ' aria-hidden="true"'
    b=f'<rect x="65" y="10" width="21" height="8" rx="4" fill="{beacon}"></rect>' if beacon else ''
    rect=f'<rect width="100" height="100" rx="{radius}" fill="{bg}"></rect>' if bg else ''
    return f'<svg width="{n}" height="{n}" viewBox="0 0 100 100"{lab} style="display: block; flex: none">{rect}<path d="{VF_PATH}" fill="none" stroke="{fg}" stroke-width="{sw}" stroke-linejoin="miter" stroke-miterlimit="10"></path>{b}</svg>'

FONTS='<link rel="preconnect" href="https://fonts.googleapis.com">\n<link href="https://fonts.googleapis.com/css2?family=Funnel+Display:wght@300..800&family=Funnel+Sans:wght@300..800&family=Geist+Mono:wght@400..600&display=swap" rel="stylesheet">'
BASE_CSS=("body{margin:0} .s-menu{display:none} details>summary::-webkit-details-marker{display:none} "
"a:focus-visible,button:focus-visible,input:focus-visible,summary:focus-visible{outline:3px solid "+AMBRE+";outline-offset:3px} "
"@keyframes s-bar-in{from{transform:translateY(160%)}to{transform:none}} @supports (animation-timeline: scroll()){.s-bar{animation:s-bar-in linear both;animation-timeline:scroll(root);animation-range:560px 680px}} "
"@media (max-width:820px){.s-hide-m{display:none!important}.s-menu{display:inline-flex}.s-cta>a{flex:1 1 100%;justify-content:center}}")

def doc(title, body, w, h, extra_css=""):
    return f'''<!doctype html>
<html lang="fr">
<head>
<meta charset="utf-8">
<title>{title}</title>
<script src="./support.js"></script>
</head>
<body>
<x-dc>
<helmet>
{FONTS}
<style>{BASE_CSS} {extra_css}</style>
</helmet>
{body}
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{{"$preview":{{"width":{w},"height":{h}}}}}'>
class Component extends DCLogic {{
  renderVals() {{ return {{}}; }}
}}
</script>
</body>
</html>
'''

MONO="font-family: 'Geist Mono', ui-monospace, monospace"
DISP="font-family: 'Funnel Display', 'Helvetica Neue', Arial, sans-serif"
WRAP="max-width: 1320px; margin: 0 auto; padding-left: clamp(20px, 4vw, 40px); padding-right: clamp(20px, 4vw, 40px)"
H2=f"margin: 0; {DISP}; font-weight: 500; font-size: clamp(34px, 4vw, 56px); line-height: 1; letter-spacing: -0.035em; text-wrap: balance"
def eyebrow(t, col=GRIS, mb=16): return f'<p style="margin: 0 0 {mb}px; {MONO}; font-size: 12.5px; letter-spacing: 0.08em; color: {col}">{t}</p>'

def root_open(mobile): return f'<div style="font-family: \'Funnel Sans\', \'Helvetica Neue\', Arial, sans-serif; color: {NUIT}; background: {PAPIER}; min-width: 0; overflow-x: hidden{"; padding-bottom: 88px" if mobile else ""}">'

TOPBAR=f'''<div style="background: {NUIT}; color: {PAPIER}; {MONO}; font-size: 12px; letter-spacing: 0.06em">
<div style="{WRAP}; padding-top: 10px; padding-bottom: 10px; display: flex; flex-wrap: wrap; gap: 6px 24px; justify-content: space-between">
<span>DÉPANNAGE AUTO · VAL-DE-MARNE (94)</span>
<span class="s-hide-m" style="color: #A9B4C2">DISPONIBILITÉ, DÉLAI ET TARIF CONFIRMÉS À L’APPEL</span>
</div>
</div>'''

def header(home=True):
    p="" if home else "/"
    nav="".join(f'<a href="{p}#{a}" style="color: {PAPIER}; text-decoration: none">{t}</a>' for a,t in [("services","Services"),("zone","Zone"),("securite","Sécurité"),("questions","Questions")])
    return f'''<header style="{WRAP}; padding-top: 18px; padding-bottom: 18px; display: flex; gap: 16px 32px; align-items: center; justify-content: space-between">
<a href="/" aria-label="VF Dépannage, accueil" style="display: flex; align-items: center; gap: 12px; color: {PAPIER}; text-decoration: none; white-space: nowrap">{mark(38, bg=AMBRE, fg=NUIT, beacon=None)}<span style="{DISP}; font-weight: 600; font-size: 21px; letter-spacing: -0.035em">VF Dépannage</span></a>
<nav class="s-hide-m" aria-label="Navigation principale" style="display: flex; gap: 30px; font-size: 15px; font-weight: 500">{nav}</nav>
<div style="display: flex; gap: 8px; align-items: center">
<a class="s-hide-m" href="https://wa.me/33743771999" style="display: inline-flex; align-items: center; min-height: 44px; padding: 0 16px; border-radius: 12px; border: 1.5px solid rgba(243,240,233,0.45); color: {PAPIER}; text-decoration: none; font-weight: 600; font-size: 15px">WhatsApp</a>
<a class="s-hide-m" href="tel:+33743771999" style="display: inline-flex; align-items: center; gap: 8px; min-height: 44px; padding: 0 18px; border-radius: 12px; background: {AMBRE}; color: {NUIT}; text-decoration: none; font-weight: 600; font-size: 15px">{ph(16)}Appeler</a>
<button type="button" class="s-menu" aria-label="Ouvrir le menu" style="align-items: center; justify-content: center; width: 44px; height: 44px; border-radius: 12px; border: 1.5px solid rgba(243,240,233,0.45); background: transparent; color: {PAPIER}; cursor: pointer"><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><path d="M4 8h16M4 16h16"></path></svg></button>
</div>
</header>'''

def cta_buttons():
    return f'''<div class="s-cta" style="display: flex; flex-wrap: wrap; gap: 10px; margin-top: 34px">
<a href="tel:+33743771999" style="display: inline-flex; align-items: center; gap: 12px; min-height: 58px; padding: 0 24px; border-radius: 14px; background: {AMBRE}; color: {NUIT}; text-decoration: none; font-weight: 600; font-size: 17px">{ph(18)}Appeler le 07 43 77 19 99</a>
<a href="https://wa.me/33743771999" style="display: inline-flex; align-items: center; gap: 10px; min-height: 58px; padding: 0 22px; border-radius: 14px; background: rgba(243,240,233,0.08); border: 1.5px solid rgba(243,240,233,0.4); box-sizing: border-box; color: {PAPIER}; text-decoration: none; font-weight: 600; font-size: 17px">{chat(18)}Écrire sur WhatsApp</a>
</div>'''

def faq_block(items):
    return "\n".join(f'''<details style="background: #fff; border-radius: 16px; padding: 0 22px">
<summary style="list-style: none; cursor: pointer; display: flex; justify-content: space-between; align-items: center; gap: 20px; padding: 20px 0; font-size: 17px; font-weight: 600; line-height: 1.35"><h3 style="margin: 0; font: inherit">{q}</h3><span aria-hidden="true" style="flex: none; width: 30px; height: 30px; border-radius: 50%; background: {PAPIER}; display: flex; align-items: center; justify-content: center; font-weight: 400; font-size: 18px">+</span></summary>
<p style="margin: 0 0 22px; max-width: 620px; font-size: 16px; line-height: 1.55; color: {ARDOISE}">{a}</p>
</details>''' for q,a in items)

def chip(c, base=False):
    if base:
        return f'<li><a href="/depannage-{slug(c)}/" style="display: inline-flex; align-items: center; gap: 8px; padding: 9px 14px; border-radius: 999px; background: {AMBRE}; color: {NUIT}; text-decoration: none; font-size: 14.5px; font-weight: 600">{c}<span style="{MONO}; font-size: 10.5px; font-weight: 500">BASE</span></a></li>'
    return f'<li><a href="/depannage-{slug(c)}/" style="display: inline-flex; padding: 9px 14px; border-radius: 999px; border: 1px solid {LIGNE2}; background: #FBFAF7; color: {NUIT}; text-decoration: none; font-size: 14.5px">{c}</a></li>'

TOP_COMMUNES=["Créteil","Vitry-sur-Seine","Champigny-sur-Marne","Saint-Maur-des-Fossés","Ivry-sur-Seine","Villejuif"]
def footer(mobile=False):
    col=lambda title, links, fb="1 1 170px": f'<nav aria-label="{title}" style="flex: {fb}; min-width: 0"><p style="margin: 0 0 14px; {MONO}; font-size: 12px; letter-spacing: 0.08em; color: {AMBRE}">{title.upper()}</p><ul style="margin: 0; padding: 0; list-style: none; display: flex; flex-direction: column; gap: 10px; font-size: 15px">' + "".join(f'<li><a href="{u}" style="color: {PAPIER}; text-decoration: none">{t}</a></li>' for t,u in links) + '</ul></nav>'
    svc=[(t,u) for k,t,u,d in SERVICES]
    zone=[("Dépannage à "+c if not c.startswith("Le ") else "Dépannage au "+c[3:], f"/depannage-{slug(c)}/") for c in TOP_COMMUNES]+[("Les 47 communes du 94","/depannage-94/")]
    info=[("Questions fréquentes","/faq/"),("Contact","/contact/"),("Mentions légales","/mentions-legales/"),("Plan du site","/plan-du-site/")]
    return f'''<section aria-label="Appeler VF Dépannage" style="background: {AMBRE}; color: {NUIT}">
<div style="{WRAP}; padding-top: clamp(48px, 6vw, 80px); padding-bottom: clamp(40px, 5vw, 64px)">
<p style="margin: 0 0 14px; {DISP}; font-weight: 500; font-size: clamp(22px, 2.4vw, 32px); letter-spacing: -0.03em">En panne dans le Val‑de‑Marne&nbsp;?</p>
<a href="tel:+33743771999" style="display: block; color: {NUIT}; text-decoration: none; {DISP}; font-weight: 500; font-size: clamp(46px, 10vw, 156px); line-height: 0.9; letter-spacing: -0.05em; white-space: nowrap">07 43 77 19 99</a>
</div>
</section>
<footer style="background: {MARNE}; color: {PAPIER}">
<div style="{WRAP}; padding-top: clamp(48px, 6vw, 72px); padding-bottom: 28px">
<div style="display: flex; flex-wrap: wrap; gap: {"36px 24px" if mobile else "40px 48px"}">
<div style="flex: 1.4 1 260px; min-width: 0">
<a href="/" style="display: inline-flex; align-items: center; gap: 12px; color: {PAPIER}; text-decoration: none">{mark(44, bg=AMBRE, fg=NUIT, beacon=None)}<span style="{DISP}; font-weight: 600; font-size: 24px; letter-spacing: -0.035em">VF Dépannage</span></a>
<address style="margin-top: 20px; font-style: normal; font-size: 15px; line-height: 1.6; color: #C9D3DF">Dépannage et remorquage automobile<br>Ablon-sur-Seine (94480), Val-de-Marne<br><a href="tel:+33743771999" style="color: {PAPIER}">07 43 77 19 99</a> · <a href="https://wa.me/33743771999" style="color: {PAPIER}">WhatsApp</a></address>
</div>
{col("Services", svc, "1 1 130px" if mobile else "1 1 170px")}
{col("Infos", info, "1 1 130px") if mobile else col("Zone", zone)}
{col("Zone", zone, "1 1 100%") if mobile else col("Infos", info)}
</div>
<div style="margin-top: 48px; padding-top: 18px; border-top: 1px solid rgba(243,240,233,0.18); display: flex; flex-wrap: wrap; gap: 10px 28px; justify-content: space-between; {MONO}; font-size: 12px; letter-spacing: 0.05em; color: #A9B4C2">
<span><span style="white-space: nowrap">© 2026 VF DÉPANNAGE</span> · <span style="white-space: nowrap">ABLON-SUR-SEINE</span> · <span style="white-space: nowrap">VAL-DE-MARNE (94)</span></span>
<span>VOITURE · UTILITAIRE · MOTO</span>
</div>
</div>
</footer>'''

BAR=f'''<nav class="s-bar" aria-label="Actions rapides" style="position: fixed; left: 12px; right: 12px; bottom: 12px; z-index: 10; display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 8px; padding: 6px; border-radius: 20px; background: rgba(243,240,233,0.88); -webkit-backdrop-filter: blur(12px); backdrop-filter: blur(12px); box-shadow: 0 12px 32px rgba(11,22,38,0.25)">
<a href="tel:+33743771999" style="display: flex; align-items: center; justify-content: center; gap: 10px; min-height: 52px; border-radius: 14px; background: {AMBRE}; color: {NUIT}; text-decoration: none; font-weight: 600; font-size: 16px">{ph(18)}Appeler</a>
<a href="https://wa.me/33743771999" style="display: flex; align-items: center; justify-content: center; gap: 10px; min-height: 52px; border-radius: 14px; background: {MARNE}; color: {PAPIER}; text-decoration: none; font-weight: 600; font-size: 16px">{chat(18)}WhatsApp</a>
</nav>'''

# dot map of the 94 (stylised), amber around the base
def dotmap(highlight=(104,96)):
    poly=[(18,46),(62,20),(120,24),(176,12),(226,36),(220,74),(178,100),(122,98),(76,112),(30,92)]
    def inside(x,y):
        c=False;n=len(poly)
        for i in range(n):
            x1,y1=poly[i];x2,y2=poly[(i+1)%n]
            if (y1>y)!=(y2>y) and x<(x2-x1)*(y-y1)/(y2-y1)+x1: c=not c
        return c
    dots=[]
    for gx in range(8,240,8):
        for gy in range(6,120,8):
            if inside(gx,gy):
                d=math.hypot(gx-highlight[0],gy-highlight[1])
                col=AMBRE if d<26 else ("#FFD27A" if d<44 else "#C3CCD7")
                dots.append(f'<circle cx="{gx}" cy="{gy}" r="1.7" fill="{col}"></circle>')
    rivers='<path d="M26 26 C 60 50, 80 70, 96 92 S 118 116, 134 120" fill="none" stroke="#8FB0CF" stroke-width="2.2" stroke-linecap="round"></path><path d="M232 30 C 200 52, 160 44, 128 58 S 100 66, 88 74" fill="none" stroke="#8FB0CF" stroke-width="2.2" stroke-linecap="round"></path>'
    pin=f'<circle cx="{highlight[0]}" cy="{highlight[1]}" r="7" fill="#fff"></circle><circle cx="{highlight[0]}" cy="{highlight[1]}" r="4.5" fill="{NUIT}"></circle>'
    return "".join(dots)+rivers+pin
