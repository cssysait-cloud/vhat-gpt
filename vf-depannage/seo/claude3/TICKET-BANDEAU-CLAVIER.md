# Ticket (à planifier, non appliqué) : atteindre Refuser/Accepter au clavier

**Origine :** réserve 1 de RV-1, vague 5 (21/12), sur le lot D (0db240a).
**Statut :** note préparatoire. **Aucun code modifié.** À traiter dans un lot séparé, après la mise en ligne des lots 0, A, B, C et D. Ne touche à aucun lot actuel.

## Constat

- Le bandeau (`COOKIES` dans `gen.py`) est injecté en **fin de `<body>`**, après le pied de page (ligne 244 de `gen.py`).
- Pour l'atteindre au clavier depuis le haut de la page, il faut **51 tabulations sur mobile et 96 sur ordinateur** (mesure RV-1). C'était déjà le cas en production : ce n'est pas une régression des lots actuels.
- Le bandeau est non modal : `role="dialog"` sans `aria-modal`, et sans gestion du focus. Il apparaît 1,2 s après le chargement, sans que le focus y soit déplacé.
- Les autres usages ne sont pas gênés : Appeler et WhatsApp restent atteignables en 4 et 5 tabulations, et cliquables bandeau ouvert (vérifié par RV-1).

## Options

| # | Option | Effet clavier | Risques / points d'attention |
|---|---|---|---|
| 1 | **Bandeau placé plus tôt dans le HTML** : juste après le lien d'évitement « Aller au contenu », avant l'en-tête. Présentation inchangée, car il reste en `position:fixed`. | Refuser à environ 2 à 3 tabulations | Faible. Le DOM change, pas le visuel. L'ordre de lecture des lecteurs d'écran fait passer le bandeau avant le menu : acceptable pour un choix de consentement, qui doit être fait tôt. Vérifier que `aria-live` ne répète pas l'annonce. Toutes les pages changent. |
| 2 | **Lien d'évitement dédié**, « Choisir pour les cookies », visible au focus, à côté de « Aller au contenu » et affiché seulement quand le bandeau est ouvert. | 2 tabulations, puis Entrée, puis focus sur Refuser | Un deuxième lien d'évitement à gérer, à masquer une fois le choix fait. Un peu plus de JS. |
| 3 | **Focus déplacé sur le bandeau à son apparition** (par exemple sur le texte ou sur Refuser). | 0 tabulation | Vole le focus pendant la navigation, après 1,2 s : déconseillé par les critères 2.4.3 et 3.2.1 du WCAG s'il n'est pas déclenché par l'utilisateur. Risque de gêner Appeler. **Non recommandé.** |
| 4 | **Raccourci « Cookies » dans l'en-tête**, en plus de celui du pied de page, qui ouvre le bandeau et y met le focus. | Environ 5 tabulations | Ajoute un élément au menu. Ne règle pas le premier affichage. |

**Recommandation : option 1**, éventuellement complétée par la 2.
- C'est le changement le plus simple et le plus sûr : le contenu ne bouge pas, seul l'emplacement dans le HTML change.
- Il garde l'égalité visuelle Refuser / Accepter validée (option b UX).
- Il ne touche ni au Consent Mode, ni à GTM-NQZMTQM5, ni au texte légal.
- Tant que le choix n'est pas fait, Appeler et WhatsApp restent accessibles : 2 à 3 tabulations de plus, à mesurer.

## Contrôles à prévoir pour ce futur lot

- **Clavier**, à 320, 390 et 1280 px :
  - nombre de tabulations jusqu'à Refuser, Accepter, Appeler et WhatsApp, avant et après ;
  - Entrée sur Refuser enregistre `vf-consent=denied` et ferme le bandeau.
- **Lecteur d'écran** (VoiceOver iOS, NVDA) : annonce unique du bandeau, ordre de lecture.
- **Visuel :** aucune différence aux captures 375, 390 et 1280 px. `site.css` est inchangé si seul le HTML bouge.
- **Mesure :** dataLayer et appels de consentement identiques. À faire valider par l'équipe Mesure (`claude3/mesure-vf`), puisque le gabarit de chaque page change.
- **Déploiement :** 58 fichiers HTML. Même méthode que `deploiement/` (manifeste, `retour/`).

## Hors périmètre

Pas de changement de logique ou de texte du consentement. Le bouton « Accepter » ne doit pas être mis davantage en avant.
