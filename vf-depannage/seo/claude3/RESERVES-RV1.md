# Lot réserves RV-1 (3 et 4) — branche `claude3/vf-1-reserves`

Base : `claude3/vf-3-nap` (lui-même sur `claude3/vf-resync-prod`), rebasé le 21/12. Avant le rebase : `origin/dot/vf-orly-assistance-parking`. Rien n'est publié. Source uniquement (gen.py, content.py, local.py, home.py).

## Réserve 3 — « seul un dépanneur agréé peut intervenir »

Affirmation absolue, non vérifiée pour les axes non concédés du 94 (A86, A4, A6, A106). Remplacée par la formulation prudente déjà retenue pour Orly.

| Fichier | Avant | Après |
|---|---|---|
| gen.py (bloc sécurité, toutes pages sauf Orly) | Sur autoroute ou voie rapide, utilisez une borne d’urgence : seul un dépanneur agréé peut y intervenir. | Sur autoroute ou voie rapide, suivez la signalisation et utilisez une borne d’urgence si elle est accessible sans risque. |
| gen.py (llms.txt) | - Sur autoroute et voie rapide, seul un dépanneur agréé peut intervenir : utiliser une borne d’urgence. | - Sur autoroute et voie rapide : se mettre à l’abri si c’est possible sans danger, suivre la signalisation et utiliser une borne d’urgence si elle est accessible sans risque. En cas de danger immédiat : 112. |
| content.py (carte « axes » des communes) | Sur les autoroutes et voies rapides (…), seul un dépanneur agréé peut intervenir : utilisez une borne d’urgence. Dès la sortie, on prend le relais. | Sur les autoroutes et voies rapides (…) : suivez la signalisation et utilisez une borne d’urgence si elle est accessible sans risque. Une fois arrêté en sécurité hors de ces axes, appelez-nous. |
| content.py (FAQ « Je suis en panne sur l’{axe} près de {commune} ») | Sur l’{axe}, seul un dépanneur agréé peut intervenir : utilisez une borne d’urgence ou le numéro d’urgence de l’exploitant. Si vous avez pu sortir et vous arrêter dans {commune}, appelez-nous. | Mettez-vous à l’abri si vous pouvez le faire sans danger, suivez la signalisation et utilisez une borne d’urgence si elle est accessible sans risque. Si vous avez pu sortir et vous arrêter en sécurité dans {commune}, appelez-nous. |
| local.py (Choisy-le-Roi) | Sur l’A86, seul un dépanneur agréé peut intervenir : utilisez une borne d’appel d’urgence. Une fois sorti, on prend le relais. | Sur l’A86, suivez la signalisation et utilisez une borne d’appel d’urgence si elle est accessible sans risque. Une fois arrêté en sécurité hors de l’autoroute, appelez-nous. |
| local.py (Créteil) | Sur l’autoroute, seul un dépanneur agréé peut intervenir : utilisez une borne d’appel d’urgence. Dès la sortie, on prend le relais. | Sur l’autoroute, suivez la signalisation et utilisez une borne d’appel d’urgence si elle est accessible sans risque. Une fois arrêté en sécurité hors de l’autoroute, appelez-nous. |
| local.py (2 autres communes) | Sur l’autoroute, utilisez une borne d’appel d’urgence : seul un dépanneur agréé peut y intervenir. / Sur l’autoroute, seul un dépanneur agréé peut intervenir : utilisez une borne d’appel d’urgence. | Sur l’autoroute, suivez la signalisation et utilisez une borne d’appel d’urgence si elle est accessible sans risque. (les deux) |
| home.py (gabarit non rendu actuellement) | idem bloc sécurité ; FAQ « Non. Sur autoroute, seul un dépanneur agréé… » | idem bloc sécurité ; FAQ alignée sur la FAQ générale (« …et sur les voies rapides concédées… ») |

**FAQ générale « Intervenez-vous sur l’autoroute ? »** (`/`, `/faq/`, `/depannage-94/`) : reformulée sur décision du pilote (21/12, 01h50), avec une source.

- Avant : « Non. Sur autoroute et sur les voies rapides concédées, seul un dépanneur agréé peut intervenir : utilisez une borne d’urgence ou contactez l’exploitant. En cas de danger immédiat, appelez le 112. »
- Après : « Non. Sur les autoroutes concédées, l’intervention est réservée aux dépanneurs agréés : utilisez une borne d’appel d’urgence, ou le 112 en cas de danger. Une fois sorti et en sécurité, appelez-nous. »
- VF ne revendique aucun agrément : la phrase décrit une règle, pas une qualité de l’entreprise.

**Sources** (consultées le 21/12/2026) :
- **DGCCRF**, ministère de l’Économie, fiche « Véhicules : que faire en cas de panne sur autoroute ? », écrite le 16/01/2026 : « Seules sont habilitées à intervenir, sur les autoroutes ou routes express, les entreprises agréées. » — https://www.economie.gouv.fr/dgccrf/les-fiches-pratiques/vehicules-que-faire-en-cas-de-panne-sur-autoroute
- **Justice.fr**, ministère de la Justice, fiche « Dépannage sur autoroute : règles et tarifs » : « Sur une autoroute concédée, seule une entreprise de dépannage agréée est autorisée à intervenir. Vous devez prévenir l’exploitant de l’autoroute qui contactera le dépanneur agréé. » — https://www.justice.fr/fiche/depannage-autoroute-regles-tarifs
- **Service-public.gouv.fr**, fiche F11056 « Dépannage sur autoroute : quelles sont les règles et les tarifs ? » — https://www.service-public.gouv.fr/particuliers/vosdroits/F11056

**Limite de la vérification.** Ces citations ont été relevées dans les extraits du moteur de recherche, pages et dates comprises. Le proxy de cette session bloque l’ouverture directe de ces sites (ENOTFOUND). Il faut les ouvrir dans un navigateur avant l’envoi du lot C.

La fiche DGCCRF parle aussi des « routes express ». La FAQ s’en tient volontairement aux « autoroutes concédées », comme la fiche Justice.fr.

## Réserve 4 — « vers la proximité de l’aéroport »

content.py `commune_lead` : « Que vous soyez vers la proximité de … » devient « Que vous soyez près de … ». Pour Orly, on ajoute « hors de son enceinte » (cohérent avec la page Orly : pas d’intervention dans l’enceinte aéroportuaire). Le même défaut existait pour Rungis.

| Page | Avant | Après |
|---|---|---|
| /depannage-orly/ | Que vous soyez vers la proximité de l’aéroport ou ailleurs dans la commune, … | Que vous soyez près de l’aéroport, hors de son enceinte, ou ailleurs dans la commune, … |
| /depannage-rungis/ | Que vous soyez vers la proximité du MIN de Rungis ou ailleurs dans la commune, … | Que vous soyez près du MIN de Rungis ou ailleurs dans la commune, … |

## Contrôles (rendu local du dépôt)

- `python3 gen.py` : OK, 57 URL.
- `audit.py` : 57 pages, 35 avertissements, tous « contenu propre faible », déjà présents avant le lot. Aucune nouvelle erreur.
- `check.js` : 57 liens, aucun manquant. Seule erreur console : GTM bloqué par le proxy de la session.
- `grep -r "seul un dépanneur agréé" dist` : 0 fichier. La FAQ reformulée (« réservée aux dépanneurs agréés ») figure sur `/`, `/faq/` et `/depannage-94/`.
- Fichiers rendus modifiés par rapport à la branche de base : **55**. Liste :

```
contact/index.html
depannage-94/index.html
depannage-ablon-sur-seine/index.html
depannage-alfortville/index.html
depannage-arcueil/index.html
depannage-batterie/index.html
depannage-boissy-saint-leger/index.html
depannage-bonneuil-sur-marne/index.html
depannage-bry-sur-marne/index.html
depannage-cachan/index.html
depannage-champigny-sur-marne/index.html
depannage-charenton-le-pont/index.html
depannage-chennevieres-sur-marne/index.html
depannage-chevilly-larue/index.html
depannage-choisy-le-roi/index.html
depannage-creteil/index.html
depannage-fontenay-sous-bois/index.html
depannage-fresnes/index.html
depannage-gentilly/index.html
depannage-ivry-sur-seine/index.html
depannage-joinville-le-pont/index.html
depannage-la-queue-en-brie/index.html
depannage-le-kremlin-bicetre/index.html
depannage-le-perreux-sur-marne/index.html
depannage-le-plessis-trevise/index.html
depannage-lhay-les-roses/index.html
depannage-limeil-brevannes/index.html
depannage-maisons-alfort/index.html
depannage-mandres-les-roses/index.html
depannage-marolles-en-brie/index.html
depannage-nogent-sur-marne/index.html
depannage-noiseau/index.html
depannage-orly/index.html
depannage-ormesson-sur-marne/index.html
depannage-perigny/index.html
depannage-rungis/index.html
depannage-saint-mande/index.html
depannage-saint-maur-des-fosses/index.html
depannage-saint-maurice/index.html
depannage-santeny/index.html
depannage-sucy-en-brie/index.html
depannage-thiais/index.html
depannage-valenton/index.html
depannage-villecresnes/index.html
depannage-villejuif/index.html
depannage-villeneuve-le-roi/index.html
depannage-villeneuve-saint-georges/index.html
depannage-villiers-sur-marne/index.html
depannage-vincennes/index.html
depannage-vitry-sur-seine/index.html
index.html
llms.txt
panne-voiture/index.html
pneu-creve/index.html
remorquage/index.html
```

## Déploiement

Pas de déploiement isolé. `/` et `/panne-voiture/` diffèrent déjà de la production. Ce lot doit être rebasé sur `claude3/vf-resync-prod`, puis regroupé avec vf-3 dans `deploiement/`. Les deux lots touchent presque les mêmes pages ; un seul envoi suffit.
