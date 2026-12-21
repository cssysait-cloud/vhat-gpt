#!/usr/bin/env python3
"""Prépare un lot de déploiement, fichier par fichier.

Usage : generer_lot.py AVANT APRES PROD SORTIE [--titre "..."]
  AVANT  : état servi avant ce lot (dossier type public_html)
  APRES  : état voulu après ce lot (dossier type public_html)
  PROD   : copie de la production (avec MANIFEST.txt : statut sha256 url)
  SORTIE : dossier du lot ; reçoit fichiers/<chemin public_html> (à envoyer),
           retour/<chemin public_html> (état AVANT, pour annuler ce lot seul), MANIFEST.md et DIFF.md

Seuls les fichiers qui diffèrent entre AVANT et APRES sont retenus. Aucun envoi n'est fait.
"""
import hashlib, html, os, re, shutil, sys

avant, apres, prod, sortie = sys.argv[1:5]
titre = sys.argv[sys.argv.index('--titre') + 1] if '--titre' in sys.argv else os.path.basename(sortie)
SITE = 'https://vfdepannage.fr'
IGNORE = {'8d4f21fbd61411946e3d9e90173db8e5.txt'}

def sha(p):
    return hashlib.sha256(open(p, 'rb').read()).hexdigest() if os.path.isfile(p) else None

prod_sha = {}
if os.path.isfile(os.path.join(prod, 'MANIFEST.txt')):
    for l in open(os.path.join(prod, 'MANIFEST.txt'), encoding='utf-8'):
        st, h, u = l.split()[:3]
        u = u.split('?')[0].lstrip('/')
        prod_sha[(u + 'index.html') if (u == '' or u.endswith('/')) else u] = h

def url_of(rel):
    if rel == 'index.html':
        return '/'
    if rel.endswith('/index.html'):
        return '/' + rel[:-len('index.html')]
    return '/' + rel

lignes = []
for racine, _, fichiers in os.walk(apres):
    for f in fichiers:
        p = os.path.join(racine, f)
        rel = os.path.relpath(p, apres).replace(os.sep, '/')
        if rel in IGNORE:
            continue
        a, b = sha(os.path.join(avant, rel)), sha(p)
        if a == b:
            continue
        cible = os.path.join(sortie, 'fichiers', rel)
        os.makedirs(os.path.dirname(cible), exist_ok=True)
        shutil.copyfile(p, cible)
        # retour arrière de CE lot seul : l'état AVANT de chaque fichier
        if os.path.isfile(os.path.join(avant, rel)):
            r = os.path.join(sortie, 'retour', rel)
            os.makedirs(os.path.dirname(r), exist_ok=True)
            shutil.copyfile(os.path.join(avant, rel), r)
        lignes.append((rel, b, a, prod_sha.get(rel)))
lignes.sort(key=lambda x: (x[0] != 'index.html', x[0]))

with open(os.path.join(sortie, 'MANIFEST.md'), 'w', encoding='utf-8') as o:
    o.write(f'# {titre}\n\n{len(lignes)} fichier(s). Source : `fichiers/` (même arborescence que `public_html/`).\n\n')
    o.write('| # | public_html | URL | SHA-256 attendu après envoi | SHA avant ce lot | SHA production copié le 21/12 |\n|---|---|---|---|---|---|\n')
    for i, (rel, b, a, pr) in enumerate(lignes, 1):
        o.write(f'| {i} | `public_html/{rel}` | {url_of(rel)} | `{b}` | `{a or "absent"}` | `{pr or "non copié"}` |\n')
    o.write('\n## Contrôle après envoi (SHA servi = SHA attendu)\n\n```bash\n')
    o.write('ok=0; ko=0\nwhile read -r url attendu; do\n'
            '  servi=$(curl -s -H "Cache-Control: no-cache" "' + SITE + '$url" | sha256sum | cut -d" " -f1)\n'
            '  if [ "$servi" = "$attendu" ]; then ok=$((ok+1)); else ko=$((ko+1)); echo "ÉCART $url servi=$servi"; fi\n'
            '  sleep 3   # la production renvoie 429 si on va trop vite\n'
            'done <<\'LISTE\'\n')
    for rel, b, a, pr in lignes:
        o.write(f'{url_of(rel)} {b}\n')
    o.write('LISTE\necho "conformes : $ok, écarts : $ko"\n```\n')
# Diff texte, fichier par fichier : segments de texte et attributs title/description/JSON-LD
def segments(p):
    if not os.path.isfile(p):
        return []
    t = open(p, encoding='utf-8', errors='replace').read()
    meta = re.findall(r'<(?:title)>.*?</title>|<meta [^>]*(?:name="description"|property="og:[a-z]+")[^>]*>|<link rel="(?:stylesheet|preload)"[^>]*>|<script[^>]*>[^<]*</script>', t, re.S)
    t2 = re.sub(r'<script[^>]*>.*?</script>|<style[^>]*>.*?</style>', ' ', t, flags=re.S)
    txt = [html.unescape(x).strip() for x in re.split(r'<[^>]+>', t2)]
    out = []
    for x in meta + [y for y in txt if y]:
        if x not in out:
            out.append(x)
    return out

with open(os.path.join(sortie, 'DIFF.md'), 'w', encoding='utf-8') as o:
    o.write(f'# {titre} : diff fichier par fichier\n\nPour chaque fichier : segments présents avant le lot et absents après (−), segments ajoutés (+). Texte visible, balises title/description/og, liens CSS et scripts (JSON-LD compris). Avant = état servi avant ce lot.\n')
    for rel, b, a, pr in lignes:
        av, ap = segments(os.path.join(avant, rel)), segments(os.path.join(apres, rel))
        sa, sb = set(av), set(ap)
        moins = [x for x in av if x not in sb]
        plus = [x for x in ap if x not in sa]
        o.write(f'\n## {url_of(rel)}\n\n')
        if not moins and not plus:
            o.write('(aucun segment textuel modifié : différence de balisage uniquement)\n')
        for x in moins:
            o.write('- − ' + x.replace('\n', ' ')[:600] + '\n')
        for x in plus:
            o.write('- \\+ ' + x.replace('\n', ' ')[:600] + '\n')
print(f'{sortie} : {len(lignes)} fichier(s)')
