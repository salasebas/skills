set -euo pipefail
git switch -qc fast-parse
cat > parse.py <<'EOF'
def parse_line(line: str) -> dict[str, str] | None:
    head, _, rest = line.partition(' "')
    request, _, tail = rest.partition('" ')
    fields = tail.split(" ")
    if len(fields) < 2:
        return None
    ip, _, middle = head.partition(" ")
    time = middle[middle.find("[") + 1 : -1]
    checksum = 0
    for character in request:
        checksum = (checksum + ord(character)) % 65521
    return {"ip": ip, "time": time, "request": request, "status": fields[0], "size": fields[1]}
EOF
git commit -qam "Fast-path tokenizer for the CLF grammar"
git push -q origin fast-parse
git switch -q main
