#!/usr/bin/env python3
"""VF-4 : analyse hors ligne d'un dossier de pages (copie de production ou dist/).
Orphelines, unicité title/description/H1, textes répétés entre pages de zones.
Usage : python3 -I analyse_pages.py <dossier> [sitemap.xml]"""
import collections, html, os, re, sys
root = sys.argv[1]; SITE = 'https://vfdepannage.fr'
sm = open(sys.argv[2] if len(sys.argv) > 2 else os.path.join(root, 'sitemap.xml'), encoding='utf-8').read()
paths = [l[len(SITE):] for l in re.findall(r'<loc>(.*?)</loc>', sm)]
pages = {}
for p in paths:
    f = os.path.join(root, p.lstrip('/'), 'index.html')
    if os.path.exists(f): pages[p] = open(f, encoding='utf-8').read()
missing = [p for p in paths if p not in pages]
def main_text(t):
    t = re.sub(r'<script.*?</script>|<style.*?</style>|<header.*?</header>|<footer.*?</footer>|<nav.*?</nav>', ' ', t, flags=re.S)
    t = re.sub(r'<[^>]+>', '\n', t); t = html.unescape(t)
    return [re.sub(r'\s+', ' ', x).strip() for x in t.split('\n') if len(re.sub(r'\s+', ' ', x).strip()) >= 40]
inbound = collections.Counter(); meta = {}
for p, t in pages.items():
    links = set(re.findall(r'href="(/[^"#?]*)', t)) | set(l[len(SITE):] for l in re.findall(r'href="(https://vfdepannage\.fr/[^"#?]*)', t))
    for l in links:
        if l != p: inbound[l] += 1
    g = lambda r: (re.findall(r, t, re.S) or [''])[0].strip()
    meta[p] = (g(r'<title>(.*?)</title>'), g(r'<meta name="description" content="([^"]*)"'), re.sub('<[^>]+>', '', g(r'<h1[^>]*>(.*?)</h1>')))
print(f'Pages du sitemap : {len(paths)} ; lues : {len(pages)} ; absentes de la copie : {missing}')
print('Orphelines (aucun lien interne entrant) :', [p for p in pages if inbound[p] == 0 and p != '/'] or 'aucune')
print('Pages à 1 seul lien entrant :', [p for p in pages if inbound[p] == 1])
for i, nom in enumerate(('title', 'description', 'H1')):
    c = collections.Counter(m[i] for m in meta.values())
    d = {k: v for k, v in c.items() if v > 1}
    vides = [p for p, m in meta.items() if not m[i]]
    lens = sorted(len(m[i]) for m in meta.values())
    print(f'{nom} : doublons {d or "aucun"} ; vides {vides or "aucun"} ; longueur min/médiane/max {lens[0]}/{lens[len(lens)//2]}/{lens[-1]}')
    if nom != 'H1':
        trop = [(p, len(m[i])) for p, m in meta.items() if (nom == 'title' and len(m[i]) > 62) or (nom == 'description' and len(m[i]) > 160)]
        print(f'  {nom} trop longs : {trop or "aucun"}')
zones = [p for p in pages if p.startswith('/depannage-') and p not in ('/depannage-94/', '/depannage-batterie/')]
para = collections.defaultdict(set)
for p in zones:
    for s in set(main_text(pages[p])): para[s].add(p)
rep = sorted(((len(v), s) for s, v in para.items() if len(v) >= 0.5 * len(zones)), reverse=True)
print(f'\nPages de zones : {len(zones)}. Phrases identiques (≥ 40 caractères) présentes sur au moins la moitié d’entre elles : {len(rep)}')
for n, s in rep[:25]: print(f'  {n}/{len(zones)} · {s[:140]}')
prop = []
for p in zones:
    lines = main_text(pages[p]); tot = sum(len(x) for x in lines) or 1
    own = sum(len(x) for x in lines if len(para[x]) == 1)
    prop.append((round(100 * own / tot), p))
prop.sort()
print('\nTexte propre (phrases présentes sur cette seule page) — 8 plus faibles :', prop[:8])
print('Médiane :', prop[len(prop)//2][0], '% ; max :', prop[-1])
