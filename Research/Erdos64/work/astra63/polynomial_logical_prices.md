# Polynomial physical prices in the logical circumference, with arbitrary raw spectra

29 December 2026 UTC. Written proof combining the finite weighted circumference lemma, flow potentials, logical detour and movement counting. It uses earlier graph-theoretic and computer-assisted inputs. The finite controls linked below are separate. No proof-assistant verification or numerical value of the absolute exponent is claimed.

## Statement

Let N be the one-defect minimum of [terminal comparison](terminal_comparison.md), possibly infinite. Let Y be any finite simple 2-connected dyadic-free graph of order **strictly below N** with two bivalent terminals and all other degrees at least three. Take any [ordinary physical derivation](general_pole_geometry.md#physical-bodies-and-decomposition) of Y. Put \(M\ge3\) equal to the largest logical circumference in its opened atoms, increased to at least three. A two-branch circuit in a dipole is allowed. Markers do not count.

There is an absolute constant C such that **every simple physical path and cycle** of Y has length at most
\[
                                   (2M)^C.                     \tag{1}
\]
There is no assumption on the position or existence of a qualifying raw interval, even on smaller bodies. In particular the earlier logarithm-squared bound can be replaced by a logarithm of order \(\log(2M)\) when counting possible physical powers. The result does not bound M or exclude any specific finite first obstruction.

## The two-track local theorem

We prove that the parameter J of [narrow pricing](narrow_prices.md#1-the-local-parameter) is bounded by an absolute constant. In the simple 3-connected completion R of a rigid opening mark the incoming edge e and one nonbare slot g. Require that for each other nonbare slot f individually, there is a simple logical cycle containing e,g and f. Write G for R with the edges e,g deleted.

Use the two disjoint paths between the e and g end pairs in either pairing, with actual choices in the slots. A common end uses the trivial path. Let t be the largest total real length and w the difference between largest and smallest. We claim that
\[
                                  t\le C_0(1+w) .              \tag{2}
\]
Use a sequence denying (2), so \(t\to\infty,\ w=o(t)\). Any two paths on one linkage are used simultaneously, but choices on different linkages are alternatives. These data are available on a single physical two-terminal body each time, even when that body is the root.

If e and g meet at x, that marker end has logical degree three. Its one remaining slot must be bare since no cycle through e and g uses it. Delete x. The other track is any passage between the two remaining ports in the expansion of \(R-x\), which is 2-connected. The expansion remains 2-connected because each edge is on a cycle and the pieces on a deleted slot still reach a surviving end. Apart from the specified ends there is at most one bivalent, at the other end of the bare slot. By [one-spare detour](spare_detour.md) the maximum is at least twice minimum. This case also appears in [Vivian 471 §1](https://github.com/EvanDashRust/Conjecture-Killers/blob/ac830b21/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-471.md).

If the marks are disjoint but G has a bridge h, then e,g,h form a three-edge cut, by 3-edge-connectivity of R. A linkage uses no h and consists precisely of two independent turns in the cut shores. Each nonsingleton shore is 2-connected with three distinct contact sites, and in its physical expansion all other sites are full. These are [the cut and turn properties](general_pole_geometry.md#nonplain-steps-and-the-possible-third-edge). One spare again gives \(t\ge 2(t-w)\), impossible. No port is traversed twice.

Assume then that G is bridgeless with four distinct ports. Fix one logical linkage P,Q from the e ends to the g ends. To see that one exists one may take a common cycle through the two edges in R, by 2-connectivity. We verify the three hypotheses of [separation at a common height](dual_rail_separation.md#statement), with no further edges deleted.

1. Give every edge of G its true slot maximum. Every linkage in this weighted graph has weight at most t by private substitution, and the maximum is attained. The [open circumference lemma](two_track_circumference.md) therefore bounds every simple logical circuit in G by \(7t\) with these weights. No bound on a cycle still using a mark is required.
2. By [the bare-cost comparison](dual_tracks.md#4-use-on-physical-slots) P,Q have summed logical length at least \(t-3w\). Every logical alternative between the two endpoints of P that misses Q altogether can be combined with Q. Hence its total at true maxima is at most t, and the same holds with roles reversed.
3. By [the flow lemma](dual_tracks.md) using cost one on bare edges and zero on nonbare edges, the increase of a common potential along either rail is the logical length up to \(11w\) on every subarc. Absolute potential differences on G are at most logical distance plus \(21w\). The port incidences needed there are traversable since G is bridgeless and R is 3-connected. This auxiliary potential does not change any physical test.

These are precisely the three properties excluded by the separation argument. In brief, a distant interval on one track could be isolated from the other by a bounded cut even at repeated contacts, then [logical detour](uncapped_logical.md) applied in that interval would violate item 2. Otherwise the two source ends have a short return, and so do the sink ends. Cutting those returns away from a central interval, the covering argument in the separation proof bounds every local path by \(O(t)\) by using actual cycles, contrary to logical detour again. Thus (2) holds.

## Consequence and dependencies

The absolute bound (2) gives \(J=O(1)\) in [the narrow-price theorem](narrow_prices.md#1-the-local-parameter). Its conclusion is \(\log(2+p)=O(\log(2M)+\log^2(2J))\), proving (1). There is no use of the polynomial conclusion to prove the local width estimate. In particular the invocation of uncapped logical detour concerns pieces of bounded damage at growing logical distance. Its proof uses earlier saturation and moving-separator inputs, not (1).

Two outside inputs for separation are the [path-transversal result of Kakimura, Kawarabayashi and Marx, Theorem 2.1](https://www.math.keio.ac.jp/~kakimura/papers/METR10-16.pdf#page=4) and [Locke's covering theorem](https://www.sciencedirect.com/science/article/pii/0095895682900363) at connectivity three. Other dependencies are linked at their point of use in the constituent arguments.

* [Weighted open circuits](check_two_track_circumference.txt), [dual inequalities](check_dual_tracks.txt), [logical separation](check_dual_rail_separation.txt).
* [Movement widths](check_movement_width.txt), [narrow price accounting](check_narrow_prices.txt), [rounding](check_rounded_advances.txt) and [interrupted alignment](check_interrupted_alignment.txt).

The controls concern finite steps only. The absolute constants in this deduction are unevaluated. A finite one-defect minimum would already preclude a sequence of unbounded orders below it. Thus no assertion that an arbitrary first obstruction is impossible follows simply from the sequence contradiction.
