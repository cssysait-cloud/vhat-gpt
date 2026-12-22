# Lot G : siège d'Orly sans accueil du public, zone d'intervention (préparé le 22/12, **non exécuté**)

- **Branche** : `claude3/vf-zone-service-2`, partie de `95da57c`. C'est l'état en ligne après le lot on-page 2.
- **Base vérifiée** : SHA identiques entre la construction de 95da57c et la production pour /depannage-fresnes/ et /depannage-vincennes/. `retour/` correspond donc à la production actuelle.
- **Remplacement** : ce lot remplace le lot F (`claude3/vf-zone-service`). Le lot F avait été préparé sur un état antérieur ; il ne faut plus l'envoyer.

## Ce qui change (58 pages HTML)

1. **Pied de page** (58 pages) :
   > Dépannage et remorquage auto, utilitaire et moto, à Paris et dans toute l'Île-de-France.<br>Siège : 13 rue du 11 Novembre 1918, 94310 Orly, sans accueil du public : l'équipe se déplace jusqu'au véhicule.

   Orly comme siège a été confirmé par le propriétaire le 22/12.
2. **JSON-LD `AutomotiveBusiness`** (accueil et contact) :
   - l'adresse est conservée ;
   - `areaServed` (Paris, Île-de-France) passe avant `address` ;
   - la description ajoute « Pas d'accueil du public : l'équipe se déplace. » ;
   - **aucun `openingHours`** dans tout le site.
3. **Mentions légales** :
   - « Adresse du siège » = 13 rue du 11 Novembre 1918, 94310 Orly (sans accueil du public) ;
   - la ligne « adresse de l'établissement », redondante, est retirée ;
   - forme juridique et SIRET restent « à compléter », car ils sont inconnus.
4. **Page /depannage-boissy-saint-leger/** : le bloc « Quartiers et repères » affiche « RER A (Boissy-Saint-Léger) » au lieu de « RER A (terminus Boissy-Saint-Léger) ». L'article Wikipédia ne dit pas « terminus ».

**Inchangés**, vérifié par diff complet de la construction : titres, H1, canonical, meta, CSS, JS, robots.txt, sitemap.xml, llms.txt, GTM et Consent Mode.

## Envoi (par le pilote)
- Envoyer `fichiers/` (58 fichiers).
- Vérifier les SHA-256 du MANIFEST.
- Contrôles :
  ```
  curl -s https://vfdepannage.fr/ | grep -c "sans accueil du public"                          # 1
  curl -s https://vfdepannage.fr/depannage-boissy-saint-leger/ | grep -c "terminus Boissy"   # 0
  ```

## Retour arrière
Renvoyer `retour/` (58 pages, production actuelle).

## Lot E (favicon)
Il est toujours construit sur l'ancien état. Je le régénère sur ce lot G une fois celui-ci en ligne.
