#!/usr/bin/env python3
"""Copie lente (lecture seule) des fichiers servis en production, pour la resynchronisation.
Usage : python3 -I copie_prod.py <dossier_sortie>. Une requête toutes les 3 s, reprise sur 429."""
import hashlib, os, re, sys, time, urllib.request, urllib.error
OUT = sys.argv[1]; BASE = 'https://vfdepannage.fr'
UA = 'Mozilla/5.0 (compatible; VF-audit/1.0)'
def get(u):
    for i in range(6):
        time.sleep(3)
        try:
            r = urllib.request.urlopen(urllib.request.Request(u, headers={'User-Agent': UA}), timeout=30)
            return r.status, r.read()
        except urllib.error.HTTPError as e:
            if e.code != 429: return e.code, e.read()
            time.sleep(20 * (i + 1))
        except Exception as e:
            time.sleep(10)
    return 0, b''
s, sm = get(BASE + '/sitemap.xml')
paths = [l[len(BASE):] for l in re.findall(r'<loc>(.*?)</loc>', sm.decode())]
extra = ['/robots.txt', '/sitemap.xml', '/llms.txt', '/404.html', '/favicon.svg']
css_js = set()
log = []
for p in paths + extra:
    s, b = get(BASE + p)
    f = os.path.join(OUT, p.lstrip('/'), 'index.html') if p.endswith('/') else os.path.join(OUT, p.lstrip('/'))
    os.makedirs(os.path.dirname(f), exist_ok=True); open(f, 'wb').write(b)
    log.append(f'{s} {hashlib.sha256(b).hexdigest()} {p}')
    if p == '/': css_js |= set(re.findall(r'(?:href|src)="(/[^"]+\.(?:css|js)(?:\?[^"]*)?)"', b.decode(errors='replace')))
for p in sorted(css_js):
    s, b = get(BASE + p); q = p.split('?')[0]
    f = os.path.join(OUT, q.lstrip('/')); os.makedirs(os.path.dirname(f), exist_ok=True); open(f, 'wb').write(b)
    log.append(f'{s} {hashlib.sha256(b).hexdigest()} {p}')
open(os.path.join(OUT, 'MANIFEST.txt'), 'w').write('\n'.join(log) + '\n')
print('\n'.join(l for l in log if not l.startswith('200 ')) or 'tout en 200', len(log))
