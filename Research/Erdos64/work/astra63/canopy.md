# Separating pairs around every finite set

Let \(H\) be an infinite locally finite simple 2-connected
graph, with all degrees at least three. Exclude dyadic cycles
and assume there is no [family 3 comparison](vertex_rank.md)
of any finite size in \(H\). Assume **no** vertex starts three
rays pairwise disjoint except at that vertex. The result
below does not need unimodularity. A dyadic is a power of
two at least four. All paths and cycles are simple.

Here is a partial counterpart to
[the three-ray theorem](universal_turns.md). At least one
of the following occurs.

1. Every finite set lies in the interior of a finite induced
   2-connected region with exactly two boundary vertices,
   with arbitrarily long intervals of **consecutive integers**
   among the lengths of paths between them inside. In particular
   there are arbitrarily long intervals of consecutive cycle
   lengths. If a class of edge-overlapping cycles is infinite
   at any bounded scale, every sufficiently large integer
   occurs as a cycle length.
2. The finite regions above, dropping the path condition,
   have unbounded orders of simple 3-connected skeletons in
   their SPQR decompositions rooted at a virtual boundary edge.

The former third alternative of arbitrarily tall aligned
trees with uniformly bounded leaf insertions is **excluded**
by [the two even comparisons](power_extras.md#excluding-unbounded-aligned-trees-with-bounded-insertions).
This applies with arbitrary bare levels.

There is no asserted edge prescription in item 1. The
progressions may arise on a different branch of the region
from a specified edge. The proof does not force a dyadic
from a progression by itself.

## Exhaustion by finite regions

For each vertex \(v\) there is a nonempty finite set
containing \(v\) with just two outside neighbors. Indeed
apply the [ray criterion](remote_switch.md#disjoint-rays-and-guards)
in \(H-v\) to its neighbors. After deleting at most two
vertices, all surviving neighbors there are in finite
components. Restore \(v\) and use its finite component.
Two deletions are necessary by 2-connectivity.

Every nonempty finite set has outside boundary of size at
least two. If two finite sets of boundary size two intersect,
their union has boundary size two by submodularity of the
outside boundary size. This follows from submodularity of
the closed neighborhood size by subtracting the set size.
If the sets are disjoint but adjacent, at least one outside
neighbor of each is absorbed into the union, giving the
same conclusion. Thus every finite connected subgraph is
contained in the interior side of such a two-site cut.

Let \(a,b\) be the two sites. Use the finite components of
\(H-\{a,b\}\) together with \(a,b\), including any edge
between them. The resulting finite region becomes 2-connected
by adding \(ab\) if needed, by compressing exterior excursions
after one deletion. Each component at the cut, including any
infinite one, sees both sites. The region is a chain of
blocks between \(a,b\), allowing bridges. Indeed any branch
off that chain would contradict connectivity after a single
deletion even after adding \(ab\). Every nonbridge block
on the chain has exactly two boundary sites in \(H\),
its entrance and exit. Every other vertex of the block
has its full degree there. Each boundary site has degree
exactly two within the block, since otherwise the block
would be a family 3 witness with empty selection. The
block is induced since the finite region was induced.

Every finite set lies in the interior of one such block.
First cover the set and all its neighbors by a finite
2-connected subgraph, starting with a cycle and adding
ears by the two-fan lemma. Cover this subgraph by the
finite region just constructed. It lies in one block
and all the specified vertices have all their neighbors
there. In particular the nonbridge blocks under
consideration have unbounded order.

## Path choices in the decomposition

Suppose alternative 2 is absent, and take an upper bound
\(M\) on the skeleton orders there. In each such block take
the [rooted reduced decomposition](clean_strands.md#decomposition-and-clean-pieces),
with an extra virtual boundary edge, parallel if necessary.
A piece is the expansion of a link, including the whole
block opened at the virtual edge. Its poles are the ends
of that link. Its interior has full degrees and both poles
have exterior incidences. Every piece is a single edge or
is 2-connected after adding the pole edge. As above,
each nonbridge block of a piece has bivalent entrance and
exit and all nonports have degree at least three inside
that block. Bridges cannot be consecutive. Hence every
nonbare piece has a nonbridge block and the degrees at
its poles are one or two. A port of a nonbridge block
has a neighbor outside its vertex set. Indeed it has degree
two inside, all nonports have their full incidences there,
and an omitted physical edge between the two ports would
give a witness by restoring it.

Each nonbare piece has terminal lengths of both parities
and a pair differing by one or two. Fix all but one
nonbridge block of its chain. In this block, with ports
\(s,t\), the [two-spare theorem](fixed_two_spare_step.md)
gives the small difference. An edge \(st\) or its addition
gives an odd length, since adding it when absent is a
family 3 operation and a forced dyadic uses the new edge.
A common neighbor gives an even length. Without one,
identify \(s,t\), dropping any resulting loop. This too
is a family 3 comparison, using the connected block minus
\(s\) and joining its former neighbors other than \(t\)
to \(t\). The merger has degree four or two and all others
have degree at least three. Any forced dyadic uses the
merger with one incidence from each preimage and opens to
an even terminal path.

For a nonbare piece \(X\), let \(k(X)\) be the largest
\(k\) such that the terminal spectrum contains a translate
of
\[
                  \{0,d\}+A_1+\cdots+A_k ,
\]
where \(d\) is positive and odd and each \(A_i\) is a
subset of \(\{0,\ldots,M+2\}\) containing zero with gcd
one or two. For a set containing zero we take the gcd
of its elements, requiring a nonzero element.
Require also \(d\le M\). This is possible
by descending to a deepest nonbare subpiece. Its links
are all bare so it is a rigid node, as a bare series
would have a bivalent interior and a bare parallel bundle
would duplicate an edge. In this piece both parities
occur within an order of at most \(M\). Propagate these
two options back up by fixing paths through the successive
containing links. Thus \(k\ge0\), and all quantities are finite.
Any piece can be used in a path through its parent
by fixing a skeleton circuit through its link and the parent
edge, so \(k\) does not decrease going up. In a series
node or on a fixed skeleton route, if a second nonbare
piece can be used together with \(X\), keep the full menu
from \(X\) and one small difference from the second piece.
This increases the lower bound by one. More generally,
\(s\) nonbare links on a route give \(k\ge s-1\).

### Every rigid parent adds a menu

Let \(e\) be the parent edge in a simple 3-connected
skeleton \(R\), and \(f\) a link expanded by a nonbare
child \(X\). We claim that \(k\) at this node is at
least \(k(X)+1\). By the preceding observation we may
suppose no other nonbare link lies on a cycle with
\(e,f\).

If \(e,f\) meet at \(a\), write \(b,c\) for their
other ends. All edges of \(R-a\) are bare since each
lies on a \(b,c\) path in this 2-connected graph.
The degree of \(a\) in \(R\) is three, since opening
at \(e\) gives degree at most two at its poles after
expansion. In \(R-a\) there is at most one bivalent
apart from \(b,c\). Hence it gives a small step by
the two-spare theorem. Use either path with any route
through \(X\).

Now suppose \(e,f\) are disjoint. With no other nonbare
link, the [two-mark gcd theorem](../shore_push/GeneralTwoMarkedEdges.md)
applies, since \(R-\{e,f\}\) is physical and has
no square or octagon. Use all cycle lengths through
both edges, subtracting their minimum to get one allowed
set \(A_i\). After removing the two edges the remaining
total lengths can be combined with every path in \(X\),
regardless of orientation.

Otherwise each other nonbare link \(h\) makes
\(\{e,f,h\}\) a three-edge cut by
[the three-edge criterion](two_mark_boundaries.md#a-body-behind-three-sites-away-from-the-ports).
There is at most one such \(h\). Indeed orient the cuts
towards one end of \(e\). Two incomparable shores give
two nonempty differences whose boundaries total at most
four by removing the contribution of \(e\). Nested distinct
shores would have an intervening nonempty set with boundary
at most two since \(e,f\) both cross both cuts. Both
contradict 3-edge-connectivity.

Each shore of this cut is nontrivial because \(e,f\)
are disjoint. The three endpoints on either side are
distinct, and contracting the other side gives a simple
3-connected graph, by the
[shore argument](clean_strands.md#decomposition-and-clean-pieces).
Deleting the contracted vertex leaves the physical
2-connected shore with at most one bivalent besides
the ends of \(e,f\) there. Vary the path between those
two ends by one or two on this shore and hold the
corresponding path fixed on the other. This proves the
claim. In particular the proof only requires a gcd
assertion for the disjoint two-mark case with no other
nonbare link.

## Consequences of many menus

If \(k\) is unbounded among the whole finite blocks,
a single allowed set occurs with arbitrarily large
multiplicity since \(M\) is fixed. For a set of gcd
\(g\in\{1,2\}\), all sufficiently large multiples of
\(g\) are nonnegative sums from the set. Indeed after
division by \(g\) the nonnegative sums attain all residues
modulo any one positive generator, and one can then add
copies of that generator. A finite list of consecutive
even numbers above this threshold therefore occurs in
the sum of sufficiently many copies by padding with
zeros. The reserved odd difference gives equally long
progressions of both parities with starts differing by
at most \(M\), hence arbitrarily long intervals of
consecutive integers.

To see why the stated alternative 1 uses arbitrary
finite sets, suppose there is a finite set \(S\) for
which \(k\) is bounded on all covering blocks with \(S\)
in the interior. This alone gives a sequence of whole
blocks of unbounded order and bounded \(k\), which is
the hypothesis used below. Otherwise the argument for
many menus holds on the blocks covering any fixed \(S\).
The two boundary vertices of each block can be joined
outside it since \(H\) is 2-connected and the block has
exactly those two boundary vertices. This proves the
assertion on consecutive cycle lengths by closing all
paths of the chosen interval with this same exterior path.

If there is an infinite class at scale \(L\), choose
the block with progressions of both parities having
width at least \(2L+2M\). After deleting its vertices an
infinite such class \(J\) still exists by
[local finiteness](infinite_block_gaps.md#parity-and-a-test-by-disjoint-links).
There are two disjoint links to distinct vertices of
\(J\), trimmed to leave the block at their last visits
and end at first visits of \(J\). They therefore use
its two boundary vertices. By [ear substitution](infinite_block_gaps.md#a-sufficient-condition-and-the-geometry-of-large-gaps)
the path lengths between these hits in \(J\) are
unbounded with eventual gaps at most \(L-2\). Since the
two progression starts differ by at most \(M\), the
progressions together supply at least \(L\) consecutive
integers. Close all their paths
using the same links and any of the paths in \(J\).
The resulting intervals overlap or abut from some point
onwards, proving eventual coverage.

## Bounded numbers of menus force aligned trees

Take a sequence of whole blocks of unbounded order
and bounded \(k\), with the same bound \(M\) on
rigid skeletons. Over all their nonbare pieces take
the **least** \(K\) for which pieces with \(k\le K\)
have unbounded order. All pieces with smaller \(k\)
have uniformly bounded order. For pieces with \(k=K\)
an R node has bounded order after expansion, since all
its children have smaller \(k\). A series node has at
most \(K+1\) nonbare children and at most \(K+2\)
bare ones, since consecutive bare edges would have
a bivalent joint. Unless there is just one nonbare
child of value \(K\), all children again have bounded
order. With just that child there can only be an
extra edge at either end, or both.

Consequently there are parallel nodes with \(k=K\)
of unbounded expanded order. Each has exactly two
alternatives, since each pole of the piece has degree
at most two. Both alternatives use a single incidence
at each end. At most one is a bare edge. Any nonbare
alternative thus begins and ends with a bridge and
is a series node. The bridges are distinct since a
two-edge path would have a bivalent interior. Removing
them leaves a chain \(Y\) with end degrees at least
two, all other degrees at least three. Either \(Y\)
has bounded order by the preceding series count or
it is itself a parallel piece of value \(K\). In the
latter case the single nonbare child rule leaves just
the two end bridges, and consecutive series nodes have
already been merged.

Expand the latter pieces recursively, stopping at
every bounded remainder \(Y\) of the former kind.
The result consists of two disjoint copies of a rooted
tree. Each internal vertex has either two children
or one child and a **bare edge** to its corresponding
vertex on the other copy. Each pair of corresponding
leaves has a connected insertion of uniformly bounded
order \(B\) between them, with the degree conditions
just stated for \(Y\). These are all private interiors
by the decomposition. The trees have unbounded height,
since bounded height and bounded arity would bound
the total order.

This is impossible by the
[aligned-tree height bound](power_extras.md#excluding-unbounded-aligned-trees-with-bounded-insertions).
Indeed every tree edge here is a unit bridge of the
respective series alternative. All leaf insertions have
maximum terminal length at most \(B\) by their order
bound. At each branching vertex the unused child gives
a connected two-terminal graph with end degrees at least
two, all other degrees at least three, and the two parent
vertices outside it. Its descendant pieces are private.
Thus the fresh-vertex and terminal-identification tests
of that result both use the assumed family 3 comparisons
in \(H\). The height is bounded by
\(O((B+1)\log^{3/2}(B+2))\), a contradiction.
This excludes the third alternative and proves the
dichotomy.

## Bare levels in both parity classes

Here is an auxiliary estimate for a single finite
configuration, used for comparison in
[the sharper counts](power_extras.md#aligned-crossings).
It is independent of the height bound.

Follow any deepest leaf on both copies and index its
ancestors from zero, starting with its parent. An
ancestor pair is bare if it has a direct crossing.
Two bare indices cannot differ by \(D-1\) for a
power of two \(D\ge2\), as this would give a cycle
of length \(2D\). At each nonbare index \(i\) there
is an unused child branch. The
[power crossing comparison](power_columns.md#two-copies-of-an-arbitrary-branching-tree)
still applies. Indeed before adding the two edges
from the current pair, the unused child piece has
both end degrees at least two and all others at least
three. After adding a fresh apex adjacent to both
ends, a forced dyadic opens to a crossing of length
\(2c_i\) with \(c_i\ge2\) a power of two. The crossing
length is at most \(2(i+1)+B\) by deepest descent.
A transit in the unused branch uses a single leaf
insertion or terminates at a bare crossing on the
way, since changing branches would repeat a pole.

For either \(e=0,1\), use the first \(n\) available
index positions \(i=2j+e\), \(0\le j<n\), including
the bare positions in the count. Put \(r\) equal to
the number of nonbare positions. Their costs
\(a_j=c_i/2\) are powers with
\[
                      a_j\le j+C,\qquad C=1+B/4.
\]
No two occupied positions \(j<l\) have
\(l-j+a_j+a_l\) a power, since multiplying this
sum by four gives a physical cycle length.
In particular the \(j-a_j\) are distinct and
at least \(-C\). Summing and using the \(r\) largest
possible indices for the upper bound gives
\[
                  \sum a_j\le r(n-r+C).
\]

For \(2r\ge n\), the
[tail recursion](power_extras.md#tail-recursion) with
\(L=1\) and no exceptions therefore gives
\[
     \frac{(2r-n)^2}{8}+\frac{2r-n}{2}
        \ \le\ \sum a_j\ \le\ r(n-r+C).
\]
In particular the restriction on the number of bare
positions applies to each parity separately, even
within a subtree using its own deepest leaf.

## Large skeletons with few expanded links

There is a further restriction on alternative 2. Suppose
there is a sequence of rigid skeletons \(R_i\) of orders
\(n_i\to\infty\) with uniformly integrable skeleton degrees
at a uniform skeleton vertex, and just \(o(n_i)\) links
having nonbare expansions. This includes the case of
bounded degrees and boundedly many such links. Then \(H\)
contains arbitrarily long progressions of step two of
terminal lengths in finite two-contact pieces. Under
unimodular rooting of \(H\), almost surely there are then
arbitrarily long intervals of **consecutive cycle lengths**.
The assertion about cycles uses no upper bound on the
degrees in \(H\) itself.

Indeed take the graph \(F_i\) consisting of just the
skeleton vertices and bare links, omitting also the parent
edge \(e_i\). It is physical, so has no dyadic cycle. At
most \(o(n_i)\) vertices are incident with an omitted
edge. At every other vertex all incident skeleton
edges are bare and the site is internal to this expansion,
so its star in \(F_i\) equals that in \(H\).

Every uniform-root subsequential limit of \(F_i\)
is one-ended and 3-connected almost surely. To see
this, take \(U_i\) the skeleton vertices inside their
original finite dyadic-free 2-connected host block.
Edges induced on \(U_i\) in that host but missing in
\(F_i\) have both ends exceptional. Their number is
\(o(n_i)\) by the hereditary linear edge bound of
[the marked limit argument](apex_limit.md#choosing-the-thresholds).
Thus the induced degrees are uniformly integrable and
the induced graph has the same local limit as \(F_i\).
Here and below any fixed-radius neighborhood of the
exceptional set has vanishing density by uniform
integrability. The [end theorem](integrable_ends.md)
gives at most two ends. The same local limit is obtained
from \(R_i\) by the skeleton degree hypothesis. Thus it
is infinite, of minimum degree at least three, and has
no finite component behind at most two vertices, since
such a finite trap would be visible with all its incidences
in a finite 3-connected graph of arbitrarily large order.
The [two-ended exclusion](../shore_push/VertexSeparatorLimit.md)
applies exactly as in the
[uniformly integrable version](remote_switch.md#prescribing-two-edges-and-the-finite-consequence).
One end and the absence of finite traps now give
3-connectivity.

For each \(m\), use the [universal region](universal_turns.md)
in the limit, taking a step-two progression of \(m+1\)
terms for each pair of boundary sites, subsampling a
longer step-one interval if necessary. Some bounded
radius suffices with positive probability, including
the neighbor layer to test the boundary. Hence for
some \(i\) such a region occurs in \(F_i\), away from
the exceptional vertices. Join the ends of \(e_i\)
disjointly to this region in \(R_i\), stopping at first
contact. These links do not use \(e_i\), and the two
contacts are boundary sites of the physical region.
Expand any nonbare links on the approaches by fixed
paths. Their private interiors are disjoint from one
another and the region. This transfers the progression
to terminal paths in the expansion of \(R_i-e_i\).

Finally suppose \(H\) is unimodular. It has an odd cycle
by the parity test in a two-contact block. Almost surely
some finite length \(l\) admits odd cycles of that length
outside every finite set. Indeed for each odd \(l\) the
vertices on such cycles form an invariant set, which
cannot be finite nonempty by sending one unit from every
vertex uniformly to it. Use local finiteness. Choose such
a cycle off the whole finite piece just obtained. Two
disjoint links from the piece to this cycle leave the
piece through its two poles. Either arc closes every
path of the progression using these same links. The
two progressions of cycle lengths differ by an odd
number at most \(l\), giving the asserted intervals
as \(m\) grows. This does not cover skeletons with a
positive density of expanded links or with degrees
concentrated on a vanishing fraction of sites.
