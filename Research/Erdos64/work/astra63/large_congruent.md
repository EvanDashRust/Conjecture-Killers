# Large finite pieces forced by a congruence in the marked limit

Use the bounded-group conclusion of the [sparse](hub_progressions.md)
or [dense](dense_hub_progressions.md) reduction. Work in an
individual marked component \(F\) with one infinite block \(B\),
one-ended. This block is bare, with just finite groups at
its vertices. Their orders including their bases are bounded
by some fixed \(K\). Marks record lost hub incidences, and
adding all marks to one apex \(z\) is dyadic-free. Use the
bounded one-defect comparisons of these reductions. The
arguments use only finite configurations in this component.
All paths and cycles are simple.

Suppose all changes of finite sections on double rays in
\(B\) preserve length modulo some \(d>2\). This includes
exact preservation. A **piece** consists of a finite
connected two-pole network in \(B\), becoming 2-connected
on adding the pole edge, with no other contacts to the
rest of \(B\). Single edges are allowed. Its size here
counts vertices of the network before adding groups.

**Result.** There are pieces of unbounded size. Exact
pieces have bounded size. Moreover in the rooted SPQR
decompositions of the pieces, the number of pairwise
incomparable varying subpieces must be unbounded.
Here varying means having two different actual through
lengths, and the subpieces are expansions of links in
the decomposition, allowing the whole opened network.
Thus bounded groups exclude the exact case \(g=0\)
of [the one-end analysis](one_end_marks.md) and force
branching if \(g>2\). This does not yet give independent
choices on one terminal path. Two incomparable links
can lie in different alternatives of a parallel node.

## Degrees and the short-diameter test

Every edge of \(B\) is on a double ray by 2-connectivity
and the ray form of Menger. A double ray using an internal
edge of a piece must traverse it between the poles, since
the piece is finite. Thus all its passage lengths agree
modulo \(d\). This also holds for each subpiece, by
substitution. An internal bivalent has a private power
arm at its group by [the marked comparisons](apex_limit.md#power-costs-at-the-actual-physical-joints).
Use no groups at the poles of a piece when working
inside it.

A nonpath piece has at least three internal bivalents.
Otherwise take a nonbridge block of the chain between
its poles. Its entrance and exit are the only possible
points of degree loss, since the completion makes the
whole network a single block chain. The
[two-spare lemma](fixed_two_spare_step.md) contradicts
the congruence. Hence any nonpath piece has at least
three incidences to \(z\) in its interior groups and
degree at most two at each pole. Indeed, if one pole
has larger degree the decorated piece with \(z\)
would be a one-defect witness, on pruning a possible
leaf at the other pole. This also shows that all
parallel nodes have exactly two alternatives using
one incidence each at both poles.

**Size from path length.** Any finite connected graph
under the same dyadic and one-defect exclusions, with
at most \(b\) vertices of degree below three and all
paths of length at most \(l\), has bounded order in
terms of \(b,l\). Take a depth-first tree of height
at most \(l\). At each node the child subtrees have
bounded size by induction from the leaves. At most
\(b\) of them contain an exceptional vertex. Each
remaining child subtree has exterior neighbors only
on the ancestor stack, including the node. It supplies
a path between two different stack sites, with interior
in that subtree and length a power including two.
Indeed if some vertex sees two stack sites this is
immediate. Otherwise replace the stack by one new
vertex with all its incidences to that subtree.
With at most one such incidence use the subtree alone,
which would be a one-defect witness. With at least
two, the new graph is simple and meets the one-defect
degree test, so a dyadic must pass through the new
vertex. Opening there gives the path, since equal
physical ends would already give a dyadic. Two subtrees
cannot give the same pair and length, since using
both paths would give a simple dyadic cycle. Thus the
number of children is bounded, proving the induction.

**Diameter.** Connected finite subgraphs of \(B\)
of growing order \(n\) with just a bounded number
of contact vertices have diameter \(o(n)\), where
every missing incidence is at a contact. Indeed adjoin
the private groups at all included sites, without \(z\).
Order remains \(O(n)\) and the internal distances
between old sites are unchanged. A linear diameter
would give a stationary strip from a uniform complete
distance layer, exactly as in
[the layer proof](hub_progressions.md#marks-in-distance-layers).
Contacts occupy negligibly many layers. All other
incidences are visible in the marked graph, and all
finite one-defect comparisons hold. A mark in the strip
is impossible by the [marked two-ended exclusion](hub_progressions.md#eliminating-both-kinds-of-strip).
An unmarked component has no finite trap behind two
sites. Indeed each nontrivial private group contains
a flag. A finite trap without any flags at its
interior sites would therefore have all its skeleton
incidences, contrary to the 3-connectivity of the
finite hosts. To see this also for a strip sampled
within a limit, transfer the finite pattern first
to \(F\) and then to a finite host. Every occurring
finite rooted ball type belongs to the support of
the original approximation almost surely, by
countability and visibility at all sites. At a site
of \(B\) without flags or nontrivial groups there
are no omitted incidences, even with the bounded
nonbare substitutions of the dense reduction.
The [unmarked strip exclusion](../shore_push/VertexSeparatorLimit.md)
now applies. These tests prove the diameter claim.

## Bounded expansions at one node

Consider an SPQR node with all child pieces of
bounded order, or all but one of bounded order.
In the latter case call the remaining child the
hole. We claim that the total number of new sites,
that is, all sites apart from the hole interior,
is bounded. Throughout, bounds may depend on \(K\)
and the uniform bound on the other children.

For a parallel node this follows by binarity. In a
series node any run of bounded links has bounded
length. Otherwise that connected portion with only
its two end contacts has linear diameter. There are
at most two such runs.

In a rigid node use [the band decomposition](clean_strands.md#decomposition-and-clean-pieces)
with weights the lengths of arbitrary link passages.
All simple paths across the opened skeleton have
congruent weight. Each link internal to a band has
weight divisible by \(d/\gcd(d,2)\), and hence is
nonbare. Omit the hole if present. By the
[nonbare path bound](nonbare_path.md), all simple
paths in this internal skeleton have bounded length.
The same holds after expansion of its links. Indeed
a simple path visits distinct skeleton sites in order
along such a path, with at most two partial links
at the ends. After adjoining private groups the
bound persists, and adding \(z\) at most doubles
it plus two, since \(z\) is visited at most once.

The number of exceptional sites is bounded. At most
two links enter the band at each side, by the
three-cut property or the original pole degree
bound. The hole can cost two more incidences. All
other internal sites have full degree including
flags, and \(z\) itself may count as exceptional.
By the size-from-path-length test the band is of
bounded order even after expansion, since the
connected interior of a band loses at most one
edge before expansion. Treat the components and
their groups separately. Unboundedly many bands
would now give a long consecutive run avoiding
the hole and both end bands. Consecutive bands
are joined by just the two seam links, with no
skipping links. Such a run with its internal seams
has boundedly many contacts, order linear in the
number of bands and at least linear diameter,
impossible. This proves the claim.

## Runs and branching

A nested run of varying pieces with one continuing
child at each step and all side pieces of bounded
size has bounded length. Otherwise take the portion
between its outer pair of poles and its innermost
pair, discarding the interior **and edges** of the
final child. It has at most linear size in the
run length by the one-node result. Regard it as
a sequence of layers, one per node, touching only
at successive pole pairs. Appearances of a vertex
in layers form an interval. A pole cannot persist
across two nonseries nodes. At each such node
a retained pole gains at least one incidence
toward the outside in addition to those in the
continuing child. Its degree in the outermost
piece is at most two. Consecutive series nodes
are merged, so the number of layers containing
one vertex is bounded by an absolute constant.
An outer-to-inner path exists by extending any
innermost route outwards, fixing a circuit through
both specified links at each node. Thus one
component has diameter at least proportional to
the number of layers. Its only possible contacts
are the four poles, contrary to the diameter test.

Exact pieces have bounded passage length by the
[exact-slot theorem](adaptive_slots.md). Here bounded
group orders imply the required local bounds on
all the spare-arm tests. Binarity and decreasing
lengths in nested exact parallel parts bound the
total size as in that proof.

Mark in each decomposition the nodes giving varying
pieces. Their ancestors are also marked by substitution.
If the number of incomparable such pieces were
bounded, so would be the number of leaves of this
marked tree. Hence there would be boundedly many
branching nodes and runs, with boundedly many
children in the marked tree at each branching.
Each run has bounded length by the preceding
argument, since all unmarked children are exact.
Thus the entire marked tree has bounded order.
Starting at its leaves, apply the one-node result
inductively to obtain bounded expanded size at
the root. This proves the branching claim as
soon as unbounded pieces are established.

## Every edge of an infinite torso

Suppose instead there is a bound on all piece
orders. Simplify \(B\) by merging parallel links
and replacing a nonempty finite component behind
two vertices with its incident edges by a link
between them. Retain the finite networks represented
by all links. Each component meets both poles, by
2-connectivity. Completion of the new link network
by a pole edge gives 2-connectivity by compressing
exterior excursions. The current infinite graph
also remains 2-connected by projecting paths after
one deletion. Suppression of a bivalent is included.

Use a fair order, for example testing all pairs
among the first \(k\) original vertices still present
at round \(k\), merging parallel links immediately.
The expansion of each original edge stabilizes.
It grows strictly whenever changed, and by the size
bound it stays inside a fixed finite ball of \(B\).
At each surviving vertex all incidences stabilize
by local finiteness. Thus the limit \(J\) is
locally finite, simple, infinite and 2-connected.
Indeed the stabilized links have disjoint interiors
with just the surviving sites as poles, cover all
edges, and permit projecting paths between survivors
after one deletion. They preserve the single end
by the same [finite expansion argument](two_ended_marks.md#reduction-to-bounded-exact-links).
A separation by two sites would therefore cut off
a finite nonempty component, which would have
stabilized with all its incidences, contrary to
fairness. Thus \(J\) is 3-connected. Weight each
edge by the length of a fixed passage inside its
link. Finite changes of double rays in \(J\) have
weight difference zero modulo \(d\), by lifting.

In fact \(2w(f)=0\bmod d\) for **every** edge
\(f=ab\) of \(J\). Choose a finite cycle through
\(f\) minimizing the size of \(D\), the complement
of the unique infinite component \(Y\) off the
cycle. This size is finite by local finiteness and
one-endedness. As in the [finite proof](interior_weights.md),
every site of \(D\) seeing \(Y\) lies on every
\(a,b\) path of \(J[D]-f\). Otherwise close the
path with \(f\), enlarging \(Y\). The connected
graph \(J[D]-f\) must be a block chain between
\(a,b\), since off-chain sites cannot see \(Y\)
and would be cut off by their attachment. No
nonbridge block is possible either. Its nonport
sites can each be avoided, hence none sees \(Y\),
contrary to 3-connectivity at its two ports.
Thus \(D\) is just the induced cycle and every
site of it sees \(Y\) by degree.

By the [escape argument](many_ends.md#a-finite-cycle-with-three-escapes),
the matroid on the cycle of disjoint escapes into
\(Y\) has no loops and has rank at least three.
Indeed after deleting at most two vertices take
an escape in \(J\) from a surviving site and trim
at its last cycle visit. Choose a site in a parallel
class different from those of both \(a,b\). To
each endpoint separately its two arcs give a
change on a double ray via disjoint escapes.
Thus twice either arc weight equals the cycle
weight modulo \(d\). Subtract the congruences on
arcs differing by \(f\) to obtain the claim.

Consequently every link is nonbare. A ray in
\(J\) now gives arbitrarily long lists of bounded
nonbare slots with the required congruence,
contrary to [the path bound](nonbare_path.md).
This proves the result.
