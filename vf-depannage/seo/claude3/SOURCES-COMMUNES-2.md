# Lot on-page 2 : contenu local pour les 27 communes qui n'en avaient pas

- Branche : `claude3/vf-on-page-2`, partie du lot 1 figé pour RV-1 (`0a0c453`).
- **Rien n'est mis en ligne.**
- Ce lot ajoute 27 entrées dans `site/src/local.py`. Après lui, les 47 communes du site ont toutes du contenu local.

## Règles suivies
- **Sources.** Chaque fait vient de l'article Wikipédia FR de la commune. Le texte brut a été lu le 21/12/2026 par `index.php?title=…&action=raw`. Les URL sont `https://fr.wikipedia.org/wiki/<Titre>`, avec ces titres :
  - Alfortville, Arcueil, Boissy-Saint-Léger, Bonneuil-sur-Marne, Cachan, Charenton-le-Pont, Chevilly-Larue, Fontenay-sous-Bois ;
  - Fresnes_(Val-de-Marne), Gentilly_(Val-de-Marne), La_Queue-en-Brie, Le_Kremlin-Bicêtre, Le_Plessis-Trévise, L'Haÿ-les-Roses ;
  - Limeil-Brévannes, Nogent-sur-Marne, Noiseau, Ormesson-sur-Marne, Rungis, Saint-Mandé, Saint-Maurice_(Val-de-Marne) ;
  - Sucy-en-Brie, Thiais, Valenton, Villecresnes, Villejuif, Vincennes.
- **Exception.** Pour Ormesson, le centre commercial Pince-Vent sur la N4 est cité d'après l'article *Le Plessis-Trévise*.
- **Exclusions.**
  - Aucun numéro de ligne de bus : seuls les noms de réseaux et les modes ferrés sont conservés.
  - Aucun délai, prix ou intervention.
  - Aucune nouvelle page.
- **Longueur.** Un fait sans source fiable n'est pas écrit. Les communes dont l'article est pauvre ont donc un seul paragraphe : L'Haÿ, Fresnes, Le Kremlin-Bicêtre, Limeil, Valenton, Villecresnes, Boissy, La Queue, Le Plessis, Noiseau, Ormesson.
- **Tournures.** Les titres et les attaques varient : axes, quartiers, résidences, gares absentes, accès selon la provenance.
- **Autoroutes** (Charenton, Nogent) : la formule de sécurité RV-1 est reprise (borne d'appel d'urgence ou 112 en cas de danger, puis appel une fois en sécurité).

## Mesures (même méthode que le lot 1, `outils/similarite.py`)

| Sur le site | Lot 1 (0a0c453) | Lot 2 |
|---|---|---|
| Similarité médiane | 35 % | 32 % |
| Similarité maximale | 57 % (Vincennes / Saint-Mandé) | 48 % (Villecresnes / Santeny) |
| Texte propre médian | 29 % | 36 % |
| Avertissements « contenu propre faible » d'`audit.py` | 26 | 0 |

| Page | Texte propre avant → après | Similarité max avant → après |
|---|---|---|
| ablon-sur-seine | 36 → 36 % | 43 → 41 % |
| alfortville | 27 → 39 % | 46 → 38 % |
| arcueil | 27 → 35 % | 56 → 45 % |
| boissy-saint-leger | 32 → 39 % | 46 → 38 % |
| bonneuil-sur-marne | 28 → 39 % | 52 → 41 % |
| bry-sur-marne | 29 → 29 % | 48 → 46 % |
| cachan | 25 → 33 % | 49 → 41 % |
| champigny-sur-marne | 37 → 37 % | 46 → 46 % |
| charenton-le-pont | 26 → 35 % | 48 → 44 % |
| chennevieres-sur-marne | 33 → 33 % | 40 → 38 % |
| chevilly-larue | 29 → 39 % | 51 → 39 % |
| choisy-le-roi | 37 → 37 % | 44 → 40 % |
| creteil | 41 → 41 % | 41 → 37 % |
| fontenay-sous-bois | 30 → 40 % | 48 → 39 % |
| fresnes | 26 → 34 % | 50 → 42 % |
| gentilly | 25 → 35 % | 56 → 45 % |
| ivry-sur-seine | 40 → 39 % | 40 → 38 % |
| joinville-le-pont | 33 → 32 % | 48 → 44 % |
| la-queue-en-brie | 29 → 36 % | 50 → 43 % |
| le-kremlin-bicetre | 30 → 37 % | 49 → 40 % |
| le-perreux-sur-marne | 34 → 34 % | 45 → 43 % |
| le-plessis-trevise | 27 → 35 % | 46 → 39 % |
| lhay-les-roses | 27 → 34 % | 47 → 39 % |
| limeil-brevannes | 29 → 37 % | 52 → 43 % |
| maisons-alfort | 41 → 41 % | 43 → 40 % |
| mandres-les-roses | 35 → 34 % | 46 → 44 % |
| marolles-en-brie | 36 → 35 % | 44 → 42 % |
| nogent-sur-marne | 24 → 35 % | 48 → 43 % |
| noiseau | 25 → 31 % | 53 → 46 % |
| orly | 56 → 56 % | 31 → 28 % |
| ormesson-sur-marne | 27 → 33 % | 53 → 46 % |
| perigny | 35 → 35 % | 48 → 46 % |
| rungis | 32 → 43 % | 49 → 38 % |
| saint-mande | 25 → 36 % | 57 → 46 % |
| saint-maur-des-fosses | 47 → 47 % | 37 → 34 % |
| saint-maurice | 26 → 36 % | 47 → 38 % |
| santeny | 33 → 32 % | 50 → 48 % |
| sucy-en-brie | 27 → 40 % | 47 → 37 % |
| thiais | 26 → 36 % | 52 → 41 % |
| valenton | 24 → 33 % | 52 → 43 % |
| villecresnes | 24 → 30 % | 50 → 48 % |
| villejuif | 27 → 39 % | 51 → 40 % |
| villeneuve-le-roi | 37 → 37 % | 41 → 41 % |
| villeneuve-saint-georges | 42 → 42 % | 40 → 37 % |
| villiers-sur-marne | 29 → 29 % | 45 → 45 % |
| vincennes | 26 → 35 % | 57 → 46 % |
| vitry-sur-seine | 41 → 40 % | 42 → 38 % |

## Vérifications locales
- `audit.py` : aucun avertissement de contenu faible.
- `check.js` : 57 liens, aucun manquant.
- Captures en 390 et 1280 px dans `captures/on-page-2/` : Vincennes, Saint-Mandé, Rungis.

## Retour arrière
Le lot n'est pas en ligne. Pour l'abandonner : `git checkout 0a0c453 -- site/src/local.py`.

## Corrections après RV-1 (22/12)
1. **Fresnes.** La liste des résidences est retirée, car elle venait d'une section Wikipédia marquée « à sourcer ». Elle est remplacée par deux faits de l'article :
   - les accès routiers : A6 et échangeur A10, sortie Fresnes de l'A86, RN 186, N20 par la Croix de Berny ;
   - la Bièvre remise à l'air libre en 2003 sur 200 m dans le parc des Prés de la Bièvre, et le ru de Rungis.
2. **Le Plessis-Trévise.** Le titre devient « Trois accès à la commune. »
3. **Santeny.** La phrase « route boisée », qui reprenait celle de Marolles, est reformulée.
4. **Boissy-Saint-Léger.** Le mot « terminus » est retiré, car l'article dit seulement que la commune a une gare sur la ligne A du RER. À noter : la fiche commune de `communes.py` contient encore « RER A (terminus Boissy-Saint-Léger) ». C'est un contenu antérieur, hors de ce lot.
5. **La Queue-en-Brie.** « Hameaux » devient « écarts », le mot de la source : « s'est développée en absorbant au fil du temps les écarts avoisinants le vieux-village ».
