#!/usr/bin/env bash
# Contrôles lecture seule de la production. Aucun clic, aucun message, aucune soumission.
set -u
cd "$(dirname "$0")/.."; D=preuves/$(date -u +%Y%m%d-%H%M); mkdir -p "$D"
node outils/mobile.js "$D" > "$D/mobile-resume.txt" 2>&1
sleep 60
python3 -I outils/crawl.py "$D" > "$D/crawl-resume.txt" 2>&1
echo "$D"
