# Resync production → source (branche `claude3/vf-resync-prod`)

Décision 1 = option (a), pilote 21/12. Base : `origin/dot/vf-orly-assistance-parking`.
Référence production : copie en lecture seule du 21/12 (session worker), `seo/claude3/prod-20261221/` sur `claude3/vf-preuves`, commit 94ca123. 64 fichiers, tous en 200, avec MANIFEST.txt (sha256 par fichier).

## Ce qui a été réintégré

1. **Accueil `/`** : la version Paris / Île-de-France, en ligne depuis le 15/12.
   - Titre, description et og.
   - H1 « Dépannage auto à Paris et en Île-de-France » et texte d’accroche 24 h/24 et 7 j/7.
   - Repère « 24/7 interventions sur route ».
   - Titre de zone « Notre zone : tout Paris et toute l’Île-de-France. ».
   - « selon disponibilité » retiré du compteur de départements.
   - Lien « Voir les communes du Val-de-Marne ».
   - FAQ « types » : « à Paris et dans toute l’Île-de-France ».
   - JSON-LD de l’accueil : areaServed = Paris + Île-de-France. Les autres pages gardent leur JSON-LD actuel, comme en production.
2. **`/panne-voiture/`** : le bloc « Avant d’appeler — Quelles informations donner pour être dépanné ? », repris tel quel (`content.INFOS_APPEL`).

Aucun autre changement. L’adresse JSON-LD reste à Ablon, comme en production. Elle est corrigée par le lot vf-3, qui doit être rebasé sur cette branche.

## Preuve : `python3 gen.py` comparé à la production

Commande : `python3 seo/claude3/outils/compare_prod.py <copie-prod> site/dist`

```
DIFF /depannage-orly/ prod=b6935ff0a062 depot=731ea76d0de0
identiques 63 / 64
```

- **63 fichiers sur 64 sont identiques à l’octet près** : 57 pages, robots.txt, sitemap.xml, llms.txt, 404.html, favicon.svg, site.css, site.js.
- **Seul écart : `/depannage-orly/`.** C’est attendu : la production sert la version d’avant la PR #1. `gen.py` au commit 67b2249 (avant la PR #1) produit exactement le SHA de production `b6935ff0a062`. La différence vient donc uniquement de la PR #1, validée avec réserves et pas encore déployée.

## Suite

Rebaser vf-2 (bandeau), vf-3 (NAP) et les réserves RV-1 sur cette branche, puis produire `deploiement/`.
