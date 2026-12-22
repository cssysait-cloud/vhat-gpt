# ⛔ NE PAS ENVOYER

Ce lot est **remplacé** :
- le lot F est remplacé par le lot G (`claude3/vf-zone-service-2`, a4ef17d, en ligne depuis le 22/12) ;
- le lot E est remplacé par le lot E2 (`claude3/vf-favicon-2`).

Il a été construit sur un état antérieur. L'envoyer effacerait les textes des communes, ajoutés par les lots on-page 1 et 2.

# Lot E : favicons (préparé le 22/12, **non exécuté**, en attente de RV-1)

Branche `claude3/vf-favicon`, partie de `73216f4`, qui est l'état des lots A à D.

**Point de départ vérifié.** Le 22/12, le SHA-256 de quatre pages construites à partir de cette base est identique à celui de la production : /, /depannage-orly/, /remorquage/ et /contact/. La colonne « production copiée le 21/12 » du MANIFEST affiche « non copié », car la copie du 21/12 date d'avant les lots. La référence est donc la colonne « SHA avant ce lot ».

## Ce que fait le lot
- **3 nouveaux fichiers**, tirés du logo actuel (`favicon.svg` : fond #FFB21E, « VF » #0B1626) :
  - `/favicon.ico` : 16, 32 et 48 px. Aujourd'hui cette URL répond 404.
  - `/favicon-48.png` : 48 × 48 avec coins arrondis, un multiple de 48 comme Google le demande.
  - `/apple-touch-icon.png` : 180 × 180, carré et opaque, car iOS applique lui-même l'arrondi.
- **58 pages HTML** reçoivent seulement trois lignes dans le `<head>`. Rien d'autre ne change :
  ```
  <link rel="icon" href="/favicon.ico" sizes="48x48">
  <link rel="icon" href="/favicon-48.png" type="image/png" sizes="48x48">
  <link rel="apple-touch-icon" href="/apple-touch-icon.png">
  ```
  `favicon.svg`, le CSS, le JS, robots.txt, sitemap.xml, llms.txt et GTM ne changent pas.
- **Source.** `site/img-src/logo-carre-512.png` est le rendu du SVG du logo, sans arrondi. `gen.py` (`build_icons`) en tire les trois fichiers à chaque construction.
- **Aperçu** : `seo/claude3/captures/favicon-apercu.png`. On y voit dans l'ordre 180 px, 48 px agrandi et 16 px agrandi.

## Envoi (par le pilote, après RV-1)
1. Envoyer `fichiers/` dans `public_html/` : 61 fichiers.
2. Contrôles attendus :
   ```
   curl -sI https://vfdepannage.fr/favicon.ico | grep -iE '^(HTTP|content-type)'           # 200, image/x-icon ou image/vnd.microsoft.icon
   curl -sI https://vfdepannage.fr/favicon-48.png | grep -iE '^(HTTP|content-type)'        # 200, image/png
   curl -sI https://vfdepannage.fr/apple-touch-icon.png | grep -iE '^(HTTP|content-type)'  # 200, image/png
   curl -s https://vfdepannage.fr/ | grep -c 'apple-touch-icon'                            # 1
   ```
   Ensuite, vérifier les SHA-256 du MANIFEST.
3. **Cache.** Le HTML est en no-cache et les trois fichiers sont nouveaux : aucune purge n'est nécessaire. Google peut mettre plusieurs jours, voire semaines, à afficher la nouvelle icône dans les résultats. C'est normal.

## Retour arrière (ce lot seul)
1. Renvoyer `retour/` : les 58 pages dans leur état d'avant le lot.
2. Supprimer `public_html/favicon.ico`, `public_html/favicon-48.png` et `public_html/apple-touch-icon.png`.

## Lien avec les lots on-page
Les branches `claude3/vf-on-page` (0a0c453) et `claude3/vf-on-page-2` (5adef0e) ne contiennent pas ce changement du `<head>`.

Si les deux sont validés, il faut :
- fusionner `claude3/vf-favicon` dans la branche on-page ;
- régénérer le lot on-page à partir de l'état servi à ce moment-là.

Sinon, l'envoi du lot on-page retirerait les trois lignes ajoutées.
