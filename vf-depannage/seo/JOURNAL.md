# Journal SEO — une ligne par changement

Format : date · ce qui a changé · pourquoi · indicateur à surveiller · résultat constaté (à remplir 2 à 4 semaines plus tard).

| Date | Changement | Pourquoi | À surveiller | Résultat |
|---|---|---|---|---|
| 2026-12-12 | Refonte complète (57 pages statiques), GTM repris, Consent Mode v2 + bandeau cookies, robots IA, llms.txt, .htaccess (301 www et index.html, cache, 404), sections « Ce qui fait varier le prix », champ « nom » dans le formulaire WhatsApp, clé IndexNow | Remplacer le site d'une seule page (sitemap avec « / » uniquement) | Pages indexées / 57, impressions | — |
| 2026-12-12 | Premier audit (`audit.py`) : 0 erreur technique ; communes à ~22 % de contenu propre (médiane), 25 % de similarité max hors gabarit | Point de départ | Contenu propre ≥ 40 % sur les 12 communes prioritaires | — |
| 2026-12-12 | Images : AVIF + WebP en 640/960/1280, compression revue, noms de fichiers descriptifs (ex. `remorquage-voiture-plateau-1280.avif`), type AVIF déclaré dans .htaccess | Poids accueil mobile 266 → 192 Ko, desktop 660 → 439 Ko ; LCP mobile accueil (4G lente simulée) 2,6 → ~1,8 s sur le site de test | Signaux Web essentiels (Search Console), Google Images | — |
| 2026-12-12 | Section « {Commune} en détail » sur 11 communes prioritaires (Ablon, Villeneuve-le-Roi, Orly, Choisy, Vitry, Villeneuve-Saint-Georges, Créteil, Ivry, Champigny, Saint-Maur, Maisons-Alfort) : axes, ponts, quartiers, gares, parkings, consignes de sécurité. Faits tirés de Wikipédia FR uniquement (`site/src/local.py`). Thiais à faire (Wikipédia indisponible ce jour-là) | Contenu propre 22 % → 34-40 % sur ces pages | Positions « dépannage + commune » dans la Search Console ; pages indexées | — |
| 2026-12-13 | Search Console reliée via Windsor.ai (`sc-domain:vfdepannage.fr`). Point de départ, ancien site, 3 derniers mois : 3 impressions, 0 clic (« réparation porte de garage ablon-sur-seine » position 78,5 ; « dirgeant » position 3) | Mesure de référence avant bascule | Impressions et clics hebdomadaires après mise en ligne | — |
