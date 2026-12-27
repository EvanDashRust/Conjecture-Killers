# Pass 259 addendum — Removing global edge connectivity locally, explicit finite low-cut branch, and cubic expander ceiling

27 December 2026 UTC. Unrestricted Erdős #64 remains open.

## Strengthened large-core alternative

The 2-edge-connectivity assumption in Pass 259 can be replaced throughout the local module supply and switching proof by **no small cyclic shore with physical cut 0 or 1 inside W**. This follows from the verified local lemma: if a nonempty subset of a small shore had cut less than two, its cubic degree sum guarantees a cyclic connected component with cut at most one. Such a component is a forbidden SmallShore. Thus every nonempty subset inside a selected small shore has cut at least two, which is the only local premise needed by the two-port signed-three argument and the outer apex connectivity.

The new `cubic_large_minimal_core_ceiling_local` theorem proves the same large-minimal-core conclusion even for arbitrary cubic hosts with bridges or disconnected parts, provided the stated local exclusion. The global supply, protected assembly and parity closure are reused without further hypotheses.

If the local exclusion fails in a dyadic-free cubic host, a small actual shore has cut zero or one. Cut zero: its induced graph is itself cubic and dyadic-free. Cut one: the unique incident vertex has internal degree two, every other vertex has internal degree three, and two copies joined by a single bridge give a cubic graph. The bridge is formally shown to belong to no simple cycle, and a cycle in the remaining disjoint union projects to a cycle in one copy with exactly the same length. The result is an actual cubic counterexample, not a finite sampled model.

The exact logarithmic comparison `threshold_gt_one` is verified using the integer-power inequality 2224^100 < 2^1112 and a real logarithm tangent bound. Thus a proper cubic shore of cut at most one inside a minimum qualifying core has order at most 1111. Its doubled cubic counterexample has order **at most 2222**, improving the initial crude 10708 bound.

**`cubic_large_core_low_cut_alternative_sharp`**: there exists an absolute N such that every cubic host with minimum qualifying core of size at least N either contains a dyadic cycle or implies existence of an actual cubic counterexample of order at most 2222. No global edge-connectivity assumption.

**`cubic_large_core_ceiling_if_finite_sharp`**: if the cubic conjecture is verified for every order through 2222, then the girth-free large-core ceiling holds for all cubic hosts. The finite verification through 2222 has not been done.

**`cubic_minimum_counterexample_core_ceiling_sharp`**: every order-minimum cubic counterexample with more than 2222 vertices has bounded minimum qualifying core. This does not bound its full order.

## Whole-host ceiling for cubic expanders

A separate new result `cubic_expander_order_ceiling` gives a **whole-graph** order ceiling for nonempty finite two-edge-connected cubic graphs with edge expansion at least 1/1200 on nonempty half-size sets, with no girth assumption. The reason: any proper qualifying shore in a bridgeless cubic host must have more than 2048 vertices and cut strictly less than its order divided by 1200. For sets through 2048 the qualifying threshold is less than two; for larger sets log₂(2s)>12. Hence an expander's minimum qualifying core has more than half the host's vertices. The minimum-core ceiling now implies the whole-host ceiling in this class.

`cubic_finite_sparse_patch_alternative` gives the exact remaining obstruction for a dyadic-free two-edge-connected cubic host: either the host itself has bounded order, or it contains a proper minimum qualifying sparse patch of bounded order between 2049 and N−1. This is a concrete necessary restriction, not yet an exclusion of all such patches.

## Verification

Seven additional proof modules compiled. [Fresh replay](Lean259-Addendum/vivian-kernel-replay259-addendum.log) checked **24,968 transitive constants**, only standard axioms, no unsafe/partial constants or sorryAx. Same pinned Lean/Mathlib/Fangtang layers as Pass 259. Compile [SHA256SUMS](Lean259-Addendum/SHA256SUMS) order and replay the addendum root file.

The low-cut reduction and numerical one-cut threshold build on the principal campaign's discussion in [pass250_independent.md](https://github.com/EvanDashRust/Conjecture-Killers/blob/5efde3f130ca1a6bc47011aab6a67d21038ad4bf/Research/Erdos64/work/astra63/pass250_independent.md). The 2222 range, small qualifying patches in arbitrarily large hosts, and arbitrary-degree graphs are still unresolved.
