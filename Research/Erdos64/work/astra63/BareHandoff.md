# Erdős #64 · Bare return cores and odd residues · 26 December

Fetch **research/erdos64-astra63**, verify the local state and preserve unrelated files. Read [the bridge checkpoint](BridgeHandoff.md), [earlier side-arm work](SideHandoff.md), [the finite ledger](FiniteHandoff.md), and [the gap audit](return_gap_audit.md). Use the current files rather than earlier versions of a proof.

**No resolution of the conjecture.** In particular the bare-core applications are in the growing embedded setting, with a finite simple 3-connected host, all stars off the sparse cut, and orders bounded by the one-defect minimum N. Growing orders make every finite one-defect comparison legitimate within that argument. A fixed finite minimum has not been excluded. Unless explicitly described as a Lean result, the graph proofs are written deductions and use the cited earlier inputs.

## Audit and correction

The independent [bridge audit](bridge_audit.md) identified an erroneous cost comparison in the earlier side projection. [16f8ef2](https://github.com/EvanDashRust/Conjecture-Killers/commit/16f8ef2e5c011fba576cb4bbfa56b12701e0db48) fixes it. In [the moderate piece](side_projection.md#prescribing-the-price) deduct both side-run starting prices **before** choosing an arc. Their sum fits the whole length scale but can exceed the adjustment width. The 1,188 new stress cases miss the target with the old prescription and pass with the corrected one. [Lean pricing](SideProjection.lean) · [pinned report](side_projection_lean.txt).

[2e929ed](https://github.com/EvanDashRust/Conjecture-Killers/commit/2e929edd7767f2145c8f341b874bf3459b3426d7) adds that audit, the explicit cutoff at the actual displaced start d and the [heterogeneous residue calculation](neutral_subgroup.md). Extra main options can generate a larger subgroup, even when different changes have very different prices. For a label off A, handle references **globally** within the bounded residue classes. The sufficient two-correction test leaves some moduli, for example seven with only a difference three.

## Structural route

1. [82665f6](https://github.com/EvanDashRust/Conjecture-Killers/commit/82665f61b48106d97e3898d7d9f2bed67124d2e2) · [Stretched branches](stretched_branches.md). Take the original return core on the surviving packing sites. Make a sparse cut by hitting the linked bounded obstructions. A path of original bivalent interiors then has at most seventeen edges away from the packing. In a subdivision with a common odd divisor on every link and original bivalent interiors, the skeleton order is at most 31 times the number of vertices of skeleton degree at most two. The computer-assisted propagation uses D,W and the full failure trees. The short-cycle test is needed for unfolding a tree.
2. [8580bc2](https://github.com/EvanDashRust/Conjecture-Killers/commit/8580bc249a72d1766b3a8d4ef08447b64f2764ab) and the correction above · [Bounded entry](bounded_entry.md) and [odd slots](odd_slot.md). A bounded connected pattern admits some permitted entry. The proof does not allow prescribing the entry. Any two-terminal subnetwork with all original bare incidences at the interior sites, whose prices agree modulo an odd integer greater than one, is a path of at most seventeen edges. The proof bounds the rigid case before using the fixed pattern test, even at high degree.
3. [6f1cc8f](https://github.com/EvanDashRust/Conjecture-Killers/commit/6f1cc8fa330c067e461d5a657bb8a4d0284ab935) · [Exceptional sites](odd_core_order.md) and [unary chains](odd_chain.md). If d internal sites lose bare incidences, the whole order and size are \(O(1+d)\) under the same odd congruence. This uses a sufficiently large fixed pattern cutoff. In a long string with one unresolved child per layer, a persisting pole gives genuine unit spokes, while moving poles give a longitudinal menu. Check the second modulus independently of the original through residue.
4. [16dd79f](https://github.com/EvanDashRust/Conjecture-Killers/commit/16dd79f48559062f41ada574ed6c59e6a16bdd73) · [Expansion cost](bare_expansion.md) and [bare localization](bare_localization.md). The stable modulus has an odd divisor. The exceptional-site bound charges the interior of every affected link in the centroid block, giving a linear damage requirement under the stated degree or deletion-neighborhood allowance. Sparse damage and uniformly integrable degrees give hyperfiniteness. Independently, localization in the bare core alone would force physical localization and a contradiction. Recompute the core after taking the small set for line tightness. A large hanging piece visible from the limiting line would force every local ear to have exactly its span, giving a closed finite interval.

## Replay

Use Python with assertions on from this directory. Run the checks with their companions present.

~~~sh
python -B check_side_projection.py
python -B check_displaced_audit.py
python -B check_neutral_subgroup.py
python -B check_stretched_branches.py
python -B check_stretched_branches.py --all-lengths
python -B check_odd_slot.py
python -B check_odd_chain.py
lean SideProjection.lean
~~~

The six default checker outputs and the block, free-tree and finite projection checks matched receipts on the fetched 2e929ed blobs. The all-lengths run has a separate [receipt](check_stretched_all.txt). The [updated Lean file](SideProjection.lean) passed standalone Std in 4.34.1, 4.33.1 and 4.36.0. The branch, band and chain enumerations are finite computations with written reductions. The line argument has no formal verification.

## Continuing

Try to force bounded all-pairs patches in every large bare region after the [two rank cuts](one_exit_frontier.md). In the sparse damage and uniformly integrable case, use the one- and two-ended local laws, the bounded entry rules and repeated changes on escapes. For a bare network with full interior stars the odd part of the modulus is already controlled. A power of two such as four still calls for a separate argument. A small outside boundary does **not** bound the number of sites that see it. High-degree vertices and new marks after cutting must be addressed before asserting general bare localization. These issues are distinct from the comparison needed at one arbitrary finite order.
