# Note : remplacer le tag Google Ads AW-18586817423 et ses conversions

Rédigée le 22/12 par VF-SEO. Le propriétaire **garde le tag pour l'instant** et changera de compte Google Ads plus tard.

Cette note décrit seulement la démarche. **Rien n'a été modifié.**
- Le tag et GTM relèvent de l'équipe Mesure (`claude3/mesure-vf`).
- La consigne en vigueur reste : ne jamais modifier GTM-NQZMTQM5 ni le Consent Mode depuis le SEO.

## Où se trouve le tag aujourd'hui (constaté, non modifié)
- **HTML du site** : le 22/12, la page d'accueil en production ne contient que `GTM-NQZMTQM5`, et aucun `AW-…` (vérifié avec `curl -s https://vfdepannage.fr/ | grep -o "AW-[0-9]*\|GTM-[A-Z0-9]*"`).
- **Chargement** : le tag Google Ads est donc chargé par le conteneur GTM.
- **Comportement observé le 20/12** (`preuves/20261220-2342/`) : un `page_view` est envoyé vers `AW-18586817423` à chaque page, même sans consentement donné. C'est probablement un ping sans cookie du Consent Mode avancé.
- **Conversions configurées dans le conteneur** (appel, WhatsApp, autre) : **non relevées d'ici**. Il faut les lister dans GTM avant le changement de compte.

## Le jour du changement de compte

À faire par le propriétaire ou l'équipe Mesure, dans cet ordre.

1. **Dans le nouveau compte Google Ads**
   - Recréer chaque action de conversion avec le même nom et la même logique (par exemple : clic sur « Appeler », clic sur WhatsApp).
   - Noter le nouvel identifiant `AW-XXXXXXXXXX` et le **libellé** de chaque conversion.
   - Les conversions ne se transfèrent pas d'un compte à l'autre. L'historique et l'apprentissage des enchères automatiques repartent de zéro.
2. **Dans GTM-NQZMTQM5, en espace de travail, sans publier tout de suite**
   - Exporter d'abord le conteneur, ou noter le numéro de la version publiée : c'est le retour arrière.
   - Remplacer l'identifiant dans la balise Google (Google tag) qui porte `AW-18586817423`.
   - Mettre à jour l'identifiant et le libellé dans chaque balise de conversion Google Ads.
   - Ne pas toucher aux déclencheurs, ni aux réglages de consentement des balises, ni au Consent Mode.
   - Garder la balise « Linker de conversion » (Conversion Linker).
3. **Tester avant de publier**
   - Ouvrir l'aperçu GTM (Tag Assistant) sur https://vfdepannage.fr/.
   - Refuser, puis accepter les cookies.
   - Cliquer sur « Appeler » et sur WhatsApp.
   - Vérifier que les balises partent vers le **nouvel** identifiant et que le comportement selon le consentement est identique à avant.
4. **Publier** la version GTM, avec une description claire (par exemple « Bascule Google Ads vers AW-XXXXXXXXXX »).
5. **Contrôler dans le nouveau compte**
   - État de la balise : « Balise active ». Les conversions peuvent apparaître avec quelques heures de retard.
   - Ne parler de « conversion confirmée » qu'une fois des conversions effectivement reçues, pas sur la seule configuration.
6. **Ancien compte** : mettre en pause les campagnes et les actions de conversion. Ne pas supprimer avant d'avoir vérifié le nouveau compte.

## Ce que ce changement ne touche pas
- Le site : HTML, CSS, JS et llms.txt.
- Search Console, le sitemap, IndexNow.
- Les fiches Google Business Profile, Bing, Apple, PagesJaunes.
- Le DNS, la messagerie, les TXT Google.

## Retour arrière
Dans GTM, utiliser « Versions », choisir la version publiée avant la bascule, puis « Publier ». Il n'y a rien à faire sur le site.
