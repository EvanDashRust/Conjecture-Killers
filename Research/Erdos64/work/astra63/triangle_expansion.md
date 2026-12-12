# Two extensions with a triangle-free region

Here and below treewidth refers to a vertex tree decomposition.
The two conclusions use finite signature calculations in addition
to written compactness arguments. Constants from the latter are
not numerically evaluated.

1. In any sufficiently large simple **3-connected** graph, if deleting
   at most \(cn\) edges leaves a triangle-free graph of treewidth at
   most five, there are at least \(cn\) edge-disjoint dyadics of
   length at most \(L\), for absolute \(c>0,L\). The original
   graph may have triangles and unbounded degree and treewidth.
2. In **any** dyadic-free simple graph, every set \(U\) inducing a
   triangle-free graph of treewidth at most **four** satisfies
   \[
                  |U|\le K(|N(U)|+b),
   \]
   with an absolute constant, external neighbors counted as distinct
   vertices, and \(b\) the number of sites in \(U\) of ambient
   degree less than three. Neither connectivity nor a degree bound is
   required. Triangles passing outside the region are allowed.

## Common stationary argument

We spell out the variant of [the decomposition proof](width_structure.md)
needed here. Let \(H\) be the surviving graph, with \(n\to\infty\),
no dyadics through lengths tending to infinity, and \(o(n)\)
exceptional sites \(D\). All other sites have degree at least three.
We shall use one of two classes.

* In case 1 take \(H\) triangle-free of treewidth at most five.
  Require every component after any at most two vertex deletions
  to meet \(D\), padded to at least four sites.
* In case 2 take \(H=F+z\) with \(F\) triangle-free of treewidth
  at most four and \(z\) adjacent to any subset of its vertices.
  Put \(z\) in \(D\) and in every bag. There is no condition about
  components after deletions. Use this particular decomposition.

Both classes have treewidth at most five. Each has a constant
bound on the order behind one bag, when all vertices outside
that bag have degree at least three. Use respectively the
[triangle-free calculation](triangle_treewidth.md) with bound
17, and [the fixed apex calculation](apex_triangle_treewidth.md)
with bound 19 ordinary sites plus the apex. In the latter case
a common bag for ordinary exceptional sites means a bag of
the decomposition of \(F\).

Apply [the skeleton construction](width_structure.md#locating-the-paths-in-a-decomposition).
For clarity, mark a bag for each site of \(D\), padding to
four labels if needed, and span them by a minimal subtree.
At each node enlarge the bag to include all its off-subtree
material, bounded as above because off-bag vertices there
have all their incidences. Set aside the enlarged bags at
marked, leaf and branch nodes, and also put the high-degree
tail in the hub set \(Z\). This uses \(o(n)\) sites. Its
complement has uniformly vanishing degree tails and a
decomposition on the remaining paths with bounded bag size.
In case 2, \(z\in Z\) always.

Use the stationary word of ordinary intervals along these paths
as in [the transfer proof](width_structure.md#realizing-the-comparisons-at-width-p).
The same padding gives the same actual hub slots in original
bags throughout any fixed window, with probability tending to
one. In particular all hubs touching any specified finite set
of whole ordinary intervals in the limit can be taken together
in an original bag on that path. By packing equal-length
[private links](pathwidth_hubs.md#keeping-the-actual-hub-ends),
almost surely each ordinary site has at most one hub incidence,
and no simple path with distinct hub ends, all interiors ordinary,
and any fixed dyadic length including two is seen in a finite
window. Here the link graphs are simple minors of \(H\) on
\(o(n)\) vertices with at most five times as many edges. Each
ordinary incidence is visible. The graph formed by attaching
one formal vertex at all marks is dyadic-free. None of these
statements uses connectivity of \(H\).

## Excluding finite pieces behind one ordinary site

In case 1 a finite ordinary component is impossible. Its nonempty
interior with its actual hub neighbors meets the hypotheses of
[the separator property](triangle_treewidth.md#a-stronger-separator-property)
in the original decomposition after restriction. This forces
a forbidden link. Likewise consider a finite ordinary piece
behind an ordinary vertex \(x\), taking the whole finite part
after deleting \(x\) in this component. All finite components
there form a finite union by local finiteness. The rest contains
a ray from \(x\) outside the piece since the ambient component
is infinite. We need a common bag also containing \(x\).

As in [the extra contraction](width_structure.md#realizing-the-comparisons-at-width-p),
realize a sufficiently long fixed initial segment of that
ray in the padded window. At least one of its first 18
vertices must occur on the original path of bags, since a
connected set off that path lies in one attached part of
order at most 17. Keep only the edges incident to the
finite piece and the initial path from \(x\) to this occurrence.
Contract the latter to \(x\). All other sites retained are
disjoint from that path. This simply moves the named boundary
site into a common bag with all relevant hubs. In particular
there is **no change** to any of the edges incident to the
piece and no new edge in that graph. It remains triangle-free.
Use the separator test with exception \(x\) to force a link,
using neither \(x\) nor any ray edge. This
again contradicts the link exclusion. The proof does not
require triangle exclusion after merging actual hubs.

In case 2 take the same finite part, with the optional boundary
site \(x\), and attach the formal vertex at its marks. Its
ordinary subgraph is a subgraph of \(F\) in a realizing
window, hence triangle-free of treewidth at most four.
All sites except the apex and possibly \(x\) have degree
at least three. The apex computation with zero or one
ordinary boundary site leaves no interior vertex. This
excludes both finite pieces directly.

We can now invoke [the guard and strand proof](pathwidth_hubs.md#finding-a-sequence-of-bounded-separators)
in each case. The exact local input originally obtained there
from 2-connectivity of the ordinary graph is that no finite
nonempty ordinary component survives behind zero or one
ordinary deletion. The preceding arguments supply this input.
Therefore the number of ordinary sites meeting hubs is \(o(n)\).
There are only \(o(n)\) ordinary components as well. In case 1
each must touch a hub since each component of \(H\) meets
\(D\). In case 2 a component missing the hubs would already
be a triangle-free minimum-degree-three graph of treewidth at
most four, contradicting the bounded-length theorem.

## The remaining two-site condition

Run the [bulk descent](pathwidth_hubs.md#returning-to-3-connectivity)
with these components and marks. The only further local
connectivity input is absence of finite nonempty pieces behind
at most two sites in the mark-free stationary layers. In case 1
the defining condition on \(D\) gives this at once. In case 2
the vertices of any such piece retain all their incidences in
a finite window with no marks. Take the incident-edge graph,
of treewidth at most four before any completion, triangle-free.
It has at most two boundary sites. Add a boundary edge for
the width certificate if necessary by extending one endpoint
throughout a decomposition. The width is now at most five,
and the two boundary sites lie together in a bag. Use the
[order table](triangle_treewidth.md) on the **original**
incident-edge graph with these sites as \(W\). It has order
at most \(|W|\), impossible. Thus the two-ended layer argument
applies in both cases and yields the contradiction.

Consequently for each of the two classes there exist absolute
\(C,L\) such that exclusion through \(L\) implies
\(n\le C|D|\), padding to at least four labels or handling
orders below four separately. Otherwise one could take the
excluded length and the ratio to infinity simultaneously.

## Applying the bounds

For the first conclusion, remove the allowed edges and the
edges of a maximal edge-disjoint packing through \(L\) in the
remaining graph. Mark all endpoints of removed edges, padding
to four. In the original 3-connected graph, a surviving component
missing the marks after at most two deletions would be separated
from a surviving mark, since it lost no incidence. The special-set
bound just proved thus applies. As in the [packing computation](width_structure.md#computing-packing-constants),
\(c=1/(8C(1+L))\) and \(n\ge8C\) suffice. The tree-automaton
test there also computes admissible constants in principle by
adding the first-order triangle exclusion in case 1.

For the second conclusion, use case 2 in place of the one-apex
lemma of [the external-neighbor proof](external_vertices.md).
The retained ordinary graph is an induced subgraph of \(G[U]\).
The link count applies to the actual dyadic-free graph without
a width restriction. In the threshold argument replace \(12m\)
by \(16m\) by 4-degeneracy and choose \(J_0\ge32R\).
This gives the claimed inequality. The merger can create
triangles through its apex. That is exactly why the ordinary
triangle-free signature calculation alone does not give this step.
