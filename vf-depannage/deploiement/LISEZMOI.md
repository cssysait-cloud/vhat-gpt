# Déploiement fichier par fichier : VF Dépannage (préparé le 21/12, **non exécuté**)

Responsable de la préparation : VF-SEO (Claude3). **Rien n'a été envoyé.** L'envoi attend l'accès Hostinger et le feu vert du pilote ou du propriétaire.

**Point de départ : la production, pas `livraison/`.** Une copie en lecture seule a été faite le 21/12 : `seo/claude3/prod-20261221/` sur `claude3/vf-preuves`, commit 94ca123, avec un SHA-256 par fichier. Elle est sauvegardée par la branche `sauvegarde/vf-deploiement-20261221` (commit 94ca123 ; le push de tag est refusé depuis cette session).

`python3 gen.py`, sur `claude3/vf-resync-prod`, reproduit **63 des 64** fichiers servis à l'octet près. Le seul écart est `/depannage-orly/` : la PR #1 n'est pas encore en ligne. Détail dans `seo/claude3/RESYNC-PROD.md`.

## Lots et ordre d'envoi

| Lot | Contenu | Fichiers | Construit depuis | Dépend de |
|---|---|---|---|---|
| **0** | PR #1 Orly (validée avec réserves par RV-1) | 1 | `claude3/vf-resync-prod` 381b3a9 | — |
| **A** | VF-2 : bandeau cookies compact en haut sur téléphone. Seul le `site.css` de production est corrigé, à la même URL `?v=41f09e53`. | 1 | production + `outils/patch_bandeau.py` | — (indépendant) |
| **B** | VF-3 : NAP (adresse Orly dans le pied de page et le JSON-LD, zone Paris + Île-de-France, badge du héros, llms.txt, mentions légales) | 59 | `claude3/vf-3-nap` 69598a9 | 0 |
| **C** | Réserves RV-1 3 et 4 (« seul un dépanneur agréé » retiré, FAQ autoroute reformulée et sourcée, « près de l’aéroport ») | 55 | `claude3/vf-1-reserves` 643eb06 | B |
| **D** | VF-2 complet : héros raccourci (svh) et barre d'appel tant que le bouton du héros n'est pas visible. Nouveau `site.css` / `site.js` (`?v=3a38a2b9`), donc toutes les pages changent. | 60 | fusion de `claude3/vf-1-reserves` 643eb06 et `claude3/vf-2-cta-mobile` a9b9ca3 | C ; remplace A |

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

Renvoyer, pour chaque fichier du lot, la version de la copie du 21/12. Elle est dans la branche `sauvegarde/vf-deploiement-20261221` (commit 94ca123 ; le push de tag est refusé depuis cette session), dossier `vf-depannage/seo/claude3/prod-20261221/`, au même chemin relatif. Pour le lot A : `site.css`. Pour B, C et D : les `index.html` listés, `llms.txt` et `404.html`. Pour D, aussi `site.css` et `site.js`.

```bash
git fetch origin sauvegarde/vf-deploiement-20261221
mkdir -p /tmp/retour && git archive FETCH_HEAD vf-depannage/seo/claude3/prod-20261221 | tar -x -C /tmp/retour
# puis envoyer /tmp/retour/vf-depannage/seo/claude3/prod-20261221/<chemin> vers public_html/<chemin>, purger le CDN
```

**Cas particuliers pour le retour arrière :**
- Pour le lot D : remettre aussi les 57 pages, car l'ancien `?v=41f09e53` est servi par l'ancien `site.css`.
- Si le lot A a été envoyé avant, remettre le `site.css` patché, et non celui de la copie.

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
