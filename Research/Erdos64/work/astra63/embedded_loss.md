# Linear order from a vertex boundary of three

**Written result under the [fixed-base argument](fixed_base.md) and its inputs.** There is an absolute, unevaluated constant C with the following property. Let X be a nonempty finite simple dyadic-free graph, of order at most the [one-defect minimum](terminal_comparison.md#exact-reduction) N. Let Z be a subset of vertices. Assume every nonempty set U disjoint from Z with at least three sites in its complement has at least three different outside neighbors. Then
\[
                             |X|\le C(1+|Z|).                  \tag{1}
\]
No maximum degree or ambient-order ratio is assumed. In particular, if N is infinite, the conclusion holds without an order bound. If N is finite, this does **not** bound arbitrary larger examples. The result is noneffective, so it does not rule out any fixed finite minimum by itself.

## Proof

Suppose \(n=|X|\to\infty\) with \(1+|Z|=o(n)\). Enlarge Z to at least three sites and complete it to a clique. This is a simple 3-connected host for X. Indeed deleting at most two sites leaves the surviving marked sites in one component, and any other component would be a nonempty unmarked set with at least three original sites outside and at most two outside neighbors in X. All lost incidences are at Z.

Put \(h=|Z|\). For any fixed l there are eventually h disjoint paths of l vertices. Otherwise take a maximal family with fewer than h such paths and let S be their sites together with Z. Every remaining component has a neighbor in S by the boundary assumption. It has no path on l vertices so every vertex is at distance at most l from S. Every unmarked site has degree at least three by the singleton test. Thus the [bounded radius theorem](radius_N.md) gives \(n=O_l(|S|)=O_l(h)\), a contradiction. Its finite order comparisons hold eventually on this sequence.

Consequently an optimal packing of at most h paths has order \(m\ge lh\) eventually for each fixed l. Thus \(m\to\infty\), \(h+|Z|=o(m)\), and X and its completion meet E with initial cut Z. This contradicts [the fixed-base theorem](fixed_base.md#the-contradiction). The contradiction by sequences proves (1). Conversely (1) immediately forbids E because the host gives the stated outside-neighbor condition and \(|X|\ge m\).

In particular in a dyadic-free graph X of order at most N, any vertex set inside a 3-connected host with full host stars except at Z satisfies this bound with the same absolute constant. This extends [bounded degree linear loss](linear_loss.md) at the cost of the order comparison. At a two-defect minimizer of least size second, adding its terminal edge supplies such a host with two marked sites. This gives \(M\le3C\) if M is finite, without a term counting high sites. As discussed in [the finite bridge audit](ViseHandoff.md#two-logical-tasks), the value of C is not known.

## A finite localization of the missing case

Suppose \(X\) is dyadic-free, \(|X|\le N\), with at least four vertices. Mark all sites of degree below three and enough additional sites to have at least three marks. Again call this set Z. There is no host assumption now. A shore will mean an inclusion-minimal nonempty set of unmarked sites with at most two outside neighbors in X.

Every nonempty unmarked set has at least two outside neighbors. Otherwise restore its one neighbor if present and keep all incidences touching the set. All its vertices have degree at least three. If the restored site is a leaf prune it, leaving at most one bivalent. This gives a nonempty smaller witness since at least three marked sites were outside. Thus every shore has exactly two outside neighbors. It is connected, by minimality. Shores are disjoint: for intersecting ones both intersection and union are nonempty unmarked sets, so the submodular outside-neighbor bound forces the intersection also to have just two outside neighbors. Submodularity follows by counting the union of closed singleton neighborhoods, then subtracting the set cardinality.

Take one shore V, with neighbors x,y. Neither can have just one edge to V. If x had its single neighbor a there, deleting a from V leaves a smaller nonempty set with outside neighbors among a,y. A singleton V was already impossible by degree. Neither x nor y can have three or more edges to V, since keeping the two boundary sites would give a smaller one-defect graph. For the same reason x,y cannot be adjacent. Therefore both have **exactly two** contacts.

In \(X[V\cup\{x,y\}]\) only x,y are bivalent. Their edge completion is simple and 3-connected: after deletion of at most two sites, any separated component missing the surviving terminals must be a proper nonempty subset of V behind at most two sites. If both terminals were deleted, V is connected. Thus each such piece has order at most \(3C\) by (1), and at least M by definition. In particular these are bounded two-terminal objects with exact original incidence counts.

No terminal of a shore can belong to another shore. If x is in another shore W, its two different neighbors in V must be the two outside neighbors of W. Each of them sees W twice, and the only possible contacts of V into W are x and y. That makes a square. Thus even when contact sites repeat, none is in a different open body.

Let t be the number of shores. Mark one additional site in each shore. Any nonempty set still violating the three-neighbor condition would have contained one entire original shore by finite minimization. Hence
\[
                           |X|\le C(1+|Z|+t).                   \tag{2}
\]
This pays for the removal of the host condition by an explicit packing of disjoint *actual* two-contact bodies. If \(|X|<N\) the multigraph of these pieces on their terminals is a forest. Indeed any cycle, including a pair of parallel pieces, restores all terminal degrees to four and all other degrees to at least three in a physical subgraph, contradicting N. The same holds at \(|X|=N\) when X is a least one-defect graph with edge count minimized second: equality of the union's order would force it to be all of X with all its edges, and then deleting an edge incident to a degree-four terminal would preserve the one-defect conditions. No claim is made that this forbids a large forest or a large single piece.

The bound on the number of vertices in terms of these pieces is logically separate from an effective exclusion of each possible finite piece. Neither the finiteness of the catalogue nor the rank-splitting criterion in [the finite descent](rank_split.md) establishes the unrestricted conjecture.
