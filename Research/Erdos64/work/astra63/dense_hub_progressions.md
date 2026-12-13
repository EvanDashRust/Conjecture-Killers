# Short representatives for dense bounded substitutions

Take the [bounded terminal pieces](marked_skeleton_limit.md#bounded-terminal-pieces)
with the local one-defect comparisons there. Thus \(R_i\)
are finite simple 3-connected skeletons of growing order \(n\)
with parent edge \(e=ab\). In \(R_i-e\) replace the marked
edges by nonbare terminal networks of bounded order \(K\)
to give a dyadic-free physical graph, retaining all other
edges as bare unit edges. Every simple skeleton cycle has
at most \(t\) marked edges, with \(t\) fixed. It suffices to
assume a fixed bound for cycles through \(e\), by doubling
it as in the [marked-edge theorem](many_marked_edges.md).
Neither the density of marks nor the maximum degree is
restricted.

**Claim.** After deleting \(e\) and any \(o(n)\) skeleton
vertices, both the number of components and the sum of their
diameters are \(o(n)\), in skeleton edges. In particular
cycles through \(e\) and any specified other edge can be
chosen of sublinear order. For arbitrary labels in
\(\mathbb Z/2\) on the nonparent edges, each attainable
label sum on a simple \(a,b\) path avoiding \(e\) has
a sublinear representative.

This extends the [sparse layer proof](hub_progressions.md#marks-in-distance-layers).
The key difference is that a stationary **physical** strip
first eliminates hub incidences. A separate argument then
eliminates the nonbare slots in its skeleton.

## Components and layers

Write \(Y_i\) for the deleted set. The number of skeleton
edges and the order and size of the physical graph are
\(O(n)\), by the [linear edge count](marked_skeleton_limit.md#bounded-terminal-pieces)
and bounded substitutions. Remove all physical vertices
of \(Y_i\) and all slot interiors with both poles deleted.
With just one pole deleted retain the entire remaining
part of the slot, connected to the surviving pole by
the cap property. Thus each surviving skeleton component
corresponds to a connected physical component. Flag physical
sites losing incidences to \(Y_i\). Use the
[hub path packings](apex_limit.md#marks-and-path-packing)
in the original physical graph. For each fixed power
\(D\ge2\) the interiors of the packing cover \(o(n)\) sites.

If there were linearly many components, linearly many would
have physical order at most a fixed \(s\). Choose one
missing \(a,b\) and the interiors of the packings through
\(s+1\). Its skeleton sites have at least three distinct
neighbors in \(Y_i\) by 3-connectivity, since they are
disjoint from the parent ends. Each incidence to such a
neighbor yields at least one physical flag. No site has
two lost incidences, by the length-two packing. Joining all
flags to one fresh apex gives a simple graph of minimum
degree at least three and no dyadic cycle, by the packings
through \(s+1\). This is a forbidden bounded comparison.

If the diameter sum is linear, form complete distance layers
in each surviving skeleton component starting at one end of
its diameter. Concatenate the lists and root at a uniform
layer. Assign the interior vertices of each surviving slot
to the earlier of its two pole layers, or to the only
surviving pole layer. All physical edges stay within one
layer or go to a consecutive one. Keep both skeleton and
physical data, including flags, and index sites within each
layer. The expected physical order per layer is bounded
since there are linearly many layers. Thus fixed windows
are tight and we can take a stationary limit. Each level
is nonempty and finite and has finite expected order.
Each fixed window misses the seams, \(a,b\), and the
packing interiors at any fixed list of powers almost
surely. Degrees are locally finite, with physical degree
at least three counting one extra for a flag. The physical
graph remains dyadic-free even with a common fresh apex on
the flags. All bounded comparisons hold there as well.

The surviving skeleton components and physical components
still correspond. All substitutions have bounded order,
all sites off the skeleton belong to a finite attached
or traversable link, and each such link retains its
specified connectedness. Every skeleton vertex has a
neighbor one level earlier. As in the
[sparse proof](hub_progressions.md#marks-in-distance-layers)
there is almost surely no component ending at a last
level. Indeed the expected number of components ending
at any given level is constant, and summing over nonnegative
last levels gives at most the expected size of level zero.
Thus finitely many components meet every level and there
are no others. Each is two-ended. For detail, choose a
component uniformly, preserving stationarity. A finite
connected hull of the component's section in level zero
exists within some bounded window. By recurrence for
each integer width, such hulls occur arbitrarily far
in both directions at some finite width almost surely.
Each ray eventually escapes in one direction by finiteness
of levels, and these hulls join rays escaping in the same
direction outside any fixed finite set. Both directions
have rays, by unboundedness and local finiteness.

## Eliminating flags and marked edges

Bias by physical level-zero order and choose a uniform site
there. This gives a unimodular law by translating each target
layer to zero in the mass transport identity. The expected
degree is finite by the hereditary linear edge bound on
the physical graph at levels \(-1,0,1\). The
[unique block conclusion](unique_block.md) on the marked
event excludes flags since every component has two ends.
Each component is seen with positive conditional probability
by this rooting. Hence there are no flags in the stationary
strip. In particular no surviving skeleton site still has
an omitted incidence to \(Y_i\), since that would provide
a physical flag in its own or a neighboring layer.

Now bias instead by the number of skeleton sites on level
zero, and root uniformly among them. This too gives
unimodularity. Every finite skeleton pattern with all
incidences at specified sites transfers to the original
\(R_i\) whenever its occurrence has positive probability.
Indeed it is visible in a finite window, with no omitted
hub incidences, seam or parent ends there. The layer bias
is absolutely continuous, so we can use a window type of
positive unweighted limiting probability. It follows
that no finite component can be trapped behind two or
fewer vertices in the skeleton, and the cycle mark bound
is retained.

No marked skeleton edge can occur. To see this apply
[the final marked-cycle argument](many_marked_edges.md#closing-a-double-ray-from-opposite-sides).
Its use of hyperfiniteness was only to obtain the end
bound, already available here. In a 3-connected component
the three-link merger contradicts the maximal number of
marks on a cycle, using mass transport to get disjoint
bounded witnesses. Otherwise a cut of at most two vertices
leaves precisely two one-ended sides. A double ray between
them with more than \(t\) marks exists by the
[ray extension](many_marked_edges.md#a-ray-passing-through-many-marked-edges)
on the event of marks. The finite pattern enclosing that
segment, with the two exterior trees and all incidences
at its central set, transfers by the preceding paragraph.
In the **original** \(R_i\), deleting the cut still leaves
a connection between the trees, closing the segment to
a cycle with too many marks exactly as in the cited proof.

Thus the stationary skeleton is all bare. We have a
two-ended stationary strip of finite mean level order,
dyadic-free, with no finite component behind at most
two vertices. This is excluded by the
[physical strip theorem](../shore_push/VertexSeparatorLimit.md),
as in the [regional argument](cycle_escapes.md#a-region-of-linear-diameter).
This proves the claim about component counts and diameters.

## Short paths and long terminal intervals

The conclusions on short representatives follow by the
[residual augmentation argument](terminal_progressions.md#short-paths-of-prescribed-parity-in-a-large-skeleton).
It uses only 2-connectivity of \(R_i-e\) and the two
sublinear bounds just proved. For an additional specified
edge \(f\), link the two parent ends disjointly to the
ends of \(f\) in \(R_i-e\) with those same bounds. These
links cannot use \(f\), since both its ends are occupied,
and a common end with \(e\) gives a trivial link. Restoring
\(e,f\) gives the required short cycle.

In particular suppose the [hub-deleted skeleton limit](marked_skeleton_limit.md#bounded-terminal-pieces)
has positive probability of a flagged component whose
unique infinite block \(B\) has three disjoint rays and
change gcd one or two. By the cited argument the whole
block is bare. Then the expanded \(a,b\) lengths contain
arbitrarily long consecutive integer intervals along
this convergent subsequence, provided a nonbare link exists
in each graph and has a unit change as in
[the terminal lemma](unit_passage.md#two-terminal-consequence).

Indeed obtain a finite 2-connected bare region \(W\) with
arbitrarily long step-two runs between **every** pair of
its distinct sites by
[the three-region argument](hub_progressions.md#handling-every-vertex-as-a-potential-entrance).
The construction uses only \(B\), and all its edges are
physical unit edges. The final property of \(W\) is a bounded
ball test in the decorated residual skeleton with positive
probability at some fixed radius for each requested length.
Choose a nonbare link \(f\) and the short cycle through
\(e,f\) in the original skeleton. Its vertices outside
the enlarged deleted set have fixed-radius neighborhoods
of size \(o(n)\) in the residual skeleton by uniform
integrability there. Thus choose \(W\) disjoint from the
cycle. In the full skeleton take three disjoint links
between them with distinct contacts and otherwise missing
both. Two contacts on the cycle are in the same component
after deleting \(e,f\). Replace their intervening arc
in that component by the corresponding links and a
variable passage in \(W\). Opening at \(e\) retains \(f\),
whose two consecutive lengths interlace the step-two
runs after expansion. Other links can be fixed because
slot interiors are private. This proves the assertion.

## The bounded group reduction with nonbare links

Assume a nonbare edge exists at every index and every
nonbare substitution has a unit change. Suppose no
\(2m+2\) consecutive expanded terminal lengths are possible,
for a fixed \(m\ge1\). Choose a short cycle \(Z_i\) through
the parent \(e\) and one selected nonbare edge \(f\) as
above. The [finite group descent](hub_progressions.md#descent-into-finite-groups)
works also in this setting. Here are the modifications.

### Nested sets

Use the [guard and body hypotheses](hub_progressions.md#a-chain-of-separators-with-bodies-on-the-side)
in the full skeleton. We can drop the requirement that all
edges induced by \(U_1\) be bare and square-free, requiring
only that the **bare subgraph** is square-free. For
\(d\ge20(2m+1)\) nested sets we obtain \(2m+2\) consecutive
expanded lengths.

Use the first \(2m+1\) batches from that proof and the
same three tracks in each intervening strip. The guards,
2-connected subgraphs \(C_i\), existence of the three
tracks and the restrictions on where they lie depend
only on the simple 3-connected skeleton. In the strip
starting at index \(l\) consider the body \(P=P_{l+13}\).
If every edge incident with or internal to \(P\) is bare,
the three-foot step and the routes into the tracks in
that proof apply verbatim. Only edges within the body
or from a foot into it require unit length. Other links
can be fixed to any one expansion because the two
variants use the same exterior.

Otherwise take such a marked edge \(xy\). Its endpoints
lie in \(U_{l+13}-U_{l+15}\), by the foot location in
the cited proof. In \(U_{l+7}-U_{l+20}\) link \(x,y\)
disjointly to distinct sites of the tracks, trimming
at first contact and allowing trivial links. Indeed
after deleting at most one vertex a surviving start
can reach a surviving track by connectivity in \(R\).
At first hit of an intact guard from either of the two
triples in the cited proof one can continue within
that guard to a track instead of leaving the band.
Menger gives the links, which cannot use \(xy\) since
both ends are occupied. For hits on one track, replace
the section between hits by the two links and \(xy\),
keeping another track intact. For hits on different
tracks use the prefix of one and suffix of the other,
connecting through the links and \(xy\), with the
third track as companion. In each case varying the
expansion of \(xy\) gives a unit step.

Thus the two disjoint passages through each strip have
fixed end sites and an independent step of one or two
in their total. Join through each intermediate \(C_i\)
by two disjoint paths, pairing free. Close at the last
\(C_i\) and link the first one to \(Z_i\) by three
disjoint links, with the same avoidance as in the
[ear construction](hub_progressions.md#preserving-the-parity-of-the-prescribed-cycle).
Two contacts on \(Z_i\) are in the same component after
deleting the two edges \(e,f\). Use these links and the
connections inside \(C_1\) as in that construction,
replacing the intervening arc within that component.
Both edges are retained. Pairing increments of one and
using increments of two singly gives \(m\) increments
of two. Opening at \(e\) and varying \(f\) interlaces
two runs to give \(2m+2\) consecutive lengths. No parity
assertion on a weighted intermediate \(C_i\) is needed.

### Repeated sampling

Initially include all sites of \(Z_i\) in the enlarged
hub set, taking the uniform residual skeleton limit in
[the bounded substitution reduction](marked_skeleton_limit.md#bounded-terminal-pieces).
At subsequent stages work in the growing connected
induced sets \(U_i\) of the
[recursive construction](hub_progressions.md#choosing-the-layers-recursively)
away from \(Z_i\), each with at most four exterior
incidences in the full skeleton. Now vertices of \(U_i\)
may meet nonbare edges.

The intrinsic diameter of each such \(U_i\) is sublinear
in \(u_i=|U_i|\). Use the layer argument above directly
on \(U_i\) with no further deletion, retaining the
substitutions of its internal links. There are \(O(u_i)\)
edges by the same hereditary linear bounds. The at most
four boundary sites occur in a vanishing fraction of
windows in a contrary linear-diameter sequence. The
skeleton has no finite trap behind two vertices, and
the marked-cycle argument still eliminates nonbare
edges in the stationary strip. For both statements
transfer finite patterns to the full \(R_i\), in which
all incidences at interior sites of \(U_i\) are retained.
Thus a connected guard on all the boundary sites costs
\(o(u_i)\) vertices.

At each later step include this guard in a fresh deleted
set within \(U_i\) and use slowly growing degree thresholds
there. The bounded substitution reduction still applies.
The hub packings are in the physical subgraph with both
poles in \(U_i\). All retained skeleton sites have lost
incidences only to the current deleted set since the
guard contains the boundary. For absence of a marked
edge on the flag-free event, the argument of
[the no-flag case](marked_skeleton_limit.md#when-there-are-no-flags)
uses the full \(R_i\) as ambient host. Its damage count
includes the boundary and each finite transfer is at
sites retaining all original incidences.

On this flag-free event the limit would therefore be
all bare, with no finite trap behind at most two sites.
It almost surely has at most two ends. Indeed the
physical graphs of order \(O(u_i)\) have at most four
boundary sites of possibly low degree and satisfy the
bounded comparisons. Apply the [fragmentation theorem](hyperfinite.md)
off the enlarged deleted set. To justify the threshold
choice one can pass to a subsequence with convergent
physical degree frequencies as well, and lower the
skeleton threshold as needed. Slot interiors have
bounded degree, and the degree at each surviving
skeleton site in the physical graph is at most \(K\)
times its skeleton degree. Thus a physical threshold
can be enforced by the skeleton cutoff, taking the
additional deleted skeleton vertices as prescribed in
the fragmentation theorem. The discarded interiors
between deleted poles have \(o(u_i)\) sites. This gives
the end bound by physical rooting and restriction to
skeleton roots, exactly as for the flagged limit.
The same reasoning applies initially with \(R_i-e\)
and both parent sites included in the deleted set.

The unmarked two-ended case is impossible by the
[physical two-ended theorem](../shore_push/VertexSeparatorLimit.md).
The flag-free component would then be one-ended and
3-connected, so would have three disjoint rays and
change gcd one or two by
[the small-gcd argument](one_end_marks.md#when-the-gcd-is-small).
The three-region construction and the short \(Z_i\)
above supply a contrary consecutive interval. Likewise
the flagged event cannot have an infinite block with
three disjoint rays and change gcd one or two. At later
stages all choices of the three-region witness are
automatically disjoint from \(Z_i\). The links to it
are taken in the full 3-connected skeleton.

Therefore flags occur almost surely and the infinite
block is bare and one-ended. Each nonempty component
of the residual skeleton off it is finite, with just
one attachment \(x\) there and exactly two incidences
to deleted neighbors, by the
[finite group count](marked_skeleton_limit.md#a-consequence-for-the-finite-groups).
At most two skeleton edges join it to \(x\). Otherwise
the expanded component, with \(x\), its links to \(x\),
the two physical flags off \(x\) and their common apex,
has at most one bivalent. This is a forbidden bounded
comparison. In finite occurrences the two deleted
neighbors are distinct by 3-connectivity of the full
skeleton. Thus this component has exactly three exterior
neighbors and at most four exterior incidences.

If these component orders have unbounded support,
take two disjoint finite occurrences of arbitrarily
large order for the next set and the side body,
as in the recursive construction. Here one records
the full list of lost neighbor incidences and their
types at retained skeleton sites, so multiplicities
are directly visible. A diagonal subsequence ensures
the orders grow. These selected bodies can be taken
of order at least two even if singleton components
also occur. Repeating for \(20(2m+1)\) layers would
contradict the nested-set result, hence at some stage
the component orders have bounded support.

At that stage the entire **physical** group at a base
also has bounded order. There is at most one such
skeleton component per base, and links have bounded
expansions. Each additional nonbare substitution from
the base to a deleted neighbor leaves at least one
flag off the base. Indeed the deleted pole must have
a neighbor in the link interior by 2-connectivity of
the cap. At most two such flags are possible by the
one-contact count. There is also at most one bare
incidence to a deleted neighbor. The bound on physical
group orders therefore holds uniformly in this
limiting law, and everywhere almost surely by visibility.

This gives the same remaining alternatives as in the
sparse case, now in an entirely bare infinite block
with uniformly bounded physical groups. It does not
exclude those alternatives.
