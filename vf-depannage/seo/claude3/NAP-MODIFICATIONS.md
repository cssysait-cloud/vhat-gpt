# VF-3 — Alignement du site sur la fiche Google (NAP)

Décision du propriétaire, transmise par le pilote le 21/12 : la fiche Google est exacte, **13 rue du 11 Novembre 1918, 94310 Orly**. Le site s'aligne dessus. **Aucune fiche n'a été touchée.**

- Nom affiché sur le site : **VF Dépannage**, inchangé. La fiche Google s'écrit « VFdepannage » : signalé, rien de changé côté Google.
- Téléphone inchangé : 07 43 77 19 99 (`+33743771999` en JSON-LD et dans les liens `tel:`).
- Aucune page Orly créée : `/depannage-orly/` reste l'unique page de la commune.

## Phrases modifiées (source → rendu)

| # | Fichier source | Avant | Après |
|---|---|---|---|
| 1 | `gen.py` | Base : Ablon-sur-Seine (94480), Val-de-Marne. | 13 rue du 11 Novembre 1918, 94310 Orly. |
| 2 | `gen.py` | "description": "Dépannage et remorquage auto, utilitaire et moto dans le Val-de-Marne, depuis Ablon-sur-Seine.", | "description": "Dépannage et remorquage auto, utilitaire et moto à Paris et dans toute l’Île-de-France, 24 h/24 et 7 j/7, jusqu’au véhicule immobilisé.", |
| 3 | `gen.py` | "address": {"@type": "PostalAddress", "addressLocality": "Ablon-sur-Seine", "postalCode": "94480", "addressRegion": "Île-de-France", "addressCountry": "FR"}, | "address": {"@type": "PostalAddress", "streetAddress": "13 rue du 11 Novembre 1918", "addressLocality": "Orly", "postalCode": "94310", "addressRegion": "Île-de-France", "addressCountry": "FR"}, |
| 4 | `gen.py` | "areaServed": [{"@type": "AdministrativeArea", "name": "Val-de-Marne"}] + [{"@type": "City", "name": c} for c in COMMUNES], | "areaServed": [{"@type": "City", "name": "Paris"}, {"@type": "AdministrativeArea", "name": "Île-de-France"}], |
| 5 | `gen.py` | f'{c} BASE' if c == 'Ablon-sur-Seine' | f'{c} ADRESSE' if c == 'Orly' |
| 6 | `gen.py` | DÉPANNAGE · REMORQUAGE · BASE ABLON-SUR-SEINE (94) | DÉPANNAGE · REMORQUAGE · ORLY (94) · ÎLE-DE-FRANCE |
| 7 | `gen.py` | NOTRE BASEAblon-sur-Seine, notre base. Tout le 94, notre terrain. | NOTRE ZONEInstallés à Orly. Paris et toute l’Île-de-France, notre terrain. |
| 8 | `gen.py` | aria-label="Carte schématique du Val-de-Marne, base à Ablon-sur-Seine" | aria-label="Carte schématique du Val-de-Marne" |
| 9 | `gen.py` | 'Notre base est à Ablon-sur-Seine. Nous intervenons dans tout le Val-de-Marne, et dans les huit départements d’Île-de-France selon disponibilité. Le délai dépend de votre commune : il vous est annoncé à l’appel.' | 'Nous sommes installés à Orly. Nous intervenons dans tout le Val-de-Marne, à Paris et dans toute l’Île-de-France, 24 h/24 et 7 j/7. Le délai dépend de votre commune : il vous est annoncé à l’appel.' |
| 10 | `gen.py` | Île-de-France, selon disponibilité. | Paris et toute l’Île-de-France. |
| 11 | `gen.py` | 'Toutes les communes du Val-de-Marne où VF Dépannage intervient, depuis sa base d’Ablon-sur-Seine, et l’Île-de-France selon disponibilité.' | 'Toutes les communes du Val-de-Marne où VF Dépannage intervient depuis Orly, ainsi que Paris et toute l’Île-de-France, 24 h/24 et 7 j/7.' |
| 12 | `gen.py` | ('Base', 'Ablon-sur-Seine' + (' · ici' if base else '')) | ('Adresse', 'Orly' + (' · ici' if c == 'Orly' else '')) |
| 13 | `gen.py` | data-reveal>Base à Ablon-sur-Seine (94480). Intervention dans les 47 communes du Val-de-Marne, et en Île-de-France selon disponibilité. | data-reveal>13 rue du 11 Novembre 1918, 94310 Orly. Interventions à Paris et dans toute l’Île-de-France, 24 h/24 et 7 j/7, là où se trouve le véhicule. |
| 14 | `gen.py` | > Dépannage et remorquage de voitures, utilitaires et motos dans le Val-de-Marne (94). Base à Ablon-sur-Seine (94480). Intervention dans les 47 communes du département, et en Île-de-France selon disponibilité. | > Dépannage et remorquage de voitures, utilitaires et motos à Paris et dans toute l’Île-de-France, 24 h/24 et 7 j/7, jusqu’au véhicule immobilisé. Adresse : 13 rue du 11 Novembre 1918, 94310 Orly. |
| 15 | `gen.py` | - Base : Ablon-sur-Seine (94480), Val-de-Marne | - Adresse : 13 rue du 11 Novembre 1918, 94310 Orly (Val-de-Marne) - Interventions : Paris et toute l’Île-de-France, 24 h/24 et 7 j/7 |
| 16 | `gen.py` | Adresse du siège : {T}, 94480 Ablon-sur-Seine. | Adresse du siège : {T}. Adresse de l’établissement : 13 rue du 11 Novembre 1918, 94310 Orly. |
| 17 | `content.py` | (', et c’est notre base.' if c == 'Ablon-sur-Seine' else f', secteur | (', et c’est là que nous sommes installés.' if c == 'Orly' else f', secteur |
| 18 | `content.py` | "La distance entre Ablon-sur-Seine et l’endroit où se trouve la voiture." | "La distance jusqu’à l’endroit où se trouve la voiture." |
| 19 | `content.py` | "La distance depuis Ablon-sur-Seine." | "La distance jusqu’au véhicule." |
| 20 | `local.py` | ("Notre base est ici.", "Le camion part d’Ablon-sur-Seine. Quand vous appelez depuis la commune, on connaît déjà les rues, les sens de circulation et les endroits où un plateau peut se placer sans bloquer la voie."), |  |
| 21 | `content.py` | Ablon-sur-Seine, c’est notre base. Batterie, pneu crevé, panne ou remorquage : on fait le point avec vous, et la solution, le délai et le tarif sont annoncés avant toute intervention. | (supprimé, texte standard des communes) |
| 22 | `content.py` | Ici, on est chez nous. Ablon-sur-Seine est notre base : c’est d’ici que partent nos interventions dans tout le Val-de-Marne. | (supprimé, texte standard des communes) |
| 23 | `home.py` | font-weight: 600">Ablon-sur-SeineBASE · 94 | font-weight: 600">OrlyADRESSE · 94 |
| 24 | `gen.py` | *(sans objet après rebase)* | Ligne remplacée par la resync (`claude3/vf-resync-prod`) : l’accueil garde le titre et la description en ligne depuis le 15/12 (« Dépannage et remorquage 24 h/24, 7 j/7 à Paris et dans toute l’Île-de-France… »). Le badge du héros « ORLY (94) · ÎLE-DE-FRANCE » reste appliqué. |

## Données structurées (AutomotiveBusiness, toutes les pages qui l'incluent)

- `address` : `streetAddress` « 13 rue du 11 Novembre 1918 », `addressLocality` « Orly », `postalCode` « 94310 », `addressRegion` « Île-de-France », `addressCountry` « FR ».
- `areaServed` : Paris (City) et Île-de-France (AdministrativeArea), au lieu de « Val-de-Marne » + 47 communes. Les pages communes gardent leur `Service.areaServed` = la commune.
- `telephone` : `+33743771999`, inchangé.
- **Aucun** `openingHours` ni `openingHoursSpecification` : les interventions 24 h/24 ne sont pas des horaires d'accueil.

## Points à confirmer par le propriétaire (non modifiés)

1. **Siège légal** : les mentions légales affichent maintenant « Adresse du siège : à compléter » et « Adresse de l'établissement : 13 rue du 11 Novembre 1918, 94310 Orly ». Avant, elles indiquaient « …, 94480 Ablon-sur-Seine ». Je n'ai pas supposé que le siège est à Orly.
2. **Accueil du public** : llms.txt garde « Pas de garage ouvert au public : l'intervention se fait là où se trouve le véhicule ». Si l'adresse d'Orly reçoit des clients, cette phrase est à revoir. Aucun horaire d'accueil n'est publié.
3. **Ablon-sur-Seine** : la page `/depannage-ablon-sur-seine/` reste en ligne avec le texte standard des communes. Les phrases « notre base », « le camion part d'Ablon » et « chez nous » sont retirées, car plus rien ne les confirme.
4. La couverture « 47 communes du Val-de-Marne » reste mentionnée là où elle décrit les pages communes, et « selon disponibilité » est retiré des passages modifiés. Restent encore à aligner, hors de ce lot : la FAQ « zone » et deux phrases sur le remorquage dans `content.py`, ainsi que le compteur de l'accueil « 8 départements, selon disponibilité ».


**Rebasé le 21/12 sur `claude3/vf-resync-prod`.** Conflit sur l’accueil, résolu ainsi : le H1, le texte d’accroche, le titre et la description restent ceux de la production. Ce lot n’apporte à l’accueil que le badge, l’adresse et la zone servie dans le JSON-LD. « selon disponibilité » a disparu du compteur de l’accueil, car la production l’avait déjà retiré.
## Ajout du 21/12 : harmonisation « selon disponibilité » (demandé par RV-1, vague 2)

Ces pages annoncent « 24 h/24 et 7 j/7 ». La restriction « selon disponibilité » les contredisait.

| Fichier | Pages | Avant | Après |
|---|---|---|---|
| content.py (FAQ « zone ») | /depannage-94/, /faq/ | Oui, dans les huit départements d’Île-de-France selon disponibilité. Appelez-nous : on vous dit tout de suite si l’on peut venir. | Oui. Nous intervenons à Paris et dans toute l’Île-de-France, 24 h/24 et 7 j/7, jusqu’au véhicule immobilisé. Appelez-nous : le délai et le tarif sont annoncés avant d’intervenir. |
| content.py (remorquage, « Ce qu’on fait ») | /remorquage/ | Transport dans le 94 et en Île-de-France selon disponibilité. | Transport dans le 94, à Paris et dans toute l’Île-de-France. |
| content.py (remorquage, FAQ) | /remorquage/ | … dans le Val-de-Marne et en Île-de-France selon disponibilité. | … dans le Val-de-Marne, à Paris ou ailleurs en Île-de-France. |

- L’accueil n’en contient plus : la production l’avait déjà retiré du compteur.
- Plus aucune page générée ne contient « selon disponibilité ».
- Il reste une occurrence dans `home.py`, ligne 184. Elle est dans un gabarit d’accueil que le générateur ne rend pas (seul `home.CARDS()` est utilisé). Non modifiée.

**Questions ouvertes pour le propriétaire** (rien n’est changé ici) :
1. Le nom : « VF Dépannage » sur le site, « VFdepannage » sur la fiche Google.
2. La phrase de llms.txt « Pas de garage ouvert au public ».
