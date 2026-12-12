#!/usr/bin/env python3
"""Audit SEO technique de vfdepannage.fr (ou d'une copie locale).

Usage :
  python3 audit.py                                   # site en ligne
  python3 audit.py --base http://localhost:8767      # build local servi par http.server
  python3 audit.py --out rapport.md                  # écrit le rapport dans un fichier

Ce que le script contrôle, page par page (à partir du sitemap) :
  statut HTTP, <title> (longueur, doublons), meta description, canonical,
  meta robots, nombre de <h1>, JSON-LD valide, images sans alt,
  liens internes cassés, pages orphelines (absentes du maillage interne),
  nombre de mots, et similarité entre pages communes (risque « city-gate »).
Il n'utilise que la bibliothèque standard Python.
"""
import argparse, json, re, sys, urllib.request, urllib.error
from html.parser import HTMLParser
from urllib.parse import urljoin, urlparse

PROD = "https://vfdepannage.fr"
UA = "Mozilla/5.0 (compatible; vf-seo-audit/1.0)"


def fetch(url):
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    try:
        with urllib.request.urlopen(req, timeout=20) as r:
            return r.status, r.read().decode("utf-8", "replace"), dict(r.headers)
    except urllib.error.HTTPError as e:
        return e.code, "", dict(e.headers or {})
    except Exception as e:  # réseau
        return 0, str(e), {}


class Page(HTMLParser):
    def __init__(self):
        super().__init__()
        self.title, self.meta, self.links, self.h1 = "", {}, [], 0
        self.canonical, self.jsonld, self.img_noalt, self.text = None, [], 0, []
        self._in = None
        self._skip = 0

    def handle_starttag(self, tag, a):
        a = dict(a)
        if tag == "title":
            self._in = "title"
        elif tag == "meta" and a.get("name"):
            self.meta[a["name"].lower()] = a.get("content", "")
        elif tag == "link" and a.get("rel") == "canonical":
            self.canonical = a.get("href")
        elif tag == "a" and a.get("href"):
            self.links.append(a["href"])
        elif tag == "h1":
            self.h1 += 1
        elif tag == "img" and not a.get("alt") and a.get("aria-hidden") != "true":
            self.img_noalt += 1
        elif tag == "script" and a.get("type") == "application/ld+json":
            self._in = "ld"
            self.jsonld.append("")
        if tag in ("script", "style", "svg", "noscript"):
            self._skip += 1

    def handle_endtag(self, tag):
        if tag in ("title", "script"):
            self._in = None
        if tag in ("script", "style", "svg", "noscript"):
            self._skip = max(0, self._skip - 1)

    def handle_data(self, d):
        if self._in == "title":
            self.title += d
        elif self._in == "ld":
            self.jsonld[-1] += d
        elif not self._skip:
            self.text.append(d)


def shingles(words, n=5):
    return {" ".join(words[i:i + n]) for i in range(max(0, len(words) - n + 1))}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--base", default=PROD)
    ap.add_argument("--out")
    ap.add_argument("--communes", action="store_true", help="liste la part de contenu propre de chaque commune")
    ap.add_argument("--sim", type=float, default=0.55,
                    help="seuil de similarité (Jaccard sur 5-grammes) entre pages communes")
    args = ap.parse_args()
    base = args.base.rstrip("/")

    out, issues = [], []
    st, sm, _ = fetch(base + "/sitemap.xml")
    if st != 200:
        sys.exit(f"sitemap.xml inaccessible ({st})")
    urls = [u.replace(PROD, base) for u in re.findall(r"<loc>([^<]+)</loc>", sm)]
    st, rb, _ = fetch(base + "/robots.txt")
    if "Disallow: /\n" in rb.replace("\r", "") and "User-agent: *" in rb.split("Disallow: /")[0][-40:]:
        issues.append("robots.txt bloque tout le site (Disallow: /)")

    pages, titles, descs, linked = {}, {}, {}, set()
    for u in urls:
        st, html, hd = fetch(u)
        p = Page()
        p.feed(html)
        path = urlparse(u).path
        pages[path] = p
        words = re.findall(r"[a-zà-ÿœ'’-]+", " ".join(p.text).lower())
        p.words = words
        t = re.sub(r"\s+", " ", p.title).strip()
        d = p.meta.get("description", "")
        titles.setdefault(t, []).append(path)
        descs.setdefault(d, []).append(path)
        prob = []
        if st != 200: prob.append(f"HTTP {st}")
        if not 25 <= len(t) <= 65: prob.append(f"title {len(t)} car.")
        if not 70 <= len(d) <= 160: prob.append(f"description {len(d)} car.")
        if p.h1 != 1: prob.append(f"{p.h1} h1")
        canon = (p.canonical or "").replace(PROD, base)
        if canon != u: prob.append(f"canonical ≠ URL ({p.canonical})")
        rob = p.meta.get("robots", "") + " " + hd.get("X-Robots-Tag", "")
        if "noindex" in rob: prob.append("NOINDEX")
        for blk in p.jsonld:
            try:
                json.loads(blk)
            except Exception:
                prob.append("JSON-LD invalide")
        if p.img_noalt: prob.append(f"{p.img_noalt} img sans alt")
        if len(words) < 250: prob.append(f"contenu court ({len(words)} mots)")
        for h in p.links:
            full = urljoin(u, h)
            if full.startswith(base):
                linked.add(urlparse(full).path)
        if prob:
            issues.append(f"`{path}` : " + ", ".join(prob))

    # liens internes cassés
    known = set(pages)
    broken = sorted({l for l in linked if l.endswith("/") and l not in known
                     and fetch(base + l)[0] != 200})
    for l in broken:
        issues.append(f"lien interne cassé : `{l}`")
    for path in known - linked - {"/"}:
        issues.append(f"page orpheline (aucun lien interne) : `{path}`")
    for t, ps in titles.items():
        if len(ps) > 1: issues.append(f"title en double « {t} » : {', '.join(ps)}")
    for d, ps in descs.items():
        if len(ps) > 1: issues.append(f"description en double : {', '.join(ps)}")

    # pages communes : part de contenu propre (hors gabarit commun)
    # Un 5-gramme présent sur plus de 40 % des pages communes = gabarit (menu, pied, blocs partagés).
    city = {k: shingles(v.words) for k, v in pages.items()
            if re.match(r"^/depannage-[a-z-]+/$", k) and k not in ("/depannage-94/", "/depannage-batterie/")}
    freq = {}
    for s in city.values():
        for g in s:
            freq[g] = freq.get(g, 0) + 1
    tpl = {g for g, n in freq.items() if n > 0.4 * max(1, len(city))}
    own = {}
    for k, s in city.items():
        rest = s - tpl
        uniq = {g for g in rest if freq[g] <= 2}
        own[k] = (len(uniq) / max(1, len(s)), len(uniq))
    sims = []
    keys = sorted(city)
    for i, a in enumerate(keys):
        for b in keys[i + 1:]:
            A, B = city[a] - tpl, city[b] - tpl
            if A and B:
                sims.append((len(A & B) / len(A | B), a, b))
    sims.sort(reverse=True)
    for s, a, b in sims:
        if s >= args.sim:
            issues.append(f"pages communes trop proches hors gabarit ({s:.0%}) : `{a}` / `{b}`")
    for k, (ratio, n) in sorted(own.items(), key=lambda x: x[1][0]):
        if ratio < 0.25:
            issues.append(f"contenu propre faible sur `{k}` : {ratio:.0%} ({n} 5-grammes uniques)")

    avg = sum(len(p.words) for p in pages.values()) // max(1, len(pages))
    out.append(f"# Audit SEO — {base}\n")
    out.append(f"- Pages dans le sitemap : **{len(urls)}**")
    out.append(f"- Mots par page (moyenne) : **{avg}**")
    if own:
        r = sorted(v[0] for v in own.values())
        out.append(f"- Pages communes : {len(own)} · gabarit commun {len(tpl)} 5-grammes · "
                   f"contenu propre min **{r[0]:.0%}**, médiane **{r[len(r)//2]:.0%}**")
    if sims:
        out.append(f"- Similarité max hors gabarit entre 2 communes : **{sims[0][0]:.0%}** "
                   f"(`{sims[0][1]}` / `{sims[0][2]}`)")
    out.append(f"- Problèmes : **{len(issues)}**\n")
    out += [f"- {x}" for x in issues] or ["Aucun problème détecté."]
    if args.communes:
        out.append("\n## Contenu propre par commune\n")
        out += [f"- `{k}` : {r:.0%}" for k, (r, n) in sorted(own.items(), key=lambda x: -x[1][0])]
    rep = "\n".join(out) + "\n"
    if args.out:
        open(args.out, "w").write(rep)
    print(rep)
    sys.exit(1 if issues else 0)


if __name__ == "__main__":
    main()
