#!/usr/bin/env bash
# Lattice node — seed installer.
#
# Reads:  this repository (node-kit/).
# Writes: only ~/lattice-node (override with LATTICE_NODE_HOME).
# Network: none beyond the clone you already ran. No sudo. No telemetry.
# Reversible: rm -rf ~/lattice-node removes everything this script made.
set -euo pipefail

SRC="$(cd "$(dirname "$0")" && pwd)"
DEST="${LATTICE_NODE_HOME:-$HOME/lattice-node}"

mkdir -p "$DEST"
cp "$SRC/gatepost.py" "$SRC/gatepost" "$SRC/selftest.sh" "$DEST/"
cp "$SRC/FIRST-BOOT.md" "$SRC/MANIFEST.md" "$DEST/"
chmod +x "$DEST/gatepost"
export GATEPOST_HOME="$DEST"

"$DEST/gatepost" rules > /dev/null
"$DEST/gatepost" check \
  --action "Node genesis: seed installed by its operator" \
  --coherent yes --cost 1 --reversible yes \
  --anchor "node-kit/MANIFEST.md"
"$DEST/gatepost" verify

echo ""
echo "Node seeded at $DEST"
echo "Read FIRST-BOOT.md. The key is earned, not kept."
