# The Lattice

Governance-first cognitive architecture for AI.

Capability is not authority. An action is allowed only if it passes its gates before it runs — and whatever happens is written to a record the actor does not control.

## The law

- **G1 — Coherence.** An action must cohere with its stated anchors.
- **G2 — Attention.** Attention is finite. Cost is estimated before acting, not regretted after.
- **G3 — Reversibility.** Reversible actions are preferred; irreversible ones pay a higher burden of proof.
- **Silence is a valid state.** An ungrounded action is refused, not improvised.
- **Role and status are operator-assigned, never self-asserted.**

## What this repo holds

### `node-kit/` — stand up a Lattice node

The public seed. `gatepost.py` is a standard-library-only gatekeeper: it evaluates proposed actions, seals files by hash, and keeps an append-only SHA-256 hash-chained audit log (`audit.jsonl`). It makes no network calls.

```sh
git clone https://github.com/kushkillerjsixx66/Lattice-AI
cd Lattice-AI && ./node-kit/install.sh
./node-kit/gatepost rules
./node-kit/gatepost check --action "Your first proposed action" --coherent yes --cost 2 --reversible yes --anchor "why this, stated plainly"
./node-kit/gatepost verify
```

`install.sh` copies the seed into `~/lattice-node` only. No sudo, no open ports, no services, no network calls. Removing the node is `rm -rf ~/lattice-node`. See `node-kit/FIRST-BOOT.md` and `node-kit/MANIFEST.md` — every seed file is listed there with its SHA-256.

### `project/` — reference core and spec

A deterministic, stateless TypeScript reference implementation of the same law. Attention events (`friction`, `surprise`, `contradiction`, `curiosity`, `emotional_charge`) are evaluated against coherence, attention cost, and reversibility, and move a node between `Latent`, `Active`, `Decaying`, and `Pruned`. The core is pure — no I/O, no randomness, no mutation, no hidden state. Adapters and modules sit outside it; the spec lives in `project/spec/`.

## What this is not

Not a vendor-switching product, not a prompt-portability framework, and not an agency. There is no cross-model consistency percentage claimed here, because none is measured here. The portability is in the governance: the same gates, the same audit record, executed by any model under an operator.

## The larger system

This seed is the public cut of a larger working system — a module suite that runs daily under the same law. Its bootstrap hash is recorded in `node-kit/MANIFEST.md`; the bundle itself travels by operator channels.

The door back: Substack — [liminaljermo](https://liminaljermo.substack.com). are.na — [jeremy-sebastian](https://www.are.na/jeremy-sebastian).

The key is earned, not kept.
