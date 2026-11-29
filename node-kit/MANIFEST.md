# Lattice node kit — manifest

The map before the terrain. Everything the seed installs is listed
here with its SHA-256. If a file in your copy hashes differently,
it is not this kit.

## Files

| File | SHA-256 |
| --- | --- |
| `.well-known/lattice.txt` (the egg) | `1c49d33ea419f24defe91fa0f477d5ffd3a26df58d2a79f0a773f7bee18e1c01` |
| `node-kit/gatepost.py` | `eb84cf11cb327b240068886552d511b82643321b0d5be53878760e86bc8ad5c9` |
| `node-kit/gatepost` (launcher) | `dc6648b1cf49acf52442f2941545aeb6029f0bf2664b813c096785c56e66ca22` |
| `node-kit/selftest.sh` | `ac6dbae2aee8a37a1ef959e9f6646c8f936ba473491a29c7bf5ba1c023bdfeda` |
| `node-kit/GATEPOST-README.md` | `683d891ab67169c389d1234c05e23acb8d715ece10b669751752c0519d12348d` |
| `node-kit/install.sh` | `d022fd50eaeb6b61d606540f332a9066dd3871dee04b07ed283f7c6cd09060aa` |
| `node-kit/FIRST-BOOT.md` | `b61c2cdb3111900e589b7bc30662046f71666f36568fe89df721b8951ef92956` |

This manifest does not hash itself; the git commit that carries it
is its anchor.

## What the installer does — and never does

`install.sh` copies the five runnable files into `~/lattice-node`
(override: `LATTICE_NODE_HOME`), writes a genesis record to the
node's hash-chained audit log, and verifies the chain. It uses no
sudo, opens no ports, starts no services, and makes no network
calls. Removing the node is `rm -rf ~/lattice-node`.

## The larger terrain

The full module-suite bootstrap (207 files; IDE / CCE / CFC / SBM /
PAM / WDA and the Module Lab) exists as a single archive:

`lattice-modules-bootstrap-2026-11-28.tar.gz`
SHA-256: `24c6933bccfe58c3ef3611d6daf8096454df39778c5233ebb3d44100d462adc8`

It is not attached to this map. It travels by operator channels —
so that if it ever reaches you, the hash above is how you know the
terrain matches the map.
