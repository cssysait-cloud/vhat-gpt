# Lot F : adresse d'Orly présentée sans accueil du public (préparé le 22/12, **non exécuté**)

- **Branche** : `claude3/vf-zone-service`, partie de `73216f4`. C'est l'état du lot D actuellement en production : SHA identiques vérifiés le 22/12 sur /, /depannage-orly/, /remorquage/ et /contact/.
- **Origine** : décision du propriétaire du 22/12, relayée par le pilote. Il n'y a pas d'accueil du public à Orly : l'entreprise intervient en zone de service.

## Ce qui change (58 pages HTML, rien d'autre)

1. **Pied de page**, dans les 58 pages.

   Avant :
   > Dépannage et remorquage auto, utilitaire et moto.<br>13 rue du 11 Novembre 1918, 94310 Orly.

   Après :
   > Dépannage et remorquage auto, utilitaire et moto, à Paris et dans toute l'Île-de-France.<br>Adresse : 13 rue du 11 Novembre 1918, 94310 Orly, sans accueil du public : l'équipe se déplace jusqu'au véhicule.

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

**Mot « siège » non employé.** Le pilote proposait « adresse du siège ». Les mentions légales laissent l'adresse du siège à compléter et désignent Orly comme « adresse de l'établissement ». Écrire « siège » serait donc une affirmation juridique non confirmée. Le lot écrit seulement « Adresse ». Si le propriétaire confirme qu'Orly est le siège, il suffit de remplacer ce mot dans `gen.py` (fonction `footer`) et de régénérer le lot.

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

## Empilement avec les autres lots en attente
Ce lot, le lot E (favicon, `claude3/vf-favicon`) et les lots on-page 1 et 2 modifient tous les 58 pages HTML. Chaque lot a été préparé à partir de l'état du lot D.

**Après chaque envoi, il faut régénérer le lot suivant à partir de l'état servi**, en fusionnant les branches dans `gen.py`. Sinon, un lot annulerait l'autre. Je m'en charge à la demande, dès que l'ordre d'envoi est fixé.

Captures du pied de page en 390 et 1280 px : `seo/claude3/captures/zone-service/`.
