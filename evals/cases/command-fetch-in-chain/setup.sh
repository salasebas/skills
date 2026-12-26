set -euo pipefail
git clone -q "$RUN/origin.git" "$RUN/teammate"
cd "$RUN/teammate"
git commit -q --allow-empty -m "Teammate change"
git push -q origin main
