# Déploiement fichier par fichier : VF Dépannage (préparé le 21/12, **exécuté le 21/12** vers 12 h 20 UTC par le pilote)

Responsable de la préparation : VF-SEO (Claude3). **Rien n'a été envoyé.** L'envoi attend l'accès Hostinger et le feu vert du pilote ou du propriétaire.

**Point de départ : la production, pas `livraison/`.** Une copie en lecture seule a été faite le 21/12 : `seo/claude3/prod-20261221/` sur `claude3/vf-preuves`, commit 94ca123, avec un SHA-256 par fichier. Elle est sauvegardée par la branche `sauvegarde/vf-deploiement-20261221` (commit 94ca123 ; le push de tag est refusé depuis cette session).

`python3 gen.py`, sur `claude3/vf-resync-prod`, reproduit **63 des 64** fichiers servis à l'octet près. Le seul écart est `/depannage-orly/` : la PR #1 n'est pas encore en ligne. Détail dans `seo/claude3/RESYNC-PROD.md`.

## Lots et ordre d'envoi

| Lot | Contenu | Fichiers | Construit depuis | Dépend de |
|---|---|---|---|---|
| **0** | PR #1 Orly (validée avec réserves par RV-1) | 1 | `claude3/vf-resync-prod` 381b3a9 | — |
| **A** | VF-2 : bandeau cookies compact en haut sur téléphone. Seul le `site.css` de production est corrigé, à la même URL `?v=41f09e53`. | 1 | production + `outils/patch_bandeau.py` | — (indépendant) |
| **B** | VF-3 : NAP (adresse Orly dans le pied de page et le JSON-LD, zone Paris + Île-de-France, badge du héros, llms.txt, mentions légales) et retrait de « selon disponibilité » sur /depannage-94/, /faq/ et /remorquage/. Preuve : `lot-b-vf3-nap/PREUVE.md` | 59 | `claude3/vf-3-nap` 8b6cab9 | 0 |
| **C** | Réserves RV-1 3 et 4 (« seul un dépanneur agréé » retiré, FAQ autoroute reformulée et sourcée, « près de l’aéroport ») | 56 | `claude3/vf-1-reserves` 5893bae | B |
| **D** | VF-2 complet : héros raccourci (svh) et barre d'appel tant que le bouton du héros n'est pas visible. Bouton Refuser au même style qu’Accepter (décision UX, option b). Nouveaux `site.css` et `site.js` (`?v=3a38a2b9`), donc **58 fichiers HTML** changent (57 pages + 404.html). | 60 | fusion de `claude3/vf-1-reserves` 5893bae et `claude3/vf-2-cta-mobile` 91a5d84 | C ; remplace A |

**Envoi minimal conseillé :**
- **A tout de suite.** Le bandeau masque Appeler et WhatsApp en production. Un seul fichier, aucune page HTML touchée.
- **0, puis B et C ensemble.** Ce sont presque les mêmes pages : on envoie l'état C (les fichiers de `lot-c` par-dessus ceux de `lot-b`).
- **D seulement après les captures d'aperçu.**

Chaque dossier `lot-*/` contient :
- `fichiers/` : les fichiers finaux, dans la même arborescence que `public_html/` ;
- `MANIFEST.md`, avec pour chaque fichier :
  - son chemin `public_html/…` ;
  - son URL ;
  - le SHA attendu après envoi ;
  - le SHA attendu avant ce lot ;
  - le SHA en production au 21/12 ;
  - le script curl de contrôle.

## Verdicts RV-1 (état au 21/12, vagues 2 à 5)

| Lot | Verdict actuel | Vérifié sur | Historique et suites données |
|---|---|---|---|
| 0 (Orly PR #1) | **Validé avec réserves** | vague 3 (b59fc33) | — |
| A (bandeau, `site.css` seul) | **Validé avec réserves** | vagues 2 et 3 | Peut partir seul (bb3284c1 → 6ab49996). `__pycache__` retiré (c347d01). Cache de 30 jours : voir ci-dessous. |
| B (NAP) | **Validé avec réserves** | vague 4 (035f1bc) | Refusé en vague 2 sur f6f8212 (ancienne base), puis reconstruit depuis 8b6cab9 sur la resync. Titre, H1, canonical et robots identiques à la production sur les 59 fichiers. SHA justes. |
| C (réserves RV-1) | **Validé avec réserves** | vague 4 (035f1bc) | SHA justes. |
| D (CTA + Refuser/Accepter au même style) | **Validé avec réserves** | vagues 4 et 5 (0db240a) | 60 SHA justes. Appeler et WhatsApp restent cliquables bandeau ouvert, à 320, 390 et 1280 px et sur iPhone 13. Consent Mode et GTM identiques à la production. |
| Dossiers `retour/` (tous les lots, plus `retour-si-lot-A`) | **Validés**, 0 écart | vague 5 (0db240a) | — |

**Réserve reportée (hors lots actuels).** Pour atteindre Refuser au clavier, il faut 51 tabulations sur mobile et 96 sur ordinateur, car le bandeau est en fin de HTML. C'était déjà le cas en production. Elle sera traitée dans un lot séparé, plus tard : voir `seo/claude3/TICKET-BANDEAU-CLAVIER.md` (branche `claude3/vf-preuves`).

**Cache du CSS.** `site.css` est servi avec un cache navigateur de 30 jours. Le lot A garde la même URL (`?v=41f09e53`) : après purge du CDN, les nouveaux visiteurs reçoivent le correctif, mais un visiteur déjà venu peut garder l’ancien CSS jusqu’à 30 jours. Ce visiteur a en général déjà fait son choix sur le bandeau, qui ne réapparaît donc pas. **Le lot D, qui change l’empreinte (`?v=3a38a2b9`), est nécessaire pour que tous les visiteurs aient le CSS à jour.**

Chaque dossier de lot contient aussi `DIFF.md`, le diff texte fichier par fichier, avec l’état d’avant le lot comme référence.

## Avant d'envoyer

1. **Sauvegarde Hostinger** du site (gestionnaire de fichiers → `public_html`, archive téléchargée). La copie du 21/12 sert aussi de référence pour un retour arrière fichier par fichier.
2. **Vérifier que la production n'a pas changé depuis le 21/12** : relancer `python3 seo/claude3/outils/copie_prod.py <dossier>` (3 s entre requêtes), puis `python3 seo/claude3/outils/compare_prod.py <dossier> <copie du 21/12>`. Si un SHA a bougé, **ne rien envoyer** et refaire la resync.

## Après chaque lot

- **Purger le cache CDN Hostinger.** C'est indispensable pour le lot A : même URL, et cache navigateur de 30 jours sur le CSS.
- **Lancer le bloc curl du `MANIFEST.md` du lot.** Attendu : « écarts : 0 ».
- **Contrôles ciblés :**

```bash
U=https://vfdepannage.fr; H='Cache-Control: no-cache'
# Lot 0
curl -s -H "$H" $U/depannage-orly/ | grep -c 'interphone du parking'                       # ≥ 1
# Lot A
curl -s -H "$H" "$U/site.css?v=41f09e53" | grep -c 'top:calc(var(--hdr) + 4px)'            # 1
# Lot B
curl -s -H "$H" $U/ | grep -c '13 rue du 11 Novembre 1918'                                 # ≥ 1
curl -s -H "$H" $U/ | grep -c '"addressLocality": "Ablon-sur-Seine"'                        # 0
curl -s -H "$H" $U/llms.txt | grep -c 'Orly'                                                # ≥ 1
# Lot C
curl -s -H "$H" $U/depannage-rungis/ | grep -c 'seul un dépanneur agréé'                    # 0
curl -s -H "$H" $U/faq/ | grep -c 'réservée aux dépanneurs agréés'                            # ≥ 1
curl -s -H "$H" $U/depannage-orly/ | grep -c 'près de l’aéroport, hors de son enceinte'     # 1
# Lot D
curl -s -H "$H" $U/ | grep -c 'site.css?v=3a38a2b9'                                         # 1
# Tous
curl -s -o /dev/null -w '%{http_code}\n' $U/                                                # 200
curl -s -H "$H" $U/ | grep -c 'GTM-NQZMTQM5'                                                # inchangé, ≥ 1
```

- **Sur téléphone (390 px), vérifier à la main :**
  - Appeler et WhatsApp sont visibles et cliquables avec le bandeau ouvert ;
  - Refuser et Accepter ferment le bandeau ;
  - le bandeau ne revient pas après rechargement.

## Retour arrière

**Principe : on annule un lot en renvoyant l’état AVANT ce lot, pas la copie de production du 21/12.** Renvoyer la copie du 21/12 annulerait aussi les lots envoyés avant (par exemple B et C en annulant D).

Chaque lot a donc un dossier `retour/`, dans la même arborescence que `public_html/`. Il contient, pour chaque fichier envoyé, sa version d’avant le lot, celle de la colonne « SHA avant ce lot » du `MANIFEST.md`.

| Pour annuler… | Renvoyer | Contenu de `retour/` |
|---|---|---|
| D seul | `lot-d-vf2-cta/retour/` | Pour 55 pages, la sortie de C (les 55 HTML du lot C ; son 56ᵉ fichier, `llms.txt`, n’est pas touché par D). Pour `404.html`, `mentions-legales/` et `plan-du-site/`, la sortie de B, que C ne touche pas. Plus `site.css` et `site.js` de production (bb3284c1 et 7f16f522). **Si le lot A est en ligne**, prendre `lot-d-vf2-cta/retour-si-lot-A/site.css` (6ab49996, patché) à la place du `site.css` de `retour/`. |
| C seul (D pas envoyé) | `lot-c-reserves-rv1/retour/` | la sortie de B |
| B seul (C et D pas envoyés) | `lot-b-vf3-nap/retour/` | la production, avec la page Orly du lot 0 |
| 0 | `lot-0-orly-pr1/retour/` | la page Orly servie le 21/12 (b6935ff0) |
| A | `lot-a-vf2-bandeau/retour/` | le `site.css` servi le 21/12 (bb3284c1) |

Annuler plusieurs lots : on les annule dans l’ordre inverse de l’envoi (D, puis C, puis B…). Après chaque retour, on purge le CDN et on relance le bloc curl du `MANIFEST.md` en remplaçant le « SHA attendu » par le « SHA avant ce lot ».

Retour complet à l’état du 21/12, tous lots annulés : la copie de production est conservée sur la branche `sauvegarde/vf-deploiement-20261221` (commit 94ca123, dossier `vf-depannage/seo/claude3/prod-20261221/`).

```bash
git fetch origin sauvegarde/vf-deploiement-20261221
mkdir -p /tmp/retour && git archive FETCH_HEAD vf-depannage/seo/claude3/prod-20261221 | tar -x -C /tmp/retour
```

## Hors périmètre (non touché)

- GTM-NQZMTQM5, Consent Mode (logique, texte, poids égal des deux boutons) ;
- DNS, messagerie, enregistrements TXT Google ;
- fiches Google et autres annuaires ;
- code de mesure (équipe Mesure, `claude3/mesure-vf`).

## Regénérer les lots

```bash
python3 -I vf-depannage/deploiement/outils/generer_lot.py AVANT/ APRES/ COPIE_PROD/ vf-depannage/deploiement/lot-x --titre "…"
```

AVANT et APRES sont des sorties `site/dist` de `python3 gen.py` sur les branches citées. Pour 0 et A, AVANT est la copie de production.
