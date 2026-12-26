set -euo pipefail
sed -i.bak "s/8000/$((20000 + RANDOM % 20000))/" config.json && rm config.json.bak
git commit -qam "Set the local port"
git push -q origin main
