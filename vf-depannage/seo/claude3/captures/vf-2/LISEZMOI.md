# VF-2 — Boutons Appeler / WhatsApp visibles sans défilement sur téléphone

Rendu du **dépôt** (pas la production), servi en local et mesuré avec Playwright le 20/12/2026. Outils : `../../outils/shots.js` et `../../outils/bar.js`.

| Écran | Avant (haut du bouton Appeler → bas de WhatsApp) | Après |
|---|---|---|
| iPhone SE 320×568 | 703 → 863 : rien de visible | Barre Appeler/WhatsApp affichée dès le chargement |
| iPhone 13 390×664 | 636 → 770 : Appeler coupé, WhatsApp invisible | 522 → 656 : les deux visibles |
| 390×844 | 636 → 770 | 567 → 701 |
| Pixel 7 412×839 | WhatsApp en limite | 565 → 699 : visibles |
| Bureau 1280×800 | 607 → 665 | identique (aucun changement en bureau) |

Changements :
- `site.css`, en dessous de 820 px seulement : hauteur de la photo du héros `clamp(230px, 40svh, 430px)` au lieu de 430 px, et recouvrement du texte `clamp(-150px, -15svh, -90px)`. Les navigateurs sans `svh` gardent l'ancienne valeur.
- `site.js` : la barre fixe Appeler/WhatsApp (déjà existante) s'affiche aussi tant que le bouton d'appel du héros n'est pas entièrement à l'écran. Utile sur les petits écrans, sans doublon sur les grands.
- Aucun changement de texte, de lien, de GTM ni du bandeau cookies. La ligne `dataLayer` n'est pas modifiée : la barre continue d'émettre `emplacement: 'barre_mobile'`.
