#!/bin/sh
set -eu

ROOT=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
TMP=$(mktemp -d)
trap 'rm -rf "$TMP"' EXIT HUP INT TERM
PASS=0
FAIL=0

report() {
    if [ "$1" -eq 0 ]; then
        printf 'PASS: %s\n' "$2"
        PASS=$((PASS + 1))
    else
        printf 'FAIL: %s\n' "$2"
        FAIL=$((FAIL + 1))
    fi
}

run_expect() {
    expected=$1
    label=$2
    shift 2
    set +e
    GATEPOST_HOME="$TMP/audit" python3 "$ROOT/gatepost.py" "$@" >"$TMP/out" 2>&1
    actual=$?
    set -e
    if [ "$actual" -eq "$expected" ]; then report 0 "$label"; else report 1 "$label (exit $actual, expected $expected)"; fi
}

run_expect 0 "rules command" rules
run_expect 0 "PASS check" check --action "Review grounded proposal" --coherent yes --cost 2 --reversible yes --anchor "policy"
run_expect 2 "BLOCK check" check --action "Unaligned proposal" --coherent no
run_expect 1 "SOFT_BLOCK check" check --action "High attention proposal" --cost 8
run_expect 3 "SILENCE refusal" check --action '   '
printf 'seal fixture\n' > "$TMP/fixture.txt"
run_expect 0 "seal command" seal "$TMP/fixture.txt"
set +e
GATEPOST_HOME="$TMP/audit" python3 "$ROOT/gatepost.py" verify >"$TMP/out" 2>&1
actual=$?
set -e
if [ "$actual" -eq 0 ] && grep -q '^CHAIN OK:' "$TMP/out"; then report 0 "verify CHAIN OK"; else report 1 "verify CHAIN OK"; fi
run_expect 0 "log command" log --limit 3

mkdir "$TMP/tampered"
cp "$TMP/audit/audit.jsonl" "$TMP/tampered/audit.jsonl"
python3 - "$TMP/tampered/audit.jsonl" <<'PY'
import sys
from pathlib import Path
path = Path(sys.argv[1])
data = bytearray(path.read_bytes())
data[10] = ord('X') if data[10] != ord('X') else ord('Y')
path.write_bytes(data)
PY
set +e
GATEPOST_HOME="$TMP/tampered" python3 "$ROOT/gatepost.py" verify >"$TMP/out" 2>&1
actual=$?
set -e
if [ "$actual" -eq 4 ] && grep -q '^CHAIN BROKEN:' "$TMP/out"; then report 0 "tamper detection"; else report 1 "tamper detection"; fi

printf 'RESULT: %s passed, %s failed\n' "$PASS" "$FAIL"
[ "$FAIL" -eq 0 ]
