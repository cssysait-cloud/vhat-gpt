#!/usr/bin/env python3
"""VF-3/VF-4 : contrôle lecture seule de la production (sitemap, codes, canonical, robots,
JSON-LD, NAP, liens internes/sortants, redirections). Usage : python3 -I crawl.py <dossier_sortie>"""
import hashlib, html, json, re, sys, urllib.request, urllib.error, urllib.parse
from concurrent.futures import ThreadPoolExecutor
OUT = sys.argv[1] if len(sys.argv) > 1 else 'out'
import os; os.makedirs(OUT, exist_ok=True)
BASE = os.environ.get('BASE', 'https://vfdepannage.fr')
UA = 'Mozilla/5.0 (compatible; VF-audit/1.0)'

class NoRedir(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *a, **k): return None
opener = urllib.request.build_opener(NoRedir)

import time
DELAY=float(os.environ.get('DELAY','2.5'))
def get(url, method='GET', follow=False):
    for i in range(5):
        time.sleep(DELAY)
        r = _get(url, method, follow)
        if r[0] != 429: return r
        time.sleep(15 * (i + 1))
    return r

def _get(url, method='GET', follow=False):
    req = urllib.request.Request(url, method=method, headers={'User-Agent': UA})
    try:
        r = (urllib.request.urlopen if follow else opener.open)(req, timeout=20)
        return r.status, dict(r.headers), r.read() if method == 'GET' else b''
    except urllib.error.HTTPError as e:
        return e.code, dict(e.headers), e.read() if method == 'GET' else b''
    except Exception as e:
        return 0, {}, str(e).encode()

res = {}
# Hôtes et redirections
for u in ['http://vfdepannage.fr/', 'https://www.vfdepannage.fr/', 'http://www.vfdepannage.fr/', BASE + '/index.html',
          BASE + '/en/', BASE + '/ar/', BASE + '/nexiste-pas-claude3/', BASE + '/robots.txt', BASE + '/sitemap.xml', BASE + '/llms.txt',
          BASE + '/depannage-orly', BASE + '/remorquage']:
    s, h, b = get(u)
    res.setdefault('hosts', {})[u] = {'status': s, 'location': h.get('Location') or h.get('location'),
        'last-modified': h.get('Last-Modified'), 'x-robots': h.get('X-Robots-Tag'), 'server': h.get('Server'), 'len': len(b)}
s, h, robots = get(BASE + '/robots.txt'); res['robots'] = robots.decode(errors='replace')
s, h, sm = get(BASE + '/sitemap.xml')
locs = re.findall(r'<loc>(.*?)</loc>', sm.decode())
res['sitemap_count'] = len(locs)
lastmods = re.findall(r'<lastmod>(.*?)</lastmod>', sm.decode()); res['sitemap_lastmods'] = sorted(set(lastmods))

PHONE_RE = re.compile(r'(?:\+33\s?7|07)[\s.\u00a0\u202f-]?43[\s.\u00a0\u202f-]?77[\s.\u00a0\u202f-]?19[\s.\u00a0\u202f-]?99')
OTHER_PHONE = re.compile(r'(?<!\d)0[1-9](?:[\s.\u00a0\u202f]?\d{2}){4}(?!\d)')

def page(u):
    s, h, b = get(u)
    t = b.decode(errors='replace')
    d = {'url': u, 'status': s, 'sha256': hashlib.sha256(b).hexdigest(), 'last-modified': h.get('Last-Modified')}
    d['canonical'] = (re.findall(r'<link rel="canonical" href="([^"]+)"', t) or [None])[0]
    d['robots_meta'] = re.findall(r'<meta name="robots" content="([^"]+)"', t)
    d['title'] = (re.findall(r'<title>(.*?)</title>', t, re.S) or [''])[0]
    d['h1'] = [re.sub('<[^>]+>', '', x).strip() for x in re.findall(r'<h1[^>]*>(.*?)</h1>', t, re.S)]
    d['desc'] = (re.findall(r'<meta name="description" content="([^"]*)"', t) or [''])[0]
    d['hreflang'] = re.findall(r'<link rel="alternate" hreflang="([^"]+)" href="([^"]+)"', t)
    d['lang'] = (re.findall(r'<html[^>]*lang="([^"]+)"', t) or [''])[0]
    d['tel'] = sorted(set(re.findall(r'href="(tel:[^"]+)"', t)))
    d['wa'] = sorted(set(re.findall(r'href="(https://(?:wa\.me|api\.whatsapp\.com)[^"]*)"', t)))
    text = html.unescape(re.sub(r'<script.*?</script>|<style.*?</style>', ' ', t, flags=re.S))
    d['phones_ok'] = len(PHONE_RE.findall(text))
    d['phones_other'] = sorted(set(p for p in OTHER_PHONE.findall(text) if not PHONE_RE.fullmatch(p)))
    d['name_hits'] = len(re.findall(r'VF D[ée]pannage', text))
    d['horaires_mentions'] = sorted(set(m.strip() for m in re.findall(r'[^.<>]{0,50}(?:horaires?|ouvert|accueil)[^.<>]{0,60}', text, re.I)))[:8]
    ld = []
    for blk in re.findall(r'<script type="application/ld\+json">(.*?)</script>', t, re.S):
        try:
            j = json.loads(blk)
            for g in j.get('@graph', [j]) if isinstance(j, dict) else j:
                ld.append({k: g.get(k) for k in ('@type', '@id', 'name', 'telephone', 'address', 'openingHours', 'openingHoursSpecification',
                                                  'url', 'sameAs', 'priceRange', 'aggregateRating', 'review') if k in g}
                          | {'areaServed_n': len(g['areaServed']) if isinstance(g.get('areaServed'), list) else (1 if g.get('areaServed') else 0),
                             'areaServed_names': [a.get('name') for a in (g.get('areaServed') if isinstance(g.get('areaServed'), list) else [g.get('areaServed')]) if isinstance(a, dict)][:6]})
        except Exception as e:
            ld.append({'error': str(e)})
    d['jsonld'] = ld
    links = set(urllib.parse.urljoin(u, x) for x in re.findall(r'(?:href|src)="([^"#]+)"', t))
    d['links'] = sorted(l for l in links if l.startswith('http'))
    return d

with ThreadPoolExecutor(1) as ex:
    pages = list(ex.map(page, locs))
res['pages'] = pages

# Liens (internes et sortants) : statut
all_links = sorted(set(l for p in pages for l in p['links']) - set(locs))
def chk(l):
    if l.startswith(BASE):
        s, h, _ = get(l, 'HEAD'); return l, s, h.get('Location')
    s, h, _ = get(l, 'HEAD', follow=True)
    if s in (0, 403, 405): s2, h2, _ = get(l, 'GET', follow=True); return l, s2, f'HEAD={s}'
    return l, s, None
with ThreadPoolExecutor(1) as ex:
    res['links'] = [dict(zip(('url', 'status', 'note'), x)) for x in ex.map(chk, all_links)]

json.dump(res, open(f'{OUT}/crawl.json', 'w'), ensure_ascii=False, indent=1)
# Résumé lisible
print('sitemap URL:', len(locs), '| lastmod:', res['sitemap_lastmods'])
for u, v in res['hosts'].items(): print('HOST', u, v['status'], v['location'] or '', v['last-modified'] or '')
bad = [p for p in pages if p['status'] != 200 or p['canonical'] != p['url'] or any('noindex' in r for r in p['robots_meta'])]
print('pages non conformes (statut/canonical/noindex):', [(p['url'], p['status'], p['canonical'], p['robots_meta']) for p in bad])
print('tel distincts:', sorted(set(x for p in pages for x in p['tel'])))
print('wa distincts:', sorted(set(x for p in pages for x in p['wa'])))
print('pages sans numéro visible:', [p['url'] for p in pages if p['phones_ok'] == 0])
print('autres numéros:', {p['url']: p['phones_other'] for p in pages if p['phones_other']})
print('hreflang:', sorted(set(str(p['hreflang']) for p in pages)))
print('types JSON-LD:', sorted(set(str(j.get('@type')) for p in pages for j in p['jsonld'])))
print('JSON-LD avec adresse/horaires/note:', sorted(set((j.get('@type').__str__(), json.dumps(j.get('address'), ensure_ascii=False), str(j.get('openingHours') or j.get('openingHoursSpecification')), str(j.get('aggregateRating'))) for p in pages for j in p['jsonld'] if j.get('address') or j.get('openingHours') or j.get('openingHoursSpecification') or j.get('aggregateRating'))))
print('liens en erreur:', [(l['url'], l['status'], l['note']) for l in res['links'] if not (200 <= (l['status'] or 0) < 400)])
print('liens internes redirigés:', [(l['url'], l['status'], l['note']) for l in res['links'] if l['url'].startswith(BASE) and 300 <= (l['status'] or 0) < 400])
open(f'{OUT}/sha256.txt', 'w').write(''.join(f"{p['sha256']}  {p['url']}\n" for p in pages))
