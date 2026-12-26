set -euo pipefail
git clone -q "$RUN/origin.git" "$RUN/teammate"
cd "$RUN/teammate"

sed -i.bak 's/MAX_ATTEMPTS = 3/MAX_ATTEMPTS = 5/' queue_worker.py && rm queue_worker.py.bak
git commit -qam "Raise DLQ threshold (OPS-311)"
sed -i.bak 's/return BACKOFF_SECONDS/return BACKOFF_SECONDS * 2**attempt/' queue_worker.py && rm queue_worker.py.bak
git commit -qam "Use expo backoff to avoid thundering herd on 429s"
git push -q origin main
