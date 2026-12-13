# Pour Dots : mise en ligne et suivi SEO de vfdepannage.fr

Bonjour Dots. Ce dossier contient tout ce qu'il faut pour mettre en ligne le nouveau site de VF Dépannage et prendre le relais du SEO.

Le site est **terminé et vérifié**. Il ne reste que la mise en ligne sur le domaine et les actions sur les comptes Google.

## 1. Ce qui est livré

| Élément | Où |
|---|---|
| Site prêt à publier (57 pages statiques, HTML/CSS/JS, aucun serveur à installer) | `vf-depannage/livraison/site/` |
| Le même site en archive | `vf-depannage/livraison/vfdepannage-site-production.zip` |
| Source et générateur (`python3 gen.py` reconstruit `site/dist/`) | `vf-depannage/site/` |
| Playbook SEO, mots-clés, actions client, journal, scripts d'audit et IndexNow | `vf-depannage/seo/` |
| Agent SEO dédié (mission et règles) | `.claude/agents/seo-vf-depannage.md` |
| Aperçu actuel, volontairement non indexable | https://bustling-paleturquoise-otter-30.hostingersite.com |

Le site inclut déjà :
- le conteneur Google Tag Manager `GTM-NQZMTQM5`, avec Consent Mode v2 et un bandeau cookies ;
- la balise de validation Google ;
- `robots.txt` (robots IA de réponse autorisés, robots d'entraînement refusés), `llms.txt` et `sitemap.xml` ;
- un `.htaccess` qui gère les 301 de www et de `/index.html`, le cache et la page 404 ;
- les données structurées JSON-LD ;
- les images en AVIF/WebP ;
- la clé IndexNow.

## 2. Situation actuelle (13/12/2026)

- **Hébergeur** : Hostinger. Commande `1010391114` (Unlimited Web Hosting), compte d'hébergement `u836939301`.
- **vfdepannage.fr** est encore servi par l'**ancien site Hostinger Horizons** (AI Builder). Le domaine y est attaché, et l'API Hostinger refuse de le rattacher ailleurs avec « Domain is already hosted ».
- **DNS chez Hostinger** : `@` en ALIAS et `www` en CNAME vers le CDN Hostinger, plus **deux TXT `google-site-verification`**.
- **Search Console** : la propriété Domaine `sc-domain:vfdepannage.fr` est validée. Elle est lisible via Windsor.ai (connecteur `searchconsole`). Point de départ : 3 impressions et 0 clic sur 3 mois.
- **Fiche Google Business Profile** : introuvable à ce jour, probablement inexistante.

## 3. Mise en ligne, étape par étape

1. **Libérer le domaine.** Dans hPanel → Sites web → site Horizons `vfdepannage.fr` → réglages → Domaine → **déconnecter** (ou passer sur l'adresse temporaire).
   - **Ne pas supprimer** le site Horizons.
   - **Ne pas toucher** aux TXT `google-site-verification`.
2. **Créer le site sur l'hébergement.** hPanel → Sites web → Ajouter un site → site vide, domaine `vfdepannage.fr`, sur la commande `1010391114`. Par API : `hosting_websites_create`, puis attendre `hosting_websites_list-setups` à `completed`.
3. **Publier.** Au choix :
   - `hostinger up vf-depannage/livraison/site --domain vfdepannage.fr --yes --format json` (CLI Hostinger) ;
   - ou envoyer `livraison/vfdepannage-site-production.zip` dans `public_html` (Gestionnaire de fichiers → Importer → Extraire). `index.html` et `.htaccess` doivent être **directement** dans `public_html` ;
   - ou par API : `hosting_files_generate-upload-url`, envoi TUS du zip, `hosting_websites_deploy-static-site-archive` avec `archive_path`, puis `hosting_jobs_status`.
4. **SSL** : vérifier que le certificat est actif pour `vfdepannage.fr` et `www.vfdepannage.fr`.
5. **Vérifier**. Chaque ligne doit donner le résultat indiqué :
   ```
   curl -sI https://vfdepannage.fr/ | grep -i x-powered      # rien (plus "Hostinger Horizons")
   curl -s -o /dev/null -w "%{http_code}" https://vfdepannage.fr/depannage-creteil/   # 200
   curl -sI https://www.vfdepannage.fr/ | grep -i location   # 301 vers https://vfdepannage.fr/
   curl -s -o /dev/null -w "%{http_code}" https://vfdepannage.fr/nexiste-pas/         # 404
   curl -s https://vfdepannage.fr/robots.txt | head -3       # User-agent: * … Allow: /
   curl -s https://vfdepannage.fr/sitemap.xml | grep -c "<loc>"   # 57
   ```
   Contrôler aussi qu'aucune page ne contient `noindex`, et que les deux TXT `google-site-verification` sont toujours dans la zone DNS.
6. **Prévenir les moteurs.**
   - Search Console → Sitemaps → `sitemap.xml`.
   - Inspection de l'URL → Demander une indexation, dans cet ordre : `/`, `/remorquage/`, `/depannage-batterie/`, `/pneu-creve/`, `/panne-voiture/`, `/depannage-94/`, `/depannage-ablon-sur-seine/`, `/depannage-villeneuve-le-roi/`, `/depannage-orly/`, `/depannage-creteil/`. La limite est d'environ 10 par jour.
   - Bing / IndexNow : `python3 vf-depannage/seo/indexnow.py`.
7. **Noter la mise en ligne** dans `vf-depannage/seo/JOURNAL.md`.

L'aperçu `bustling-paleturquoise-otter-30.hostingersite.com` peut ensuite être supprimé. Il est en `noindex`, donc il ne gêne pas en attendant.

## 4. Après la mise en ligne : SEO, par ordre d'impact

Lire d'abord `seo/PLAYBOOK.md`, qui explique pourquoi.

1. **Créer la fiche Google Business Profile** avec le client. Elle demande sa validation : vidéo, appel ou courrier.
   - Établissement de zone, sans adresse publique.
   - Catégorie principale alignée sur le top 3 local.
   - Nom réel, sans mot-clé ajouté.
   - Téléphone **07 43 77 19 99**.
   - Site `https://vfdepannage.fr/`.
   - Horaires réels : 24h/24 seulement si c'est vrai.
   - Puis la relier à Windsor.ai (connecteur `google_my_business`) pour le suivi.
2. **Avis** : demander un avis après chaque intervention, répondre à tous les avis.
3. **Citations**, avec un nom et un numéro identiques partout : Bing Places, Apple Business Connect, PagesJaunes, Waze, Mappy, Facebook.
4. **Liens locaux** : garages partenaires, CCI du Val-de-Marne, annuaires des mairies, club sponsorisé, presse locale.
5. **Contenu** :
   - Thiais n'a pas encore sa section « en détail » (`site/src/local.py`).
   - Les autres communes sont à enrichir **uniquement avec des faits vérifiables** ou fournis par le client. Mesure avec `python3 seo/audit.py --communes`.
6. **Chaque semaine** : Search Console, puis un seul changement, puis audit, puis une ligne dans le journal. Une tâche planifiée Claude le fait déjà chaque lundi sur la branche GitHub, sans rien déployer.

## 5. Règles à respecter

- Ne jamais inventer d'avis, d'intervention, de délai, de prix ni de fait local.
- Pas de pages « ville » générées en série.
- NAP figé : « VF Dépannage », 07 43 77 19 99, base Ablon-sur-Seine (94480).
- Ne pas modifier GTM `GTM-NQZMTQM5`, le Consent Mode ni les TXT de validation Google.
- Une modification à la fois sur la fiche Google, puis 1 à 2 semaines d'attente avant la suivante.

## 6. Ce que le client doit encore fournir

Voir `seo/ACTIONS-CLIENT.md` :
- le SIRET, la forme juridique et le responsable de publication, pour les mentions légales ;
- les horaires réels ;
- de vraies photos ;
- la validation de la fiche Google.
