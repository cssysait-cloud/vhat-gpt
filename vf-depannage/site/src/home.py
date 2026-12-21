from parts import *

CARD_GLOW="box-shadow: 0 0 0 6px rgba(243,240,233,0.07), 0 30px 60px -24px rgba(0,0,0,0.55)"
PILL=f"position: absolute; top: -11px; right: 16px; z-index: 1; background: {NUIT}; color: {PAPIER}; {MONO}; font-size: 10.5px; letter-spacing: 0.06em; padding: 5px 9px; border-radius: 999px"
CHECK=f'<span aria-hidden="true" style="width: 20px; height: 20px; border-radius: 50%; background: {AMBRE}; display: inline-flex; align-items: center; justify-content: center; flex: none"><svg width="12" height="12" viewBox="0 0 24 24" fill="none" stroke="{NUIT}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12.5l4.5 4.5L19 7.5"></path></svg></span>'

def CARDS():
    return [
f'''<div style="position: relative; background: #fff; border-radius: 18px; padding: 18px; {CARD_GLOW}">
<span style="{PILL}">01 · APPEL</span>
<div style="display: flex; align-items: center; gap: 12px">{mark(42, bg=MARNE, fg=PAPIER)}
<span style="display: flex; flex-direction: column"><strong style="font-size: 15px; font-weight: 600">VF Dépannage</strong><span style="{MONO}; font-size: 12px; color: {GRIS}">07 43 77 19 99</span></span></div>
<p style="margin: 16px 0 10px; font-size: 13px; color: {GRIS}">On vous demande&nbsp;:</p>
<div style="display: flex; flex-direction: column; gap: 8px; font-size: 14px">
<span style="display: flex; align-items: center; gap: 10px">{CHECK}Votre position</span>
<span style="display: flex; align-items: center; gap: 10px">{CHECK}Votre véhicule</span>
<span style="display: flex; align-items: center; gap: 10px">{CHECK}Ce qui se passe</span>
</div>
</div>''',
f'''<div style="position: relative; background: #fff; border-radius: 18px; padding: 18px; {CARD_GLOW}">
<span style="{PILL}">02 · WHATSAPP</span>
<p style="margin: 0 0 10px; {MONO}; font-size: 11.5px; color: {GRIS}">DEMANDE PRÉPARÉE</p>
<p style="margin: 0; background: #EEF2F6; border-radius: 14px 14px 14px 4px; padding: 12px 14px; font-size: 14px; line-height: 1.45">Bonjour VF Dépannage, j’ai besoin d’une assistance automobile dans le Val-de-Marne (94).</p>
<div style="margin-top: 12px; display: flex; flex-direction: column; gap: 6px; font-size: 13px">
<div style="display: flex; justify-content: space-between; gap: 8px; padding: 8px 0; border-top: 1px solid {LIGNE}"><span style="color: {GRIS}">Besoin</span><span style="font-weight: 600">Batterie et démarrage</span></div>
<div style="display: flex; justify-content: space-between; gap: 8px; padding: 8px 0; border-top: 1px solid {LIGNE}"><span style="color: {GRIS}">Où</span><span style="font-weight: 600">Créteil</span></div>
</div>
<div style="margin-top: 8px; display: flex; justify-content: flex-end"><span style="width: 36px; height: 36px; border-radius: 50%; background: {MARNE}; color: {PAPIER}; display: flex; align-items: center; justify-content: center">{ARROW}</span></div>
</div>''',
f'''<div style="position: relative; background: #fff; border-radius: 18px; padding: 18px; {CARD_GLOW}">
<span style="{PILL}">03 · ZONE</span>
<svg viewBox="0 0 240 120" style="width: 100%; height: auto; display: block; border-radius: 10px; background: #EEF2F6">{dotmap()}</svg>
<div style="margin-top: 12px; display: flex; justify-content: space-between; align-items: baseline; gap: 8px"><strong style="font-size: 15px; font-weight: 600">Orly</strong><span style="{MONO}; font-size: 11.5px; color: {GRIS}">ADRESSE · 94</span></div>
<p style="margin: 4px 0 0; font-size: 13px; color: {GRIS}">47 communes du Val-de-Marne, toute l’Île-de-France.</p>
</div>''',
f'''<div style="position: relative; background: #fff; border-radius: 18px; padding: 10px 10px 16px; {CARD_GLOW}">
<span style="{PILL}">04 · PRISE EN CHARGE</span>
<img src="/_blob/{IMG['arrimage']}" alt="" width="1536" height="1024" style="display: block; width: 100%; height: auto; aspect-ratio: 4 / 3; object-fit: cover; object-position: 60% 50%; border-radius: 12px; background: {MARNE2}">
<p style="margin: 12px 8px 0; font-size: 14px; line-height: 1.45">Dépannage sur place, ou remorquage vers le garage convenu.</p>
</div>''',
    ]

SVC_ALT=["Pinces d’assistance au démarrage branchées sur une batterie de voiture","Pneu avant crevé sur une voiture garée, feux de détresse allumés","Conducteur en gilet jaune au téléphone à côté de sa voiture capot ouvert","Voiture treuillée sur le plateau d’une dépanneuse"]
def compact_rows():
    return "\n".join(f"""<li><a href="{u}" style="display: grid; grid-template-columns: 92px minmax(0, 1fr); gap: 14px; align-items: center; background: #fff; border-radius: 18px; padding: 8px 14px 8px 8px; color: {NUIT}; text-decoration: none">
<span style="position: relative; display: block"><img src="/_blob/{IMG[k]}" alt="{alt}" width="1536" height="1024" loading="lazy" style="display: block; width: 92px; height: 92px; object-fit: cover; border-radius: 12px; background: {BRUME}"><span style="position: absolute; left: 6px; bottom: 6px; width: 28px; height: 28px; border-radius: 8px; background: {AMBRE}; display: flex; align-items: center; justify-content: center">{icon(k, 16)}</span></span>
<div style="min-width: 0"><div style="display: flex; justify-content: space-between; align-items: center; gap: 8px"><h3 style="margin: 0; {DISP}; font-weight: 500; font-size: 21px; letter-spacing: -0.03em; line-height: 1.1">{t}</h3><span aria-hidden="true" style="flex: none; width: 26px; height: 26px; border-radius: 50%; background: {MARNE}; color: {PAPIER}; display: flex; align-items: center; justify-content: center"><svg width="13" height="13" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12h14M13 6l6 6-6 6"></path></svg></span></div>
<p style="margin: 5px 0 0; font-size: 14px; line-height: 1.4; color: {ARDOISE}; display: -webkit-box; -webkit-line-clamp: 2; -webkit-box-orient: vertical; overflow: hidden">{d}</p></div>
</a></li>""" for (k,t,u,d),alt in zip(SERVICES,SVC_ALT))

BASE_TAG=f' <span style="{MONO}; font-size: 10px; font-weight: 500; padding: 2px 5px; border-radius: 4px; background: {AMBRE}">BASE</span>'
def communes_block(mobile, chips):
    if not mobile:
        return f"""<ul aria-label="Communes du Val-de-Marne" style="flex: 1.6 1 520px; min-width: 0; margin: 0; padding: 0; list-style: none; display: flex; flex-wrap: wrap; gap: 8px; align-content: flex-start">
{chips}
</ul>"""
    li="".join(f'<li style="break-inside: avoid; border-top: 1px solid {LIGNE}"><a href="/depannage-{slug(c)}/" style="display: block; padding: 10px 0; color: {NUIT}; text-decoration: none{"; font-weight: 600" if c=="Ablon-sur-Seine" else ""}">{c}{BASE_TAG if c=="Ablon-sur-Seine" else ""}</a></li>' for c in COMMUNES)
    return f"""<div style="flex: 1 1 100%; min-width: 0">
<details style="border-radius: 16px; background: #fff; box-shadow: inset 0 0 0 1px {LIGNE}">
<summary style="list-style: none; cursor: pointer; display: flex; justify-content: space-between; align-items: center; gap: 12px; padding: 18px 20px; font-weight: 600; font-size: 16px">Voir les 47 communes<span aria-hidden="true" style="flex: none; width: 30px; height: 30px; border-radius: 50%; background: {AMBRE}; color: {NUIT}; display: flex; align-items: center; justify-content: center; font-size: 18px">+</span></summary>
<ul aria-label="Communes du Val-de-Marne" style="margin: 0; padding: 0 20px 14px; list-style: none; columns: 2; column-gap: 18px; font-size: 14.5px">{li}</ul>
</details>
</div>"""

def hero_cards(mobile):
    c=CARDS()
    if mobile:
        items=''.join(f'<div style="flex: 0 0 82%; scroll-snap-align: start; display: flex; flex-direction: column">{x}</div>' for x in c)
        return f'''<div aria-hidden="true" style="flex: 1 1 100%; min-width: 0; color: {NUIT}">
<p style="margin: 0 0 4px; display: flex; justify-content: space-between; {MONO}; font-size: 11.5px; letter-spacing: 0.08em; color: #A9B4C2"><span>COMMENT ÇA SE PASSE</span><span>4 ÉTAPES →</span></p>
<div style="display: flex; gap: 14px; overflow-x: auto; scroll-snap-type: x mandatory; scroll-padding-left: 20px; margin: 0 -20px; padding: 18px 20px 40px; scrollbar-width: none">{items}<div style="flex: 0 0 6px"></div></div>
</div>'''
    return f'''<div aria-hidden="true" style="flex: 1 1 540px; min-width: 0; display: flex; flex-wrap: wrap; gap: 20px; color: {NUIT}">
<div style="flex: 1 1 250px; min-width: 0; display: flex; flex-direction: column; gap: 20px">
{c[0]}
{c[2]}
</div>
<div style="flex: 1 1 250px; min-width: 0; display: flex; flex-direction: column; gap: 20px; padding-top: 48px">
{c[1]}
{c[3]}
</div>
</div>'''

TILE_LBL={"batterie":"Batterie à plat","pneu":"Pneu crevé","panne":"Panne mécanique","remorquage":"Remorquage"}
def hero_mobile():
    tiles="".join(f'''<li><a href="{u}" style="display: flex; flex-direction: column; justify-content: space-between; gap: 18px; min-height: 104px; box-sizing: border-box; padding: 14px; border-radius: 16px; background: rgba(243,240,233,0.07); box-shadow: inset 0 0 0 1px rgba(243,240,233,0.14); color: {PAPIER}; text-decoration: none">
<span style="display: flex; justify-content: space-between; align-items: flex-start"><span style="width: 36px; height: 36px; border-radius: 10px; background: {AMBRE}; display: flex; align-items: center; justify-content: center">{icon(k, 19)}</span><span aria-hidden="true" style="color: #A9B4C2"><svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M7 17L17 7M9 7h8v8"></path></svg></span></span>
<span style="font-weight: 600; font-size: 16px; line-height: 1.2">{TILE_LBL[k]}</span>
</a></li>''' for k,t,u,d in SERVICES)
    trust="".join(f'<li style="display: flex; flex-direction: column; gap: 4px; padding: 0 10px; border-left: 1px solid rgba(243,240,233,0.18)"><span style="{DISP}; font-weight: 500; font-size: 20px; letter-spacing: -0.03em; color: {PAPIER}">{a}</span><span style="font-size: 12.5px; line-height: 1.3; color: #A9B4C2">{b}</span></li>' for a,b in [("Tarif","annoncé avant d’intervenir"),("3","voiture, utilitaire, moto"),("47","communes du 94")])
    return f'''<section aria-labelledby="titre" style="position: relative; padding-bottom: 40px">
<div style="position: relative; height: 430px; overflow: hidden; background: {MARNE2}">
<img src="/_blob/{IMG['camion']}" alt="Dépanneuse plateau transportant une voiture dans une rue du Val-de-Marne, gyrophare allumé" width="1536" height="1024" fetchpriority="high" style="position: absolute; inset: 0; width: 100%; height: 100%; object-fit: cover; object-position: 80% 50%">
<div aria-hidden="true" style="position: absolute; inset: 0; background: linear-gradient(180deg, rgba(11,22,38,0.78) 0%, rgba(11,22,38,0.1) 26%, rgba(15,46,82,0) 46%, rgba(15,46,82,0.86) 78%, {MARNE} 100%)"></div>
</div>
<div style="position: relative; margin-top: -150px; padding: 0 20px">
<p style="margin: 0 0 16px; display: inline-flex; align-items: center; gap: 8px; padding: 7px 12px 7px 10px; border-radius: 999px; background: rgba(11,22,38,0.55); backdrop-filter: blur(8px); -webkit-backdrop-filter: blur(8px); box-shadow: inset 0 0 0 1px rgba(243,240,233,0.16); {MONO}; font-size: 11.5px; letter-spacing: 0.06em; color: {PAPIER}"><span aria-hidden="true" style="width: 8px; height: 8px; border-radius: 50%; background: {AMBRE}; box-shadow: 0 0 0 4px rgba(255,178,30,0.25)"></span>BASE ABLON-SUR-SEINE · 94</p>
<h1 id="titre" style="margin: 0; {DISP}; font-weight: 500; font-size: 43px; line-height: 0.98; letter-spacing: -0.045em; text-wrap: balance">Dépannage auto dans le <span style="color: {AMBRE}">Val‑de‑Marne</span>. On s’en occupe.</h1>
<p style="margin: 16px 0 0; font-size: 16.5px; line-height: 1.5; color: #D5DDE7">Batterie, pneu, panne ou remorquage&nbsp;: la solution, le délai et le tarif sont annoncés avant d’intervenir.</p>
<a href="tel:+33743771999" style="margin-top: 24px; display: flex; align-items: center; gap: 14px; padding: 12px 18px 12px 12px; border-radius: 18px; background: {AMBRE}; color: {NUIT}; text-decoration: none; box-shadow: 0 18px 40px -18px rgba(255,178,30,0.6)">
<span aria-hidden="true" style="flex: none; width: 48px; height: 48px; border-radius: 13px; background: {NUIT}; color: {AMBRE}; display: flex; align-items: center; justify-content: center">{ph(21)}</span>
<span style="display: flex; flex-direction: column; gap: 2px; min-width: 0"><strong style="font-size: 18px; font-weight: 700; letter-spacing: -0.01em">Appeler maintenant</strong><span style="{MONO}; font-size: 14px; letter-spacing: 0.02em">07 43 77 19 99</span></span>
<span aria-hidden="true" style="margin-left: auto; flex: none">{ARROW}</span></a>
<a href="https://wa.me/33743771999" style="margin-top: 10px; display: flex; align-items: center; justify-content: center; gap: 10px; min-height: 52px; border-radius: 14px; box-shadow: inset 0 0 0 1.5px rgba(243,240,233,0.35); color: {PAPIER}; text-decoration: none; font-weight: 600; font-size: 16px">{chat(18)}Décrire la panne sur WhatsApp</a>
<nav aria-labelledby="t-situation" style="margin-top: 34px">
<p id="t-situation" style="margin: 0 0 12px; {MONO}; font-size: 11.5px; letter-spacing: 0.08em; color: #A9B4C2">QUEL EST LE PROBLÈME&nbsp;?</p>
<ul style="margin: 0; padding: 0; list-style: none; display: grid; grid-template-columns: 1fr 1fr; gap: 10px">{tiles}</ul>
</nav>
<ul aria-label="En bref" style="margin: 30px -10px 0; padding: 0; list-style: none; display: grid; grid-template-columns: repeat(3, minmax(0, 1fr))">{trust}</ul>
</div>
</section>'''

def hero(mobile=False):
    return f'''<section aria-labelledby="titre" style="{WRAP}; padding-top: clamp(32px, 5vw, 72px); padding-bottom: clamp(56px, 7vw, 104px); display: flex; flex-wrap: wrap; gap: 56px 64px; align-items: center">
<div style="flex: 1 1 500px; min-width: 0">
{eyebrow('<span style="white-space: nowrap">DÉPANNAGE · REMORQUAGE</span> · <span style="white-space: nowrap">ABLON-SUR-SEINE (94)</span>', AMBRE, 22)}
<h1 id="titre" style="margin: 0; {DISP}; font-weight: 500; font-size: clamp(42px, 5.4vw, 78px); line-height: 0.98; letter-spacing: -0.04em; text-wrap: balance">Dépannage auto dans le <span style="color: {AMBRE}">Val‑de‑Marne</span>. On s’en occupe.</h1>
<p style="margin: 26px 0 0; max-width: 500px; font-size: clamp(17px, 1.4vw, 19px); line-height: 1.5; color: #D5DDE7">Batterie à plat, pneu crevé, panne mécanique ou remorquage&nbsp;: on fait le point avec vous, et la solution, le délai et le tarif sont annoncés avant toute intervention.</p>
{cta_buttons()}
<ul aria-label="Véhicules pris en charge" style="margin: 22px 0 0; padding: 0; list-style: none; display: flex; flex-wrap: wrap; gap: 8px; font-size: 14px; font-weight: 500">
<li style="padding: 6px 12px; border-radius: 999px; border: 1px solid rgba(243,240,233,0.3)">Voiture</li>
<li style="padding: 6px 12px; border-radius: 999px; border: 1px solid rgba(243,240,233,0.3)">Utilitaire</li>
<li style="padding: 6px 12px; border-radius: 999px; border: 1px solid rgba(243,240,233,0.3)">Moto</li>
</ul>
</div>

{hero_cards(mobile)}
</section>'''

def services(mobile=False):
    cards=compact_rows() if mobile else "\n".join(f'''<li style="display: flex"><a href="{u}" style="flex: 1 1 auto; background: #fff; border-radius: 20px; padding: 8px 8px 20px; box-sizing: border-box; display: flex; flex-direction: column; gap: 12px; color: {NUIT}; text-decoration: none">
<span style="position: relative; display: block">
<img src="/_blob/{IMG[k]}" alt="{alt}" width="1536" height="1024" loading="lazy" style="display: block; width: 100%; height: auto; aspect-ratio: 3 / 2; object-fit: cover; border-radius: 14px; background: {BRUME}">
<span style="position: absolute; left: 10px; bottom: 10px; width: 40px; height: 40px; border-radius: 11px; background: {AMBRE}; display: flex; align-items: center; justify-content: center">{icon(k)}</span>
</span>
<h3 style="margin: 0; padding: 6px 12px 0; {DISP}; font-weight: 500; font-size: 26px; letter-spacing: -0.03em; line-height: 1.05">{t}</h3>
<span style="padding: 0 12px; font-size: 15px; line-height: 1.5; color: {ARDOISE}">{d}</span>
<span style="margin: auto 12px 0; display: flex; justify-content: space-between; align-items: center; padding-top: 14px; border-top: 1px solid {LIGNE}; font-size: 14px; font-weight: 600">Les bons gestes et la prise en charge<span aria-hidden="true" style="flex: none; width: 32px; height: 32px; border-radius: 50%; background: {MARNE}; color: {PAPIER}; display: flex; align-items: center; justify-content: center">{ARROW}</span></span>
</a></li>''' for (k,t,u,d),alt in zip(SERVICES,["Pinces d’assistance au démarrage branchées sur une batterie de voiture","Pneu avant crevé sur une voiture garée, feux de détresse allumés","Conducteur en gilet jaune au téléphone à côté de sa voiture capot ouvert","Voiture treuillée sur le plateau d’une dépanneuse"]))
    return f'''<section id="services" aria-labelledby="t-services" style="{WRAP}; padding-top: clamp(72px, 9vw, 120px)">
<div style="display: flex; flex-wrap: wrap; gap: 20px 48px; justify-content: space-between; align-items: flex-end; margin-bottom: 40px">
<div>{eyebrow("NOS INTERVENTIONS")}<h2 id="t-services" style="{H2}">Dites-nous ce qui se passe.</h2></div>
<p style="margin: 0; max-width: 380px; font-size: 16px; line-height: 1.5; color: {ARDOISE}">Chaque situation a sa page&nbsp;: les bons gestes en attendant, et ce que l’on peut faire sur place.</p>
</div>
<ul style="margin: 0; padding: 0; list-style: none; display: grid; grid-template-columns: repeat(auto-fit, minmax(min(260px, 100%), 1fr)); gap: 16px">
{cards}
</ul>
</section>'''

def process():
    steps=[("01","Vous appelez ou écrivez","Par téléphone ou sur WhatsApp&nbsp;: votre position, votre véhicule, ce qui se passe."),
    ("02","On fait le point","La solution envisagée, le délai et le tarif vous sont annoncés avant d’intervenir."),
    ("03","Prise en charge","Après votre accord&nbsp;: dépannage sur place, ou remorquage vers le garage convenu.")]
    li="".join(f'''<li style="flex: 1 1 260px; min-width: 0; padding-top: 22px; border-top: 2px solid {NUIT}">
<span style="display: inline-flex; align-items: center; justify-content: center; min-width: 44px; height: 28px; padding: 0 10px; box-sizing: border-box; border-radius: 999px; background: {MARNE}; color: {AMBRE}; {MONO}; font-size: 12.5px; letter-spacing: 0.06em">{n}</span>
<h3 style="margin: 18px 0 10px; {DISP}; font-weight: 500; font-size: 28px; letter-spacing: -0.03em; line-height: 1.05">{t}</h3>
<p style="margin: 0; max-width: 360px; font-size: 16px; line-height: 1.55; color: {ARDOISE}">{d}</p>
</li>''' for n,t,d in steps)
    return f'''<section aria-labelledby="t-process" style="{WRAP}; padding-top: clamp(72px, 9vw, 120px)">
{eyebrow("COMMENT ÇA SE PASSE")}
<h2 id="t-process" style="{H2}; margin-bottom: 40px">Pas de surprise&nbsp;: tout est annoncé avant.</h2>
<ol style="margin: 0; padding: 0; list-style: none; display: flex; flex-wrap: wrap; gap: 32px 40px">{li}</ol>
</section>'''

def photo(pos, mobile=False):
    return f'''<section aria-labelledby="t-base" style="{WRAP}; margin-top: clamp(72px, 9vw, 120px)">
<div style="position: relative; border-radius: 28px; overflow: hidden; min-height: {440 if mobile else 560}px; display: flex; align-items: flex-end; background: {MARNE2}">
<img src="/_blob/{IMG['camion']}" alt="Dépanneuse plateau, gyrophares allumés, avec une voiture chargée dans une rue résidentielle du Val-de-Marne" width="1536" height="1024" loading="lazy" style="position: absolute; inset: 0; width: 100%; height: 100%; object-fit: cover; object-position: {pos}">
<div aria-hidden="true" style="position: absolute; inset: 0; background: linear-gradient(180deg, rgba(11,22,38,0) 35%, rgba(11,22,38,0.85) 100%)"></div>
<div style="position: relative; padding: clamp(28px, 4vw, 56px); color: {PAPIER}; max-width: 780px">
{eyebrow("NOTRE BASE", AMBRE)}
<h2 id="t-base" style="margin: 0; {DISP}; font-weight: 500; font-size: clamp(34px, 4.4vw, 60px); line-height: 1; letter-spacing: -0.035em">Ablon-sur-Seine, notre base. Tout le 94, notre terrain.</h2>
</div>
</div>
</section>'''

def zone(mobile=False):
    depts="".join(f'<span style="padding: 3px 7px; border-radius: 6px; background: {AMBRE}; color: {NUIT}">{d}</span>' if d=="94" else f'<span style="padding: 3px 0">{d}</span>' for d in ["75","77","78","91","92","93","94","95"])
    chips="\n".join(chip(c, c=="Ablon-sur-Seine") for c in COMMUNES)
    return f'''<section id="zone" aria-labelledby="t-zone" style="{WRAP}; padding-top: clamp(72px, 9vw, 120px); display: flex; flex-wrap: wrap; gap: 40px 72px">
<div style="flex: 1 1 360px; min-width: 0">
{eyebrow("ZONE D’INTERVENTION")}
<h2 id="t-zone" style="{H2}; margin-bottom: 20px">Dépannage dans les 47 communes du Val‑de‑Marne.</h2>
<p style="margin: 0 0 28px; font-size: 16px; line-height: 1.55; color: {ARDOISE}">Ablon-sur-Seine est notre zone principale. Nous intervenons dans tout le Val-de-Marne, et dans les huit départements d’Île-de-France selon disponibilité.</p>
<form role="search" aria-label="Vérifier ma commune" style="display: flex; flex-direction: column; gap: 8px">
<label for="commune" style="font-size: 14px; font-weight: 600">Votre commune</label>
<div style="display: flex; gap: 8px">
<input id="commune" type="text" autocomplete="address-level2" placeholder="Ex. Vitry-sur-Seine" style="flex: 1 1 auto; min-width: 0; min-height: 52px; padding: 0 16px; border-radius: 12px; border: 1.5px solid {LIGNE2}; background: #fff; font: inherit; font-size: 16px; color: {NUIT}">
<button type="button" style="min-height: 52px; padding: 0 20px; border-radius: 12px; border: 0; background: {MARNE}; color: {PAPIER}; font: inherit; font-weight: 600; font-size: 15px; cursor: pointer">Vérifier</button>
</div>
</form>
<p style="margin: 28px 0 0; {MONO}; font-size: 13px; letter-spacing: 0.04em; display: flex; flex-wrap: wrap; gap: 6px 14px; color: {GRIS}" aria-label="Départements couverts">{depts}</p>
<a href="/depannage-94/" style="display: inline-flex; align-items: center; gap: 10px; margin-top: 28px; color: {NUIT}; font-weight: 600; font-size: 15px">Toute la zone d’intervention {ARROW}</a>
</div>
{communes_block(mobile, chips)}
</section>'''

def securite():
    li=lambda n,t,last=False: f'<li style="display: grid; grid-template-columns: 40px minmax(0, 1fr); padding: 14px 0; border-top: 1px solid #22324A{"; border-bottom: 1px solid #22324A" if last else ""}"><span style="{MONO}; font-size: 13px; color: #8E9BAD; padding-top: 3px">{n}</span>{t}</li>'
    return f'''<section id="securite" aria-labelledby="t-secu" style="{WRAP}; margin-top: clamp(72px, 9vw, 120px)">
<div style="border-radius: 28px; background: {NUIT}; color: {PAPIER}; padding: clamp(32px, 5vw, 72px); display: flex; flex-wrap: wrap; gap: 40px 72px; align-items: center; justify-content: space-between">
<div style="flex: 1 1 440px; min-width: 0; max-width: 600px">
{eyebrow("AVANT D’APPELER", AMBRE)}
<h2 id="t-secu" style="{H2}; margin-bottom: 32px">Votre sécurité d’abord.</h2>
<ol style="margin: 0; padding: 0; list-style: none; font-size: 17px; line-height: 1.5">
{li("01","Allumez vos feux de détresse.")}
{li("02","Mettez-vous à l’abri, si vous pouvez le faire sans danger.")}
{li("03","Sur autoroute, suivez la signalisation et utilisez une borne d’urgence si elle est accessible sans risque.", True)}
</ol>
</div>
<a href="tel:112" style="color: {PAPIER}; text-decoration: none; display: flex; flex-direction: column; gap: 8px">
<span style="{DISP}; font-weight: 300; font-size: clamp(120px, 15vw, 220px); line-height: 0.82; letter-spacing: -0.06em; color: {AMBRE}">112</span>
<span style="font-size: 15px; color: #A9B4C2">En cas de danger immédiat.</span>
</a>
</div>
</section>'''

FAQ=[("Quels types de dépannage proposez-vous&nbsp;?","Dépannage sur place, remorquage, assistance batterie et démarrage, pneu crevé ou véhicule immobilisé. Pour les voitures, les utilitaires et les motos, dans tout le Val-de-Marne."),
("Le délai et le tarif sont-ils annoncés à l’avance&nbsp;?","Oui. Ils dépendent de votre commune et de la nature de la panne, et vous sont annoncés lors de la prise de contact, une fois la situation évaluée, avant toute intervention."),
("Intervenez-vous sur l’autoroute&nbsp;?","Non. Sur les autoroutes concédées, l’intervention est réservée aux dépanneurs agréés&nbsp;: utilisez une borne d’appel d’urgence, ou le 112 en cas de danger. Une fois sorti et en sécurité, appelez-nous."),
("Comment demander un devis&nbsp;?","Appelez le 07 43 77 19 99, ou décrivez votre situation sur WhatsApp&nbsp;: vous vérifiez le message avant de l’envoyer, puis nous revenons vers vous avec la solution, le délai et le tarif."),
("Dépannez-vous les motos et les utilitaires&nbsp;?","Oui&nbsp;: voitures, utilitaires et motos, dépannés sur place ou remorqués selon la situation.")]

def faq():
    return f'''<section id="questions" aria-labelledby="t-faq" style="{WRAP}; padding-top: clamp(72px, 9vw, 120px); padding-bottom: clamp(72px, 9vw, 120px); display: flex; flex-wrap: wrap; gap: 32px 72px">
<div style="flex: 1 1 320px">{eyebrow("QUESTIONS")}<h2 id="t-faq" style="{H2}">Ce qu’on nous demande souvent.</h2></div>
<div style="flex: 1.6 1 560px; min-width: 0; display: flex; flex-direction: column; gap: 10px">{faq_block(FAQ)}</div>
</section>'''

def page(mobile):
    body=f'''{root_open(mobile)}
{'' if mobile else TOPBAR}
<div style="{'position: relative; z-index: 2; margin-bottom: -80px' if mobile else 'background: '+MARNE}; color: {PAPIER}">
{header()}
</div>
<main>
<div style="background: {MARNE}; color: {PAPIER}">
{hero_mobile() if mobile else hero(mobile)}
</div>
{services(mobile)}
{process()}
{photo("74% 50%" if mobile else "50% 60%", mobile)}
{zone(mobile)}
{securite()}
{faq()}
</main>
{footer(mobile)}
{BAR if mobile else ""}
</div>'''
    return body
