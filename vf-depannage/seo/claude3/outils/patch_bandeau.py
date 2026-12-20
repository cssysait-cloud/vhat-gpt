#!/usr/bin/env python3
"""Applique au site.css DE PRODUCTION la seule règle mobile du bandeau cookies (VF-2).
Usage : python3 -I patch_bandeau.py <site.css de production> <site.css à déployer>
S'arrête si la règle d'origine n'est pas trouvée exactement une fois (production différente du dépôt)."""
import hashlib, sys
src, dst = sys.argv[1], sys.argv[2]
s = open(src, encoding='utf-8').read()
old = "@media (max-width:820px){.cookies{left:12px;right:12px;bottom:84px;max-width:none}}"
new = ("/* Téléphone : bandeau compact ancré en haut, sous l’en-tête, pour laisser visibles et cliquables Appeler et WhatsApp avant tout choix */\n"
       "@media (max-width:820px){.cookies{left:12px;right:12px;top:calc(var(--hdr) + 4px);bottom:auto;max-width:none;padding:12px 14px;border-radius:14px;transform:translateY(-12px)}"
       ".cookies p{font-size:13px;line-height:1.4}.cookies div{margin-top:10px}.cookies .btn{min-height:44px;padding:8px 12px;font-size:14px}}")
n = s.count(old)
if n != 1: sys.exit(f'ARRÊT : règle d’origine trouvée {n} fois dans {src}')
out = s.replace(old, new)
open(dst, 'w', encoding='utf-8').write(out)
for f, t in ((src, s), (dst, out)): print(hashlib.sha256(t.encode()).hexdigest(), f)
