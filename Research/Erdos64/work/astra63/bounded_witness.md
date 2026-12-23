# Bounded two-defect obstructions in arbitrary graphs

All graphs are finite, simple and undirected. A dyadic is a
simple cycle of length \(2^j,\ j\ge2\). A **witness for F** is
a nonempty graph J that

* has no dyadic, has minimum degree at least two and has at most
  two vertices of degree two, and
* embeds as a subgraph of F after at most one vertex is deleted
  from J. The remaining sites give its **support** in F.

The optional missing vertex and its incident edges are arbitrary.
In particular dyadic exclusion must hold in J itself. A cycle
using the missing site need not lift to F.

**Written theorem.** There exist absolute \(K,C\) with the
following properties.

1. Whenever any F has a witness, F has one of order at most K.
2. If X is dyadic-free, Z contains every vertex of X of degree
   below three and \(X-Z\) has no witness of order at most K,
   then
   \[
                          |X|\le C(|Z|+1).
   \]
3. Writing b for the number of vertices below degree three in a
   dyadic-free X and r for the maximum number of witnesses of
   order at most K with pairwise disjoint supports,
   \[
                           |X|\le C'(b+r).
   \]
   The witnesses may all be required to be connected, with
   exactly two nonadjacent bivalents, and 3-connected upon
   adjoining the edge between them.

These constants have **not** been evaluated. The proof uses
[the line closure](line_closure.md) and its written inputs.
Existence of a two-defect obstruction alone would not disprove
Erdős #64. In particular, the theorem does not turn comparison
with smaller graphs of minimum degree three into an induction
proof of #64.

## Restricting the line proof to tests outside the damaged sites

For a contrary sequence in the finite line assertion, assume only

* every site outside Z has degree at least three in X, and
* there is no witness for \(X-Z\) of order less than \(|X|\).

As before X has no dyadic, \(m\to\infty\) and \(h+|Z|=o(m)\).
Longestness and all physical cycle tests take place in X.
The [scope check](scope_review.md) verifies the hypotheses in
the earlier papers for this strengthening. We summarize the
important distinction.

If U is nonempty, avoids Z and has at least three sites outside
it, then a boundary of at most two is possible only if there
are two boundary sites and **both belong to Z**. Indeed keep
all edges at U and the outside neighbors. Prune leaves and
isolated vertices. The graph is not a forest since a tree
containing a vertex of degree at least three needs at least
three leaves, and leaves can occur only at the boundary.
At most two sites have degree below three throughout pruning.
The resulting smaller dyadic-free graph would be a witness if
at most one of the outside sites were in Z.

Put Z in the initial removal set of [the rank proof](r2.md).
In [the joint estimate](r1.md) the private leaf articulation
is outside Z. Hence the interior cannot see just one other
outside site. The full leaf block is disjoint from Z. Folding
its incidences to a fresh site uses just one deletion to leave
a subgraph of \(X-Z\), and the fold misses enough path sites
to have smaller order. In the two-link argument both poles
are outside Z. In the splitting arguments only a single outside
neighbor would be present on an undamaged branch. In
[fragmentation](fragment_m.md) move Z outside the interior.
Every bounded test on a physical limit graph after the removal
of Z and high vertices uses at most one further vertex, including
the common apex where needed. Every finite pattern remaining
after that deletion embeds in \(X-Z\), since we work in the
connected root component even when a pattern is disconnected.
The second application of localization is inside this limit,
which passes every finite order test. Thus neither a second
auxiliary vertex nor a test behind two members of Z is required.

## From paths to total order

Suppose \(|X|/(1+|Z|)\to\infty\) under the two hypotheses above.
Fix an integer l. There are \(\Omega_l(|X|)\) disjoint paths
on l vertices. Here are details justifying the change of scale.

Use [the uniform-root construction](apex_limit.md) on X with Z
included among the hubs. The hereditary edge bound gives tight
original degrees. A sublinear additional set of high sites may
be put into the hubs so that the remaining degrees are uniformly
integrable on scale \(|X|\). In particular neighborhoods of
sublinear sets occupy sublinear volume at every fixed radius
in the remaining graph. At each fixed power price the maximal
packing of paths between hubs, disjoint internally in the
remaining graph, has size \(O(\#\text{hubs})\) by the
[equal-price argument](many_hub_fans.md). At price two this
also removes multiple incidences locally. The limit at a
uniform surviving vertex has minimum degree two and at least
three counting one direct mark, with no dyadic even after
adjoining one apex.

The root component cannot be finite. If it has at least two
marks, adjoin the apex and obtain a bounded witness, with at
most the apex bivalent. If it has at most one mark use the
component alone. The argument is by countability over every
finite rooted type, with an extra viewing layer to certify
completeness of the component. This proves infinitude almost
surely. A uniform root therefore sees a path on l sites for
any fixed l. Some fixed bound on the order of the doubled
viewing ball retains positive probability, say at least \(1/2\).
Greedily keeping disjoint viewing balls loses only this bounded
factor. The claim follows by local convergence and subsequences.

Now take l tending to infinity slowly so those paths cover
\(m_0\) sites with \(m_0/(1+|Z|)\to\infty\). Take the same
budget \(h=m_0/l\) of paths but maximize their total order
m in X. Then \(m\ge m_0\) and \((h+|Z|)/m\to0\), contrary
to the restricted line assertion. Consequently there is an
absolute C giving the linear order bound with the strict-order
witness test.

## The nested minimum

Given any F admitting a witness choose one J of least order,
then least size. Put into Z its optional deleted vertex and
its at most two bivalents. Then \(J-Z\) embeds in F, so there
is no witness for \(J-Z\) of smaller order than J. This is
simple composition of **subgraph embeddings**. We never delete
a second site of the new witness. The order bound just proved
applies to X equal to J, since J itself has no dyadic and
all degrees outside Z are at least three. Hence
\[
                              |J|\le4C .
\]
This proves 1 with \(K=\lceil4C\rceil\), and 2 follows immediately.
It is immaterial that F itself may have dyadics.

Every subgraph of J with the required degrees would itself
qualify, using the same deletion if needed. The subgraph-only
part of [the least-pole proof](../shore_push/UnrestrictedPoleCuts.md)
therefore applies. Discarding components, deleting one edge
in the absence of defects, deleting a unique bivalent, deleting
two adjacent bivalents, or keeping a side behind at most two
sites and pruning, all use only subgraphs. These operations
give exactly the connectivity and terminal conditions stated
in 3. In particular the support can be taken connected. One
can always delete a site even if none was needed originally.

Finally take a maximal disjoint collection of such supports of
order at most K and put its union, together with the b low sites,
into Z. A bounded witness left in \(X-Z\) would give one of
the prescribed type there by the same minimization. By 2 the
order is at most \(C(1+b+Kr)\). If X is nonempty and b vanishes,
X itself is a witness before any deletion, so \(r\ge1\) by 1.
This absorbs the additive constant. The empty case is immediate.
