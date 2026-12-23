# Localizing an optimal path without a degree bound

All graphs are finite and simple, paths and cycles simple and
lengths in edges. Use [the two-defect comparison](../shore_push/UnrestrictedPoleCuts.md)
at M, with edge count minimized second. A dyadic is a cycle of
length \(2^j,\ j\ge2\).

**Theorem.** Take G attaining this minimum and A the sites of a
packing of at most h disjoint paths, maximizing its total order m.
Alternatively A can be one path longest between two distinct fixed ends
in G, without a parity restriction, with \(h=1\).
For each \(\alpha>0\) there exists a constant \(B_\alpha\) such
that there is a region U satisfying
\[
   |A-U|+|\partial U|\le\alpha m,\qquad |U|\le B_\alpha m,       \tag{1}
\]
where \(\partial U=N_G(U)-U\) is the actual outside vertex
boundary. No upper bound is imposed on the number of edges to
this boundary. There is no assumed order ratio or bound on h.

The proof is written, with separate checks of the main constituent
arguments. This note supplies the threshold order and scope.
In particular \(B_\alpha\) is not uniform as \(\alpha\downarrow0\).
At \(h=o(m)\) a sequence satisfying the comparisons cannot have
\(|G|=O(m)\) by [the local packing bound](distance_returns.md#two-local-consequences-of-the-comparison-at-m).
The purpose of (1) is to give [a line-root limit](line_tight.md)
on the smaller scale m. Losing a fixed fraction of m is different
from losing \(o(m)\) at bounded order ratio.

## Choosing three thresholds in the right order

Suppose (1) fails at some fixed \(\alpha>0\), with the minimum
ratio \(|U|/m\) over regions satisfying its first inequality
tending to infinity. The whole graph is allowed. Here and below
contradiction sequences express uniform implications with the
comparison hypotheses, not a sequence of different global minima.
For m bounded use the following qualification. In the packing case,
if a site is uncovered then every path outside A has order at most
\(m/h\) by adding or replacing a shortest member. The
[depth-first bound](terminal_budget_and_escape.md#few-external-neighbors-and-bounded-internal-path-length-imply-small-order)
with A as boundary, allowing the two defects, bounds |G| in
terms of m. At M use the component comparison with the boundary
padded to size three and including the two defects, as in
[the packing estimate](hub_donors_review.md#degree-free-partial-absorption-at-the-two-defect-minimum).
In the single-path variant G is 2-connected. Indeed a cut
vertex would leave just two components, one containing each
of s,t, by 3-connectivity after adding st. The side with one
terminal together with the cut vertex, pruned if necessary, is
a smaller two-defect graph. For fixed terminals of a longest
path, any cycle is reached by two disjoint links from them,
so the circumference is bounded by twice the path length.
The [vine bound](vine_triples.md#a-vine-and-the-path-intervals-it-omits)
and the same depth-first argument bound the order. Thus m grows.

For any fixed positive integer s there is a patch size \(K_s\)
such that every sufficiently large region V with sufficiently
small outside boundary relative to its order contains linearly
many disjoint patches J of order at most \(K_s\), each J
containing three disjoint patches of circumference at least s.
A patch here is a 2-connected subgraph with two simple paths
of lengths p and p+2 for every pair of distinct sites, with p
depending on the pair.

Use [the proof with three rays](thick_patches.md). In the limit
first obtain three disjoint all-pairs regions with enough steps
to give circumference at least s (use the paths for the ends
of an edge and close the longer path by the edge). This uses
recurrence of each bounded witness. Enclose all three in a
finite 2-connected subgraph. The same two-link argument to a
region missing the prescribed pair of sites gives the outer
patch J. The finite-ball transfer, thinning and contradiction
sequence there give the asserted \(K_s\) and positive density.
Increase the constants \(K_s\) if necessary to be nondecreasing.

**Extra envelope.** For each further fixed b, require one such
J to lie in a 2-connected subgraph of V of circumference at
least b. The previous \(K_s\) still suffices, with the threshold
on the order and boundary ratio now allowed to depend on b.
Indeed otherwise pass to the uniform-root limit of failures,
again deleting the sublinear high set. Its deletion can spoil
only sublinearly many members of a disjoint family. Thus the
limit has positive probability of seeing the required J within
radius \(K_s\), by the initial density and local convergence.
Almost surely the whole infinite component is 2-connected.
It contains a cycle of length at least b by taking two distant
vertices on a common cycle. A finite 2-connected enlargement of
this cycle and J exists as in the patch proof. Some fixed ball
then displays the configuration with positive probability,
contradicting finite failure. Only J needs the uniform bound.
There is no density assertion uniform in b for the envelopes.

Apply this result to \(V=U-A\) after omitting also the two
bivalents. For *every* U obeying the first inequality in (1)
these regions have order divided by m tending uniformly to
infinity and boundary at most \((1+\alpha)m+2\). Choose
\(R_b\to\infty\) so slowly that the extra-envelope assertion
holds for **all** such U simultaneously for \(b=R_b\) and all
integers \(1\le s\le R_b\). This just uses the finitely many
thresholds at each fixed b.

Now use the [two rank reductions](r2.md), first with this
\(R_b\), taking \(C_0\) to be the two defects. Choose
\(K\to\infty\) slowly enough for the three-link estimate and
only then take \(R_s\to\infty\) sufficiently slowly that
\(R_s\le R_b\) and \(K_{R_s}\le K\).
The resulting U has \(|A-U|+|\partial U|=o(m)\). By construction
its V contains J of order at most K, in an envelope of
circumference at least \(R_b\) there, with three disjoint inner
patches of circumference at least \(R_s\). This contradicts
the conclusion of the rank reductions. This proves (1).

The two circumference requirements serve different purposes.
The first allows a **single** long route in testing tip
separations even if it intersects many other such routes.
The jointly used short routes are charged separately. The
second requirement is imposed only after cutting the first
linkage, so an entire long patch survives behind the two-site
separator. No quantitative trade between patch order and
density was assumed.

## Fixed ends, and damaged subgraphs

Here is the scope check for a single longest path between fixed
distinct ends. Use its own linear order in place of the formal
concatenation. All order comparisons must preserve the ends.

* In [the joint estimate](r1.md) each proper ear is at most
  the span of its tips. Thus the long price B of x,y is at
  most \(m-1\) even if an opening used the original joint.
  The bound by \(2(m/h+1)\) in the **preliminary** absolute
  boundary estimate is unnecessary. Only the fixed-price
  charge and the final joint estimate are used. The
  [arm count](private_arms.md#a-parity-detail-in-the-arm-estimate)
  applies even with ends fixed. There is only one path
  on which to make nested bins.
* The reversals, six-terminal switches and the middle-target
  comparisons in the repeated-target proof keep the two ends.
  Where a weaving path on k long rungs was used as a member
  of a competing packing to bound h by \(O(m/(kD))\), skip
  this comparison for fixed ends. Instead the next
  middle-target calculation already gives \(m=\Omega(kD)\)
  on even **one** retained ladder, using just the two small
  rail bins and its outside target. This is before any use
  of the large bins or their counts. In the inside-bin
  cases only the small-bin order comparisons are needed.
* In the carrier count of [the block proof](r2.md) no original
  block needs an estimate on the length of a disjoint path.
  Before reassignment the original two distinct approaches to
  each used block and its long turn have span at least \(D/2\).
  Thus \(D\le 2m\), sufficient for the bin count on one path.
  The same bound after adding sibling turns uses proper ears
  at their new tips. None of the simple cycles for projections
  uses a formal join.

More generally along a sequence with \(m\to\infty\) one may use
G itself as the graph **for longestness**, with \(o(m)\) sites Z
allowed to lack host incidences. Require every nonempty set
disjoint from Z with at least three other sites present outside
it to have at least three outside neighbors in G. Require the
same dyadic exclusion and the two-defect comparisons used here.
It suffices that every dyadic-free simple graph of minimum degree
at least two and at most two bivalents has order at least
\(|G|\). Alternatively for the comparisons it suffices to have
the exclusions at every fixed order eventually, and at the
orders of the particular one-vertex folds of the private leaf
blocks in the joint estimate. One may impose these last tests
just on graphs which become physical subgraphs upon deleting
at most one site.

Indeed take \(C_0\supseteq Z\) instead of just s,t. In the
joint proof all private components and their leaf interiors
avoid Z and have A outside. Each leaf comparison uses a fresh
apex with order below \(|G|\). The two-exit proof uses three
outside neighbors only for sets off A and off \(C_0\). For
the uniform-root proof use \(V=U-(A\cup C_0)\), still of much
larger order than m in a contrary sequence. The full incidence
test for finite subsets is unchanged. In the unmarked splitting
step any direction behind a single block corner has damage if
another corner remains and there are three sites outside that
direction. If needed flag three arbitrary sites as additional
damage to ensure this last condition. This suffices for that
step without an external finite host. The same statements apply
to a subgraph of an infinite graph with no finite nonempty set
behind two sites if Z includes every inside site losing an
incidence and the comparison tests hold.

This extension permits retaining a small number of actual
boundary sites as members of G, with all their retained edges
usable in the path comparison. It does **not** permit forbidding
them as internal vertices while charging only their number.
Deleting these sites outright may create too many new losses.

## From localization to a line law

Take \(h=o(m)\). For each fixed \(\alpha\downarrow0\) take a
region (1). Apply [fragmentation](fragment_m.md) within it
with outside set \(\partial U\), moving the original damaged
sites there if needed, and parameter \(\eta=\alpha\).
The number of deleted sites is \(O(\alpha m)+o(m)\) with an
absolute coefficient independent of \(B_\alpha\). The order of
the resulting pieces may depend on \(\alpha\). See the
[separate fragmentation review](fragment_m_review.md).
The [line-root transfer](line_tight.md) now applies. In particular
there is one common removal of \(o(m)\) sites including
original damage, leaving tight neighborhoods at a uniform
surviving path site, and flags for all these thresholds on
the same limiting graph. At most two ends remain. An extra
mark denotes a neighbor of the removed set, even if the
removed site itself never appears in the limit.

The use of (1) alone would not justify passing the number of
ends or an assertion of finite expected degree. No density or
tree assumption on the omitted graph is made.
