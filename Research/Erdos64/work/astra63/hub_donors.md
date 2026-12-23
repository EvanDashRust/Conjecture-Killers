# Removing hubs without a residual connectivity hypothesis

Use [the linear bound for many hubs](many_hubs.md). The following
consequence does not require that removing the high vertices
leaves connected pieces of any prescribed size. As elsewhere, all
graphs are finite and simple and all dyadics are simple cycles of
power-of-two length at least four.

**Claim.** For each Δ there are \(c>0\), K and a lower order
threshold with the following property. Suppose J is dyadic-free
and lies inside a 3-connected graph H, with n vertices in J and
at most cn sites losing an incidence of H. Suppose a set Y of
at most cn vertices of J leaves maximum degree ≤Δ. Then for
large enough n there are at least cn disjoint bounded regions
of \(J-Y\), of order ≤K with at most one neighbor there outside
the region. Each gives a dyadic-free connected simple graph of
minimum degree ≥2 with at most two bivalents and order ≤K+2,
by the operation below. The whole regions with the optional
single neighbors can be chosen disjoint. Different constructions
may involve the same original high vertices, but the replacements
use one fresh vertex **per separate comparison**. These are not
asserted to be simultaneous physical subgraphs.

**Proof.** Write \(F=J-Y\) and \(C\ge1\) for the constant in the
many-hub theorem. Flag the losses outside Y and three arbitrary
vertices of F as base damage \(Z_0\). We take c small enough
that F is large. The second test of (T) holds off these sites by
3-connectivity of H, since the three padded sites leave a further
survivor after any two deletions.

Consider inclusion-minimal nonempty U lying off \(Z_0\) with
\(|\partial_F U|\le1\). Each is connected, since otherwise one
of its components qualifies. They include a minimal set inside
each nonempty violation. A hitting set for all the minimal sets
of size at most K together with one for the larger ones completes
\(Z_0\) to meet (T). Thus for sufficiently small c, any hitting
set for **all** of them must have size at least \(n/(2C)\)
when n is large, by (1) there and \(|F|\ge(1-c)n\).

Here are details to account for overlaps in this assertion. In
each connected component of F the eligible minimal sets are
also minimal without the damage restriction, since every subset
of an eligible set avoids all damage. An isolated site is one
possibility. In a nontrivial component a minimal U is a component
left by deleting its sole outside neighbor x. Indeed a whole
component with at least two sites is not minimal. In a component
without a cut vertex these sets are complements of one site,
so two sites hit all of them. In a component with a cut vertex
the minimal sets are just the interiors of the leaf blocks,
counting bridges as blocks. To check this, if the separating x
is a cut vertex, the branch in question contains a leaf block
interior, itself eligible before imposing the damage restriction.
If x is not a cut vertex, its complement contains a leaf block
interior missing x, since there are at least two such disjoint
interiors. This proves the assertion by minimality, and a leaf
block interior has no smaller one-neighbor set by 2-connectivity
of a nonbridge block or by being a singleton. Thus the large
sets admit a hitting set of size ≤\(2n/K\).

Take \(K>8C\). The small sets require a hitting set of size at
least \(n/(4C)\). Greedily take a maximal collection of disjoint
small sets. Their union hits all the small sets, so the collection
has at least \(n/(4CK)\) members. Each enlarged by its one
possible outside neighbor has size ≤K+1, and any site is in at
most Δ+1 enlarged sets since the original sets were disjoint.
A further greedy thinning gives at least \(a_\Delta n\)
disjoint enlarged sets for some fixed positive \(a_\Delta\).

Each U sees at least two distinct members of Y by 3-connectivity
of H and the padded sites. If one site of U sees two, charge
the resulting two-edge path between hubs. Otherwise retain U
with its internal edges and all its edges to the optional
outside neighbor x in F. Replace all U-to-Y incidences by edges
to one fresh site y. This is simple, gives y degree at least
two, and preserves all degrees on U. A dyadic here must use y.
Opening at y gives a path joining two actual members of Y
through the enlarged set, of that same dyadic length. They cannot
be the same member by dyadic exclusion in J.

At each power length, including two, there are \(O(|Y|)\)
charges by [the disjoint path argument](many_hub_fans.md#charging-witnesses-on-different-hubs).
For power two the same-pair exclusion is a physical square.
There are at most \(1+\log_2(K+2)\) lengths to consider.
Choose c small enough in terms of Δ, K that these charges cost
at most \(a_\Delta n/2\) members and \(c\le a_\Delta/2\).
All remaining comparisons are dyadic-free. If x has degree one,
delete it, leaving at most one new bivalent. All other sites
besides x and y had full degree. This proves the claim.

**Use at the two-defect minimum.** If M is attained as in
[the separator reduction](../shore_push/UnrestrictedPoleCuts.md)
by a graph G minimizing order then size, G lies in a 3-connected
host after adding the edge between its two bivalents. Only those
two sites are lost in G. Hence for each Δ either M is bounded
in terms of Δ or **more than** \(c_\Delta M\) sites have degree
above Δ. Otherwise removing just those sites and applying this
claim gives a strictly smaller two-defect graph. The same
comparison holds under a bound on the orders of all possible
two-defect donors only if those donors are known to be absent
up to K+2. No such absolute bound or absence is asserted.
In particular this argument neither supplies a finite
counterexample nor proves that no finite two-defect graph exists.
