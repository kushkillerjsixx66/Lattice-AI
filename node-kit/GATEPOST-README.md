# gatepost

`gatepost.py` is a local, standard-library-only Lattice Pulse gatekeeper. It evaluates proposed actions, commits file hashes, and keeps an append-only SHA-256 hash chain in `audit.jsonl`. It makes no network calls.

## The law

- **G1 COHERENCE (invariant I·COH):** an action must cohere with its stated anchors. `--coherent no` blocks.
- **G2 ATTENTION (invariant III·ATT):** attention is finite; the budget is 10.0 units. Above 7.0 is `SOFT_BLOCK`; above 10.0 is `BLOCK`.
- **G3 REVERSIBILITY (invariant II·REV):** reversible actions are preferred. `no` with cost above 3.0 blocks; `no` alone is a soft block; `partial` is a note.
- **IV·SIL:** fabrication with no grounding is a hard failure. An empty action produces structured silence: a `REFUSED` record, without an invented assessment.

The verdict ladder is `PASS < SOFT_BLOCK < BLOCK`. Exit codes are PASS 0, SOFT_BLOCK 1, BLOCK 2, REFUSED 3, and broken chain 4. Each record hashes canonical JSON (sorted keys, compact separators, UTF-8) without its `hash` field and links to the previous record. A seal binds a file name, size, SHA-256, and SHA3-256; its record hash is the commitment.

## Use

```sh
python3 gatepost.py rules
python3 gatepost.py check --action "Publish the reviewed policy" --coherent yes --cost 4 --reversible yes --anchor "approved policy"
python3 gatepost.py check --action "Retire the legacy service" --coherent yes --cost 4 --reversible no
python3 gatepost.py seal policy.txt
python3 gatepost.py verify
python3 gatepost.py log --limit 5
```

The audit file defaults to `audit.jsonl` beside the script. Set `GATEPOST_HOME` to use another directory. `selftest.sh` exercises every command and a tamper case in temporary directories.

For the Operator — on his birthday. The key is earned, not kept.
