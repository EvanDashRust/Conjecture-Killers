# Even shortening below the absolute maximum, independent of degree

Let M be the [two-defect minimum](two_defect_hubs.md). In any
finite simple dyadic-free graph of order ≤M with z vertices
of degree below three, let P be a longest simple path **without
a parity constraint** between prescribed distinct terminals.
Let m count its edges. If g is the largest integer in [0,m]
with no positive **even** saving at most g, then

    g = O( z + sqrt(m+1) log²(2m) ).                              (1)

There is no additional bound on the order or the degrees.
The estimate includes the corresponding graph attaining M itself.
It applies to the longest cycle through a prescribed edge, and to
the longest through a prescribed pair of successive edges when
the middle vertex has bounded degree, after the relevant deletion.
For an angle, count all deficiency sites after deleting its center.

The comparison at M is essential. This does not assert (1) all
the way up to the one-defect minimum N, nor when m is maximal
only in its own parity. Its long-path input makes the constant
ineffective. We use the local
[short ordinary ear lemma](short_ordinary_ears.md).

## A linear order obstruction at M

There cannot be dyadic-free graphs F of order ≤M with a path of
length t→∞, order O(t) and o(t) vertices of degree below three.
Here is why the [long-path packing theorem](no_lines.md) suffices
even without 2-connectivity. Keep only the component containing
the path. In the block-cut tree each leaf block has a deficient
site away from the joint, since otherwise its interior has full
degree with one contact (a bridge leaf itself is deficient).
A block of tree degree two likewise has a deficient nonjoint site
if it is not a bridge. Otherwise the block alone gives a smaller
two-defect comparison. Nodes of degree ≥3 have aggregate degree
O(number of leaves). A cut node of tree degree two joining two
bridges is itself a deficient site. Thus there are o(t) blocks
in total: along any degree-two chain between leaves and branching
nodes, a run of consecutive bridge blocks charges the intervening
joints. The one-block case is immediate for the count.

The sum of block orders is O(t), and the total number of
bivalents inside nonbridge blocks is o(t), since newly counted
sites are joints and their total multiplicity is o(t). The path
uses a consecutive section in each block it visits. Fix any
small η>0. The blocks of order below the packing theorem's fixed
threshold cost o(t) altogether, and so do those above its fixed
bivalent fraction. Every remaining block contributes at most η
times its order to the path. Indeed the two local tests hold
through every fixed order eventually: smaller one-defect graphs
cannot exist and the two-contact blocks are themselves excluded
by M. These comparisons are valid since M≥t+1. Taking η small
enough gives a contradiction. This application does not need
the computational detour estimate to verify the second test.

## Repeated contacts

Let R consist of h vertices of P. Write W for a full component
off P and T for all its feet not in R. Suppose 1≤|T|≤4. Call W
exceptional if there is a path of power length ≥2 between
different vertices of R with all internal sites in W and T,
using just the component and its contact edges. Its price is
at most 5m, by splitting at any internal T sites and using
ordinary longestness on each resulting ear.

For h<M, from the exceptional components keep a maximal
selection with disjoint T sets. The equal-price count
in [the hub proof](two_defect_hubs.md#two-elementary-tools)
gives O(h log(2m)) components. If h≥M then all spine sites
already lie in R. Add the selected T sets to R. Every old exceptional
component still gives a power path between old hubs, but may use
a newly added hub internally. Thus **exceptionality need not
persist** on enlarging R.

We use the following precise form of the iteration instead.
Start with **all** full components in the family, each having at
most four nonhub feet of diameter ≤g. Components of bounded order
as in the short ordinary ear lemma do not need to be counted.
For any larger W with a remaining nonhub foot, take its current
T and hubs. If there is no exceptional passage, distinct hub
contacts have different W neighbors. Identify all the hub feet
to a single vertex h, omitted when there are none. The graph is
simple and dyadic-free, since a new dyadic would open to the
excluded power passage, or already exist at one old hub.
It has order ≤|W|+5<M for large m. The short ordinary ear lemma
bounds |W|, a contradiction. Its hypotheses concern only paths
through W between remaining T feet, so they continue to hold
after any enlargement of the hub set.

Consequently at each step, for the **large-order** components
still having a nonhub foot, we may select a new power passage
and take a maximal subfamily with disjoint remaining T sets.
Every such component loses at least one nonhub foot to the
enlargement. In at most four rounds their original nonhub feet
are all covered, at cost O(h log⁴(2m)). The argument also covers
h=0, since then no large-order component in this family exists.

## A short-scale interval

Suppose (1) fails along a sequence. Take consecutive bins of
w sites along P, with possibly a short final bin, where

    sqrt(m+1) log²(2m) = o(w),      w=o(g).

Write K for the number of bins. Thus K log⁴(2m)=o(w). Use the
[large bin pairs](square_root_gap.md#finding-an-interval-served-almost-entirely-from-inside)
realizing 20 ears in distinct connections with distinct feet on
both sides, counting chords as separate connections. No two such
pairs strictly interlace. This uses the same-color double and
four-ear reversals, since a nonzero even saving ≤g is impossible.
Every component, even a deficient one, has at most four feet in
any interval of diameter ≤g by the tree argument.

Put d=⌈g/(16w)⌉. Choose a large pair of least index difference
among those with difference at least d, if one exists. Use the
whole interval I of bins including both bounding bins, or the
entire path if there is no such pair. Let L=|I|=Ω(g) count
vertices. We need no coverage in the bounding bins, costing o(L)
sites. For any interior bin X, every bin at index difference
≥d from X makes a pair with X that is not large, by minimality
and noninterlacing. The same is true for **all** bins outside
I even at smaller difference, by noninterlacing. Use all bins
as interior when no pair was chosen.

Against each of these bins take a maximal selection from X as
in the large-pair test. Put its opposite ends into a set R_X,
and exclude all X feet of the selected connections. There are
O(K) such exclusions and |R_X|=O(K). Every connection at any
other site x in X has all its non-R_X feet inside I and in bins
of difference less than d from X. Indeed any other occurrence
would extend its maximal selection. Their diameter is at most
2dw<g. For a full component the ordinary passage hypotheses
hold since any passage has cost at most its span and a shorter
passage of matching parity would give the prohibited saving.
In particular exact price two is impossible by square exclusion.

By the repeated-contact argument, at cost O(K log⁴(2m))=o(w)
further sites of X we can ignore **all** full components of
order above one absolute bound. Count sites touched by deficient
components separately over I. At most z such components account
for O(z(1+L/g))=o(L) sites since z=o(g). Thus, except for o(L)
sites in I, every internal site of degree at least three can use
a chord or a full component of bounded order, with all feet
within I or in its bin's R_X. The sum of the sizes of the R_X
is O((1+L/w)K)=o(L).

Keep the spine on I, one such connection at each served site,
with all incidences of its component, and all their outside
feet. No artificial edge is used here. Outside feet are actual
vertices from the union of the R_X and cost o(L) vertices even
if needed by many connections. All included interiors have
full degrees. Only o(L) spine or outside sites may now have
degree below three. The retained order is O(L) and the spine
has length L−1. This contradicts the linear order obstruction,
proving (1).

The two different uses of longestness are important. It both
bounds the price of a passage passing through previously mobile
sites and makes every short nonconsecutive passage strictly
shorter than its span. Mere maximality within a parity is not
being used in their place.
