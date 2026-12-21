# Lot 0 — PR #1 Orly (page /depannage-orly/)

1 fichier(s). Source : `fichiers/` (même arborescence que `public_html/`).

| # | public_html | URL | SHA-256 attendu après envoi | SHA avant ce lot | SHA production copié le 21/12 |
|---|---|---|---|---|---|
| 1 | `public_html/depannage-orly/index.html` | /depannage-orly/ | `731ea76d0de0aa22efb55abd8ebfd01ae6e91beb99bae9bb37806f21899e6bec` | `b6935ff0a0625da58894de0b6e2d95ce7303df26a16e11a5600083e68c3d78f5` | `b6935ff0a0625da58894de0b6e2d95ce7303df26a16e11a5600083e68c3d78f5` |

## Contrôle après envoi (SHA servi = SHA attendu)

```bash
ok=0; ko=0
while read -r url attendu; do
  servi=$(curl -s -H "Cache-Control: no-cache" "https://vfdepannage.fr$url" | sha256sum | cut -d" " -f1)
  if [ "$servi" = "$attendu" ]; then ok=$((ok+1)); else ko=$((ko+1)); echo "ÉCART $url servi=$servi"; fi
  sleep 3   # la production renvoie 429 si on va trop vite
done <<'LISTE'
/depannage-orly/ 731ea76d0de0aa22efb55abd8ebfd01ae6e91beb99bae9bb37806f21899e6bec
LISTE
echo "conformes : $ok, écarts : $ko"
```
