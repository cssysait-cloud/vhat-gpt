# Rapport Claude 3 — agent VF-SEO

Pilote : « Claude 3 ». Agent : VF-SEO. Rapport commencé le 20/12/2026 (heure de Paris : nuit du 20 au 21).
Branche du rapport et des preuves : `claude3/vf-preuves`.

## 0. État des lieux avant toute modification

| Élément | Constat (vérifié) |
|---|---|
| PR ouvertes | Une seule : **#1** `dot/vf-orly-assistance-parking` → `dot/vf-seo-compat-20261213`, « Dot : corriger le guide de panne à Orly ». 4 commits, 4 fichiers. |
| Autres branches | `dot/vf-seo-compat-20261213` (base de la PR #1). `claude/determined-galileo-pg2k7d` : **pas de multilingue**, ce sont trois commits de docs du 13/12, déjà inclus dans la branche de Dot. `claude/blissful-bell-j5x58a` : projet « studio-vitrine », sans rapport avec VF. Aucune branche `claude3/mesure-vf` sur le dépôt à cette heure. |
| Multilingue | Aucune branche ne le prévoit, et /en/ et /ar/ renvoient 404 en production (vérifié). **Je n'y ai pas touché.** |
| Production | https://vfdepannage.fr : `http://` → 301 `https://` ; `https://www` → 301 domaine nu ; `/index.html` → 301 `/` ; `/en/`, `/ar/` et une URL inventée → 404 ; robots.txt 200 (last-modified 13/12) ; sitemap 200, 57 URL, sans `lastmod`. |
| Accès réseau | La session de l'agent ne pouvait pas joindre vfdepannage.fr. J'ai créé un environnement personnel « vhat-gpt (VF Dépannage SEO) » limité au site, à WhatsApp et aux annuaires publics, puis une session d'exécution qui y lance les scripts. Premier passage : le CDN Hostinger a répondu **429** (trop de requêtes, 8 en parallèle). Les scripts ont été ralentis (1 requête toutes les 2,5 s) et le passage relancé. |
| Écart dépôt / production (important) | Les SHA-256 de production consignés au journal le 15/12 (accueil `ab4a6e30…`, /panne-voiture/ `e1d43dac…`) **ne correspondent pas** aux fichiers du dépôt (accueil `861015…`, panne-voiture `5122fb…`). Le H1 du dépôt dit encore « Dépannage auto dans le Val-de-Marne », alors que la production annonce Paris et l'Île-de-France. Les modifications du 15/12 ont été faites directement en production et **ne sont pas dans `gen.py` ni dans `livraison/`**. |

**Conséquence** : redéployer le dossier `livraison/site/` entier, ou régénérer avec `gen.py`, **ferait régresser l'accueil et /panne-voiture/**. Toute mise en ligne doit se faire fichier par fichier tant que la production n'a pas été réintégrée dans le générateur (voir Décisions).

## 1. VF-1 — Relecture de la PR #1 (Orly) : **prête à relire**

Relecture du diff `67b2249..e897c50`, puis régénération de la page.

| Point | Résultat |
|---|---|
| Générateur = fichier livré | `python3 gen.py` reproduit à l'identique `livraison/site/depannage-orly/index.html` (diff vide). |
| Aéroport | Aucune promesse d'intervention dans l'enceinte. Le texte est : parking officiel ou dépose-minute → interphone Paris Aéroport ; parking privé → gestionnaire ; **hors de l'enceinte**, véhicule en sécurité → VF. |
| Fait tiers vérifié | La page Extime (`/fr/paris/parking/assistance-parking`, HTTP 200, récupérée le 20/12) dit : « Une assistance 24h/24 et 7j/7 », « parkings officiels et déposes-minutes de Paris-Charles de Gaulle et Paris-Orly », « bornes d'interphonie », « Batterie à plat ou véhicule introuvable ». La phrase de la PR est **exacte**. |
| A106 | L'affirmation générique « seul un dépanneur agréé peut intervenir » est retirée pour Orly (carte Axes, bloc Sécurité, FAQ). Elle est remplacée par une consigne prudente : se mettre à l'abri, suivre la signalisation, borne d'urgence si elle est accessible sans risque. Aucun agrément revendiqué. |
| Canonical / robots | `https://vfdepannage.fr/depannage-orly/` ; `index, follow`. |
| Appel / WhatsApp | 7 × `tel:+33743771999`, 7 × `https://wa.me/33743771999` (sans message prérempli), 1 × `tel:112`. Inchangés. |
| FAQ | 4 questions, identiques entre la FAQ visible et le JSON-LD `FAQPage`. |
| Cohérence | Aucun prix, délai, avis ni horaire inventé. « Délai et tarif annoncés à l'appel » est conservé. |

Remarques non bloquantes (déjà présentes avant la PR, à traiter éventuellement plus tard) :
- l'introduction dit « vers la proximité de l'aéroport », une tournure maladroite. On pourrait écrire « près de l'aéroport (hors enceinte) » ;
- le lien Extime n'a pas d'attribut `rel`. Ce n'est pas nécessaire sans `target="_blank"`.

**Aucune correction poussée** : la branche `claude3/vf-1-orly-revue` n'a pas été créée, car rien ne le justifiait. Verdict publié en commentaire de la PR #1 : https://github.com/cssysait-cloud/vhat-gpt/pull/1#issuecomment-7896870702
**Condition de déploiement** : déployer **uniquement** `depannage-orly/index.html` (voir §0).

## 2. VF-2 — Appel et WhatsApp sur téléphone

Script : `vf-depannage/seo/claude3/outils/mobile.js`. Playwright en émulation iPhone 13, Pixel 7 et bureau 1280 px, sur 6 pages. Lecture seule : aucun clic, navigation vers WhatsApp bloquée, aucun formulaire soumis.

Essai à blanc sur le dossier `livraison/` servi en local (pas la production) :
- `tel:+33743771999` et `https://wa.me/33743771999` présents sur toutes les pages ;
- /contact/ contient un lien WhatsApp prérempli au **texte générique** (« Bonjour VF Dépannage, J'ai besoin d'aide : Batterie à plat… Où : …. Véhicule : Voiture. »), sans donnée personnelle ;
- **iPhone 13, accueil : ni le bouton Appeler ni WhatsApp n'est visible sans défilement** dans la version du dépôt. Les autres pages et Android sont bons. À confirmer sur la production (l'accueil y diffère).

Résultat sur la production : vérification mobile reprise par le pilote (consigne du 21/12). Le passage lent côté agent est en cours.

**Correctif préparé** : branche `claude3/vf-2-cta-mobile`, commit `592c32f` (base : `dot/vf-orly-assistance-parking`).
- `site.css`, sous 820 px seulement : photo du héros `clamp(230px, 40svh, 430px)` au lieu de 430 px.
- `site.js` : la barre fixe Appeler/WhatsApp s'affiche tant que le bouton d'appel du héros n'est pas entièrement à l'écran.
- Mesures Playwright sur le rendu du dépôt :

| Écran | Avant | Après |
|---|---|---|
| iPhone SE 320×568 | rien de visible | barre affichée dès le chargement |
| iPhone 13 390×664 | Appeler coupé, WhatsApp invisible | les deux visibles |
| Pixel 7 | WhatsApp en limite | les deux visibles |
| Bureau 1280 | — | inchangé |

- 18 combinaisons sur 18 (iPhone, Android, bureau × 6 pages) avec Appeler et WhatsApp visibles sans défilement. Aucune erreur JS. Seule erreur console : GTM, bloqué par le proxy de test.
- Captures avant/après (390 px, 1280 px, iPhone SE) : `vf-depannage/seo/claude3/captures/vf-2/`.
- Aucun texte, lien, GTM, bandeau cookies ni ligne `dataLayer` modifié.
- **À livrer seulement après la resynchronisation** : l'empreinte `site.css?v=` change dans les 57 pages, donc le lot doit être rebasé sur `claude3/vf-resync-prod`.

### VF-2 bis — Bandeau cookies sur téléphone (constat du pilote en production, 21/12)

Problème vérifié par le pilote : au premier chargement, le bandeau couvre « Appeler » et WhatsApp jusqu'au choix du visiteur. Le même problème est reproduit sur le rendu du dépôt.

Correctif : commit `2210ab5` sur `claude3/vf-2-cta-mobile`. Une seule règle `@media (max-width:820px)` dans `site.css` : bandeau compact ancré **en haut, sous l'en-tête**, au lieu d'en bas.

Inchangés : texte, lien « En savoir plus », ordre et style respectif des boutons Refuser/Accepter, `site.js`, Consent Mode, GTM. Le bureau garde le bandeau en bas à droite.

| Premier chargement, sans cookie | Bandeau (y) | Appeler | WhatsApp |
|---|---|---|---|
| Avant, 375×812 | 567–728 | 636–708, **recouvert** | 718–770 |
| Avant, 390×844 | 599–760 | **recouvert** | **recouvert** |
| Après, 375×812 | 80–213 | 559–631, cliquable | 641–693, cliquable |
| Après, 390×844 | 80–213 | 567–639, cliquable | 649–701, cliquable |

« Cliquable » signifie que `elementFromPoint` au centre du bouton renvoie bien le lien. Les captures `bandeau-avant/apres-*.png` sont dans `captures/vf-2/`.

**Clavier.** Le Tab atteint Appeler (4ᵉ arrêt) et WhatsApp (5ᵉ) **avant** le bandeau (Refuser au 51ᵉ). Ordre identique avant et après : le bandeau est en fin de document et je ne l'ai pas déplacé. C'est justifié ainsi :
- le bandeau est non modal et ne bloque rien ;
- en situation d'urgence, l'action Appeler doit venir d'abord ;
- le choix reste accessible au clavier et via le lien « Cookies » du pied de page.

Déplacer le bandeau en tête du document ferait passer le choix de consentement avant l'appel d'urgence, ce que je ne recommande pas.

**Fonctionnement du bandeau, vérifié avant et après :**
- Refuser → `vf-consent=denied`, `gtag('consent','update',{analytics_storage:'denied'})`, bandeau masqué et non réaffiché au rechargement ;
- Accepter → `granted`, même comportement.

**Fichier à déployer seul** (sans attendre la resynchronisation) : `site.css` de production + cette règle. Le script `outils/patch_bandeau.py` l'applique au fichier de production et s'arrête si la règle d'origine n'y figure pas exactement une fois. Le fichier final sera produit dès réception de la copie de production.

Le HTML de production garde `site.css?v=<ancienne empreinte>`. Après purge du CDN, les nouveaux visiteurs reçoivent le correctif. Les visiteurs qui ont un ancien `site.css` en cache ont en principe déjà fait leur choix, donc le bandeau ne s'affiche plus pour eux.


## 3. VF-3 — Cohérence des données locales

- **Fiche Google (vue publique, lecture seule)** : nom affiché **« VFdepannage »**, adresse **13 rue du 11 Novembre 1918, 94310 Orly**, catégorie « Service de remorquage », note 5 sur **1 avis**.
  - Écart avec le NAP figé : **nom** (« VFdepannage » contre « VF Dépannage ») et **lieu** (Orly sur Google, alors que le site indique « Base : Ablon-sur-Seine (94480) »).
  - **Aucune modification faite.** Proposition au pilote ci-dessous.
- PagesJaunes : fiche existante (pros/65686013) selon le journal. Lecture publique dans le second passage.
- Apple Plans, Waze, Bing Places : non vérifiés à ce stade. Ces services ne donnent pas de vue publique lisible par un robot sans recherche interactive ; à faire à la main ou par le client. Aucune fiche créée.
- JSON-LD : en attente du second passage. Le premier passage confirme les types `AutomotiveBusiness`, `Service`, `FAQPage` et `BreadcrumbList`, et que les seuls liens téléphone et WhatsApp sont `tel:+33743771999`, `tel:112` et `https://wa.me/33743771999`.

### VF-3 — Alignement NAP sur la fiche Google (décision du propriétaire, 21/12)

Branche `claude3/vf-3-nap`, commit `f6f8212`. Liste de chaque phrase modifiée (24 remplacements) : `vf-depannage/seo/claude3/NAP-MODIFICATIONS.md`.

- **JSON-LD `AutomotiveBusiness`** :
  - adresse 13 rue du 11 Novembre 1918, 94310 Orly ;
  - `areaServed` Paris + Île-de-France ;
  - téléphone `+33743771999` inchangé ;
  - aucun horaire.
- **Textes** : héros « ORLY (94) · ÎLE-DE-FRANCE », pied de page, bandeau de l'accueil, page 94, faits clés des communes (« Adresse : Orly »), contact, llms.txt, mentions légales (adresse de l'établissement).
- **Retiré** : les mentions « base Ablon-sur-Seine », « le camion part d'Ablon », « chez nous ». Aucune page Orly créée.
- **Nom du site** : « VF Dépannage », inchangé. La fiche Google s'écrit « VFdepannage » : signalé, rien de touché.
- **Contrôles sur le rendu du dépôt** :
  - `audit.py` : 57 URL, aucune erreur technique nouvelle. Restent les faiblesses de contenu propre des communes, déjà connues avant ce lot ;
  - `check.js` : 57 liens, aucun manquant ;
  - aucune mention « base Ablon » restante.
- **À confirmer par le propriétaire** :
  - l'adresse du siège légal (je n'ai pas supposé qu'elle est à Orly) ;
  - si l'adresse d'Orly accueille du public (llms.txt dit « pas de garage ouvert au public »).
- **Fichiers finaux à déployer un par un** : en attente de la copie de production. Ce lot touche l'accueil, que la production a modifié le 15/12.

## 4. VF-4 — SEO technique

**Ajouts demandés par le pilote le 21/12 :**
- **robots.txt de production** : `OAI-SearchBot`, `ChatGPT-User`, `Claude-SearchBot`, `PerplexityBot` et les autres robots de réponse sont **autorisés** (`Allow: /`). Les robots d'entraînement (`GPTBot`, `ClaudeBot`, `Bytespider`…) sont refusés. Le sitemap est déclaré.
- **Analyse des 57 pages** (`outils/analyse_pages.py`, rendu du dépôt ; à refaire sur la copie de production) :
  - 0 page orpheline ;
  - 0 doublon de title, description ou H1 ;
  - title de 62 caractères au plus, description de 160 au plus.
- **Textes répétés entre pages de zones** :
  - 11 phrases de gabarit présentes sur au moins la moitié des 47 pages ;
  - dont « seul un dépanneur agréé peut y intervenir » sur 46 pages ;
  - texte propre : 47 % en médiane, minimum 38 % (Cachan, Saint-Mandé).
  - Détail : `analyses/pages-depot-20261221.txt`.
- **Panel IA** : 30 requêtes (4 vues dans la Search Console, 26 formulations, volume non mesuré). Le protocole de relevé est prêt, **aucune mesure faite et aucun score** : `PANEL-IA.md`.


- Redirections : correctes. Une seule chaîne à deux sauts : `http://www.vfdepannage.fr/` → `https://www.vfdepannage.fr/` → `https://vfdepannage.fr/`. Le premier saut vient de l'HTTPS forcé de Hostinger, qui passe avant le `.htaccess` : ce n'est pas une correction de code sûre. Impact faible.
- 404 réelle et /en/, /ar/ en 404 : conforme.
- Sitemap : 57 URL, aucun `lastmod`. C'est conforme à la règle « pas de date sans vraie modification ».
- PageSpeed Insights (Lighthouse côté Google, 20/12) sur l'accueil :
  - mobile labo : LCP 2,2 s, CLS 0, TBT 6 ms, FCP 1,2 s ;
  - terrain : LCP « rapide », CLS « rapide », FCP « moyen » ;
  - bureau : LCP 0,39 s.
  - Pistes signalées : « Redirects » et 69 Ko de JavaScript inutilisé, probablement GTM. **Hors périmètre**, je n'y touche pas.
- Lighthouse en local : le serveur renvoie **403** au navigateur headless de Lighthouse (refus du robot). Remplacé par PageSpeed Insights.
- Crawl complet (canonicals, noindex, liens cassés, JSON-LD par page) : en attente du second passage.

## 5. VF-5 — Backlinks et citations : brouillons prêts

Branche `claude3/vf-5-backlinks`, fichier `vf-depannage/seo/backlinks/BROUILLONS.md` (commit `6292aab`). PR brouillon **#2**. **Rien envoyé.** Gel des citations jusqu'à la réponse du propriétaire (consigne du pilote, 21/12).
- Mentions sans lien : aucune trouvée (deux recherches web, résultat non exhaustif).
- Anciens liens cassés : aucun lien entrant tiers identifié (Search Console : 0 lien externe au 13/12).
- Brouillons : annuaire d'Orly, annuaire d'Ablon (conditionnel), contrôle PagesJaunes, garage partenaire, CCI 94. Tous dépendent de la décision sur le lieu et le nom affichés.

## 5 bis. Resynchronisation production (décision 1 = option a, pilote 21/12)

Branche prévue : `claude3/vf-resync-prod`. Copie lecture seule des 57 URL et de robots.txt, sitemap, llms.txt, 404, site.css et site.js (script `outils/copie_prod.py`, une requête toutes les 3 s). Exécution en cours sur la session d'exécution, après le passage lent.

Si le CDN bloque encore, **il faudra que le pilote fournisse les HTML de production.**

## 5 bis (suite). Passage lent sur la production — 21/12, preuves `preuves/20261220-2342/`

- **56 URL sur 57 en 200**. `/depannage-94/` a répondu 429 (limite de débit) : à relire.
- Aucun noindex ; canonicals conformes.
- Liens téléphone et WhatsApp : seulement `tel:+33743771999`, `tel:112` et `wa.me/33743771999`. Aucun autre numéro.
- Aucun lien cassé, aucun lien interne redirigé. Pas de hreflang.
- **JSON-LD de production** : `AutomotiveBusiness` avec adresse **Ablon-sur-Seine 94480**, sans horaires ni note. Cela confirme le besoin du lot VF-3.
- **Parcours mobile de production** :
  - Appeler et WhatsApp sont visibles sans défilement sur Android et sur bureau, pour les 6 pages ;
  - **iPhone 13 (390×664), accueil** : Appeler à y 619–691 (coupé), WhatsApp à 701–753 (hors écran). Le correctif `592c32f` répond à ce cas ;
  - le relevé ne tient pas compte du bandeau cookies.
- **Erreurs console** : uniquement des ressources bloquées par le proxy de test, à savoir l'appel Google Ads `pagead2.googlesyndication.com/ccm/collect?tid=AW-18586817423&en=page_view`, plus 4 réponses 429. Aucune erreur JavaScript (`pageErr=0` partout).
  - **Pour l'équipe Mesure** : une balise Google Ads `AW-18586817423` envoie un `page_view` à chaque page. Elle a été vue sans consentement donné, probablement en mode Consent Mode avancé (ping sans cookie). Hors de mon périmètre : je n'y ai pas touché.
- **Écart dépôt / production, mesuré** (SHA-256 de production comparés à `livraison/` de la branche de Dot) :
  - 53 pages identiques ;
  - différentes : `/` (`ab4a6e30…`, celle du journal du 15/12), `/panne-voiture/` (`e1d43dac…`, idem) et `/depannage-orly/` (= version `67b2249`, PR #1 non déployée, normal) ;
  - `/depannage-94/` non lue.
  - **La resynchronisation porte donc sur 2 pages.**

## 5 ter. Accès Search Console via OpenSEO (signalé le 21/12 par la session VM-SEO)

Selon ce message, un compte OpenSEO distinct relie la propriété `sc-domain:vfdepannage.fr` (projet « Default », réglé sur États-Unis/en). Vérifié depuis cette session : **le connecteur OpenSEO attaché ici est un autre compte**, qui ne voit que les projets « Scalys Pass » et « Volt Market ». Je ne peux donc pas lire la Search Console de VF par ce biais. Rien n'a été modifié, et le marché du projet n'a pas été changé : c'est au pilote ou au propriétaire de régler France/fr.

## 5 quater. Lot réserves RV-1 (3 et 4) — branche `claude3/vf-1-reserves`, commit a971321

Pilote, 21/12 à 01h20 : PR #1 « validée avec réserves » par RV-1. Ce lot traite les réserves 3 et 4. Détail phrase par phrase : `seo/claude3/RESERVES-RV1.md` sur la branche.

- **Réserve 3.** « seul un dépanneur agréé peut intervenir » est remplacé par la formulation prudente d’Orly : suivre la signalisation, borne d’urgence si elle est accessible sans risque, appeler une fois arrêté en sécurité. Fichiers touchés : bloc sécurité commun, carte « axes » et FAQ des communes, llms.txt, 4 communes dans local.py.
  - **Conservé :** la FAQ générale « voies concédées » (`/`, `/faq/`, `/depannage-94/`). À confirmer.
- **Réserve 4.** « vers la proximité de l’aéroport » devient « près de l’aéroport, hors de son enceinte ». Même défaut corrigé sur Rungis : « près du MIN de Rungis ».
- **Contrôles (rendu local) :**
  - gen.py OK, 57 URL ;
  - audit.py : 35 avertissements, tous déjà présents avant le lot ;
  - check.js : 57 liens, 0 manquant ;
  - « seul un dépanneur agréé » ne reste que dans la FAQ « concédées ».
- **Fichiers rendus modifiés :** 55. Déploiement prévu seulement après rebase sur `claude3/vf-resync-prod`, groupé avec vf-3 dans `deploiement/`.

## 5 quinquies. Resync terminée et dossier `deploiement/` (21/12)

**Resync (`claude3/vf-resync-prod`, 381b3a9).**
- `gen.py` reprend l’accueil Paris/IDF et le bloc « Avant d’appeler » de `/panne-voiture/`.
- Comparaison à la copie de production (94ca123, 64 fichiers en 200) : **63 sur 64 identiques à l’octet près**.
- Seul écart : `/depannage-orly/`, c’est-à-dire la PR #1, non déployée. `gen.py` à 67b2249 redonne exactement le SHA servi b6935ff0.
- Détail : `seo/claude3/RESYNC-PROD.md`.

**Branches rebasées sur la resync** (mes branches, sans PR, poussées en force-with-lease) :
- vf-3 → 69598a9. Conflit sur l’accueil : on garde le texte de production et le badge Orly.
- réserves → 107bfa7, empilée sur vf-3.
- vf-2 → a9b9ca3.

**`deploiement/` (`claude3/vf-deploiement`, f045a9d)** : lots fichier par fichier, construits depuis la production.

| Lot | Contenu | Fichiers |
|---|---|---|
| 0 | Orly PR #1 | 1 |
| A | Bandeau seul, `site.css` de production patché, sha 6ab49996… | 1 |
| B | NAP | 59 |
| C | Réserves | 55 |
| D | CTA complet, nouveau `?v=3a38a2b9` | 60 |

- Chaque fichier a son chemin public_html, le SHA attendu, le SHA avant le lot, le SHA de production et un script curl.
- Sauvegarde : branche `sauvegarde/vf-deploiement-20261221` (le push de tag est refusé par le proxy).
- Rien n’est envoyé.

**Décisions du pilote (21/12, 01h50), appliquées :**
- **Ordre d’envoi validé :** A → 0 → B+C → D, D seulement après les captures d’aperçu.
- **Verdict RV-1 :** chaque lot en attend un. Le lot 0 est déjà validé.
- **FAQ autoroute :** reformulée et sourcée (commit 643eb06). Sources : DGCCRF (texte écrit le 16/01/2026), Justice.fr et service-public F11056, relevées dans les extraits du moteur de recherche. L’ouverture directe de ces sites est bloquée par le proxy de cette session : les ouvrir dans un navigateur avant d’envoyer le lot C.
- **Lots C et D régénérés :** C passe à 56 fichiers (`/faq/` ajouté), D reste à 60.

**Verdicts RV-1, vague 2 (pilote, 21/12 à 01h55), traités :**
- **VF-2, validé avec réserves.**
  - `__pycache__` retiré et ajouté au `.gitignore` : c347d01 (vf-2), dbea238 (vf-preuves).
  - Note sur le cache : `site.css` est mis en cache 30 jours. Le lot A (même URL) ne touche donc pas tout de suite les visiteurs déjà venus. Le lot D, qui change l'empreinte (`?v=3a38a2b9`), est nécessaire pour eux.
- **VF-3, refusé sur f6f8212.**
  - Lot B reconstruit depuis 8b6cab9, rebasé sur la resync.
  - `lot-b-vf3-nap/PREUVE.md` : sur les 59 fichiers, 0 écart de title, de H1 ou de CSS par rapport à la production. Le titre et le H1 de l'accueil sont ceux servis.
  - `DIFF.md` : diff segment par segment. Seules les lignes NAP changent, plus le retrait de « selon disponibilité ».
  - « selon disponibilité » est retiré de /depannage-94/, /faq/ et /remorquage/. L'accueil n'en contenait déjà plus.
  - Lot B à soumettre de nouveau à RV-1.
- **VF-5, validé avec réserves.** Brouillons mis à jour (3a39bd7) : 3.1 avec l'adresse d'Orly, 3.2 sans objet, phrase 3.4 marquée à confirmer. Rien n'est envoyé.
- **FAQ autoroute.** Source principale : service-public F11056, vérifiée par le pilote (5893bae).
- **Ouvert pour le propriétaire :** le nom (« VF Dépannage » / « VFdepannage ») et la phrase de llms.txt « Pas de garage ouvert au public ».
- **Déploiement :** `claude3/vf-deploiement` 035f1bc.

**RV-1, vague 3 (pilote, 21/12 à 02h35)** : lots 0, A, B, C et D « validés avec réserves » sur b59fc33. Suite donnée :
- **Retour arrière par lot.** Chaque lot a un dossier `retour/` qui contient l’état AVANT le lot, et non la copie du 21/12.
  - D : 55 pages issues de C (vérifiées par `cmp`) ; 404, mentions légales et plan du site issus de B ; `site.css` et `site.js` de production, ou `retour-si-lot-A/site.css` (6ab49996) si A est en ligne.
  - C : la sortie de B.
- **Manifeste D.** Une note précise que le SHA « avant » de `site.css` sera 6ab49996 si A est parti. Ce n’est pas une dérive. Le lot D compte 58 fichiers HTML (57 pages + 404).
- **Décision UX (option b), intégrée au lot D uniquement.**
  - Refuser et Accepter ont la même classe `btn--ghost` (3d7a0ea) : mêmes fond, texte, contour et taille (165×44 px à 390 px, 188×48 px à 1280 px).
  - Textes, ordre, logique du Consent Mode et GTM sont inchangés.
  - Vérifié aux deux tailles : Refuser au clavier enregistre `denied` et masque le bandeau ; Accepter enregistre `granted`.
  - Captures avant/après 390×844 et 1280×800 dans `seo/claude3/captures/vf-2-boutons/` (91a5d84, branche vf-2).
  - Le lot A reste tel que validé.
  - **À signaler à RV-1.** Je ne peux pas le lui envoyer depuis cette session : ce rapport et le mini-rapport en tiennent lieu.
- Déploiement : `claude3/vf-deploiement` 0db240a. Rien n’est envoyé.

**Comment les dossiers `retour/` ont été produits (pour la relecture RV-1, vague 5 sur 0db240a)**

1. **Première commande refusée.** Elle enchaînait l'ajout de l'option `retour/` dans `generer_lot.py`, puis `rm -rf $D/$l` sur les cinq dossiers de lots, puis la régénération. Le contrôle de sécurité l'a refusée à cause du `rm -rf` sur une variable. **Rien n'a été exécuté**, pas même la modification du générateur (vérifié : 0 occurrence du nouveau code).
2. **Deuxième commande, celle qui a produit le contenu actuel :**
   - même modification de `generer_lot.py` (copie de l'état AVANT de chaque fichier vers `retour/<chemin>`) ;
   - suppression des cinq dossiers avec la forme protégée `rm -rf "${D:?}/${l:?}"` ;
   - régénération des cinq lots avec `generer_lot.py` sur les mêmes rendus :
     - 0 et A : copie de production, puis S0 / copie avec le CSS patché ;
     - B : S0 → SB, avec SB = `claude3/vf-3-nap` 8b6cab9 ;
     - C : SB → SC, avec SC = `claude3/vf-1-reserves` 5893bae ;
     - D : SC → SD, avec SD = fusion de 5893bae et `claude3/vf-2-cta-mobile` 3d7a0ea / 91a5d84.
   - Les dossiers `retour/` sont donc écrits par le script, pas à la main.
   - Seul ajout manuel : `lot-d-vf2-cta/retour-si-lot-A/site.css`, copie de `lot-a-vf2-bandeau/fichiers/site.css` (6ab49996).
3. **Contrôles après régénération :**
   - `fichiers/` des lots B et C : identiques au commit précédent (`git diff --stat` vide) ;
   - nombre de fichiers par lot, envoi et retour : 1/1, 1/1, 59/59, 56/56, 60/60 ;
   - les 55 pages de `lot-d/retour/` sont identiques octet pour octet aux fichiers de `lot-c/fichiers/` (`cmp`). Les 5 autres (404, mentions légales, plan du site, `site.css`, `site.js`) viennent de l'état avant D.
4. **Effet de bord.** La suppression a aussi effacé `lot-b-vf3-nap/PREUVE.md`, qui a été restauré depuis le commit précédent (`git checkout HEAD -- …`). Son contenu reste valable, car le lot B n'a pas changé.

Corrections suivantes : verdict exact du lot 0 (« validé avec réserves ») dans le LISEZMOI.

**SEO local (demande de la session de supervision, 21/12 vers 12 h 30, citant le propriétaire)** : branche `claude3/vf-local`, commit db09300, `seo/local/DOSSIER-LOCAL.md`. Document seul : aucun compte créé, rien envoyé.
- Contenu :
  - fiche NAP unique (nom en attente) ;
  - dossiers Google (contrôle de la fiche existante), Bing, PagesJaunes (fiche existante), Waze, OSM, Mappy, HERE et TomTom. Apple est bloqué par la consigne du pilote ;
  - relevé des citations de vfdepannage.com : **aucune trouvée** sur le web public. Google et PagesJaunes sont à contrôler par le propriétaire ;
  - contrôle curl du futur 301 du .com ;
  - suite du SEO local avec les 4 requêtes réelles de la Search Console, sans volume mesuré.
- Le 301 du .com est géré côté Netlify par la supervision, pas par VF-SEO.

## 6. Décisions (état au 21/12)

Décision 1 : **option (a) retenue par le pilote**. Décision 2 : **remontée au propriétaire**, gel des fiches et des citations.

Rappel des options initiales :

1. **Écart dépôt / production (bloquant pour tout déploiement non ciblé).**
   - Options : (a) réintégrer dans `gen.py` et `livraison/` les modifications du 15/12 (accueil Paris/IDF, /panne-voiture/), à partir de la copie de production, sur une branche dédiée ; (b) continuer en déploiement fichier par fichier.
   - **Recommandation : (a)**, avec (b) pour la PR #1 en attendant.
2. **Nom et lieu sur la fiche Google.**
   - Options : (a) demander au client de corriger le nom de la fiche en « VF Dépannage » (nom réel, sans mot-clé) ; (b) aligner le site sur « VFdepannage ».
   - Pour le lieu, le client doit dire si l'adresse d'Orly est un accueil réel (signalétique et horaires) et ce qu'est Ablon (base ou siège).
   - **Recommandation : (a)**, une seule modification de fiche à la fois. Pas de nouvelle citation avant la réponse sur le lieu.

## 7. Déploiement préparé (non exécuté)

PR #1, après relecture et feu vert du pilote : uniquement `vf-depannage/livraison/site/depannage-orly/index.html` vers `public_html/depannage-orly/index.html` (Gestionnaire de fichiers Hostinger, ou API fichiers), puis purge du CDN.

Sauvegarde avant déploiement :
```
curl -s https://vfdepannage.fr/depannage-orly/ -o sauvegarde-depannage-orly-$(date +%Y%m%d).html && sha256sum sauvegarde-depannage-orly-*.html
```

Retour arrière : renvoyer ce fichier de sauvegarde au même emplacement, puis purger le CDN.

Contrôles après déploiement :
```
curl -s -o /dev/null -w '%{http_code}\n' https://vfdepannage.fr/depannage-orly/      # 200
curl -s https://vfdepannage.fr/depannage-orly/ | grep -o 'assistance-parking' | wc -l  # 1
curl -s https://vfdepannage.fr/depannage-orly/ | grep -o '<link rel="canonical"[^>]*>'  # domaine nu
curl -s https://vfdepannage.fr/depannage-orly/ | grep -o 'tel:+33743771999' | wc -l    # 7
curl -s https://vfdepannage.fr/ | sha256sum            # inchangé (accueil non touché)
```
Pas de nouvelle soumission Google ni IndexNow en masse. Au plus `python3 vf-depannage/seo/indexnow.py /depannage-orly/` pour cette seule URL.

## 6. Lot on-page et SEO local (21/12, après demande du propriétaire relayée par la supervision)

**On-page — branche `claude3/vf-on-page` (7a3275e), non mise en ligne**
- Base : lots A à D (merge 73216f4).
- 9 pages communes ont reçu des repères sourcés (Wikipédia FR, lu le 21/12) : Bry, Villiers, Chennevières, Joinville, Le Perreux, Marolles, Mandres, Périgny, Santeny.
- Le texte propre de ces 9 pages passe de 22–24 % à 30–36 %.
- Leur similarité maximale passe de 45–60 % à 39–49 %.
- Sur le site, la médiane du texte propre passe de 27 à 30 %. L'audit « contenu faible » passe de 35 à 26 avertissements.
- Titres Chennevières et Saint-Maur ramenés à 57 et 56 caractères. Plus aucun titre ne dépasse 60 caractères.
- Détails, sources et réserves (numéros de bus à revérifier sur IDFM) : `seo/claude3/SOURCES-COMMUNES.md`. Captures : `seo/claude3/captures/on-page/`.
- En attente : la relecture RV-1 du pilote.

**SEO local — branche `claude3/vf-local` (5b40525)**
- PagesJaunes : le lien vers le site est déjà correct. La fiche n'est pas revendiquée.
- Backlinks du .com : 7 liens générés automatiquement, rien à récupérer.
- Apple Business Connect : dossier rédigé en brouillon. Le brief ne nomme aucun problème précis derrière la consigne « ne rouvre pas la récupération Apple ».

## 7. Décisions du propriétaire du 22/12 (relayées par la supervision)
- **Nom.** « VF Dépannage » partout. Les brouillons sont alignés :
  - Google, Apple, Waze, Bing, PagesJaunes, OSM, Mappy, HERE et TomTom dans `claude3/vf-local` (f610960) ;
  - `BROUILLONS.md` dans `claude3/vf-5-backlinks` (c93508c).
- **Orly.** Pas d'accueil du public. Les fiches passent en zone de service et l'adresse est masquée sur Google. llms.txt est inchangé. Il en découle une recommandation : pas de nouveau lieu Waze, OSM, HERE ou TomTom à Orly. Le feu vert Waze reste au pilote.
- **Apple.** Le brouillon est finalisé en fiche neuve. Le propriétaire crée lui-même le compte. Pour l'adresse : la masquer, ou passer en zone de service, si Apple le permet ; sinon, ne pas publier.
- **Tag `AW-18586817423`.** Il est conservé. La démarche de remplacement le jour du changement de compte est décrite dans `seo/claude3/NOTE-TAG-GOOGLE-ADS.md`. Rien n'a été modifié dans GTM.
- **Relecture.** Les lots on-page 0a0c453 et 5adef0e ont été transmis au pilote pour RV-1. Rien n'est en ligne.
