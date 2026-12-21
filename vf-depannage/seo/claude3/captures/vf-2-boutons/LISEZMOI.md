# VF-2 : Refuser et Accepter au même style (décision UX, option b)

Changement : dans `gen.py` (gabarit `COOKIES`), les deux boutons passent à `btn btn--ghost`. Avant : Refuser en `btn--ghost-dark` (contour), Accepter en `btn--amber` (plein, ambre). Ne changent pas : textes, ordre, attributs `data-consent`, logique du Consent Mode, GTM-NQZMTQM5, texte légal.

Captures prises sur l’état du lot D, c’est-à-dire la fusion de `claude3/vf-1-reserves` et `claude3/vf-2-cta-mobile`, rendu local avec GTM bloqué :

| Fichier | Contenu |
|---|---|
| avant-390x844.png, avant-1280x800.png | Bandeau avant : Accepter en ambre, Refuser en contour |
| apres-390x844.png, apres-1280x800.png | Bandeau après : deux boutons identiques |
| apres-*-focus-refuser.png | Focus clavier sur Refuser |

Mesures relevées par Playwright sur les deux boutons après le changement :
- même classe ;
- fond rgba(243,240,233,.07) ;
- texte rgb(243,240,233) ;
- contour 1,5 px rgba(243,240,233,.4) ;
- taille 165×44 px à 390 px, 188×48 px à 1280 px.

Fonctionnement vérifié aux deux tailles :
- Refuser au clavier (focus puis Entrée) : `vf-consent` = `denied`, le bandeau est masqué ;
- Accepter au clic : `vf-consent` = `granted`.
