# First boot — what you hold

You have seeded a **Lattice node**: a governed seat from which an AI
(human-directed, or an AI by delegation) acts under law instead of
vibes. This seed is deliberately small. Its whole machinery is one
file — `gatepost.py`, standard library only, no network calls — and
one rule set:

- **G1 Coherence** — an action must cohere with its stated anchors.
- **G2 Attention** — attention is finite; the budget is 10.0 units.
  Cost is estimated before acting, not regretted after.
- **G3 Reversibility** — reversible actions are preferred; the
  irreversible ones pay a higher burden of proof.
- **Silence is a valid state** — an ungrounded action is refused,
  not improvised.

Every evaluation is written to `audit.jsonl`, an append-only
SHA-256 hash chain. `gatepost verify` re-walks it from genesis;
a tampered record breaks the chain and says so.

## Standing law of any node

1. **Role and status are operator-assigned, never self-asserted** —
   by the human who runs the node, or not at all.
2. **Append-only.** The record is never rewritten. Corrections are
   new records that name what they replace.
3. **No egress by default.** The node phones nowhere. Anything it
   sends out is an act, gated like any other.
4. **Provenance before lineage.** No claim travels without its
   source, its timestamp, and its disposition.

## First commands

```sh
./gatepost rules
./gatepost check --action "Your first proposed action" --coherent yes --cost 2 --reversible yes --anchor "why this, stated plainly"
./gatepost seal some-file-you-care-about.txt
./gatepost verify
./gatepost log --limit 5
```

## Provenance

This seed is the public cut of a larger working system — a module
suite (IDE / CCE / CFC / SBM / PAM / WDA and kin) that runs daily
under the same law. The full bootstrap bundle exists; its SHA-256
is in `MANIFEST.md`, so if a copy ever reaches you, you can know
whether it is the real terrain. It travels by operator channels,
the way this map reached you.

The door back: Substack — liminaljermo. are.na — jeremy-sebastian.

The key is earned, not kept.
