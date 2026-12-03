# Applying the exact one-shore increment to a genuine chain of three-cuts

Use the full cyclic three-cut chain of a hard (3,3) crossing graph B
from `CyclicCuts.md` and `LengthTransfers.md`. A cyclic middle piece M
has three distinct ports at either end, disjoint across ends. Outside
these six sites it is cubic. At each end a state chooses two of the
three ports. A traversal has two vertex-disjoint left-to-right paths
with these four ends, in either pairing. The local claims below require
no monochromatic mates in the interior of the middle pieces.

For any fixed states, insert a *bookkeeping* edge between the selected
ports at each end. Suppress the other two ports to obtain T. Exclude
the small crossing kernels (cycle and theta) from this criterion. The
suppressed cubic crossing kernel of M is simple and 3-connected:
any cyclic small cut would leave total induced deficiency at most ten
on its two cyclic sides, violating the six each inherited from B.
Degree-two runs have at most two sites by the complementary deficiency
bound in `ShortMarkedDiameter.md`. Each same-end pair is on distinct
kernel edges: otherwise the sites are adjacent in M and form a triangle
at the corresponding hub in its cyclically four-edge-connected capped
torso of order at least eight. Thus adding the two bookkeeping edges
is by two 3-connectivity-preserving edge-bridging extensions, and the
cycle through both marks and a spare exists as proved for T in
`ShortMarkedDiameter.md`. The cut size, matroid, and connectivity proofs
in `PeripheralMateStep.md` use only M's six deficits and bipartiteness;
the bookkeeping edges never enter its detours. The exact increment
between two through totals is two, even if the chosen four endpoints
have different bipartition type from the mate ends of the original B.

More specifically, let D_M be the maximum, over the nine choices of
states, of the resulting T diameters. Put

    C(D) = 5 + 18(2D+1) + 2(D+1)(6D+4)^2.

If |M|>(4D_M+2)C(D_M), then **every** pair of states has an exact
step-two option, by `OneCopyPeripheralAudit.md`. One can replace the
size test by the actual peripheral-cycle criterion for each state.

If both physical mates lie wholly on opposite ends of the chain, the
marked cycle assembly in `LengthTransfers.md` therefore gives an
uninterrupted progression of j+1 two-mate lengths in steps of two
for j such middle atoms. Distinct atoms give disjoint physical changes
with both boundary states fixed. This applies simultaneously with
the usable short rung strings found in that note.

**No-mate restriction, regardless of how the mates meet the chain.**
If B contains no dyadic and n=|B|, the number g of these every-state
flexible cyclic atoms is O(n log log(3+n)/log(2+n)). Use alternate
qualifying atoms as anchors and flexible pieces. One can choose two
through paths and a physical unit rung in each anchor by the minimum-
distance rerouting proof of `MinimumSupportChain.md`, applied to the
two internally disjoint paths between its hubs in the 3-connected
capped torso. That proof does not use an edge between the hubs.
These choices pin its two states. In each gap between anchors there
is a state-free flexible atom. Any intervening rung string transmits
each state to some state in either direction (follow the two lanes
straight). A cyclic atom allows all state pairs. Thus the state
requests coming from both anchors can be joined at the flexible atom,
which still offers its two options for the resulting fixed states.
Unspecified end caps are unnecessary for the following cycles.

Glue the lower choices to form two literal disjoint rails between
the outer anchors. Their cumulative position sums X_i at the rung
ends strictly increase and are at most n. A pair of anchors bounds
a single simple cycle via the two rungs. Between the i-th and j-th
one can lengthen by 2h for 0<=h<=j−i without changing the two rung
closures. This is exactly the input for the integer translate lemma
of `StripDifferenceBound.md` with increment two (discard a parity of
X_i if necessary). The bound is on actual embedded pieces of B.
Sparse long chains or chains with too few of the indicated attachments
remain outside this dyadic forcing argument.
