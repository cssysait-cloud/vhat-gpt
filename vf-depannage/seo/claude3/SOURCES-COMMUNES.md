# Lot on-page — sources des faits ajoutés aux pages communes

Branche : `claude3/vf-on-page`, partie de l’état après les lots A à D (commit 73216f4). **Pas de mise en ligne.**

Les faits viennent de l’article Wikipédia FR de chaque commune. Le texte source a été lu le **21/12/2026** par `index.php?title=…&action=raw`.
Tous les ajouts se trouvent dans `site/src/local.py`. Le texte ne donne **aucun délai, prix ou zone d’intervention nouvelle**. Il ne crée **aucune page**.

| Commune | Faits utilisés | Source |
|---|---|---|
| Bry-sur-Marne | A4, gare RER A, pont de Bry vers Le Perreux et Nogent, Grande Rue commerçante | https://fr.wikipedia.org/wiki/Bry-sur-Marne |
| Villiers-sur-Marne | A4 au nord et à l’ouest, gare Villiers-sur-Marne – Le Plessis-Trévise (RER E, place Pierre-Semard), centre commercial des Armoiries | https://fr.wikipedia.org/wiki/Villiers-sur-Marne |
| Chennevières-sur-Marne | aucune gare sur la commune, gare La Varenne – Chennevières (RER A, à Saint-Maur), pont de Chennevières, quartier du Bois-l’Abbé | https://fr.wikipedia.org/wiki/Chennevi%C3%A8res-sur-Marne |
| Joinville-le-Pont | RD 4 (ex-N4), pont de Joinville sur l’île Fanac, avenue du Général-Gallieni entre Polangis et Palissy, gare RER A | https://fr.wikipedia.org/wiki/Joinville-le-Pont |
| Le Perreux-sur-Marne | RN 34 en 2×2 voies, A86 en tunnel (accès à Fontenay et au pont de Nogent), A4 non desservie (échangeurs au pont de Nogent et à la fourchette de Bry), gares Nogent – Le Perreux (RER E), Neuilly-Plaisance et Val de Fontenay | https://fr.wikipedia.org/wiki/Le_Perreux-sur-Marne |
| Marolles-en-Brie | RN 19 (Paris–Troyes), domaine de Grosbois, forêt Notre-Dame, vallée du Réveillon avec un golf | https://fr.wikipedia.org/wiki/Marolles-en-Brie_(Val-de-Marne) |
| Mandres-les-Roses | commune rurale aux deux tiers sur le plateau de Brie, ferme des Tours Grises, église Saint-Thibault, ancienne gare ouverte en 1876 et fermée en 1953 | https://fr.wikipedia.org/wiki/Mandres-les-Roses |
| Périgny | boucle de l’Yerres, limites avec l’Essonne et la Seine-et-Marne, environ 2 500 habitants, environ 30 km de Paris, la Rigaude | https://fr.wikipedia.org/wiki/P%C3%A9rigny_(Val-de-Marne) |
| Santeny | RN 19, Francilienne (N104) à 2 km, forêt Notre-Dame, le Réveillon | https://fr.wikipedia.org/wiki/Santeny |

**Points de prudence**
- Volontairement non repris : la future gare Bry-Villiers-Champigny, dont la date n’est pas certaine.
- **Numéros de lignes de bus retirés** le 21/12, à la demande de la supervision : ils changent souvent et ne sont pas vérifiables d’ici sur le site d’IDFM. Les gares, axes, ponts et quartiers sont conservés.
- **Autoroutes et voies rapides :** le texte reprend la formule RV-1. Il ne propose pas d’intervention sur la voie.

## Titres
- Le seuil de raccourcissement est passé à 60 caractères dans `gen.py`. Il était à 62.
- Chennevières-sur-Marne : 62 → 57 caractères.
- Saint-Maur-des-Fossés : 61 → 56 caractères.
- Plus aucun titre ne dépasse 60 caractères.

## Mesures
Méthode : shingles de 5 mots sur le texte du `<main>` des 49 pages `depannage-*`. Le script est fourni dans `outils/similarite.py`.

| | Avant | Après |
|---|---|---|
| Similarité médiane entre pages | 36 % | 35 % |
| Similarité maximale | 60 % (Périgny / Santeny) | 57 % (Vincennes / Saint-Mandé, hors lot) |
| Texte propre médian | 27 % | 30 % |
| Avertissements « contenu propre faible » de `audit.py` | 35 | 26 |

| Page | Texte propre avant → après | Similarité max avant → après |
|---|---|---|
| Bry-sur-Marne | 22 → 30 % | 54 → 48 % |
| Mandres-les-Roses | 23 → 36 % | 58 → 45 % |
| Périgny | 23 → 35 % | 60 → 48 % |
| Villiers-sur-Marne | 23 → 31 % | 52 → 44 % |
| Chennevières-sur-Marne | 24 → 35 % | 45 → 39 % |
| Joinville-le-Pont | 24 → 34 % | 55 → 48 % |
| Le Perreux-sur-Marne | 23 → 34 % | 54 → 45 % |
| Marolles-en-Brie | 24 → 36 % | 50 → 44 % |
| Santeny | 24 → 35 % | 60 → 49 % |

## Vérifications locales
- `audit.py` : aucune erreur. Il reste 26 avertissements de contenu faible, tous sur des pages hors de ce lot.
- `check.js` : 57 liens, aucun manquant.
- Captures dans `captures/on-page/`, en 390 et 1280 px, pour Joinville, Santeny et Chennevières. Elles sont prises avec `prefers-reduced-motion`.

## Retour arrière
Le lot n’est pas en ligne. Pour l’abandonner : `git checkout 73216f4 -- site/src/local.py site/src/gen.py`.

## Après retrait des numéros de bus (commit de figeage RV-1)

| Page | Texte propre | Similarité max |
|---|---|---|
| Bry-sur-Marne | 29 % | 48 % |
| Mandres-les-Roses | 35 % | 46 % |
| Périgny | 35 % | 48 % |
| Villiers-sur-Marne | 29 % | 45 % |
| Chennevières-sur-Marne | 33 % | 40 % |
| Joinville-le-Pont | 33 % | 48 % |
| Le Perreux-sur-Marne | 34 % | 45 % |
| Marolles-en-Brie | 36 % | 44 % |
| Santeny | 33 % | 50 % |

Sur le site entier : texte propre médian 29 %, similarité médiane 35 %, similarité maximale 57 % (Vincennes / Saint-Mandé).
