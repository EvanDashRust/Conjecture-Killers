# Disjoint paths leaving large cycles

This is a consequence of the
[metric diameter argument](infinite_block_gaps.md#dense-finite-windows-from-metric-diameter)
and the archived
[physical two-ended strip theorem](../shore_push/VertexSeparatorLimit.md).
Use finite simple **3-vertex-connected** graphs free of
dyadic cycles. Degrees are unrestricted. The connectivity
hypothesis is on the ambient graph. It has not been deduced
for general counterexamples to Erdős 64.

Fix \(L>1,\ m\ge2,\ A\ge1\), and a positive integer \(k\).
There are constants \(c>0,\ n_0\) depending only on these
parameters with the following property. Let \(C\) be a
simple cycle of length \(n\ge n_0\). Let \(U\) contain
its vertices and have size at most \(An\).
At least one of the following holds.

* There are \(m\) simple cycles through one common edge
  with successive length ratios in \([L,2L)\).
* There are at least \(cn\) pairwise vertex-disjoint
  paths of length \(k\), each starting in \(U\) and
  having all \(k\) further vertices outside \(U\).
* There is a [family 3 comparison](vertex_rank.md) on
  a connected subgraph of at most
  \((3k)^{k+1}\) vertices, all outside \(U\).

For \(k=1\) the last alternative can be omitted. Thus
this case forces a large matching out of every such \(U\)
in the absence of the cycle window. In particular for
graphs of least one-defect order, sufficiently large
in terms of \(k\), the last alternative is also impossible.
The paths in the second conclusion need not be geodesic,
and no pairing of their distant ends is asserted.

## A region of linear diameter

We first record the regional version of the
[uniform-layer argument](../shore_push/CubicLinearDiameter.md).
There is no sequence of connected induced regions \(W_i\)
in the stated hosts, of orders \(w_i\to\infty\), with

* \(o(w_i)\) sites having a neighbor outside \(W_i\), and
* intrinsic diameter at least \(\alpha w_i\) for some
  fixed \(\alpha>0\).

Indeed take complete distance layers inside the region
from one end of an intrinsic diameter. Choose a layer
uniformly. For each fixed window the expected total
number of sites in it is at most the number of layers
of the window divided by \(\alpha\). A layer with an
exterior incidence is seen with probability tending
to zero, also in each fixed window. Label sites by
distinct integers within each layer from one up to its
size. The finite window types are tight since bounded
total order leaves only finitely many types. The diagonal
stationary limit on integer levels has nonempty finite
levels of finite mean order and no dyadic. Each site
has full degree at least three. No finite nonempty
component can be trapped behind at most two sites.
Such a trap would be visible with all its incidences
in a finite window and would already violate ambient
3-connectivity. Edges skip no level, so this reasoning
does not require a degree bound.

For clarity, every site has a neighbor in the previous
level, and every component reaches unboundedly far right
as well. A component with a last level would meet every
level to its left. The expected number ending at any
given level cannot be positive since summing over all
nonnegative last levels would exceed the finite expected
size at level zero. Hence there are only finitely many
components, each meeting every level. Select one uniformly.
It has precisely two ends. The full level sections
separate the two directions. Their finite connected
hulls recur inside bounded windows of some fixed width
with positive frequency in each direction, by stationarity
and the ergodic theorem, allowing a different width on
each ergodic part. Thus rays escaping in the same
direction remain connected outside every finite deletion.
This is exactly the stationary strip ruled out in
[the arbitrary-degree argument](../shore_push/VertexSeparatorLimit.md).
The two-ended part there uses the finite mean layer
mass, absence of finite traps and physical dyadic exclusion,
all retained here. Passing from the host to induced
regions changed only the vanishing set of exceptional layers.

In the absence of the cycle window the diameter of
\(V(C)\) in the ambient metric is at least
\(n/(56\cdot4^K)\), using the \(K\) in the metric argument.
Thus no sequence of connected induced regions containing
these cycles, of order \(O(n)\), can have only \(o(n)\)
sites of exterior incidence as \(n\to\infty\).

For the matching assertion, otherwise choose a maximal
matching of size \(o(n)\) leaving \(U\). Add the outer
ends to \(U\). Only the endpoints of this matching may
still have exterior neighbors. The component containing
\(C\) in the induced graph contradicts the regional
conclusion.

## Bounding the total order behind a set

Here is an elementary observation independent of the
strip argument. Let \(S\) be any vertex set containing
\(U\). Consider a collection of components of \(G-S\),
each admitting a rooted tree of height at most \(h\le k-1\)
on its vertices, with the endpoints of every component edge
comparable in the tree. Height counts vertices. Assuming
the third alternative absent, the sum of their orders is
at most \(D_k |S|\) for a constant \(D_k\). Only
2-connectivity of the host is needed here in addition to
minimum degree three and dyadic exclusion.

Each such component \(W\) has at least two distinct
neighbors in \(S\) by 2-connectivity and \(|S|\ge2\).
If some vertex in \(W\) has two such neighbors there
is an \(S\)-to-\(S\) path of length two with distinct
ends and interior in \(W\). Otherwise collapse all
these exterior contacts to one new vertex \(z\), keeping
\(W\) and its edges to \(z\). This graph is simple,
has degree at least two at \(z\) and at least three
elsewhere. A dyadic cycle would open to an \(S\)-to-\(S\)
path of dyadic length with distinct ends. It cannot
avoid \(z\) or return to one and the same contact by
dyadic exclusion in the physical graph.

If there is no dyadic cycle, the collapsed graph contains
a smallest witness, where a witness is nonempty with
minimum degree two and at most one bivalent. We may
keep it induced. It is connected and has no cut vertex.
Otherwise use a component without the possible bivalent,
restoring the cut vertex when present. If the restored
cut vertex is a leaf remove it, losing degree only at
its neighbor. This gives a smaller witness.

Putting \(z\) above the component tree gives a tree
of height at most \(k\) with all edges between comparable
sites. Restrict it to the witness, reattaching surviving
sites to their nearest surviving ancestors. Connectivity
gives one tree. No vertex can have more than \(3k\)
children there. Indeed along the ancestor path through
that vertex choose up to three neighbors at each path
site to preserve degree three, or both neighbors at a
bivalent. At most \(3k\) child subtrees contain any
of the selected neighbors. Delete a child subtree
not so used, if one exists. Only sites on the ancestor
path can lose neighbors, and the retained witnesses to
their degrees contradict minimality. Thus the witness
has order at most \((3k)^{k+1}\). If it uses \(z\),
delete \(z\) to get a connected subgraph of \(W\)
with the required selected exterior contacts. Otherwise
use the witness itself with empty selection. Both give
the excluded third alternative.

We have consequently obtained one path per component,
each of length a power of two, possibly two, with distinct
ends in \(S\) and with all interiors disjoint. The length
is at most \(2^k+1\). In fact a graph admitting such a
tree of height \(h\) has no path on more than \(2^h-1\)
vertices, by deleting the root from a path and using
induction on at most two remaining portions.

At each fixed length \(d\) the paths project to a simple
dyadic-free graph on \(S\). Two parallel paths would
give a physical cycle of length \(2d\). Any simple
dyadic cycle of projected edges would lift to a simple
cycle of length multiplied by \(d\), again a power
of two. By the [linear edge bound](apex_limit.md#choosing-the-thresholds)
each projected graph has \(O(|S|)\) edges. Hence
there are \(O_k(|S|)\) components in the collection.
Add the root of each selected tree to \(S\). The
remaining components belonging to this collection
now admit trees of height at most \(h-1\) by restriction,
since there are no edges between different child subtrees.
Repeat for at most \(h\) rounds. The size of \(S\)
grows by at most a factor depending on \(k\) at each
round and absorbs every selected component. This proves
the observation.

## Packing the paths

Suppose the asserted constants do not exist. Take
\(n\to\infty\) with no cycle window, no comparison
of the stated size, and a maximal collection of the
paths of size \(o(n)\). Let \(X\) be all their
vertices, including the starts. Put \(S=U\cup X\).
In every component of \(G-S\) meeting a neighbor of
\(U\setminus X\), start a depth-first search at one
such neighbor. The height is at most \(k-1\), since
a root path on \(k\) vertices could be preceded by
a step out of \(U\setminus X\), contrary to maximality.
Depth-first trees have the required comparability.

The preceding observation bounds the total order of
these components by \(O_k(|S|)\). Add them all to \(S\).
Only vertices of \(X\) can now have exterior neighbors.
The induced component containing \(C\) has order \(O(n)\)
and at most \(o(n)\) sites of exterior incidence, the
required contradiction.
