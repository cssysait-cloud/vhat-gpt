# Playbook SEO — VF Dépannage (vfdepannage.fr)

> **État vérifié après bascule, 13 décembre 2026.** La fiche Google de VF Dépannage existe et est validée : la conserver, ne pas créer de doublon. Le nouveau site est en ligne ; le sitemap a été envoyé à Google et dix demandes individuelles sont acceptées. IndexNow a retourné 202, pas une confirmation d’indexation. L’export Hostinger et deux résolveurs ne contenaient pas les deux TXT Google annoncés avant la bascule ; aucun TXT n’a été changé. Search Console reste accessible. Pour l’exécution, priorité à la [checklist post-lancement](CHECKLIST-POST-LANCEMENT.md) et au [journal](JOURNAL.md).

Ce document est la référence de l'agent `seo-vf-depannage`. Il résume comment Google classe réellement un dépanneur local en 2026, et ce qu'on fait (ou pas) pour monter dans les résultats.

Sources :
- Vidéos YouTube, Shorts, Reels et TikTok de praticiens du SEO local, analysées avec vidIQ en décembre 2026 (fiches Google, « Core 30 », mise à jour d'août 2025, indexation, AI Overviews).
- Dépôts GitHub d'outils SEO pour agents : AgriciDaniel/claude-seo, coreyhaines31/marketingskills, zubair-trabzada/geo-seo-claude, Illyism/seo-skills.
- La documentation publique de Google (Search Central et aide Search Console).

---

## 1. Comment Google traite le site, étape par étape

**Découverte → exploration (crawl) → rendu → indexation → classement.** Une page qui bloque à une étape n'apparaît jamais, quelle que soit sa qualité.

| Étape | Ce qui la déclenche ou la bloque | État sur vfdepannage.fr |
|---|---|---|
| Découverte | sitemap.xml soumis, liens internes, liens externes | sitemap de 57 URL ; maillage complet (0 page orpheline selon `audit.py`) |
| Exploration | robots.txt, code HTTP 200, vitesse du serveur | robots ouvert, 200 partout, cache CDN Hostinger |
| Rendu | HTML lisible sans JavaScript | HTML statique : tout le texte est dans le HTML |
| Indexation | pas de `noindex`, canonical correct, contenu utile et **non dupliqué** | canonicals justes. **Risque : pages communes à ~22 % de contenu propre** |
| Classement | pertinence, distance, notoriété (local) ; qualité, liens, comportement (organique) | dépend surtout de la fiche Google, des avis et des liens locaux |

**Ce qui attire Googlebot plus souvent :**
- Contenu réellement mis à jour, avec une date `lastmod` honnête dans le sitemap. Ne jamais changer la date sans changer la page.
- Des liens depuis des sites déjà explorés souvent (presse locale, annuaires de la ville, partenaires).
- Un serveur rapide et sans erreurs 5xx.
- Pour un site de 57 pages, le « budget de crawl » ne compte pas : le frein est la qualité perçue, pas la quantité.

**« Explorée, actuellement non indexée »** dans la Search Console veut presque toujours dire que Google juge la page trop proche d'une autre ou trop mince. Le remède : du contenu propre et des liens. Redemander l'indexation n'y change rien.

## 2. Google Search Console : mode d'emploi

La propriété **Domaine** `vfdepannage.fr` est accessible avec le compte Google VF. Ne jamais modifier les enregistrements de validation ni déduire leur présence du seul accès à la propriété. La balise `<meta name="google-site-verification">` de l’ancien site est reprise dans la livraison.

**Soumissions effectuées le jour de la mise en ligne ; ne pas relancer à l’identique :**
1. Sitemaps : soumettre `https://vfdepannage.fr/sitemap.xml`.
2. Inspection de l'URL : demander l'indexation de 10 pages au maximum (le quota est d'environ 10 par jour). Ordre :
   - `/` ;
   - `/remorquage/`, `/depannage-batterie/`, `/pneu-creve/`, `/panne-voiture/` ;
   - `/depannage-94/` ;
   - les 4 communes prioritaires (section 6).
3. Vérifier la lecture et les pages réellement indexées avant de décider si des demandes supplémentaires seraient utiles.

**Chaque semaine :**
- **Performances → Requêtes.** Repérer les requêtes en **position 5 à 20 avec des impressions** : ce sont les gains les plus rapides. Il faut alors renforcer la page qui se positionne (titre, H2, paragraphe qui répond, liens internes vers elle).
- **Performances → Pages.** Une page avec beaucoup d'impressions et un CTR faible a besoin d'un meilleur `<title>` et d'une meilleure meta description.
- **Indexation → Pages.** Surveiller « Explorée, non indexée », « Détectée, non indexée », « Doublon sans canonical ».
- **Signaux Web essentiels** : rester au vert.
- **Actions manuelles et Sécurité** : doivent rester vides.

**Délais réalistes :**
- Indexation : de quelques jours à 3 semaines.
- Premières positions stables : 2 à 3 mois.
- Pack local (la carte) : dépend surtout de la fiche Google, pas du site.

## 3. Le pack local (la carte Google) : le levier n°1

Pour « dépannage voiture Créteil », Google affiche d'abord 3 fiches sur une carte, avant les résultats web. Trois facteurs comptent : **pertinence, distance et notoriété**.

**La fiche Google Business Profile (déjà validée : à optimiser sans doublon)**
- **Catégorie principale** identique à celle des concurrents qui sont dans le top 3. Vérifier avec les extensions GMB Everywhere ou GMB Spy. Probablement « Service de dépannage automobile » ; « Service de remorquage » en secondaire.
- **Établissement hybride ou de zone** selon l’accueil réel et la signalétique. Confirmer le rôle d’Ablon et d’Orly, puis conserver uniquement les zones réellement couvertes. Ne pas traiter les horaires d’intervention comme horaires d’accueil.
- **Nom** = le nom réel de l'entreprise, sans mots-clés ajoutés (risque de suspension).
- **Services** : prendre ceux que Google propose, puis créer des « produits » qui portent les mêmes noms (batterie, pneu crevé, panne, remorquage).
- **Horaires 24h/24** seulement si quelqu'un décroche vraiment la nuit. Un appel sans réponse se paie en avis négatifs.
- **Description** : commence par « VF Dépannage » et place les mots-clés dans des phrases naturelles.
- **Photos réelles** (camion, interventions, plateau) avec des noms de fichiers parlants, par exemple `remorquage-voiture-creteil.jpg`. Pas de banque d'images.
- **Site web** : `https://vfdepannage.fr/`. Le numéro doit être **exactement** le même que sur le site : 07 43 77 19 99.
- **Une modification à la fois**, puis 1 à 2 semaines d'attente avant la suivante, pour savoir ce qui a fonctionné.

**Les avis**
- La qualité, les mots-clés (« remorquage », la ville), les photos et la **régularité** comptent plus que le nombre total.
- Demander un avis à chaque intervention, par un lien court envoyé par SMS ou WhatsApp.
- Répondre à **tous** les avis en citant le service et la ville quand c'est naturel.
- Jamais de faux avis ni d'avis achetés : c'est interdit et Google les supprime en masse.

## 4. La confiance (E-E-A-T) et la cohérence NAP

Google, comme les assistants IA, recoupe les informations d'une source à l'autre. Plus elles concordent, plus le site est jugé fiable.
- **NAP identique partout** (Nom, Adresse ou zone, Téléphone) : site, fiche Google, Bing Places, Apple Business Connect, PagesJaunes, Waze, Facebook, annuaires.
- **« Super citations »** à créer : Bing Places, Apple Business Connect (Plans), Waze, PagesJaunes, Mappy, annuaire de la CCI du Val-de-Marne, sites des mairies quand ils listent les artisans.
- **Liens locaux** : partenariats avec des garages, un club sportif sponsorisé, la presse locale (Le Parisien 94, journaux municipaux), les fournisseurs.
- **Mentions légales complètes** : SIRET, forme juridique, responsable de la publication. Elles sont encore à compléter avec le client.
- **Preuves réelles** : photos datées, avis intégrés au site, nombre d'interventions s'il est vérifiable.

## 5. Moteurs IA (AI Overviews, ChatGPT, Perplexity, Claude)

Ce qui est déjà en place :
- robots.txt autorise les robots de **réponse** (OAI-SearchBot, ChatGPT-User, Claude-SearchBot, PerplexityBot…) et refuse ceux d'**entraînement** (GPTBot, ClaudeBot…).
- llms.txt.
- Données structurées `AutomotiveBusiness`, `Service`, `FAQPage` et `BreadcrumbList`.
- Sections « Ce qui fait varier le prix » : les moteurs IA citent volontiers les pages qui expliquent un prix sans l'inventer.

Pour être cité, il faut des phrases factuelles et autonomes : « Le remorquage d'une voiture dans le Val-de-Marne dépend de la distance jusqu'au garage, de l'accès au véhicule… ». Les mêmes informations doivent figurer sur la fiche Google et dans les annuaires.

## 6. Priorités de contenu

**Pages communes : le risque principal.**
- Depuis la mise à jour d'août 2025, Google traite comme du spam les pages « ville » produites en série à partir d'un même gabarit.
- `audit.py` mesure environ **22 % de contenu propre** par commune. Le reste est du gabarit (menu, pied de page, blocs de service). Les pages ne se ressemblent pas entre elles (25 % au maximum hors gabarit), mais chacune est mince.
- **Objectif : au moins 40 % de contenu propre**, d'abord sur les communes prioritaires, en ajoutant **seulement des informations vraies** :
  - interventions réellement faites là (sans données personnelles) ;
  - axes et points noirs connus (A86, RN6, RN7, A4, ponts sur la Seine et la Marne) ;
  - contraintes d'accès (parkings souterrains, hauteur limite, rues étroites) ;
  - garages où l'on remorque souvent ;
  - photos prises dans la commune.
- Si une commune n'a rien de vrai à dire, mieux vaut une page courte et honnête que du remplissage.

**Communes prioritaires** (proches de la base d'Ablon, puis les plus peuplées) :
1. Ablon-sur-Seine
2. Villeneuve-le-Roi
3. Orly
4. Choisy-le-Roi
5. Vitry-sur-Seine
6. Villeneuve-Saint-Georges
7. Thiais
8. Créteil
9. Ivry-sur-Seine
10. Champigny-sur-Marne
11. Saint-Maur-des-Fossés
12. Maisons-Alfort

**Le site doit refléter la fiche Google (« Core 30 »)** : une page par catégorie et par service, avec un `<title>` du type « service + Val-de-Marne / ville ». C'est déjà le cas.

## 7. Ce qu'on ne fait jamais

- Pages communes remplies de texte générique ou réécrit en série.
- Faux avis, avis achetés, avis « échangés ».
- Mots-clés ajoutés au nom de la fiche Google, fausse adresse, boîte postale.
- Liens achetés, réseaux de blogs (PBN), échanges de liens en masse.
- Changer le numéro de téléphone ou le nom à un seul endroit.
- Modifier plusieurs choses à la fois sur la fiche Google.
- Changer `lastmod` sans changer la page.

## 8. Indicateurs suivis (JOURNAL.md, chaque semaine)

- Search Console : clics, impressions, CTR et position moyenne (site entier, et chacune des 5 pages clés).
- Nombre de pages indexées sur 57.
- Fiche Google : appels, itinéraires, clics vers le site, nombre d'avis et note moyenne.
- Position dans le pack local pour « dépannage voiture + ville » sur les 12 communes prioritaires. Outil possible : une grille de positions, par exemple Local Falcon.
- Clics « appel » et « WhatsApp » remontés par GTM (`clic_appel`, `clic_whatsapp`).
