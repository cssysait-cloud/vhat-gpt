# ⛔ NE PAS ENVOYER

Ce lot est **remplacé** :
- le lot F est remplacé par le lot G (`claude3/vf-zone-service-2`, a4ef17d, en ligne depuis le 22/12) ;
- le lot E est remplacé par le lot E2 (`claude3/vf-favicon-2`).

Il a été construit sur un état antérieur. L'envoyer effacerait les textes des communes, ajoutés par les lots on-page 1 et 2.

# Lot F : adresse d'Orly présentée sans accueil du public (préparé le 22/12, **non exécuté**)

- **Branche** : `claude3/vf-zone-service`. Mise à jour du 22/12 : la branche est reconstruite sur **l'état en ligne après le lot on-page 1** (0a0c453, envoyé par le pilote vers 09 h 55 UTC). `retour/` est donc la production actuelle. Vérification : SHA identiques entre la construction de 0a0c453 et la production pour /depannage-santeny/ et /depannage-joinville-le-pont/. Les 10 pages communes du lot 1 gardent leur nouveau texte dans ce lot.
- **Origine** : décision du propriétaire du 22/12, relayée par le pilote. Il n'y a pas d'accueil du public à Orly : l'entreprise intervient en zone de service.

## Ce qui change (58 pages HTML, rien d'autre)

**Mise à jour du 22/12.** Le propriétaire confirme en direct qu'Orly est le **siège**. Le pied de page dit donc « Siège : … ». Les mentions légales renseignent « Adresse du siège ».

1. **Pied de page**, dans les 58 pages.

   Avant :
   > Dépannage et remorquage auto, utilitaire et moto.<br>13 rue du 11 Novembre 1918, 94310 Orly.

   Après :
   > Dépannage et remorquage auto, utilitaire et moto, à Paris et dans toute l'Île-de-France.<br>Siège : 13 rue du 11 Novembre 1918, 94310 Orly, sans accueil du public : l'équipe se déplace jusqu'au véhicule.

2. **JSON-LD `AutomotiveBusiness`**, sur les 2 pages qui le portent (accueil et contact).
   - L'adresse est conservée, car elle est vraie.
   - `areaServed` (Paris, Île-de-France) passe avant `address`.
   - La description ajoute : « Pas d'accueil du public : l'équipe se déplace. »
   - Le JSON reste valide.
   - Vérification `openingHours` : il n'y en a **aucun** dans le site, ni avant ni après. Rien ne peut donc passer pour des horaires d'accueil.

3. **Inchangés** (vérifié par diff complet de la construction : seules les lignes ci-dessus diffèrent) :
   - titres, H1, canonical, meta description ;
   - corps des pages, CSS, JS ;
   - robots.txt, sitemap.xml, llms.txt (sa phrase « Pas de garage ouvert au public » est jugée juste) ;
   - GTM et Consent Mode.

4. **Mentions légales**, sur 1 page.
   - « Adresse du siège : à compléter » devient « 13 rue du 11 Novembre 1918, 94310 Orly (sans accueil du public) ».
   - La ligne « Adresse de l'établissement », devenue redondante, est retirée.
   - La forme juridique et le SIRET restent « à compléter » : ils sont inconnus à ce jour.

## Envoi (par le pilote, après RV-1)
- Envoyer `fichiers/` : 58 fichiers.
- Vérifier les SHA-256 du MANIFEST.
- Contrôles :
  ```
  curl -s https://vfdepannage.fr/ | grep -c "sans accueil du public"          # 1
  curl -s https://vfdepannage.fr/contact/ | grep -o '"areaServed"' | wc -l   # 1
  ```

## Retour arrière
Renvoyer `retour/` : les 58 pages dans l'état du lot D.

## Ordre d'envoi décidé par le propriétaire (22/12)
1. **F** (ce lot).
2. **E** (favicon).
3. **On-page 1**.
4. **On-page 2**.

Chaque lot suivant sera **régénéré** à partir de l'état servi juste avant lui.

## Empilement avec les autres lots en attente
Ce lot, le lot E (favicon, `claude3/vf-favicon`) et les lots on-page 1 et 2 modifient tous les 58 pages HTML. Chaque lot a été préparé à partir de l'état du lot D.

**Après chaque envoi, il faut régénérer le lot suivant à partir de l'état servi**, en fusionnant les branches dans `gen.py`. Sinon, un lot annulerait l'autre. Je m'en charge à la demande, dès que l'ordre d'envoi est fixé.

Captures du pied de page en 390 et 1280 px : `seo/claude3/captures/zone-service/`.
