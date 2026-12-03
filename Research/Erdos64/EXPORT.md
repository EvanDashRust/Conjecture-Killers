# Erdős #64 research export

The question asks whether every finite nonempty simple undirected graph of minimum degree at least three contains a simple cycle of length $2^k$ for some integer $k\ge 2$. No complete proof or certified counterexample is claimed. [Canonical statement](https://www.erdosproblems.com/64)

## Research

- The December 2 handoff describes the earlier proof chain, the rooted census, exact graph constructions, negative experiments and remaining obligations. [Research handoff](RESEARCH_HANDOFF.md) · [Proof and experiment index](handoff-2026-12-02/PROOF_AND_EXPERIMENT_INDEX.md)
- Later written arguments address high girth and expansion, weighted crossing kernels, physical cycle calibration on walls and the role of exterior connections. Each theorem states its graph and degree hypotheses. [High girth](work/shore_push/HighGirthPhysicalCalibration.md) · [Weighted crossing kernels](work/shore_push/HeavyLinkTerminalRigidity.md) · [Bounded-stretch walls](work/shore_push/BoundedStretchWall.md)
- The modular one-apex example has no dyadic cycle, but its arm interiors have degree two. It tests an intermediate lifting claim. [Construction and certificate](work/shore_push/ApexModularWall.md)
- Lean 4.33.1 checked the exact terminal-path closure and recurring-residue interval lemmas. Their printed axiom sets are `propext`, `Classical.choice` and `Quot.sound`. The full wall and expansion arguments have written proof reviews. [Lean source](work/shore_push/TerminalProgression.lean) · [Kernel output](work/shore_push/TerminalProgression.verification.log) · [Earlier verification record](handoff-2026-12-02/VERIFICATION.md)

Two of the latest written proofs extend the wall estimates to bounded mean physical stretch and give a degree-preserving descent for groups supported directly on horizontal rows. Both received independent written review. The full graph arguments have no Lean replay. [Mean-stretch proof](work/shore_push/MeanStretchWallDescent.md) · [Anchor identification proof](work/shore_push/AnchorFusionDescent.md)

For every fixed odd prime $p$, a globally least counterexample containing a wall of side $t$ with every link stretched to $p$ edges must have order at least $c_p t^3$. The proof allows unbounded degrees. It gives a smaller graph of minimum degree three when the bound fails. The two simultaneous identifications and the physical return paths received independent written review. [Two-anchor proof](work/shore_push/PrimeWallTwoAnchorDescent.md)

The latest extension allows different physical lengths on the wall links. If their sum is at most $At^2$ and none is divisible by four, a globally least counterexample containing this wall of side $t$ has order at least $c_A t^3$. The general proof received independent written review. Its finite geometry checker verifies 2,376 physically simple returns, including twenty exact dyadic examples. [Weighted proof](work/shore_push/WeightedWallAnchorReturn.md) · [Attachment and uniform-length argument](work/shore_push/FailedWallCapFusion.md) · [Executable check](work/shore_push/weighted_anchor_return_check.py)

When links divisible by four are allowed but none is divisible by eight, a failure of the cubic order bound forces a small, genuine two-edge shore. Its terminal-path restrictions yield an order bound of $c t^{5/2}$ for the stated prime-power wall families. The written proofs use global leastness among all minimum-degree-three graphs. [Two-edge shore](work/shore_push/ShortArmTwoEdgeShore.md) · [Twelve-stretch construction](work/shore_push/TwelveStretchCapMonitor.md) · [Weighted returns](work/shore_push/WeightedThreePrimaryReturn.md) · [Odd-prime theorem and modulus-56 countermodel](work/shore_push/ShortArmPrimeField.md)

Pinned Lean 4.33.1 and a separate kernel replay checked eight finite residue theorems, with transitive axioms `propext` and `Quot.sound`. The proofs concerning physical wall paths are written arguments. [Lean source](work/shore_push/ShortArmResidues.lean) · [Kernel log](work/shore_push/ShortArmResidues.verification.log) · [Portable Lean replay](work/shore_push/replay_short_arm_residues.py) · [Modulus-24 test](work/shore_push/short_arm_mod24.py) · [Odd-field elimination](work/shore_push/short_arm_prime_field.py)

The physical incidences at a two-edge shore now give a cubic order bound for every bounded-mean wall with no link length divisible by eight. The odd prime divisors are unrestricted. The supporting calculations and the wall-free consequence for an expanding core are in the linked sources. The elementary packing result also applies when a site's only recovered arm has some larger dyadic length. These graph-level proofs are written. [Wall theorem](work/shore_push/EightFreeWallDescent.md) · [Joint two-pole comparison](work/shore_push/ShortArmPhysicalIncidences.md) · [Expanding cores](work/shore_push/MarkedExpandingCores.md) · [Dyadic arm packing](work/shore_push/DyadicArmPacking.md) · [Parallel rail choices](work/shore_push/DyadicArmParallelRails.md) · [Prime-three finite check](work/shore_push/short_arm_three_band.py)

An exact comparison with three parallel copies rules out an odd common divisor of the transit lengths in the stated three-piece configuration. The test uses global leastness and fully satisfied interior degrees and needs no expansion. A separate expanding-core construction handles arbitrary odd switch weights with bounded common-hub arms. These graph arguments received written review. [Three-piece comparison](work/shore_push/ThreeParallelHubComparison.md) · [Marked stations](work/shore_push/MarkedStationExpanderDescent.md) · [Complete pieces at a hub](work/shore_push/CompleteHubSlotComparison.md) · [Adjustable chains](work/shore_push/DyadicArmAdjustableChains.md) · [Expanding subdivisions](work/shore_push/DyadicArmsOnExpandingSubdivisions.md)

## Restore the evidence

The source tree exposes the principal human-readable files. The numbered archive parts also include datasets, proof certificates, execution records and the earlier versions needed for independent replay. The first archive is the independently reviewed 175,670,255-byte checkpoint with SHA-256 `b242719cea12e8f667873063e6427631e6efdf6c5927ce2292c245a302bec4a7`. The second contains additional and updated files. The third adds the subsequent wall proofs and their path checker linked above. [Archive and part hashes](CHECKSUMS.json)

From this directory run the following with Python 3.11 or later. The script verifies every part, all reassembled archives and their CRCs before extracting into a new or empty directory. It applies the updates after the reviewed checkpoint. Paths in the older handoffs are relative to that restored directory. [Restore script](restore_checkpoint.py)

```sh
python restore_checkpoint.py ../erdos64-restored
```

The restored `FILE_MANIFEST.tsv` describes the original checkpoint. `UPDATE_MANIFEST.tsv` identifies which later files supersede it. Dependency versions are recorded in the handoff and pin files. Build caches, installed toolchains and unrelated desktop content are excluded from the export.

