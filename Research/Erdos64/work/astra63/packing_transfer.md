# From disjoint long paths to edge-disjoint dyadic cycles

All graphs are finite and simple. Lengths count edges on simple
paths or simple cycles. A dyadic cycle has length a power of two
at least four. The mass of a family of paths or cycles is the
sum of their lengths.

**Finite transfer.** For every \(\alpha>0\) there exist \(c>0\)
and an integer \(M\) with the following property. Let \(G\) be
2-connected of order \(n\ge M\), with at most \(cn\) bivalent
vertices. Suppose \(G\) contains vertex-disjoint paths, each
of length at least \(M\), of mass at least \(\alpha n\).
Then at least one of these holds.

* \(G\) has **edge-disjoint dyadic cycles of mass at least
  \(cn\)**.
* The [one-defect minimum](terminal_comparison.md) \(N\)
  satisfies \(N\le M\).

In a subcubic graph the cycles are automatically vertex-disjoint.
For every fixed maximum degree the [strengthening](#two-strengthenings)
also gives vertex-disjoint cycles with constants depending
on that bound. In unbounded degrees they may share vertices.
The result applies,
in particular, to one path or cycle of length linear in \(n\),
taking a smaller positive fraction in the cycle case.

There is no dyadic exclusion assumption on \(G\). We give
a sequence form that also applies to any specified small edge
set meeting all dyadic cycles. It uses the
[line exclusion](no_lines.md) in the setting of the
[connecting forest hypotheses](short_forests.md). As there,
the \(N\) formulation uses the computer-assisted path comparison.
The sequence form instead takes explicit local tests.

## Deleting a transversal

Suppose \(n\to\infty\), the 2-connected graphs \(G\) have
\(o(n)\) bivalents and \(X\) is a set of \(o(n)\) edges
meeting every dyadic cycle. Write \(F=G-X\), retaining
all vertices. For every fixed \(b\) assume eventually the
following.

1. No nonempty dyadic-free graph of order at most \(b\)
   with minimum degree at least two and at most one
   bivalent becomes a subgraph of \(F\) upon deletion
   of at most two vertices.
2. In every 2-connected subgraph of \(F\) of order
   at most \(b\), with two distinct designated vertices
   and all others of degree at least three there, the
   lengths of paths between the designated vertices
   have extremes \(d,L\) with \(L\ge2d+2\), and the
   differences have gcd one.

The second test is stated irrespective of outside incidences
so it passes to every nonbridge block. Only that inherited
test at two contacts and the test on the two-contact blocks
themselves will be used.

Suppose \(G\) has vertex-disjoint paths of mass at least
\(\alpha n\) and count \(o(n)\). We prove that \(G\) has
edge-disjoint dyadic cycles of mass \(\Omega(n)\), passing to
a subsequence if needed. This suffices to contradict mass
\(o(n)\) in the finite reduction below. In particular the
cycles obtained can all be required to meet the specified
\(X\), by its definition. Removing \(X\) from the given
paths leaves vertex-disjoint paths in \(F\) of mass at least
\(\alpha n-o(n)\), with count still \(o(n)\).

## Block accounting

Use the block-cut forest of \(F\), with bridges counted as
blocks and cut vertices as the other node type. Omit isolated
vertices. There are \(o(n)\) components, since \(G\) is
connected and we deleted \(o(n)\) edges. Only \(o(n)\)
vertices in \(F\) have degree below three. The sum of block
orders is at most \(2n\), since the sum of orders minus
one per block is at most \(n\).

There are \(o(n)\) leaf blocks. For each fixed order bound
a leaf block up to that order must have a non-cut vertex
of degree below three in \(F\). For a bridge this is immediate.
Otherwise the leaf block itself would violate test 1 without
any changes. Such non-cut witnesses are private, and larger
blocks are few by the sum of block orders. Thus in the
block-cut forest the total degree of nodes of degree at
least three is \(o(n)\). This follows by summing degree
minus two over each nontrivial tree. Isolated block nodes
also number \(o(n)\).

Call a block regular if it has precisely two cut vertices
\(u,v\) of \(F\) and every other vertex has degree at least
three in \(F\) and is not an endpoint of \(X\). There are
\(o(n)\) other blocks, by the preceding bounds and privacy
of the non-cut vertices. For a regular block all its
non-cut vertices have their full incidences also in \(G\).
The order bound in test 2 will be used for the bounded
regular nonbridge blocks with terminals \(u,v\).

### Large-block tails

For **any** vertex-disjoint family of paths in \(F\)
of count \(o(n)\), the number \(w(b)\) of their edges
in blocks of order greater than \(b\) satisfies
\[
                \lim_{b\to\infty}\limsup_n w(b)/n=0 .
                                                               \tag{1}
\]
Indeed suppose there is positive mass on the scale \(n\)
in blocks of orders above \(b_n\to\infty\) on a subsequence.
Call these blocks large. They are 2-connected and
dyadic-free. Their count and the sum of their numbers of
cut vertices are \(o(n)\), by the preceding counts for
large orders and branching nodes. Hence the total number
of bivalents in these blocks, counted separately in the
blocks, is \(o(n)\). A bivalent which is not a cut vertex
has degree two in \(F\).

Within each large block the path portions of positive
length are disjoint paths. The total number of these
portions is \(o(n)\), since each end is an original end
or a cut vertex in that block. One can also see that a
path cannot leave and reenter a block since an outside
component attaches to only one site. Choose a large block
carrying a fixed positive fraction of its own order in path
mass, with both the bivalent count and the number of path
portions negligible compared with its order. Such blocks
exist by averaging. Indeed discard blocks with either bad
count greater than a vanishing fraction of their order,
taking that fraction slowly enough that the discarded
order is \(o(n)\), then use the bound \(2n\) on the
remaining order.

This gives a sequence satisfying the two inherited local
tests required by [line exclusion](no_lines.md). Its orders
diverge. The path portions of negligible count can be
restricted to lengths tending to infinity, losing negligible
mass, by a slow choice of the cutoff. The line exclusion
contradicts this sequence, proving (1). Consequently the
mass in all nonregular blocks of any such family is \(o(n)\),
by first bounding their orders and then using (1).

Two consecutive bridges on a path meet at a cut vertex.
If it has degree two in the block-cut forest and both
blocks are bridges, it has degree two in \(F\). Otherwise
it is a branching node of that forest. Thus the total
number of consecutive bridge pairs in the disjoint paths
is \(o(n)\). It follows for our given path family that
regular nonbridge blocks carry at least
\(\alpha n/2-o(n)\) of the mass, since bridge edges are
at most the nonbridge edges plus the path count and the
number of consecutive bridge pairs. By (1) some fixed
bound \(b_0\) therefore gives at least \(\gamma n\)
distinct regular nonbridge blocks of order at most \(b_0\)
for a fixed \(\gamma>0\).

## A forest retaining all regular passages

In each component of \(F\) connect the endpoints of \(X\)
there by a minimum tree, taking nothing if there are none.
Let \(T\) be this forest. Every cut vertex of \(F\)
belongs to it. Indeed for a cut vertex \(u\), each part
of its component off \(u\) contains an endpoint of \(X\),
since \(G-u\) is connected. The unique passages between
different parts must use \(u\).

For every regular block its two cut vertices are thus in
\(T\), joined there by a path inside the block. The tree
has just this passage in the block, as interior vertices
have no exterior incidences and none are terminals. In
\[
                            H=T\cup X
\]
every such passage lies on a cycle. To check this, for
a regular block with cut vertices \(u,v\), start at
\(u\) by an edge in \(F\) to a component at \(u\) away
from the block. Continue from there to \(v\) in \(G-u\),
stopping at first hit. This gives an exterior route
avoiding all block edges and its interior, since
the only other entrance is \(v\). Replace its successive
portions in \(F\) by tree paths. Their ends are among
\(u,v\) and the endpoints of \(X\), hence lie in \(T\).
Each replacement still avoids the block. Indeed deleting
its edges in \(F\) separates \(u,v\) by the block-cut
forest, and a tree path through the block between outside
sites would have to join these two sides. The resulting
walk gives an exterior path in \(H\), as claimed.

The forest \(T\) has \(o(n)\) leaves, so deleting
\(o(n)\) edges at its branching vertices leaves a
vertex-disjoint path family of count \(o(n)\), ignoring
isolates. This follows by the same sum of degrees at
branching nodes as before. Hence (1) holds for \(T\)
itself, and its mass on nonregular blocks is \(o(n)\).
No diameter assumption for the residual graph has been
used.

## Closing many passages at once

The cycle space of \(H\) has dimension at most \(|X|=o(n)\).
Choose a uniform even edge set. Each regular passage is
selected whole or missed whole, since its interior has
degree two, and toggling a cycle through it gives selection
probability one half. Fix an outcome retaining at least
\(\gamma n/2\) of the indicated regular blocks of order
at most \(b_0\). Decompose into edge-disjoint simple
cycles. Their number is \(o(n)\) by independence in the
cycle space. Every used passage belongs to just one cycle.

Fix \(b\ge b_0\) large enough that the total mass of
\(T\) in blocks of order greater than \(b\) is at most
\(\gamma n/64\) eventually. On each selected cycle write
\(j\) for the number of regular nonbridge passages in
blocks of order at most \(b\), and \(z\) for the number
of other edges. Write \(J=\sum j\ge\gamma n/2\).

Across these cycles there are \(o(n)\) consecutive pairs
of edges which are both bridges of \(F\). The same cut
vertex count used for paths applies, since the incidences
with bridges at branching cut vertices are bounded by
the sum of their block-cut degrees and no edge is used
twice. Hence the total number of bridge edges is at most
the total number of other edges plus \(o(n)\). Here a
run of bridge edges costs one for the run and one per
consecutive pair, and no cycle consists entirely of
bridges of \(F\). Counting nonbridge **passages** in
place of their edges also works, since a run of bridges
can begin only after the end of a passage or after a
remaining single edge. There are at most
\(\gamma n/64+o(n)\) remaining non-bridge edges outside
the \(J\) passages, by (1), the nonregular bound and
\(|X|=o(n)\). Consequently
\[
                   \sum z\le J+\gamma n/32+o(n).
                                                               \tag{2}
\]

A cycle with \(z<2j-4b^3\) can be made dyadic by
independently varying just its \(j\) passages. Indeed
each passes test 2. For the sums with fixed remaining
edges the maximum minus twice the minimum is at least
\(2j-z\). Since \(j>2b^3\), the
[bounded sumset lemma](menu_switches.md#an-interval-from-independently-varied-turns)
applies and retains an interval after losing at most
\(2b^3\) in total width. The upper end minus twice the
lower end decreases by at most \(4b^3\), so the upper
end is at least twice the lower end. This suffices for a dyadic
since the minimum is already at least \(j\). Equivalently
this is the [physical count](rank_packing.md#branching-and-physical-parity)
applied separately to the selected cycles.

Let \(J_0\) count the passages on cycles failing this
strict inequality. Then
\[
                    2J_0\le\sum z+o(n)
\]
since there are \(o(n)\) cycles and \(b\) is fixed.
By (2) the remaining cycles account for at least
\(J/3\) passages for large \(n\). Make all those cycles
dyadic. The changes preserve simplicity and edge
disjointness simultaneously. The interior vertices of
every changed block have no other incidences in \(G\),
and no other cycle uses edges of that block. Its two cut
vertices stay fixed. Thus the resulting dyadics have mass
at least \(J/3\), proving the sequence claim.

## Finite reduction

With explicit tests, for each \(\alpha>0\) there are \(c>0\)
and \(M\) such that in the finite statement one can
instead specify an edge transversal \(X\) of size at most
\(cn\) and require the two tests on \(F\) through order
\(M\). The edge-disjoint dyadic conclusion then holds
directly. Otherwise take \(c=1/i\) and \(M=i\) and apply
the sequence claim.

If the finite statement fails at some \(\alpha\), use
\(M=i,\ c=1/i\) to obtain a sequence with \(N>i\)
and with the maximum mass of edge-disjoint dyadics
less than \(n/i\). There are at most \(n/i\) given paths.
Take for \(X\) the union of the edges of a maximum-mass
dyadic packing. It meets every dyadic cycle by maximality.
Test 1 holds automatically at each fixed bound eventually.
Test 2 holds by the [two-link comparison](two_link_sites.md#the-density-bound-on-each-cycle)
applied to each bounded block with the two designated
sites. This calculation needs only the intrinsic degree
conditions, dyadic exclusion and order at most \(N+1\).
The sequence claim now contradicts the maximum-mass
assumption.

The sequence proof also works with a vertex transversal
of total incident edge count \(o(n)\), using those edges
as \(X\). Small vertex count alone does not ensure small
damage. For example, the wheel on a non-dyadic rim has
all its dyadics through a single vertex. Removing that
vertex leaves every rim site bivalent.

## Two strengthenings

**Three-connected hosts.** In the sequence argument no
regular nonbridge block of \(F\) can occur if \(G\) is
3-connected. Its two cut vertices separate its nonempty
interior from the exterior even in \(G\), since that
interior is untouched by \(X\). The exterior is nonempty
by the cut vertices in \(F\). Thus even the existence of
the indicated \(\gamma n\) blocks is a contradiction.
In the finite statement with a 3-connected host and
\(N>M\), after adjusting the constants, **every edge set
meeting all dyadic cycles has size at least \(cn\)**.
Indeed the contrary sequence with a smaller set gives
exactly the preceding situation. Under maximum degree
\(D\) this also gives a vertex transversal lower bound
\(cn/D\).

**Bounded degrees.** For any fixed maximum degree \(D\),
the finite transfer holds with **vertex-disjoint dyadic
cycles**, with \(c,M\) now also depending on \(D\). The
same improvement holds for the sequence claim. Here is
the only change to the proof. In \(H\) delete its bridges,
keeping all regular passages, which lie on cycles.
In the resulting bridgeless graph of maximum degree
at most \(D\), there is a distribution on vertex-disjoint
unions of simple cycles selecting each edge with probability
\(1/D\). Use this distribution in place of the uniform
even set. We obtain \(J\ge\gamma n/D\) and choose the
large-block tail error at most \(\gamma n/(64D)\)
instead. All cycle counts and passage arguments work
unchanged. The new passages are vertex-disjoint across
cycles as well, since their interiors are private and
their ends were on the original vertex-disjoint cycles.
For the finite reduction take as \(X\) every edge incident
with a vertex used by a maximum-mass vertex-disjoint
dyadic packing. With packing mass \(o(n)\) this costs
\(o(n)\) edges and maximality ensures it meets all
dyadic cycles.

To justify the distribution, suppose \(D\ge2\). Make two
slots at each vertex \(v\), joined by an edge of weight
\(1-\deg(v)/(2D)\). Make a pair of new sites for each
old edge \(uv\), one at each end, joined by an edge of
weight \(1-1/D\). Link each new site to both slots of
its end by edges of weight \(1/(2D)\). Weights sum to
one at every site. Every odd vertex set has cut weight
at least one. Indeed an odd number of the designated
pairs are split. At least three split pairs suffice
since each pair edge weighs at least one half. If only
a slot pair splits, each incident edge site contributes
one crossing link to its slots, giving the required
\(\deg(v)/(2D)\) extra. If only one edge pair splits,
one of its ends opposite both its slots suffices.
Otherwise the slot sets of its two original ends are
on opposite sides. A second old edge crosses this cut
of the original vertices by bridgelessness. Its two
new sites stay together, so at one end both links cross.

Thus by the perfect matching polytope theorem the weights
are a convex combination of perfect matchings. In a
perfect matching select an old edge if its pair edge is
absent. Both corresponding sites then use slots at their
respective ends, and at any vertex either both slots are
used this way or neither is. This gives a union of
vertex-disjoint cycles with the claimed marginals.

For completeness, the needed polytope assertion follows
by induction even for loopless multigraphs. Consider
extreme nonnegative weights with vertex sums one and every
odd cut of weight at least one. The order is even. If a
tight odd cut has both sides of size at least three,
contract either side in turn, discarding loops, keeping
parallel edges distinguished. Both smaller instances
satisfy the conditions, since the contracted side has
odd order. Their matching distributions by induction can
be coupled on the unique used cut edge by the common
marginals. The joined matchings realize the original
weights. If there is no such tight cut, extremality
precludes a nonzero perturbation on the positive support
with zero vertex sums, since sufficiently small changes
in either direction preserve every strict inequality.
Remove unit edges and their ends. In any remaining
component the minimum degree is at least two and the
edge count cannot exceed the order, by the linear
independence just established. It must be a cycle.
An even cycle permits alternating perturbation and
an odd one has cut weight zero, both impossible.
Thus the extreme point is integral. The bounded polytope
is the convex hull of its extreme points, completing
the induction, including the empty case.
