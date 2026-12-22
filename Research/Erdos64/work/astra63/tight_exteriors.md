# Path localization without a bound on total exterior order

**Written theorem.** Consider a sequence of finite simple dyadic-free
graphs G of maximum degree at most a fixed Δ. Take a collection of
vertex-disjoint oriented paths and cycles with site union P, total
order m tending to infinity and o(m) members. Assume

1. only o(m) vertices of G have degree below three, and
2. for every fixed B the first [local comparison](short_forests.md)
   through order B holds eventually. Thus no dyadic-free graph on
   at most B sites with minimum degree two or more and at most one
   bivalent becomes a subgraph by deleting at most two sites.

In item 2 the subgraph is a subgraph of G. A sufficient order test in
minimum-graph applications is that the allowed comparison bounds
stay below the [one-defect minimum](terminal_comparison.md).

For a positive integer K let a_K count sites of P with a neighbor
in a component of G−P of order greater than K. Assume

    lim as K→∞ of limsup a_K/m = 0.                               (T)

No expectation or bound on the total order of those components
is assumed. Bare chords or edges between members are allowed.

**Localization.** For every sequence R tending to infinity, all
but o(m) sites of P have the following property. Every neighbor in P
is at distance at most R on the same member. Every adjacent component
of G−P has order ≤ R and all its feet are within distance R on the
same member. Distances on cycles are circular. In particular almost
every third incidence can be restored in a bounded neighborhood
in path order, in the sense of this two-limit statement.

The proof uses the linked written results, including a physical
expander theorem and the new ordinary-column comparison. The
hypothesis (T) concerns the distribution seen at **path sites**.
A linear bound for every fixed cutoff does not imply (T).

## A limit sampled only on the paths

Root uniformly on P and pass to a subsequential marked local limit
with the arrows and membership in P retained. Bounded degree gives
compactness by a diagonal subsequence. The law obeys the mass
transport identity on sites of the marked set: for bounded-radius
tests this is finite double counting over P, and then ordinary
monotone class extension gives the identity for all nonnegative
transports on such sites. Every visible site has degree ≥3 almost
surely. Indeed fixed-radius neighborhoods of the deficiencies or
path ends meet only o(m) potential roots. Similarly the marked set
is a union of oriented double rays, the lines. The rooted component
is infinite. It has no dyadic and satisfies the finite two-site
test by transfer of finite witnesses. A nonempty finite side off
one site would give a one-defect comparison, pruning a leaf at
that site first if needed.

All components outside the lines are finite almost surely. A
visible incident component of size greater than K at a root has
a finite witness in radius K+1. Use (T) and then transport to
exclude any incident infinite component at any line site. Every
component off the lines in the rooted graph has a line neighbor.

## Fragmentation paid for in path sites

We give the details because applying a fragmentation theorem
directly at ambient order could cost more than m. For any η>0
retain P and all its neighboring exterior components of order
≤ K. The induced physical graph F has order n≤(1+ΔK)m. The
number of sites at which the degree has fallen is at most a_K.
Mark all these sites and the original deficiencies in F.

Use the [cut splitting](integrable_ends.md#splitting-and-counting-contacts-in-blocks)
with t>0 chosen **after** K so that tn ≤ ηm. It costs ≤tn
edges to give the cut profile c s/log²(2s) on the smaller side
s in each final part, for some fixed c>0. Mark both ends of the
cut edges. The total damaged count d is at most a_K+o(m)+2ηm.
Every nonbridge block of a part inherits the profile up to an
absolute change of c, by assigning its attached components to
their corners.

Here is the adjustment for possible original cut vertices. In
the block incidence tree of a part, with a center for each
nonbridge block and ordinary edges for bridges, select centers
of blocks of order at least M. In addition to the damaged sites
use the following auxiliary marks. Whenever a side off a corner
of a selected block contains no damage and no other selected
center, it must have at least B−1 vertices away from that corner
for any fixed B at which the comparison holds. Indeed its sites
with the corner, retaining the edges on that side, otherwise
give a forbidden finite graph with just the corner possibly
bivalent or a leaf. Take one such auxiliary mark in that side.
The off-corner portions of these sides for different corners or
different selected centers are disjoint by the tree structure.
If multiple branches leave the same corner, it suffices to
consider their union off that block. Use B large enough after K
that the number of auxiliary marks is ≤ηm. The comparison is
licensed for all sufficiently late members. If G is 2-connected,
a nonempty side without damage is already impossible.

Each nonprivate corner of a selected block therefore leads
towards a mark or another selected center. In the subtree
spanning the marks and selected centers, the sum of degrees
at the selected centers is at most twice their number plus the
number of marks. Each private bivalent in a selected block is
damaged and is counted only once. Take M large enough for the
[physical expander theorem](../shore_push/PeripheralExpanderAdjustment.md)
and at least 4/ε for its **absolute** bivalent tolerance ε.
For the sum Q of selected block orders and their count l we have

    ε Q ≤ 2l + 2d + ηm,       Q ≤ (4d+2ηm)/ε.

Remove all their edges at cost ≤ Δ Q. For the remaining blocks
of order less than M, the bounded-piece tree cutting in
[integrable ends](integrable_ends.md#splitting-and-counting-contacts-in-blocks)
costs ≤ (Δ+ΔM)n/U edges to leave components of order at most U.
Take U sufficiently large in terms of η,K,M,Δ. Thus all cuts
within F together cost O_Δ(a_K + ηm + o(m)). Crucially the
implicit constant here is independent of K and of the cut profile.

In the full graph flag also every edge with at least one end
outside F. Any line root within fixed radius r of such a flag
lies within r+1 of a contact counted by a_K. For fixed r, the
probability of being near **any** flag is therefore at most
O_(r,Δ)(a_K/m + η + o(1)). Take η decreasing to zero and K
sufficiently large at each stage by (T). Pass diagonally with
all these flags. For each stage a uniform bound on uncut
component order transfers, and the probability at a line root
of a cut in any fixed radius tends to zero with the stages.

## Ends and lines

There are at most two ends. One may use the [separating-ball
argument](integrable_ends.md#counting-separations-into-at-least-three-infinite-sides)
with the following explicit normalization. If three ends occur,
some fixed radius about a line root separates three infinite
sides with positive probability (a sufficiently large ball
contains a witnessing separator). Retain disjoint clean such
balls by local priorities, centered only at line sites. Clean
means no cut endpoint within one step of the ball. Their center
probability stays bounded away from zero because of the degree
bound and the local cut probabilities. In each finite uncut
component their number is bounded by the number of cut endpoints
there. Indeed contract those connected balls and take a spanning
tree pruned to the cut endpoints. Three distinct sides of each
ball reach distinct branches with cut endpoints, so it has
degree at least three.

To average, use the following finite charging. For each fixed stage
the flags *within F* are only O_Δ(a_K + ηm + o(m)) in number.
Use just F with those flags for the tree count, taking also
as boundary the sites where a neighbor was lost on passing to F.
A retained ball lies completely in F whenever it is clean, since
its center is a line site and all edges leaving F are flagged.
Each infinite side in the limit exits the bounded uncut component
through a flagged edge. The near endpoint belongs to F. Thus
only near endpoints in F are needed. The comparison between the
number of clean centers and the number of such endpoints can
be averaged by finite double counting as follows. Keep the
F-membership labels in the joint limit. For a fixed uncut size
bound U, distribute one unit per such endpoint in a component
meeting a line equally among that component's line sites, and
similarly for centers. The count of endpoints sent to the root
is a bounded local test and its expectation is at most
O_Δ(limsup a_K/m + η) by the finite bound. The count of centers
received has expectation equal to their root probability by
line-site transport, even though the three-infinite-sides event
is not local. It cannot be larger than the endpoint count,
a contradiction. This bypasses any need for integrability of
the off-line decorations.

If there is a cut vertex, both sides are infinite and there are
exactly two ends. The [longitudinal line argument](line_root_two_ends.md#what-is-integrable)
uses only the guards and line-site transport. All lines must
pass through the cut, so there is only one. With no cut vertex,
apply [the two-ended theorem](line_root_two_ends.md) or
[the one-ended theorem](line_root_one_end.md), respectively.
The finite-component flags above are the extra input for the
one-ended case. In every case the rooted component has just one
line.

For fixed R the stated localization at a root is a finite test:
explore each incident exterior component up to R+1 sites, and
check its feet against the two directed R-step sections. As R
grows it holds almost surely in the limit, by finiteness of the
components and uniqueness of the line. Any failure of the
uniform claim along an R tending to infinity would contradict
this on taking a further subsequence.

The theorem controls sites, not the expected order of the
components they touch, and proves no uniform numerical cutoff.
