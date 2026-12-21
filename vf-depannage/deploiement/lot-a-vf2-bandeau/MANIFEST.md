# Lot A — VF-2 bandeau cookies (site.css seul, même URL)

1 fichier(s). Source : `fichiers/` (même arborescence que `public_html/`).

| # | public_html | URL | SHA-256 attendu après envoi | SHA avant ce lot | SHA production copié le 21/12 |
|---|---|---|---|---|---|
| 1 | `public_html/site.css` | /site.css | `6ab49996b4e69dfd61ad36bd374ce15ba2256951d641a65d5b8d9e34fd5a6a2c` | `bb3284c14c43d57d14dff7e536a21bf592c6dbf2954092eda9dc0bcc4487705d` | `bb3284c14c43d57d14dff7e536a21bf592c6dbf2954092eda9dc0bcc4487705d` |

## Contrôle après envoi (SHA servi = SHA attendu)

```bash
ok=0; ko=0
while read -r url attendu; do
  servi=$(curl -s -H "Cache-Control: no-cache" "https://vfdepannage.fr$url" | sha256sum | cut -d" " -f1)
  if [ "$servi" = "$attendu" ]; then ok=$((ok+1)); else ko=$((ko+1)); echo "ÉCART $url servi=$servi"; fi
  sleep 3   # la production renvoie 429 si on va trop vite
done <<'LISTE'
/site.css 6ab49996b4e69dfd61ad36bd374ce15ba2256951d641a65d5b8d9e34fd5a6a2c
LISTE
echo "conformes : $ok, écarts : $ko"
```
