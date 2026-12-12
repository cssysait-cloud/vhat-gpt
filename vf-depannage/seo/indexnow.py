#!/usr/bin/env python3
"""Signale les URL du site à IndexNow (Bing, Yandex, Seznam, Naver…).

À lancer APRÈS chaque mise en ligne, depuis un poste qui peut joindre api.indexnow.org :
  python3 indexnow.py                         # toutes les URL du sitemap
  python3 indexnow.py /remorquage/ /faq/      # seulement les pages modifiées (recommandé)

Google n'utilise pas IndexNow : pour Google, passer par la Search Console
(sitemap + « Inspection de l'URL » > « Demander une indexation » sur les pages clés).
"""
import json, re, sys, urllib.request

HOST = "vfdepannage.fr"
KEY = "8d4f21fbd61411946e3d9e90173db8e5"  # doit correspondre à INDEXNOW dans site/src/gen.py

if len(sys.argv) > 1:
    urls = [f"https://{HOST}{p}" for p in sys.argv[1:]]
else:
    sm = urllib.request.urlopen(f"https://{HOST}/sitemap.xml", timeout=20).read().decode()
    urls = re.findall(r"<loc>([^<]+)</loc>", sm)

body = json.dumps({"host": HOST, "key": KEY,
                   "keyLocation": f"https://{HOST}/{KEY}.txt",
                   "urlList": urls}).encode()
req = urllib.request.Request("https://api.indexnow.org/indexnow", data=body,
                             headers={"Content-Type": "application/json; charset=utf-8"})
with urllib.request.urlopen(req, timeout=20) as r:
    print(r.status, f"{len(urls)} URL envoyées")  # 200 ou 202 = reçu
