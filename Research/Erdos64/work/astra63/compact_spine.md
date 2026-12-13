# Small connected subgraphs carrying the hub contacts

Consider either of the settings of
[short parity representatives](hub_progressions.md) or
[bounded substitutions](dense_hub_progressions.md).
The full skeleton \(R\) is finite, simple and 3-connected.
Take a cycle \(Z\) through the parent edge \(e\),
of sublinear order. In the application with a nonbare
substitution \(f\), require \(Z\) to contain \(f\) as well.
All orders below vary along a sequence.

The conclusions apply also to the later stages of the
[recursive sampling](dense_hub_progressions.md#repeated-sampling).
To cover both versions, write \(U=V(R)\) at the initial
stage. At a later stage let \(U\) be the growing connected
induced set disjoint from \(Z\) with at most four exterior
incidences. Use \(n=|U|\), and measure all costs **inside**
\(U\). Take a prescribed set \(Y\) of \(o(n)\) vertices of
\(U\). At the initial stage include \(Z\) in \(Y\).
At later stages include all boundary vertices of \(U\)
in \(Y\). In the sparse case there are only \(o(n)\)
exceptional edges within \(U\), at later stages none.
In the bounded substitution case the same constant bound
on the marks per cycle holds in the full \(R\). The
physical graph of the internal edges in \(U\), omitting
the parent, has order and size \(O(n)\).

**Claim.** There are subgraphs
\[
                  Z\subseteq C_1\subseteq C_2\subseteq R
\]
containing all of \(Y\) and all vertices outside \(U\),
each of order \(o(n)\) inside \(U\). The graph \(C_1\)
is 2-connected. After deleting any two or fewer vertices
in \(C_2\), all surviving vertices of \(C_1\) are connected
in \(C_2\) with the deletions.

In particular any three distinct vertices of \(C_1\) can
be joined disjointly to three distinct sites of \(Z\)
inside \(C_2\), by Menger. All such linkages below permit
trivial paths and stop at first contact with \(Z\).

## Connecting terminals off a small deletion

In \(R[U]\) delete any \(o(n)\) vertices \(D\), and prescribe
another \(o(n)\) vertices as terminals in the remainder.
In each component connect its terminals by a tree of
minimum size, doing nothing for components without terminals.
The **total** order of these trees is \(o(n)\).

Suppose instead the total is linear along a subsequence.
The forest has \(o(n)\) leaves, terminals and vertices of
degree different from two, with \(o(n)\) total forest
degree at those sites. Split it into segments at all those
sites, and orient each segment arbitrarily. Choose a uniform
forest vertex. For any fixed \(r\), almost surely in the
limit it is more than \(4r\) steps on its segment from
both ends.

Call such sites deep for \(r\). Distances in the following
argument are in \(R[U]-D\). Any two deep sites at distance
at most \(2r\) must be on the same segment and separated by
at most \(2r\) steps there. In fact if the two sites are
in the same tree and further apart in that tree, add the
short path and remove the first \(2r+1\) edges of the tree
path between the sites, discarding the internal part of
that section except where used on the new path. No terminal
or branch is lost and the connected union has fewer edges,
contradicting minimality. The sites cannot be in distinct
trees since these are in distinct components. Consequently
for each vertex there are at most \(2r+1\) deep sites within
distance \(r\) of it.

It follows by double counting that at a uniform forest site
the laws of all fixed-radius balls are tight, including
the full original degrees within \(U\) of all sites there.
Indeed restrict to deep roots, and sum the ball sizes
or ball degree totals using the preceding multiplicity
bound and the \(O(n)\) size of \(R[U]\). Moreover every
fixed neighborhood of an \(o(n)\) set is avoided with
probability tending to one. In particular avoid all
boundary sites of \(U\), exceptional endpoints in the
sparse case, parent ends, and for each fixed power the
interiors of the [hub path packing](apex_limit.md#marks-and-path-packing)
for the deletion \(D\) in the physical graph on \(U\).
For the last test project each affected slot to its
surviving poles, at most two skeleton sites per affected
physical site.

Take a local subsequential limit retaining the oriented
segments, all slot types where applicable, and incidences
to \(D\) as flags with their types. The component of the
root contains a distinguished oriented geodesic double ray
\((p_j)_{j\in\mathbb Z}\), with \(p_0\) the root,
by the distance test at every radius. No other forest
vertices are in this component. Indeed for each fixed
distance test one must also rule out nearby forest sites
that are not deep. Those sites number \(o(n)\) for each
fixed depth and the neighborhood estimate applies. The law
is stationary under shifting the root to \(p_1\), since
the two ends of the oriented segments have negligible
density. These assertions concern the decorated graph,
including the deletion flags.

Assign each vertex to its nearest \(p_j\), breaking ties
toward smaller \(j\). The expected size assigned to \(p_0\)
is finite. To check this, in the finite graphs assign each
site of a component containing terminals to a nearest forest
site, ordering the segments arbitrarily and then along their
orientations to break ties. The expected size at a uniform
forest site is at most \(n\) divided by the total forest
order. The allocation within any fixed radius passes to
the limit since all nearby competitors there are on the
same oriented segment. Truncate the count and then increase
the radius and truncation to obtain the bound.

Now give every vertex \(v\) the integer level
\[
                  h(v)=\min_{j\in\mathbb Z}
                             \bigl(j+d(v,p_j)\bigr).
\]
The minimum exists since all terms are at least
\(-d(v,p_0)\) by geodesicity. We have \(h(p_j)=j\)
and levels across edges differ by at most one. The
level sets have finite expected size. In fact send one
unit per vertex on the integer line from its nearest
index to its level. By stationarity the expected totals
sent and received at zero agree. This construction
retains stationarity, since shifting the distinguished
root down the ray simply translates all levels. Every
vertex has a neighbor one level earlier, by following
a shortest path to a minimizing index or taking the
preceding ray vertex.

We have obtained the stationary strip of the
[sparse layer proof](hub_progressions.md#eliminating-both-kinds-of-strip)
or of the [bounded substitution proof](dense_hub_progressions.md#eliminating-flags-and-marked-edges).
For clarity, the strip is connected, each level is finite
and nonempty, and the geodesic witnesses both directions.
The argument by recurrence of finite connected hulls of
the level-zero section gives exactly two ends. For physical
rooting assign each link interior to the earlier level of
its surviving poles, or to the only one. The expected
physical mass per level is finite too. Indeed the expected
sum of original skeleton degrees allocated to the nearest
index zero is finite by the same finite allocation test
with the \(O(n)\) original degree sum as weights. Transfer
these weights to the levels by stationarity, and use the
bounded substitution size. All finite properties of the
limit component hold throughout the strip. In particular
the physical flags may be joined to one common apex by
the packing exclusions at every fixed radius.

Thus the same strip contradiction applies. Biasing by
physical level order gives unimodularity, with finite
expected degree by the hereditary physical edge bound on
three levels. The marked part of the
[unique block theorem](unique_block.md) excludes physical
flags. With none, complete finite incidence patterns transfer
to the full \(R\) by the local limit above. This transfer
does not require the levels to have been defined before
taking the limit. In the bounded substitution case the
[marked-cycle argument](dense_hub_progressions.md#eliminating-flags-and-marked-edges)
therefore excludes all nonbare links as well. The bare strip
has no finite trap behind at most two sites by the same
transfer. This contradicts the
[two-ended strip theorem](../shore_push/VertexSeparatorLimit.md).
It proves the total tree order assertion.

## Two augmentations

First take a connected graph \(C_0\) containing all of \(Y\)
and the whole graph outside \(U\), using only \(o(n)\)
sites in \(U\). Connect \(Y\) by the preceding tree assertion
with no deletion, including all edges to the exterior.
Every exterior component is thus connected to the result.
Include \(Z\) in full.

We use an elementary sparse certificate. In any finite
simple graph on \(s\) vertices one can retain at most \(4s\)
edges preserving the connected components after every
deletion of at most two vertices. Scan the edges, adding
an edge only if its endpoints are disconnected by some
such deletion of other vertices in the current graph.
A skipped edge is never needed. For \(s\ge3\) there are
at most \(4(s-2)-1\) added edges. Induct on \(s\), starting
with \(s=3\). Just before the last addition, a separator
of order at most two puts its ends on opposite sides.
All preceding edges are in the two induced sides, each
including the separator. On either side the retained
subsequence still satisfies the addition rule, since
disconnection persists on restriction. If both orders
are at least three, add the two inductive bounds and one,
using that their sum of orders is at most \(s+2\). If a
side has at most two vertices, it supplies at most one
edge and the other side has at most \(s-1\) sites. This
gives the same bound, including the case of two small sides.

For a current subgraph \(C\) of cost \(o(n)\) containing
\(C_0\) put \(D=V(C)\cap U\). Each component outside \(C\)
lies in \(U-D\) and its neighbors in \(C\) belong to \(D\).
Form a graph on \(D\) by completing each such neighborhood
to a clique. Retain the sparse certificate and for each
retained pair select one witnessing component and one
contact there for each end. Connect all selected contacts
within each component by the preceding tree assertion.
This costs \(o(n)\) in total since there are only \(O(|D|)\)
selected contacts. Add these trees, the retained contact
edges, and all edges on \(V(C)\) to \(C\).

After any deletion of up to two vertices **of the old**
\(C\), its surviving sites are connected in the enlarged
graph. Indeed compress excursions of paths in \(R\) to
the cliques, use the certificate with the same deletions,
and lift by the new trees. For \(C=C_0\), a single deletion
outside \(C_0\) already leaves \(C_0\) connected. Thus all
sites of \(C_0\) lie in one 2-connected block of the enlarged
graph, by its block-cut tree and the cycle \(Z\).
Keep just this block as \(C_1\). Repeat the augmentation
with \(C=C_1\). Any deletion of up to two vertices involving
a new vertex leaves \(C_1\) connected on its surviving
sites by 2-connectivity. This proves the claim with the
resulting \(C_2\).

## A third entrance off the hubs

For distinct \(x,y\in V(C_1)\), write \(J\) for the component
of \(C_2-\{x,y\}\) containing the remaining sites of \(C_1\).
Put \(C'=C_2[V(J)\cup\{x,y\}]\). For every \(v\in V(J)\)
there are three disjoint links inside \(C'\) from \(x,y,v\)
to distinct sites of \(Z\). Indeed after deleting both \(x,y\)
the assertion for the surviving start holds by the definition
of \(J\). After any other deletion of at most two sites, one of
\(x,y\) survives. In \(C_2\) it reaches a surviving site of
\(Z\). Excursions into the discarded components can only run
between \(x,y\), so after the last such excursion there is
still a surviving start reaching \(Z\) in \(C'\). Apply
Menger. Similarly for one prescribed \(y\), the component
of \(C_2-y\) containing \(C_1-y\), with \(y\) restored,
allows two disjoint links from \(y,v\) to \(Z\) by the
same test.

# Using one escape at the actual hub

We apply the claim to the hub-deleted uniform limits of the
[sparse proof](hub_progressions.md#which-components-can-occur)
and [bounded substitution proof](dense_hub_progressions.md#repeated-sampling),
at any one of the sampling stages. Take \(Y\) equal to the
enlarged hub set there, containing the required sites above.
Assume with positive probability we have a flagged component,
a unique infinite block \(B\) that is bare and one-ended,
finite private groups, and all bounded one-defect comparisons
as in the opening hypotheses, including after adjoining the
common apex. Use the change gcd \(g\) of
[the one-escape argument](one_end_marks.md).

**Result.** The case \(g=1,2\) with just two disjoint rays
to the end gives the same finite reroutings as with three
rays. In the sparse case, given a short \(Z\) as above,
there are runs of arbitrarily many terms in steps of two
of the parity of \(Z-e\) among the expanded terminal lengths.
In the bounded substitution case with \(Z\) containing
a nonbare \(f\) admitting a unit change, there are arbitrarily
long consecutive intervals. These conclusions are along
the convergent subsequence. No bound on the sizes of private
groups in the limiting law is needed.

## Two starts of opposite parity

A private arm at \(u\in B\) uses only the finite group there
to reach the common apex \(z\), possibly by a single flag.
If \(g=2\), the block \(B\) is bipartite by
[odd cycle escape](one_end_marks.md#removing-the-extension-requirement-at-small-gcd).
Write \(\chi\) for its bipartition. The values
\[
                 \chi(u)+c\pmod2
\]
of private arms of length \(c\) take **both** values.

Indeed \(B\) has finite induced 2-connected regions with
only two boundary sites containing any given finite set
in their interior. Use the [pair exhaustion](canopy.md#exhaustion-by-finite-regions).
The argument to obtain the region with these boundaries
uses only 2-connectivity and the absence of three disjoint
rays, omitting the degree deductions there. In detail,
in \(B-v\) there cannot be three disjoint rays from the
neighbors of \(v\). After deleting at most two sites all
remaining such neighbors therefore lie in finite components.
Restoring \(v\) gives a finite side with exactly two outside
neighbors. Unions of touching sides again have two outside
neighbors by submodularity and 2-connectivity. Cover a
finite 2-connected subgraph containing the given set and
its neighbors by such a side. At the resulting pair take
all finite components together with the pair. Adding the
pair edge makes the graph 2-connected, so without it the
blocks form a chain. The block containing the 2-connected
subgraph has the required boundaries and interior.

There are infinitely many bases with flags in their groups,
by the nearest-site transport and finiteness of the groups.
Include at least three such bases in the specified set.
Restore all private groups of interior sites of the region,
and join their flags to \(z\). The resulting dyadic-free
graph has degree at least three except possibly at its two
boundary sites, both of degree at least two. Its paths
between these two sites have both parities by the
[terminal comparisons](terminal_comparison.md#no-fixed-congruence-for-terminal-lengths).
Explicitly an edge or its addition gives odd length, and
a common neighbor or identification gives even length,
dropping a loop in the adjacent case. If all arm values
agreed, any such path would have parity given by the
boundary colors. It can leave \(B\) only by using two
private arms through \(z\), since otherwise it would
repeat a base, and the two arms together would contribute
the same parity as a passage in \(B\). This proves the
assertion.

## A finite configuration

Fix \(m\ge1\). We need runs of \(m+1\) terms of step two
or consecutive intervals of \(2m+2\) terms. In the limit
we construct a finite connected subgraph \(Q\) in the
residual skeleton with a tip \(p\) and an escape leaving
\(Q\) immediately at \(p\). There are two designated
incidences to deleted neighbors, allowed to coincide.
From either of these deleted ends to \(p\) there is a
menu of paths using only the designated incidence and
edges of \(Q\), in their physical expansions. The menus
have the following properties.

* Each contains a step-two run of \(m+1\) terms.
* Their union contains \(2m+2\) consecutive lengths.
* The lengths measured in the two menus can be chosen of
  opposite parities. In the sparse case they use only
  nonexceptional edges.

Here and subsequently a lifted incidence to a deleted
neighbor is used just at the start of the path. This
description never requires two such neighbors to have the
same identity in the finite host.

For \(g=2\), choose the two arms of opposite color values
just proved, connecting their bases by a finite simple
path in \(B\). Take a tip on the path adjacent to the
infinite complementary component. The two arms continued
to this tip have opposite parity. For \(g=1\), start with
just one private arm, repeating the same incidence.
Apply [the single escape extension](one_end_marks.md#concatenation-with-only-one-escape)
with the path and this tip, or with the single base for
\(g=1\). Repeating finite batches of occurring changes
gives a translate of an arbitrarily long progression of
step \(g\), added to the length of **each** initial option.
This follows by separating signs in a Bézout identity for
\(g\) as in the cited proof. For \(g=2\) allow enough terms
to absorb the fixed initial odd separation. These menus
meet the requirements with a common final tip \(p\). All
extensions use bare edges of \(B\). The portions in a
private group project to simple skeleton paths. They start
at one actual lost incidence and follow whole links since
the interiors are private and an already visited pole may
not repeat. Thus only the specified incidences and a finite
connected union \(Q\) of skeleton vertices are needed.

Almost surely one can take five such configurations
\(Q_i,p_i\) disjoint, and a finite connected subgraph \(A\)
off all of them with an edge to each \(p_i\). To see this,
first enclose each configuration in a finite region with
a connected guard off it in \(B\), separating its \(B\)
sites from infinity. Include all finite sides and private
groups there. Existence within a finite radius, including
the escape test, is invariant and measurable. For some
fixed radius in each realization there are infinitely many
choices by the usual mass transport excluding a finite
nonempty invariant set. Choose five with disjoint enclosing
regions, separated by at least two steps. The tips still
have escapes after deleting all other configurations.
Replace any excursion of a ray through another configuration
by a path in its guard and simplify. Thus the tips see
the same infinite component off the configurations by
one-endedness. Join their first neighbors there by finite
paths to form \(A\).

Only this last **finite** configuration is transferred.
Existence within some bounded radius has positive limiting
probability by countable union. Use the decorated residual
skeleton, recording each lost incidence and bounded link
type where appropriate. In the sparse case discard all
exceptional endpoints at the deletion stage. Ordinary
incidences to the hub set can still be used. In the bounded
substitution case all path tests are on finite link types.
The finite event requires no information on the identities
of the deleted neighbors or on which edges in the host
belonged to an infinite block. The \(o(n)\) vertices of
\(C_2\) inside \(U\) but outside \(Y\) have an \(o(n)\)
neighborhood at any fixed radius in the residual skeleton
by uniform integrability there. Consequently choose an
occurrence with \(A\) and all \(Q_i\) off \(C_2\). Its
designated incidences now have actual ends in
\(Y\subset V(C_1)\).

## Routing to the short cycle

Suppose first that three different configurations can
be assigned three distinct actual hub ends, one designated
end in each. Take the three disjoint links in \(C_2\)
from those ends to \(Z\). To join any two of the contacts
on \(Z\), use their links, the corresponding menus to
the tips, the two edges into \(A\) and a path in \(A\)
between their hits, possibly trivial. This is an ear with
all interiors off \(Z\). Each of the three approaches down
to \(A\) has a step-two run.

In the bounded substitution case, two of the contacts lie
on the same component of \(Z-\{e,f\}\), deleting edges only.
Replace the arc between them there by the ear. This keeps
\(e,f\), and varying \(f\) by one interlaces the step-two
run to give the consecutive interval after opening at \(e\).

In the sparse case use one fixed tree of \(A\) connecting
all three approaches. Label each contact by the sum modulo
two of its distance along \(Z-e\) from the first parent
end and its approach length to a fixed root of the tree,
using a chosen run. Two labels agree. The tree path between
the hits has parity given by the two root distances, so the
ear preserves the parity of \(Z-e\) while supplying the run.
This argument works for the given edge lengths, including
on the fixed links inside \(C_2\).

Otherwise use the bipartite graph between the five indices
and their designated actual hub ends. Its maximum matching
has size at most two. By König's theorem a cover of size
at most two leaves at least three indices whose designated
ends all belong to one set of at most two hubs.

If one hub \(y\) occurs as **both** designated ends at
least twice among these indices, take the one-hub graph
\(C'\) of [the third entrance argument](#a-third-entrance-off-the-hubs).
In \(R-y\) link the union of \(A\) and all five configurations
to \(C'-y\), trimming at last visit to the union and first
visit to \(C'\). This is possible by connectivity. If the
last visit is in a configuration, sacrifice just that
configuration and extend the link back through it and its
tip edge into \(A\). Otherwise its endpoint already belongs
to \(A\). The resulting approach from \(v\in V(C')-\{y\}\)
to \(A\) misses all unsacrificed configurations. There is
still one with both ends at \(y\). Use both its menus as
alternatives from \(y\), and the two disjoint links from
\(y,v\) to \(Z\) in \(C'\). We have an ear with consecutive
lengths. Substitute between the two contacts along \(Z-e\).
This gives both parities in the sparse case, and the
whole consecutive interval in the bounded substitution
case without needing to retain \(f\).

In the remaining case choose the two hubs \(x,y\) of the
cover. After losing any one of the at least three indices,
the remainder admits an assignment of \(x,y\) to distinct
indices. Indeed failure would require at least two indices
with both ends at a single hub, already handled. Take the
two-hub graph \(C'\) and its component \(J\) as above.
Use \(R-\{x,y\}\) to link the union to \(J\), trimming
and sacrificing at most one index as in the previous case.
Now take \(x,y\) at distinct remaining configurations and
the third approach from \(v\in V(J)\) to \(A\). The
[three disjoint links](#a-third-entrance-off-the-hubs) from
\(x,y,v\) to \(Z\) in \(C'\) complete the same construction
as for three distinct hub ends. The third approach may have
fixed length, since any two of the three include at least
one full menu.

In all cases passages are simple in the full skeleton
before expansion, and all used links have private physical
interiors. This proves the rerouting result, including
at later sampling stages where the fixed exterior may
be arbitrarily large. With the previous three-ray
argument the only remaining change gcd values in the
flagged obstruction are zero and those greater than two.
