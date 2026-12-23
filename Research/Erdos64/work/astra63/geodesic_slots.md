# Cutting distant rails with outside labels of unbounded degree

This is a degree-free substitute for the single split in
[geodesic partition](geodesic_partition.md). Three kinds of cost
have different effects on later splits.

## Physical setup

Work in a connected subgraph G of a finite simple 3-connected H,
with an oriented geodesic P in G. A section F is a connected
subgraph of G meeting P in an interval I (including all its edges).
Assume |I|≥3 in vertices. Keep a set S of sites of G outside F,
and mark u sites of F. Every unmarked site of F has all its
incidences of H in F except possibly edges of G to S. Set

* a equal to the number of sites in S off P adjacent to F in G,
* l equal to the maximum length between the ends of I inside F,
* B an upper bound for lengths of simple cycles meeting I at least
  twice inside F with **one** of the following optional additions.
  Add a single site of S off P with its incident G edges to F,
  or an interval of P strictly before or strictly after I, with
  the G edges between that interval and F. Only intervals between
  contacts of S with F on the same side need be tested, including
  a singleton for one contact.

All lengths count edges. Marked sites need not retain all their
incidences. Every marked site is assumed in the core T, the union
of the simple paths in F between the ends of I. Equivalently it
is the chain of blocks between them, including bridges. Each
component outside T has exactly one attachment in T. In T each
nonempty set off I has at least two outside neighbors, since a
path through one of its vertices enters and leaves through distinct
vertices. These facts follow directly by the block-cut tree.

## Split lemma

For a fixed k≥2 take k successive disjoint child intervals of I,
with gaps of at least L≥6 omitted vertices between them. In each
gap let A and D denote the **whole** prefix and suffix up to and
after the gap, including other prospective gaps. Put
\[
       K=10+(l+B)/L .
\]
One can separate every such A,D simultaneously by deleting

* \(O_k(K^4)\) vertices off P,
* \(O_k(K^4+(1+a)K^2)\) sites of I, and
* pieces off I having in F at most \(2u+O_k((1+a)K^2)\)
  outside neighbors in total.

The third bill is an **internal** mark bill. It has no factor k
on the 2u term. One may additionally delete the gaps. Restore
deleted sites of child intervals with only interval edges. The
result has no component meeting two children. Indeed the part
between a last child hit and a first different child hit cannot
use any restored site, even as an endpoint. A restored site
there has only interval edges. Within each resulting child
component all original F edges can then be restored without
joining different components. In particular each restored P site
is a single internal mark. Losses from elsewhere to it in other
children are to a site of P outside those children.

## One gap

Take components W of F minus the two rails A,D that touch both.
The intervening I sites belong to one component. There is no
edge directly from A to D by isometry. Call W ordinary for this
calculation if it contains the intervening sites or gives a path
between two distinct contacts on a **single** rail of length at
least L/3 internally in W.

### Ordinary components

There are \(O(K^4)\) vertex-disjoint A,D paths using these
components with interiors off the rails. Take a monotone
subfamily of h rungs, reversing a rail if needed. As in
[distant rails](distant_rails.md#ordered-rungs) interpolate their
indices on the rails. Every additional path between ladder sites
internally outside it has index span at most
\(K_0=\lceil B/L\rceil+4\), also when the path uses a permitted
addition. Otherwise weave across the strictly intermediate
rungs, omitting at most one for parity of the destination rail,
and close with the additional path. This simple cycle meets I
at least twice and is too long. Rung lengths are at least L by
isometry.

For an interior index i more than \(K_0+1\) from either end, if
its rung is in the same W as another rung, use a first connection
to another rung through W. The returns via the two subrungs to
one rail or to the other have summed length at least 2L. If
alone in W, omit the intervening-site component, costing at most
one index. The prescribed long return on one rail is available
in every other ordinary W. Every rail contact of such an isolated
W is within \(K_0\) of i by an additional path to that rung.
All returns used stay in their indicated index neighborhoods
on the ladder, and each off-ladder component used meets such a
neighborhood. Two returns separated by more than \(3K_0\)
therefore cannot share any such component, since the contacts
of one component have index diameter at most \(K_0\).

Select greedily with index separations greater than \(3K_0\).
Install the selected returns on the cycle made by the two rails
and the two outer rungs. It remains a simple cycle meeting I at
least twice. Thus at most 3B/L returns were selected, giving
\(h=O(K^2)\). Erdős–Szekeres gives the claimed packing bound,
and Menger a cut of that order, allowed on both rails. Restrict
to the rails and ordinary components, truncating any packed path
to last and first contacts.

### Components where neither rail has a long return

Write X and Y for its sets of actual contacts on
A and D. In W plus just X and the contact edges, let T_X
consist of X and all vertices on paths between different X
sites. Each of its vertices has distance less than L/3 from A,
by splitting such a path at intervening X sites. If |X|≥2
then \(T_X\cap W\) is connected and contains every W neighbor
of X. Indeed any two such neighbors of different sites can
be joined in W with every vertex of the path in T_X, and
those of the same site connect via a neighbor of a different
site. The rest of \(T_X\cap W\) lies on such paths.
Every component of W minus T_X has only one neighbor in T_X,
counting X. To see this for |X|≥2, any two different T_X
sites have disjoint paths to different X sites in T_X,
allowing trivial paths. After any single deletion at least
one of the pair still reaches X, by the two portions of its
defining path, so this follows by Menger. An excursion joining
the two sites outside T_X would therefore enlarge T_X.
For |X|=1 this assertion is direct. Define T_Y symmetrically.

The two cores are disjoint and have no edge between them
by the distance between the rails. If both classes have at
least two sites there is at least one component of W outside
both cores touching both cores. Indeed W is connected and
each of the two core interiors is connected. Two such
components use the same X-side contact since the Y-core
interior connects them in W minus T_X, and conversely. Take
the **union** U including all these parallel choices. It is nonempty, has just two outside neighbors
in F, and deleting it cuts all crossings through W. Each
crossing uses one of the indicated components.

If one class is a singleton, each crossing still uses a nonempty
set behind at most two sites, albeit possibly a different set
for each crossing. For instance with Y singleton and |X|≥2 take
the component of W minus T_X containing the last W site before
Y. It has only one contact toward X, and its only possible
other contact is the singleton Y. For two singletons take W.
These sets are off I. The absence of direct edges between
the cores includes the possibility of an edge from T_X to Y.

### Common deletion for old marks

First consider the W of this second type **without** any
neighbor in S. Each of the crossing sets behind two sites just
constructed, using a single component if appropriate, contains
a mark. Otherwise its neighbors in H are all in its F boundary,
contrary to 3-connectivity, with a surviving site of I.
Its intersection with T is thus nonempty, off I and behind
at most two sites in T. It contains every part of the
corresponding crossing inside the set, since any such crossing
extends to an end-to-end path by I.

The maximal nonempty sets in T off I with at most two outside
neighbors in T are disjoint. Use submodularity on an intersecting
pair and the lower bound two for its intersection. Remove all
such maximal sets bearing a mark, with every hanging component
of F whose attachment is removed. This cuts all the indicated
crossings and costs at most 2u outside neighbors in F,
**once for all gaps**. The classifications and the remaining
cuts all use the original F, before any of these deletions.

### Outside labels

Among the W of the second type touching S, choose crossing
paths greedily with no repeated W or repeated tip until
maximal. Charge each selected W to any one of its neighbors in
S off P or to one of only two classes of neighbors on P,
according to the side of I. There are at most \(a+2\) charges
available as labels. In a monotone subsequence of one label,
the interiors of any two rungs can be linked by an additional
path. Stay in the separate W's up to their respective outside
contacts, trimming at the rungs. Use their common outside
neighbor or the P segment between their outside neighbors.
The connection is internally disjoint from the whole ladder
and uses at most one permitted addition. Hence all indices
lie within \(K_0\), by the earlier weaving comparison.
Erdős–Szekeres bounds the number chosen by \(O((a+2)K^2)\).

Delete their tips in P. For each selected W with both classes
of size at least two, also delete the set U above, costing two
inside losses. In the other selected W a singleton class has
already been deleted. Every unselected W has an entire class
of tips deleted by maximality, since any specified two opposite
tips connect through W. The union of all deletions over the
gaps has the stated costs. This proves the split lemma.
