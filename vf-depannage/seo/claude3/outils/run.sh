#!/usr/bin/env bash
# Contrôles lecture seule de la production. Aucun clic, aucun message, aucune soumission.
set -u
cd "$(dirname "$0")/.."; D=preuves/$(date -u +%Y%m%d-%H%M); mkdir -p "$D"
python3 -I outils/crawl.py "$D" > "$D/crawl-resume.txt" 2>&1
node outils/mobile.js "$D" > "$D/mobile-resume.txt" 2>&1
for p in / /depannage-orly/ /remorquage/ /depannage-creteil/; do n=$(echo "$p" | tr -d / ); n=${n:-accueil}
  CHROME_PATH=/opt/pw-browsers/chromium timeout 240 npx -y lighthouse@12.2.1 "https://vfdepannage.fr$p" --form-factor=mobile --only-categories=performance,accessibility,best-practices,seo --chrome-flags="--headless --no-sandbox" --output=json --output-path="$D/lh-$n.json" --quiet
  python3 -c "import json,sys;j=json.load(open('$D/lh-$n.json'));a=j['audits'];print('$p',{k:round(v['score']*100) for k,v in j['categories'].items()},'LCP',a['largest-contentful-paint']['displayValue'],'CLS',a['cumulative-layout-shift']['displayValue'],'TBT',a['total-blocking-time']['displayValue'])" >> "$D/lighthouse-resume.txt" 2>&1
done
curl -s -o "$D/extime-assistance.html" -w '%{http_code}\n' https://www.extime.com/fr/paris/parking/assistance-parking > "$D/extime-status.txt"
echo "$D"
