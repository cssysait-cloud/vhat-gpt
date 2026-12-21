# Lot B : preuve de non-régression par rapport à la production (copie du 21/12)

Le lot B part de `claude3/vf-3-nap` (8b6cab9), rebasé sur `claude3/vf-resync-prod` (381b3a9), et non plus de f6f8212. Il ne modifie ni les titres, ni les H1, ni les liens CSS/JS. Contrôle automatique sur les 59 fichiers :

| Fichier | title identique | H1 identique | site.css?v identique |
|---|---|---|---|
| index.html | oui | oui | oui |

**Fichiers HTML avec un écart de title, de H1 ou de CSS : 0.** Le tableau ne détaille que l’accueil, plus les éventuels écarts.

Accueil, valeurs servies et conservées :
- title : « Dépannage auto 24h/24 à Paris et en Île-de-France | VF »
- H1 : « Dépannage auto à Paris et en Île-de-France »

Le détail segment par segment de chaque fichier est dans `DIFF.md`, avec l’état après le lot 0 comme référence. Les seules différences sont :
- l’adresse (Ablon-sur-Seine → 13 rue du 11 Novembre 1918, 94310 Orly) ;
- « Base » → « Adresse » ;
- la zone servie (Paris + Île-de-France) ;
- le retrait des mentions « notre base » / « le camion part d’Ablon » ;
- le retrait de « selon disponibilité » sur /depannage-94/, /faq/ et /remorquage/.

Pour /depannage-orly/, la comparaison directe à la production contient aussi la PR #1 (lot 0, déjà validé).
