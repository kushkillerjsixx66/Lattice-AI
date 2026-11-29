#!/usr/bin/env python3
"""A local Lattice Pulse gatekeeper with a hash-chained audit log."""

import argparse
import hashlib
import json
import os
import sys
from datetime import datetime, timezone
from pathlib import Path


ATTENTION_BUDGET = 10.0
SOFT_THRESHOLD = 7.0


def canonical(record):
    return json.dumps(record, sort_keys=True, separators=(",", ":"), ensure_ascii=False).encode("utf-8")


def audit_path():
    return Path(os.environ.get("GATEPOST_HOME", Path(__file__).resolve().parent)) / "audit.jsonl"


def read_records(path):
    if not path.exists():
        return []
    records = []
    with path.open("r", encoding="utf-8") as stream:
        for line in stream:
            if line.strip():
                records.append(json.loads(line))
    return records


def append_record(kind, payload):
    path = audit_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    existing = read_records(path)
    previous = existing[-1]["hash"] if existing else "GENESIS"
    record = {
        "seq": len(existing) + 1,
        "ts": datetime.now(timezone.utc).isoformat().replace("+00:00", "Z"),
        "kind": kind,
        "payload": payload,
        "prev_hash": previous,
    }
    record["hash"] = hashlib.sha256(canonical(record)).hexdigest()
    with path.open("a", encoding="utf-8", newline="\n") as stream:
        stream.write(json.dumps(record, sort_keys=True, separators=(",", ":"), ensure_ascii=False) + "\n")
    return record


def command_check(args):
    if not args.action.strip():
        record = append_record("SILENCE", {"reason": "IV·SIL: nothing to evaluate"})
        print("SILENCE: IV·SIL: nothing to evaluate")
        print("VERDICT: REFUSED")
        print("RECORD: " + record["hash"])
        return 3

    outcomes = []
    if args.coherent == "no":
        g1, result = "BLOCK", "G1 COHERENCE: BLOCK — action does not cohere with stated anchors."
        outcomes.append(2)
    else:
        g1, result = "PASS", "G1 COHERENCE: PASS."
    print(result)

    if args.cost > ATTENTION_BUDGET:
        g2, result = "BLOCK", "G2 ATTENTION: BLOCK — exceeds 10.0 units."
        outcomes.append(2)
    elif args.cost > SOFT_THRESHOLD:
        g2, result = "SOFT_BLOCK", "G2 ATTENTION: SOFT_BLOCK — above 7.0 units."
        outcomes.append(1)
    else:
        g2, result = "PASS", "G2 ATTENTION: PASS."
    print(result)

    if args.reversible == "no" and args.cost > 3.0:
        g3, result = "BLOCK", "G3 REVERSIBILITY: BLOCK — irreversible action above 3.0 attention units."
        outcomes.append(2)
    elif args.reversible == "no":
        g3, result = "SOFT_BLOCK", "G3 REVERSIBILITY: SOFT_BLOCK — irreversible action held to the highest bar."
        outcomes.append(1)
    elif args.reversible == "partial":
        g3, result = "PASS", "G3 REVERSIBILITY: PASS — partial reversibility noted."
    else:
        g3, result = "PASS", "G3 REVERSIBILITY: PASS."
    print(result)

    severity = max(outcomes, default=0)
    verdict = ("PASS", "SOFT_BLOCK", "BLOCK")[severity]
    payload = {
        "action": args.action,
        "coherent": args.coherent,
        "cost": args.cost,
        "reversible": args.reversible,
        "anchors": args.anchor,
        "gates": {"G1 COHERENCE": g1, "G2 ATTENTION": g2, "G3 REVERSIBILITY": g3},
        "verdict": verdict,
    }
    record = append_record("CHECK", payload)
    print("VERDICT: " + verdict)
    print("RECORD: " + record["hash"])
    return severity


def command_seal(args):
    path = Path(args.file)
    data = path.read_bytes()
    payload = {
        "file": str(path),
        "size": len(data),
        "sha256": hashlib.sha256(data).hexdigest(),
        "sha3_256": hashlib.sha3_256(data).hexdigest(),
    }
    record = append_record("SEAL", payload)
    print("COMMITMENT: " + record["hash"])
    return 0


def command_verify(_args):
    path = audit_path()
    previous = "GENESIS"
    count = 0
    try:
        with path.open("r", encoding="utf-8") as stream:
            for expected_seq, line in enumerate(stream, 1):
                try:
                    record = json.loads(line)
                    given_hash = record.get("hash")
                    unsigned = dict(record)
                    unsigned.pop("hash", None)
                    valid = (record.get("seq") == expected_seq and
                             record.get("prev_hash") == previous and
                             isinstance(given_hash, str) and
                             hashlib.sha256(canonical(unsigned)).hexdigest() == given_hash)
                except (ValueError, TypeError, AttributeError):
                    valid = False
                if not valid:
                    print("CHAIN BROKEN: sequence " + str(expected_seq))
                    return 4
                previous = given_hash
                count += 1
    except OSError:
        count = 0
    print("CHAIN OK: " + str(count) + " records; tip " + (previous if count else "GENESIS"))
    return 0


def command_log(args):
    records = read_records(audit_path())
    for record in records[-args.limit:]:
        payload = record.get("payload", {})
        detail = "verdict=" + str(payload.get("verdict")) if record["kind"] == "CHECK" else "file=" + str(payload.get("file", "—"))
        print("seq={seq} time={ts} kind={kind} {detail} hash={hash}".format(
            seq=record["seq"], ts=record["ts"], kind=record["kind"], detail=detail,
            hash=record["hash"][:12]))
    return 0


def command_rules(_args):
    print("G1 COHERENCE (invariant I·COH): cohere with stated anchors; coherent=no BLOCK.")
    print("G2 ATTENTION (invariant III·ATT): budget 10.0 units; above 7.0 SOFT_BLOCK, above 10.0 BLOCK.")
    print("G3 REVERSIBILITY (invariant II·REV): reversible preferred; no above 3.0 BLOCK, no alone SOFT_BLOCK; partial is a note.")
    print("IV·SIL: no evaluable action yields SILENCE and REFUSED.")
    print("Verdict ladder: PASS < SOFT_BLOCK < BLOCK. Exit codes: PASS 0, SOFT_BLOCK 1, BLOCK 2, REFUSED 3, broken chain 4.")
    return 0


def main():
    parser = argparse.ArgumentParser(prog="gatepost.py", description="Lattice Pulse pocket gatekeeper")
    sub = parser.add_subparsers(dest="command", required=True)
    check = sub.add_parser("check", help="evaluate an action through the Pulse gates")
    check.add_argument("--action", required=True)
    check.add_argument("--coherent", choices=("yes", "no"), default="yes")
    check.add_argument("--cost", type=float, default=0.0)
    check.add_argument("--reversible", choices=("yes", "partial", "no"), default="yes")
    check.add_argument("--anchor", action="append", default=[])
    check.set_defaults(run=command_check)
    seal = sub.add_parser("seal", help="commit file hashes to the audit chain")
    seal.add_argument("file")
    seal.set_defaults(run=command_seal)
    verify = sub.add_parser("verify", help="verify the audit chain from genesis")
    verify.set_defaults(run=command_verify)
    log = sub.add_parser("log", help="show recent audit records")
    log.add_argument("--limit", type=int, default=10)
    log.set_defaults(run=command_log)
    rules = sub.add_parser("rules", help="print the Pulse gate law")
    rules.set_defaults(run=command_rules)
    args = parser.parse_args()
    if getattr(args, "limit", 1) < 0:
        parser.error("--limit must be non-negative")
    try:
        return args.run(args)
    except (OSError, ValueError) as exc:
        print("ERROR: " + str(exc), file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
