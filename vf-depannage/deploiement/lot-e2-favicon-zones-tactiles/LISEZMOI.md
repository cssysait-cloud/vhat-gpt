# Lot E2 : favicon PNG/ICO et zones tactiles de 44 px dans le pied de page

Préparé le 22/12. **Non exécuté.**

- **Branche** : `claude3/vf-favicon-2`, partie de `a4ef17d`, qui est l'état en ligne après le lot G.
- **Base vérifiée** : le SHA de l'accueil construit depuis a4ef17d est identique à celui de la production (8796dc4d2390). `retour/` correspond donc à la production actuelle.
- **Remplace** l'ancien lot E (`claude3/vf-favicon`), construit sur un état antérieur. **Ne plus envoyer l'ancien lot E.**

## Contenu : 62 fichiers

1. **Trois nouveaux fichiers d'icône**, créés à partir du logo existant :
   - `favicon.ico` (16, 32 et 48 px) ;
   - `favicon-48.png` ;
   - `apple-touch-icon.png` (180 px, fond opaque).
2. **58 pages HTML** : 3 lignes ajoutées dans `<head>`. La ligne `favicon.svg` existait déjà.
   ```
   <link rel="icon" href="/favicon.ico" sizes="48x48">
   <link rel="icon" href="/favicon-48.png" type="image/png" sizes="48x48">
   <link rel="apple-touch-icon" href="/apple-touch-icon.png">
   ```
3. **`site.css`** : une seule règle est modifiée.
   ```
   .ftr address a{color:var(--papier);display:inline-flex;align-items:center;min-height:44px;padding:0 6px;margin:0 -6px}
   ```
   - Les liens « 07 43 77 19 99 » et « WhatsApp » du pied de page passent de 20 px à **44 px de hauteur cliquable**. Mesures : 116×44 et 86×44, à 390 et à 1280 px.
   - Le texte, les couleurs et l'alignement visuel ne changent pas.
   - Le suffixe `?v=` de `site.css` et de `site.js` change sur les 58 pages, car il est calculé sur les deux fichiers. Le contenu de `site.js` ne change pas.

**Inchangés**, vérifié par un diff complet : textes, titres, H1, canonical, JSON-LD, GTM, Consent Mode, `robots.txt`, `sitemap.xml`, `llms.txt`.

## Envoi (par le pilote)

Envoyer `fichiers/`, puis contrôler :
```
curl -sI https://vfdepannage.fr/favicon.ico | head -1           # 200
curl -sI https://vfdepannage.fr/apple-touch-icon.png | head -1  # 200
curl -s https://vfdepannage.fr/ | grep -c apple-touch-icon      # 1
```

## Retour arrière

1. Renvoyer `retour/` : 58 pages et `site.css`.
2. Supprimer `favicon.ico`, `favicon-48.png` et `apple-touch-icon.png`.

## Preuves

`seo/claude3/captures/lot-e2/pied-390.png` et `pied-1280.png`.
