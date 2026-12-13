# Where marked edges can survive after removing the hubs

The [component bound alone](marked_hubs_counterexample.md)
does not replace uniform integrability in the
[many marked edges theorem](many_marked_edges.md). Here is
a reduction for its use on an expanded terminal skeleton.
First there is a general assertion without any length test.

## A restriction in the hub-deleted limit

Let \(R_i\) be connected finite simple graphs of growing
order \(n\), with a set \(A_i\) of marked edges. Suppose every
cycle has at most \(t\) marked edges, with \(t\) fixed. The
version with this bound only for cycles through a specified
edge in a 2-connected graph gives the hypothesis with \(2t\),
by the richer-arc argument of the cited theorem.

Delete any \(o(n)\) vertices \(Y_i\) for which the remaining
graphs have a locally finite unimodular uniform-root limit
with finite mean degree, passing to a subsequence. Keep
both the surviving edge marks and a flag at each site
adjacent in the host to a deleted vertex. The hypothesis
on the limit is satisfied for the usual
[slowly increasing degree thresholds](apex_limit.md#choosing-the-thresholds)
in sequences with a linear edge bound.

**Claim.** Almost surely, in a component of this limit
with any flag, **every infinite 2-connected block has no
marked edges**.

For each fixed length bound consider paths off \(Y_i\)
between distinct flagged sites with more than \(t\)
marked edges. Select a maximal vertex-disjoint packing of
these paths. Attach one edge to a deleted neighbor at either
end. Each resulting path has distinct deleted ends, since
otherwise it would close to a cycle with more than \(t\)
marks. Parallel projected edges or a cycle in the
multigraph on \(Y_i\) would lift by the disjointness to a
cycle with too many marks. The packing thus has fewer than
\(|Y_i|\) members if that set is nonempty. If it is empty
there are no flagged sites.

The union of the packed paths has size \(o(n)\). Its
fixed-radius neighborhoods still have size \(o(n)\), even
without uniform integrability, given the stated local
convergence to a locally finite law. Indeed restrict to
roots with radius-\(2r\) ball of size at most \(K\).
Each site within distance \(r\) of such roots can see at
most \(K\) of them, by the ball around any one of them.
The excluded fraction tends to zero with \(K\). By maximality
and increasing the radius and length bound through the
integers, almost surely **no path between distinct flags
has more than \(t\) marked edges**.

If a marked edge is in an infinite block \(B\), marks on
edges of that block occur in every infinite side there
behind a finite deletion. To see this apply
[nearest-site transport](infinite_turn.md#the-boundary-hypothesis-under-mass-transport)
within each block with an internal marked edge, targeting
the vertices incident with such edges. The expected total
sent is at most the expected root degree since the blocks
at a vertex use distinct incidences. For the same reason,
in the whole component containing flags every infinite side
behind a finite deletion contains a flag. Passing from
infinitely many edge endpoints to edges within a given side
uses local finiteness at the deleted sites.

Start at a flag, approaching \(B\) by a path ending at first
contact \(x\), possibly trivial. In \(B\) grow a ray from
\(x\) containing more than \(t\) marked edges. The
[one-ray extension](many_marked_edges.md#a-ray-passing-through-many-marked-edges)
needs no second end for this assertion. At each step the
infinite component at the tip after deleting the earlier
prefix contains infinitely many marked edges and \(B\)
is 2-connected. Keep the prefix through the last required
edge. In the whole graph, delete the combined prefix except
its final tip. That tip still belongs to an infinite
component, by the unused tail in \(B\), and so can reach
a flag there. Concatenation contradicts the path restriction.
This proves the claim.

## Bounded terminal pieces

Suppose now that \(R_i\) are 3-connected skeletons of
growing order with parent edges \(e_i=a_ib_i\). For each
edge other than the parent substitute either a single edge
or a nonbare finite connected two-terminal graph becoming
2-connected upon adding the terminal edge. They have private
interiors and all internal vertices have degree at least
three. Mark exactly the nonbare edges in the skeleton.
Assume all substituted orders are bounded by \(K\) and the
physical expansion \(X_i\) of \(R_i-e_i\) is dyadic-free.
Assume also the bounded one-defect comparisons, for example
that \(X_i\) has order below the
[one-defect minimum](terminal_comparison.md) \(N\).
Suppose as above that the marks per cycle stay bounded.

The number of skeleton edges is linear. Bare edges form
a dyadic-free graph, so apply the hereditary linear edge
bound. For marked edges alone the circumference is bounded
by \(t\). Their graph has bounded degeneracy by considering
an endpoint of a longest path in each subgraph. Pass to
convergent degree frequencies, take the slow threshold for
the skeleton degrees and delete \(Y_i\), including \(a_i,b_i\).
The retained original degrees are uniformly integrable.
Keep the substitution types as decorations and at each
retained vertex also the list of incident edges to \(Y_i\)
with their substitution types. Take a marked local limit.
Types are from a finite set, and the decorated ball laws
are tight by the retained original degree bound.

Each substituted link admits a terminal passage of power
length including one and two. A terminal edge or common
neighbor suffices. Otherwise identify the poles. This
gives a simple graph of degree at least two at the merger
and at least three elsewhere. A dyadic is forced and must
open to a terminal path since the original piece is
dyadic-free. Thus **only \(o(n)\) skeleton edges have
both ends in \(Y_i\)**. Indeed at any fixed power,
a cycle of such edges would expand by their private
passages to a cycle of length multiplied by this power.
Their graph is therefore dyadic-free and has linearly many
edges in \(|Y_i|\). There are just boundedly many powers
and one omitted parent edge.

Expand the surviving edges and the links to deleted
neighbors, omitting the deleted ends themselves. Put
a flag in this physical graph at each site with an
incidence thus lost. The physical graph with one common
apex on these flags is simple and dyadic-free almost
surely. Indeed a site with two lost incidences is excluded
by the length-two packing, and for each dyadic the
corresponding [path packing](apex_limit.md#marks-and-path-packing)
excludes a new cycle of that length. Here the packing
is in \(X_i\) using the same \(Y_i\). Its fixed-length
interiors number \(o(n)\) in physical sites. The neighborhood
bounds apply to the physical residual too, since its order
is \(O(n)\), retained skeleton degrees are uniformly
integrable and all stretching factors are bounded by a
constant depending on \(K\). The input root is a uniform
retained skeleton site, of positive density in this
residual graph. Components made entirely of interiors
between deleted ends have order \(o(n)\) in total.

More explicitly take the uniform physical root limit as
well, recording the original skeleton vertices. Restricting
to roots at such vertices recovers the expansion of the
skeleton-rooted limit. The expansion in each fixed ball is
determined by a bounded decorated skeleton ball, since a
link has bounded order and any traversal has length at least
one. Thus the physical limit can be used before conditioning
on root type. It satisfies the local comparisons since these
involve bounded subgraphs and at most one extra vertex, and
the physical input orders tend to infinity below \(N\).
It has degree at least three counting flags, since only
the parent endpoints could lack degree and they were deleted.
The marked part of the [unique block conclusion](unique_block.md)
applies on the event of a physical flag. Every surviving
skeleton site with a deleted neighbor gives at least one
physical flag in its own expanded incidence. Indeed deletion
of one terminal leaves the rest of the link connected,
by 2-connectivity of its cap.

In this case the residual skeleton has a unique infinite
2-connected block, one-ended, with finite groups attached.
To see the correspondence, every deleted-neighbor piece
is finite and hangs only at its surviving base. Every
skeleton block expands to a 2-connected graph by routing
through other edges around any link whose inside has a
deletion. More precisely the exterior gives an alternative
between the link poles, so its virtual cap edge may be
replaced by that alternative. When a pole is deleted the
remaining part of its link is connected to the other pole.
Conversely a cut site of the skeleton still separates
the incident sides on expansion, and a bridge link
can belong only to finite blocks within its own expansion.
Thus infinite blocks correspond, and ends agree by projecting
and lifting paths through finite expansions.

It follows by the claim that the unique infinite skeleton
block on this event consists **only of bare physical edges**.
An incident nonbare edge can still lead to a finite group or
to a deleted vertex.

## A consequence for the finite groups

Fix a vertex \(v\) of that infinite block. Consider all
nontrivial components hanging at \(v\) in the residual
skeleton, before expansion. Together they are finite.
If there is one, its sites must have at least two distinct
deleted neighbors in the finite hosts. Otherwise removal
of \(v\) and at most one additional site disconnects a
finite part, impossible by 3-connectivity. This argument
uses a finite ball including all incidences of those sites
and the flags, without having to record the identities
of the deleted neighbors in the limit.

After expansion, each deleted-neighbor incidence gives
at least one distinct physical flag. The finite physical
group at \(v\) has at most two flags off \(v\) by the
[one-contact bound](apex_limit.md#finite-sides-and-the-number-of-ends).
Hence at most one skeleton component hangs there.
If one does, it has exactly two incidences to deleted
neighbors, each with just one physical flag, and there
are no further flags off \(v\) in that group. This
argument counts each incidence with its multiplicity.
A nonbare link to a deleted neighbor could include a
direct terminal edge, giving a flag at its surviving
base as well. Such a base inside a hanging component
is distinct from \(v\) and counted in the bound.

These assertions localize the positive density obstruction.
They do not show that the bare infinite block or its
armed finite groups are impossible.

## When there are no flags

In the 3-connected skeleton setting the event of no flags
cannot carry a marked edge either. This part needs uniform
integrability of the retained degrees but **no information
on the expansions**. If the invariant event \(E\) of no
flag and some marked edge has positive probability, take
vertices at distance greater than \(h_i\) from all flags
and distance at most \(h_i\) from a retained marked edge,
in the graph off \(Y_i\), with \(h_i\) tending to infinity
sufficiently slowly. The resulting sets approach the
probability of \(E\) in relative size and have \(o(n)\)
sites adjacent to the exterior in the original graphs.
For each fixed radius the tests are local, and in the
limit the two distance shells defining the boundary have
vanishing probabilities as the radius grows. No selected
site is adjacent to a deleted vertex. Use diagonal
convergence also with each fixed rooted marked ball type.
Neighborhoods of the boundary of fixed radius in the
residual graph have size \(o(n)\). Thus the induced
subgraphs have limit the conditional law given \(E\).

Now use [splitting near the marked edges](many_marked_edges.md#splitting-near-the-marked-edges)
directly on these induced subgraphs. The only required
input properties are uniformly integrable degrees,
vanishing boundary fraction, the same cycle bound,
and arbitrarily high limiting probability of a mark
within a sufficiently large fixed distance. The host
3-connectivity used in counting nonprivate corners is
that of \(R_i\), and all boundary sites are counted as
damage. This gives hyperfiniteness there and hence
at most two ends in this conditional limit. A finite
component behind one or two sites is impossible since
all incidences are visible without flags, contradicting
3-connectivity of \(R_i\). The [final merger and two-ended
closure](many_marked_edges.md#closing-a-double-ray-from-opposite-sides)
now apply. In the two-ended case transfer all incidences
at the finite central set to the **original** graphs,
possible since no site of the limiting component is
flagged. This contradicts \(E\).

Consequently in the bounded expansion setting, whenever
the number of marked skeleton edges is at least a fixed
positive fraction of the skeleton order, the event of
a residual flag has positive probability. Indeed only
\(o(n)\) marks can have two deleted endpoints, and the
uniform integrability of retained original degrees gives
positive probability of seeing an incident marked edge,
including marks on the list to deleted neighbors.
On the flagged event the unique infinite block is bare
by the preceding argument.

## Why a lowest dense node has bounded substitutions

Here is a way of arranging the bounded substitution hypothesis
in a proof by minimal countersequence for
[terminal progressions](terminal_progressions.md). Use the
same block and SPQR conditions as there. Every nonbare
substitution supplies both parities and a difference of one
or two. Comparisons exclude a nonempty one-defect subgraph
in the expansion, including the two-terminal expansion of
any rigid node opened at its parent edge.

At a rigid node let \(R\) be its 3-connected skeleton,
\(e=ab\) the parent edge, and \(f\) a specified nonbare
child. Suppose there are at least three nonbare children.
Then some other nonbare child \(h\) lies with \(e,f\)
on a common simple cycle of \(R\).

Indeed both \(a,b\) have degree at least two in the physical
expansion of \(R-e\), and all other degrees are at least
three. The expansion is a connected dyadic-free subgraph,
so both must have degree exactly two by comparison. Hence
the ends of \(e\) are cubic in \(R\). At most one choice
of \(h\) completes an edge cut with \(e,f\). A cut among
these three edges would have to use all three, and two
different such cuts would have a nonempty symmetric
difference of size two, itself a cut. This contradicts
3-edge-connectivity. Also, if all three were incident with
one site they would be that cubic site's entire cut.
Thus for one of the other nonbare children use the
[three-edge criterion](two_mark_boundaries.md#a-body-behind-three-sites-away-from-the-ports).
For intersecting edges delete their common end and link
the two other ends through the third edge in the
2-connected remainder.

For a terminal network \(T\) define \(r(T)\) to be the
largest \(r\) for which its path length set contains
\[
             L+\left\{\sum_{j=1}^r\epsilon_j d_j:
                         \epsilon_j\in\{0,1\}\right\},
                    \qquad d_j\in\{1,2\}.
\]
This number is finite since the largest and smallest
lengths differ by at least \(r\) whenever the displayed
menu occurs. It adds as a lower bound on independent
serial sections. Using the cycle above, fixing all other
sections in that cycle and through all ancestors, gives
\[
                 r(T_{\rm whole})\ \ge\ r(T_f)+1.
\]
Here \(T_f\) is the child expansion at \(f\), using the
step at \(h\). The same inequality holds with any nonbridge
block of \(T_f\) as the smaller terminal graph, by fixing
the rest of its block chain. Independently, if \(T_f\)
or any such block has even **one** progression of \(m+1\)
terms in steps of two, varying parity at \(h\) supplies
progressions of both parities in the whole. So in a
failure of the desired conclusion each of these smaller
graphs has no such progression. In particular each has
\(r<2m\), by pairing the increments of one.

For precision, suppose a growing sequence of failures has
a growing rigid node with at least three nonbare children
and unbounded maximum child order. Pass to a subsequence
on which the largest child grows. It contains a growing
nonbridge block after another subsequence. Indeed the
number of nonbridge blocks is at most \(r(T_f)<2m\),
since each supplies a step. Consecutive bridges would
give an internal bivalent and are impossible. Thus there
is a growing sequence of two-terminal block failures with
bounded \(r\). Among all such sequences minimize the
uniform upper bound on \(r\).

In this minimizing sequence, whenever a rigid node
has at least three nonbare children, the orders of its
child expansions are uniformly bounded over all these
nodes. Otherwise the same descent produces another growing
sequence of block failures with strictly smaller uniform
upper bound. No assumption on where the rigid node occurs
in the SPQR tree is required. This reduction allows a
proof first to treat sequences with bounded \(r\) and
bounded substitutions at dense rigid nodes, and then to
return to the original sequence. It makes no assertion
that these remaining failures exist.
