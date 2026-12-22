#!/bin/bash
# Publish Fairway Ledger to the phone: bump build, rebuild, push, wait until live.
# Usage: bash deploy.sh "what changed"
set -e
cd /c/Users/malau/golf-stats
export PATH="$PATH:/c/Program Files/GitHub CLI"
OLD=$(grep -o 'const BUILD = "v[0-9]*' app.src.html | grep -o '[0-9]*$')
NEW=$((OLD+1)); TODAY=$(date +%F)
sed -i "s/const BUILD = \"v$OLD · [0-9-]*\"/const BUILD = \"v$NEW · $TODAY\"/" app.src.html
sed -i "s/fairway-ledger-v[0-9]*/fairway-ledger-v$NEW/" sw.js
python build.py | grep -q 'syntax OK' || { echo "SYNTAX ERROR - not deployed"; exit 1; }
git add -A && git commit -qm "v$NEW: ${1:-update}" && git push -q
U=https://malaughery41172.github.io/fairway-ledger/
for i in $(seq 1 40); do
  curl -s "$U?x=$RANDOM$i" | grep -q "const BUILD = \"v$NEW " && { echo "LIVE: v$NEW · $TODAY"; exit 0; }
  sleep 10
done
echo "Pushed v$NEW but Pages has not served it yet"; exit 2
