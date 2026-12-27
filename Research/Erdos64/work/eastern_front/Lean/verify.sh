#!/usr/bin/env bash
# Check the exported theorems, then replay their transitive proof dependencies.
set -euo pipefail
cd "$(dirname "$0")"
lake build Eastern
lake env lean Check.lean | diff -u Check.log -
lake env lean Replay.lean | diff -u Replay.log -
echo "All axiom checks and the kernel replay matched."
