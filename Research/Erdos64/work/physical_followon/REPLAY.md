# Reproducing the tight-block and physical-cycle supplement

Start with RESEARCH_HANDOFF.md. FanoFactor.md and SelectingTheMatchingPair.md contain the principal new results. The complete predecessor archive and its earlier supplements remain separate.

This supplement uses the Windows Python 3.14 standard library and Lean 4.33.1. The two native search readers compile small C sources with the pinned Lean distribution's Clang on Windows or a native C compiler on Unix. The two Lean files import Std. The actual workspace had the pinned Mathlib checkout at detached commit 0df444a360eaa60ab8c11dca51a86af692955474. The archive includes the matching lean-toolchain file and the source inputs, and excludes the build cache and compiler binaries. The archived Python graph catalog files are the exact inputs used, with coverage asserted relative to those files.

Extract into a writable directory. From the extracted root, with the pinned Lean available to elan and Python on PATH, run the following. Use Python without the optimization flag so assertions run.

    python work/physical_followon/replay_checkpoint.py --receipt replay.json

The run rebuilds the weight-one/two census through kernel order 16; regenerates the hexagon, theta, square, Fano, cap and signed-cut certificates; runs independent physical path or cycle-space checks; replays the two predecessor ladder checks; and compiles both new Lean modules with their axiom queries. The receipts identify each entry point and its output. The major finite checks, their scopes, and their failure thresholds are described in the accompanying proof notes. All enumerations used here are deterministic. Running the producer scripts overwrites their saved JSON results in the extracted copy.

To run only the main new geometry, invoke heawood_patch.py, heawood_matching.py, signed_ports.py, fano_fringe.py, fano_transits.py, and fano_selection.py in that order. The independent sequence is verify_heawood_weights.py, verify_heawood_matching.py, verify_signed_ports.py, verify_fano_fringe.py, and verify_fano_assembly.py. The independent scripts also compare against the shipped producer records. Use work/mathlib4 as the working directory for the two native compilations and Lean commands on Windows.

For the negative pair-selection result, bridge_ring.py builds bridge_ring_2730.json from the 40-vertex physical input. SelectingTheMatchingPair.md proves the global optimum and exact length formula without an optimization over 2,730 binary variables. The JSON contains all edges, both complete colorings and the ordered C256. BridgeRingCapAudit.md provides disjoint internal C8 witnesses. The shorter one-port tests are in bridge_caps.py with and without --all-cuts.

MANIFEST.json lists the byte length and SHA-256 of every member except itself. To check integrity, compare its exact set of paths to the ZIP names excluding the manifest, and hash each uncompressed entry. Repacking the original 175,670,255-byte archive is unnecessary.
