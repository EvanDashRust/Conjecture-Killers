# Why a free exchange of equal routes cannot be installed intact at the minimum

The [two-star example](two_stars.md) uses components in which an involution fixes the exterior and interchanges alternatives of equal price. Here is a finite obstruction to that mechanism at the **actual** [one-defect order minimum](terminal_comparison.md#exact-reduction) N. The obstruction needs no edge tie-break and applies in arbitrary degree. It also describes what happens when some edges are exchanged with their own reverse. No conclusion about arbitrary equalities of path counts follows.

## A comparison on disjoint pairs

In a simple dyadic-free physical graph H of order at most N select a nonempty collection of pairwise disjoint pairs of sites \(P_i=\{a_i,b_i\}\). Let Z be a simple graph on their indices. Fix a common power \(c\ge1\). Each link ij of Z is realized by two disjoint paths of length c matching the sites of \(P_i\) with those of \(P_j\) in either order. For selected indices i also give two c-edge paths joining their two sites to one common physical point \(z_i\), disjoint except for that point. The points \(z_i\) are off all pairs and need not coincide. All these paths use private interiors missing the pairs and all the points. Apart from their prescribed incidences at pairs and points they are mutually disjoint.

Adjoin a single new vertex z to Z joined to each selected index if there is any. Call this simple graph T. It has no dyadic cycles.

* A simple cycle avoiding z lifts by following the matchings. If the sheet at the start is unchanged there are two disjoint simple lifts of length c times the circuit length. If the sheet is switched there is one simple cycle of length twice that product. In the latter case the second traversal visits the opposite member of every pair; the two routes on each link are disjoint.
* A simple cycle through z uses two marked indices i,j. On its remaining path follow both sheets, obtaining two disjoint paths. If \(z_i=z_j\), use just one of them and close at that shared point. If \(z_i\ne z_j\), use both and join their corresponding ends through \(z_i\) and through \(z_j\). The result is one physical simple cycle with multiplier c or \(2c\) respectively.

Under the order comparison \( |T|<N\), it follows that
\[
       \sum_{i\in S}(3-d_{T[S]}(i))_+\ge2
                      \qquad(\varnothing\ne S\subseteq V(T)).      \tag{1}
\]
Indeed a total of at most one gives exactly the degrees required for a smaller comparison. The order check is automatic in a host of order N with \(N\ge4\), since at most \(\lfloor N/2\rfloor+1\) vertices were used. For the applications at \(c=1\), no physical symmetry beyond these actual disjoint incidences is necessary.

## The consequence for an involution

Let H attain the least order with at most one bivalent, and let \(\tau\) be an automorphism of order two. Its nontrivial orbits are pairs. If a bivalent exists it is fixed, so every site in a pair has degree at least three.

Use the pairs of one connected component of the following quotient Z on the moved sites. Join distinct pairs if there is an edge between them. Such edges form exactly one matching: equivariance gives a matching and a second one would make a square. Each pair has at most one common fixed neighbor, again by square exclusion. A physical edge within one pair will be called a flipped edge. Mark an index if the pair has a fixed neighbor, writing f for the number of marked indices of this component. Write t for the number of flipped edges there.

Apply the preceding projection with \(c=1\), using the fixed neighbors as the points \(z_i\). For an index i the degree in T is the original degree of either member minus one precisely if there is a flipped edge at i. No other incidence was lost. T has the additional site z of degree f when \(f>0\). Consequently:

* Every such component has at least one flipped edge. For \(f=0\) or \(f\ge3\) and \(t=0\), T would have minimum degree three. For \(f=2\) only z would be bivalent. For \(f=1\) omit z and lose one incidence at just one index.
* For \(f=0\) or \(f\ge3\), at least two flipped edges are necessary. Otherwise the same T has at most one bivalent. In fact at least two indices must have degree exactly two in T.
* If the component has no fixed contacts it has at least **four** flipped edges. Indeed for two or three such indices choose any two and join them directly in Z. They are nonadjacent since two flipped edges plus the matching between them would make a square. Any simple path between them in Z of length d lifts on both sheets and closes through the two flipped edges to length \(2d+2\). Thus adding the direct edge creates no dyadic. It repairs both indices and leaves at most one bivalent. This argument is for \(f=0\); a path using the extra apex was not included in this length calculation.

In particular no nonidentity involution of an actual H can preserve the orientation of every edge that it preserves setwise. The same conclusion excludes a local involution which fixes all attachments of a subregion and interchanges only interiors meeting the degree conditions, since it extends to H by the identity. The pair projection itself already works on any private full collection of moved stars with marked fixed contacts, even if the rest of H admits no symmetry.

If H is cubic and 3-connected and there are at least three fixed sites, then every moved component has at least three **different** fixed neighbors. Otherwise deleting its at most two fixed neighbors separates it from a remaining fixed site. No two pairs meet the same fixed neighbor since this would require four incidences there. Thus \(f\ge3\) and each component needs at least two flips. There is no conclusion that every fixed-site involution is impossible.

## Simultaneous price consequences for the flips

For \(f\ge3\) take any matching on the flipped indices covering all but at most one, and add its edges to T. There are no loops or duplicates by the same square test. The resulting simple graph still has order below N and all except possibly one site full. A dyadic cycle is forced, and must use a nonempty subset of the new matching. Removing those new edges exposes disjoint paths of original T. Every used flipped index appears as a path end exactly once. The inserted matching edges and this pairing form one alternating cycle on the used indices. This last conclusion applies to the used submatching only.

If no path uses z, a path of length d between flipped indices gives a real cycle of length \(2d+2\) using the two sheets and both flips. If one path uses z, delete its two edges at z. This leaves a pair of disjoint paths from flipped indices to two different marked indices. For lengths a,b of these paths (possibly zero), the two individual cycles have lengths \(2a+3,2b+3\) by joining the sheets through the flip at the start and the fixed neighbor at the other end. Their vertex sets are disjoint except possibly for a shared fixed neighbor. The other lifted cycles are disjoint from these and each other. The **sum** of all these actual cycle lengths is twice the forced dyadic, since each original path of cost d receives the extra two after doubling, including the case \(d=a+b+2\). No single dyadic is inferred from this total.

In particular if \(t=2\) or 3, **any pair** of flipped indices must admit the second alternative with
\[
                          a+b=D-3
\]
for a dyadic D. A single path off z would already double to a forbidden dyadic. The fixed neighbors or their approached indices need not be prescribed. At a cubic H the two resulting odd cycles are vertex-disjoint. At higher degree they can meet at the same fixed site, and turning through that site twice is not a legitimate cycle.

The same projection and simultaneous rule hold for an abstract system of disjoint paired stars with matching links, fixed contacts and one internal edge at each flipped pair, provided that at each member the **retained** physical degree is at least three. In this local application the graph which carries the pairs need only be dyadic-free of order at most N. This is why simply restoring full degree inside every symmetric replacement in the two-star obstruction cannot work without changing the mechanism. It does not rule out parity cancellation with no corresponding involution or paired-star model.

Run `python -B check_pair_projection.py` for the [checks](check_pair_projection.py) and [receipt](check_pair_projection.txt). The abstract fixtures check projection privacy, both possible multipliers and the separate treatment of flipped contacts. They do not furnish any one-defect graph.
