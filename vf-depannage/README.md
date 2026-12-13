# vfdepannage.fr

**Mise en ligne et passation : lire `DOTS.md`.** Le site prêt à publier est dans `livraison/` (dossier `site/` et archive zip).

- `site/` : générateur du site statique (57 pages). Commande : `cd site/src && python3 gen.py`. Le résultat va dans `site/dist/` et n'est pas versionné.
- `seo/` : playbook, carte des mots-clés, actions client, journal, `audit.py` et `indexnow.py`.
- Agent dédié : `.claude/agents/seo-vf-depannage.md`.

Ce dossier est exclu des déploiements Vercel du dépôt (`.vercelignore`). Le site est hébergé chez Hostinger.
