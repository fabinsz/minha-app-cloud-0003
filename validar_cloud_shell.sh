#!/usr/bin/env bash
set -euo pipefail

cd -- "$(dirname -- "$0")"

python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt

PORT=8080 .venv/bin/python app.py >servidor.log 2>&1 &
servidor=$!
trap 'kill "$servidor" 2>/dev/null || :; wait "$servidor" 2>/dev/null || :' EXIT

url="http://localhost:8080"
for tentativa in {1..30}; do
    if ! kill -0 "$servidor" 2>/dev/null; then
        cat servidor.log >&2
        exit 1
    fi
    if curl -fsS "$url/health" 2>/dev/null | grep -q 'aluno-0003'; then
        break
    fi
    sleep 0.2
done

evidencia="curl_lab1_0003.txt"
{
    printf '%s\n' '$ curl -v http://localhost:8080/health'
    curl -v "$url/health"
    printf '\n%s\n' '$ curl -v -X PUT http://localhost:8080/itens/1 -H "Content-Type: application/json" -d "{}"'
    curl -v -X PUT "$url/itens/1" -H "Content-Type: application/json" -d '{}'
} 2>&1 | tee "$evidencia"

grep -Eq '^< HTTP/[0-9.]+ 200' "$evidencia"
grep -Eq '^< HTTP/[0-9.]+ 400' "$evidencia"
grep -Eqi '^< X-Aluno-Id: aluno-0003' "$evidencia"
