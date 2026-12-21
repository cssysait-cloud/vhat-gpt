# Relecture indépendante — pilote « Claude 3 » (agent RV-1)

Relecture faite le 21/12/2026 (00 h, heure de Paris), en lecture seule. Je n'ai rien modifié sur les branches relues, rien fusionné et rien déployé.
Captures 390 px et 1280 px : `relecture-claude3/captures/` (script `relecture-claude3/captures.js`, Playwright, mouvement réduit, GTM, Supabase et mesure bloqués).

| Lot | Verdict |
|---|---|
| 1. VF Dépannage — PR #1 `dot/vf-orly-assistance-parking` (/depannage-orly/) | **VALIDÉ AVEC RÉSERVES** |
| 2. Volt Market — `claude3/vm-seo-technique` **jusqu'à b5ed931 seulement** | **VALIDÉ AVEC RÉSERVES** — les commits suivants (64fdef5 SMM noindex, sitemap 179 → 82, et 3 commits de rapport, jusqu'à 8f9955b) **ne sont pas relus** |
| 3. Scalys Pass — `claude3/sp-1-promesses` | **VALIDÉ AVEC RÉSERVES** (une commande de retour arrière à corriger avant usage) |

---

## 1. VF Dépannage — PR #1, /depannage-orly/

Diff relu : `dot/vf-seo-compat-20261213...dot/vf-orly-assistance-parking`, 4 commits (aa1823f, 59697f8, d928a73, e897c50). Rapport de l'équipe : `vf-depannage/seo/RAPPORT-CLAUDE3.md` sur `claude3/vf-preuves`.

**Fichiers touchés** (4, tous dans `vf-depannage/`) : `livraison/site/depannage-orly/index.html`, `site/src/content.py`, `site/src/gen.py`, `seo/JOURNAL.md`. Aucun fichier d'une autre équipe n'est touché.

| Point | Résultat |
|---|---|
| **Non-régression par rapport à la production** | **OK, vérifié.** J'ai récupéré https://vfdepannage.fr/depannage-orly/ le 21/12 à 00 h 10 UTC (HTTP 200, après plusieurs 429 du CDN). SHA-256 `b6935ff0a0625da58894de0b6e2d95ce7303df26a16e11a5600083e68c3d78f5`. Ce fichier est **identique octet pour octet** au fichier de la base de la PR (`dot/vf-seo-compat-20261213`). Les modifications de production du 15/12 n'ont donc pas touché cette page. Le diff de la PR est exactement l'écart avec la production, et il ne porte que sur 4 zones : JSON-LD FAQ, carte « Axes » et carte « Conseil local », étape 03 du bloc sécurité, FAQ visible. Le fichier à déployer a pour SHA-256 `731ea76d0de0aa22efb55abd8ebfd01ae6e91beb99bae9bb37806f21899e6bec`. |
| Générateur = fichier livré | OK. `python3 gen.py` (57 pages) reproduit `livraison/site/` à l'identique (`diff -rq` vide, sur les 57 pages). |
| Exactitude : aéroport | OK. Aucune promesse d'intervention dans l'enceinte. Parking officiel ou dépose-minute → interphone de l'assistance Paris Aéroport ; parking privé → gestionnaire ; hors enceinte et véhicule en sécurité → VF. Le « 24 h/24 et 7 j/7 » de la carte est attribué à l'assistance Paris Aéroport, pas à VF : c'est exact d'après la page Extime citée par l'équipe VF. Je ne l'ai pas rouverte moi-même. |
| Exactitude : A106 | OK. L'affirmation « seul un dépanneur agréé peut intervenir » est retirée pour Orly, aux 3 endroits (carte Axes, étape 03, FAQ et son JSON-LD). Aucun agrément n'est revendiqué. Le 112 reste présent. |
| Exactitude : prix, délais, avis | OK. Aucun prix, délai, avis ni volume ajouté. « Délai et tarif annoncés à l'appel » est inchangé. |
| Numéro, Appel, WhatsApp | OK. 7 × `tel:+33743771999`, 7 × `https://wa.me/33743771999`, 1 × `tel:112`, comme avant la PR. |
| SEO | OK. Title `Dépannage auto à Orly (94310) \| VF Dépannage`, un seul H1 « Dépannage auto à Orly », canonical `https://vfdepannage.fr/depannage-orly/`, `index, follow`. JSON-LD `Service`, `BreadcrumbList` et `FAQPage` valides (JSON lisible) ; FAQ visible = FAQ JSON-LD, 4 questions. Le sitemap et robots.txt ne sont pas touchés. |
| Liens internes | OK. Tous les liens internes de la page existent dans `livraison/site/`. Un seul lien externe ajouté (extime.com, même onglet). |
| Accessibilité et mobile | OK pour le changement. Pas de débordement à 390 px, un seul `main`, focus visible (contour 3 px), aucune erreur JS. Préexistant et hors PR : liens téléphone et WhatsApp du pied de page hauts de 20 px, et bouton d'appel du héros haut de 43 px (< 44). Captures : `vf-orly-*.png`, `vf-orly-aeroport-*.png`. |
| Sécurité | OK. Aucun secret ni aucune donnée personnelle. |
| Retour arrière | Plausible. Le rapport VF (§ 7) prévoit de sauvegarder la page de production par `curl` avant l'envoi, puis de la renvoyer au même emplacement. La copie que j'ai récupérée (SHA `b6935ff0…`) est identique à `git show origin/dot/vf-seo-compat-20261213:vf-depannage/livraison/site/depannage-orly/index.html`, qui sert aussi de sauvegarde. |

**Réserves (non bloquantes) :**
1. **Déployer uniquement** `depannage-orly/index.html`, comme le prévoit le rapport VF. Ne jamais redéployer `livraison/site/` entier : l'accueil et /panne-voiture/ régresseraient.
2. Le CDN Hostinger renvoie souvent 429 aux robots. Si le `curl` de sauvegarde échoue, télécharger le fichier depuis le Gestionnaire de fichiers, ou utiliser la copie du dépôt citée plus haut. Avant l'envoi, vérifier que le SHA-256 de la production est toujours `b6935ff0…` : si ce n'est plus le cas, la page a changé entre-temps et il faut s'arrêter.
3. Incohérence restante, hors périmètre : la phrase « seul un dépanneur agréé peut intervenir » reste sur les autres pages communes concernées par l'A4, l'A6, l'A86 ou le périphérique (`content.py` l. 37, 173 et 208 ; `gen.py` l. 191 et 534 ; `home.py` l. 208 et 220 ; `local.py`). Si l'équipe la juge trop affirmative pour Orly, elle l'est aussi ailleurs : à traiter dans un lot séparé.
4. Texte préexistant : « vers la proximité de l'aéroport » (introduction) et l'étiquette « La proximité de l'aéroport ». C'est maladroit et en légère tension avec « hors de l'enceinte ». À reformuler plus tard.
5. La page parle encore du Val-de-Marne, alors que l'accueil de production annonce Paris et l'Île-de-France. Ce n'est ni faux ni nouveau, mais l'alignement est à prévoir dans la resynchronisation.

---

## 2. Volt Market — `claude3/vm-seo-technique`

Diff relu : `ed987bc..b5ed931` (5 commits). Base = `main` ed987bc. La sauvegarde `sauvegarde/claude3-seo-technique-2026-12-21` existe sur le dépôt et pointe bien sur ed987bc.

**Fichiers de code touchés** : `config/seo-build.mjs` (robots.txt, fichier partagé, déclaré dans le rapport), `public/_headers` (ajout en fin de fichier), `src/client/volt-shop.tsx`, `tests/seo-descriptions.test.ts`. Le reste est de la documentation, des preuves et des captures, sous `docs/seo/` et `ops/chantier/claude3-seo/`. Aucun fichier de la session SMM (`supabase/functions/*`, migrations, `src/client/admin*`) n'est touché.

| Point | Résultat |
|---|---|
| Build | OK. `npm ci` + `npm i --no-save sharp`, `tsc --noEmit` code 0, `npm run build:cloudflare` code 0 (260 pages, 179 indexables). `verify:hosted` : `CATALOGUE_ROUTES_OK 114 fiches, 179 URLs sitemap`, `HOSTED_BUNDLE_OK`. Node 22 ici, le dépôt demande Node 24 ou plus. |
| Tests ciblés | OK. seo-bootstrap-finish 1/1, seo-branchement 7/7, seo-comparatifs 6/6, seo-descriptions 7/7, smm-seo 1/1, legal-pages 1/1, volt-shop-browser 1/1 (après `npm run build`). |
| Suite complète (`npm test`) | 392/398. Les 6 échecs ne viennent pas du lot : 3 échouent aussi sur `main` (admin-mobile-layout, admin-orders-actions-browser, volt-admin-browser). audit-fixes-postgres demande PowerShell et Docker. Les 2 tests de budget de poids échouent parce qu'un test précédent de la suite reconstruit `dist-cloudflare` ; après un `build:cloudflare` propre, ils passent (6/6). JS principal gzip : 90 980 octets sur la branche contre 90 875 sur `main`, soit +105 octets, pour un budget de 95 000. |
| robots / noindex | **OK, cohérent.** robots.txt produit : `User-agent: * / Allow: / / Sitemap: https://voltmarket.digital/sitemap.xml`. Le piège « robots.txt bloque, donc le noindex n'est pas lu » est levé : `/account/` et `/admin/` sont explorables et portent `noindex, follow` dans le HTML prérendu, plus un `X-Robots-Tag: noindex` dans `_headers`. `/auth/*` n'a aucune page. Les 179 URL du sitemap sont indexables et canoniques sur voltmarket.digital ; aucune page privée n'est au sitemap. |
| `_headers` | OK sur le principe. La syntaxe `https://:project.pages.dev/*` et `https://:version.:project.pages.dev/*` est celle de la documentation Cloudflare Pages. 21 règles, sous la limite de 100. **L'en-tête en ligne n'est pas vérifiable avant déploiement** ; les contrôles du § 6 du rapport sont les bons. |
| /volt/ | OK. Le HTML prérendu porte `<h1>Produits Volt`, title `Produits Volt \| Volt Market`, un seul `main`, pas de débordement ni d'erreur JS à 390 et 1280 px. Captures `vm-volt-*.png` : l'API est injoignable en local, la liste affiche donc « momentanément indisponibles », ce qui est attendu. |
| Exactitude | OK. Aucun prix, volume ni résultat inventé dans le code. Les volumes de `CARTOGRAPHIE.md` viennent du JSON Ubersuggest joint ; je ne les ai pas recontrôlés en ligne. |
| Accessibilité | OK pour /volt. Préexistant : le bouton « Fermer le message » du toast mesure 40 × 40 px à 1280 px. |
| Sécurité | OK. Aucun secret ni aucune donnée personnelle dans le diff. Les captures VM-4 montrent des écrans sans session. |
| Retour arrière | Plausible : rollback du déploiement `a00293ac` depuis le tableau de bord Pages. Voir la réserve 2. |

**Réserves (non bloquantes) :**
1. `sharp` manque dans `package.json`. `npm run deploy:cloudflare` après un `npm ci` seul échoue : garder `npm i --no-save sharp` dans la procédure, ou ajouter la dépendance dans un lot séparé.
2. Le retour arrière côté code du rapport (`git revert d19f0ce`) est **incomplet** : la suppression des `Disallow` du robots.txt est dans `965678f`. Il faut écrire `git revert 965678f d19f0ce` (les commits de documentation peuvent rester). Le rollback Pages vers `a00293ac` reste la voie la plus simple.
3. `deploy:cloudflare` lance aussi `refresh:catalogue` : le déploiement publiera le catalogue du moment, pas seulement ce lot. C'est attendu, mais il faut le savoir en lisant la différence après déploiement.
4. Environ 2,2 Mo de captures PNG (16 fichiers) sont versionnées dans `ops/chantier/claude3-seo/`. Sans effet sur le site, mais elles alourdissent le dépôt.
5. Vérifier en ligne après déploiement, avec les commandes du § 6 du rapport, que l'en-tête `X-Robots-Tag` n'apparaît **pas** sur `https://voltmarket.digital/`.

---

## 3. Scalys Pass — `claude3/sp-1-promesses`

Diff relu : `f70a304..6ce7382` (4 commits). Base = `main` f70a304. La sauvegarde `sauvegarde/sp-1-2026-12-20` existe et pointe bien sur f70a304.

**Fichiers touchés** : `scripts/accueil/transform.ts`, `public/accueil/index.html` et `public/accueil/scalys-v3.js` (régénérés), `src/lib/wallet/apple-promise.ts` (nouveau), `src/components/SeoProductCopy.tsx`, `src/app/dashboard/coupons/page.tsx`, `src/app/join/[businessId]/page.tsx`, `src/app/c/[token]/page.tsx`, ainsi que des tests et des captures. Fichier réservé à « dot » : `tests/seo/seo-pages.test.ts`, une ligne de mock ajoutée. Ce point est déclaré dans le rapport, avec le risque de conflit avec la PR #5. Les pages guides et `dashboard/statistiques` réservées ne sont pas touchées.

| Point | Résultat |
|---|---|
| Build | OK. `npm ci`, `tsc --noEmit` code 0, `next build` code 0. `npm run build:accueil` régénère `public/accueil/` **à l'identique** des fichiers commités. |
| Tests | OK. `npx vitest run` : 117 fichiers, **1 539 passés**, 1 todo, 0 échec. |
| Avis Google contre récompense | OK. « Jeu avis Google », « Le client laisse son avis » et « Avis Google ★★★★★ » ont disparu de la page. Le build échoue si ces textes reviennent (contrôle dans `transform.ts`, et test dédié). Le jeu est maintenant lié à un « passage en caisse » et reste marqué « Bientôt » ; la question juridique de la loterie liée à un achat est chez le propriétaire. |
| QR | OK. Les QR des écrans d'exemple (carte client, viseur « au comptoir ») sont l'illustration non scannable `/accueil/push/qr.svg`. Le seul vrai QR (`scalys-qr-inscription.svg` → `/auth/register`) se trouve dans le bloc « Essayez sur votre téléphone », avec le texte alternatif « QR code vers l'inscription ». Voir la réserve 3 pour son libellé. |
| Apple Wallet | OK pour le lot. `isApplePromised()` = `APPLE_WALLET_VALIDE (false) && isAppleConfigured()`, utilisé dans les textes publics (guides via `SeoProductCopy`), le tableau de bord des coupons et les boutons de `/join` et `/c/[token]`. La route `/c/[token]/apple` est conservée : un pass déjà émis continue de fonctionner. |
| Tarif | OK. « Coupons · jeux et cartes cadeaux bientôt » au lieu de « Jeux, coupons, cartes cadeaux » présentés comme inclus. |
| SEO | Inchangé. Le lot ne touche ni robots, ni sitemap, ni canonical, ni métadonnées. Un seul H1 sur l'accueil. |
| Accessibilité et mobile | OK pour le changement. Accueil sans débordement ni erreur JS à 390 et 1280 px, focus visible. Préexistant : les 4 onglets d'étapes de la démo font 38 px de haut à 390 px (< 44). Captures `sp-accueil-*.png`. |
| Sécurité | OK. Aucun secret ni aucune donnée personnelle. Les noms de commerces clients sont conservés avec l'accord du propriétaire, d'après le rapport ; je ne peux pas le vérifier. |

**Réserves :**
1. **Retour arrière, option 2 du rapport : à corriger avant tout usage.** La commande `git checkout FETCH_HEAD -- scripts/accueil public/accueil src/components/SeoProductCopy.tsx src/app/dashboard/coupons/page.tsx && git rm src/lib/wallet/apple-promise.ts tests/wallet/apple-promise.test.ts` restaure 4 fichiers mais **pas** `src/app/join/[businessId]/page.tsx` ni `src/app/c/[token]/page.tsx`. Ces deux fichiers importent `@/lib/wallet/apple-promise`, que la commande supprime : **le build casserait**. Les tests `accueil`, `honest-copy` et les mocks des deux tests SEO ne seraient pas restaurés non plus. Utiliser uniquement l'option 1 (`git revert -m 1 <commit de fusion>`), ou restaurer tout le lot : `git checkout FETCH_HEAD -- scripts/accueil public/accueil src tests && git rm src/lib/wallet/apple-promise.ts tests/wallet/apple-promise.test.ts`.
2. Promesse Apple Wallet restante **hors lot** : `src/app/carte-fidelite-google-wallet/page.tsx` (l. 19-32, réservé à « dot », PR #3 et #5) appelle encore `isAppleConfigured()`. Si les variables Apple existent en production, cette page promet Apple Wallet. Le site ne sera conforme à la règle « pas d'Apple Wallet non validé » qu'après ce correctif côté « dot ».
3. Libellé du QR d'inscription : « Scannez ce QR … pour **créer votre carte** » et `aria-label="Créer ma carte sur ce téléphone"` ouvrent l'inscription **commerçant**. Ce n'est pas présenté comme une carte client, mais un client final peut le comprendre ainsi. Proposition : « créer la carte de fidélité de votre commerce » ou « créer votre compte commerçant ».
4. L'accroche « Carte de fidélité, messages, jeux et réponses aux avis Google : vous gérez tout depuis Scalys » cite deux fonctions marquées « Bientôt » ailleurs (jeux, réponses IA aux avis), sans le dire. Ajouter « bientôt » ou les retirer de l'accroche.
5. Conflit attendu avec la PR #5 sur `tests/seo/seo-pages.test.ts` : fusionner #5 d'abord, puis rebaser ce lot, comme le recommande le rapport.

---

## Commandes lancées (extraits)

- VF : `cd vf-depannage/site/src && python3 gen.py` → `57 pages · production` ; `diff -rq site/dist livraison/site` → vide ; `curl https://vfdepannage.fr/depannage-orly/` → 200, puis `sha256sum` (voir le § 1).
- VM : `npx tsc --noEmit` → 0 ; `npm run build:cloudflare` → 0 ; `npm run verify:hosted` → OK ; `npm test` → 392/398, échecs rejoués sur un worktree de `main` ; `node ops/chantier/claude3-seo/audit-build.mjs` → `problems: []`.
- SP : `npx tsc --noEmit` → 0 ; `npm run build:accueil` → aucun changement ; `npx vitest run` → 1 539 passés ; `npx next build` → 0.

## Avertissement (21/12, 01 h 15)

La branche `claude3/vm-seo-technique` a avancé après ma relecture : 4 commits, de b5ed931 à 8f9955b, dont **64fdef5** (`src/client/smm-seo.ts` : 97 pages /smm/ passent en `noindex, follow` et sortent du sitemap, qui passe de 179 à 82 URL). Mon verdict du lot 2 ne couvre que b5ed931. Ne pas déployer la tête de la branche avant une relecture de ces commits, ou déployer b5ed931.
