# A pentagon or triangle forces a nearby site with all three short turns

Assume a finite simple cubic graph contains no C4 or C8 and its edges are all covered by cycles of lengths 3,5,6. A turn at a site is an unordered pair of incident edges. Call a turn realized if a simple cycle of length at most six traverses it. Every site has either two or three realized turns. Write T for the sites with three. Every vertex s of a triangle or pentagon satisfies

    dist(s,T) ≤ 10.

In particular, if T is empty then all edges are on hexagons. By the [no-girth hexagon boundary theorem](HexagonBoundaryWithoutGirth.md), a fully short-covered cubic graph without a dyadic must have positive density of sites in T. More explicitly, with n vertices,

    n ≤ 92,062 · (1+3(2^10−1)) · |T|.

The constant is deliberately unsimplified to display the two estimates. The local distance assertion only uses absence of C4,C8.

**Local proof.** Suppose all sites in the ball of radius ten about s have exactly two realized turns. At such a site z those two turns have a unique edge in common; write f(z) for its other endpoint. Every short cycle through z uses zf(z).

Two distinct short cycles inside the ball cannot have at least three common edges. Their symmetric difference is a nonempty even subgraph with at most six edges. The ends of any nonempty component of their common edges are genuine divergence sites: each cycle takes the shared edge there and a different other edge. There is such an end since the original cycles are distinct and simple. The symmetric difference contains a simple cycle through that divergence site on the pair of nonshared edges. Indeed its components are vertex-disjoint simple cycles by subcubicity. Its length is at most six, so the third turn is realized there, a contradiction.

For any z within distance six of s, the two cycles realizing its two turns lie entirely in the radius-ten ball. If z points to u, u points to v≠z, and v did not point back to u, both cycles would contain the three distinct edges zu,uv,vf(v). This holds also if f(v)=z; the resulting triangle would determine the entire cycle. Thus any nonreciprocal arrow z→u leads at once to a reciprocal pair u↔v. Call z a leaf of this pair. Its two realizing cycles both contain zu and uv. Their difference contains a genuine cycle through z with its missing turn. Its length is at least seven, the total difference has at most eight edges, and C8 is excluded. There cannot be another component, which would contribute at least three edges. Hence the difference is a seven-cycle. The two original lengths sum to eleven, because they share exactly two edges. Those lengths are five and six. They diverge immediately after v since they cannot share a third edge.

Let P be a triangle or pentagon through s. At least one of its vertices ℓ has a nonreciprocal arrow: all arrows at its vertices are along P, and reciprocal arrows at all of them would give a perfect matching of this odd cycle. The preceding conclusion supplies a pentagon and hexagon through ℓ→u↔v. They share ℓu,uv and take the two opposite non-u continuations at v.

No w≠u can point to v. Otherwise w is another leaf of the same pair and has a pentagon containing wv and vu. It must be the same pentagon as the one through ℓ. In fact two distinct touching pentagons give a theta(2,3,3) by the [physical intersection lemma](MixedShortCycleInterfaces.md), and at either pole the two pentagons and their complementary hexagon realize all three turns. All sites of both pentagons under consideration lie within the ball. Thus the one pentagon must contain the three-edge segment ℓ–u–v–w, and its other arc is ℓ–y–w. Since f(y) is either ℓ or w, the forced-arrow property applied at y implies respectively f(u)=ℓ or f(v)=w, contrary to u↔v.

At u take the short cycle on its realized turn pairing uv with its third incidence, different from uℓ. After uv this cycle takes some edge vw, and shares uv,vw with one of the two cycles through ℓ. Since f(w)≠v it continues by wf(w), as does the corresponding cycle through ℓ. The two distinct cycles now share at least three edges, a contradiction. All applications are local: ℓ is at most two from s, u,v and their neighbors are at most five from s, and every vertex of a short cycle used at such a neighbor is at most eight from s. The possible auxiliary y is adjacent to ℓ. This proves the distance assertion.

For the density statement use the [vertex coverage lemma](MixedShortCycleInterfaces.md): the six-cycle union covers every vertex, and every site which is bivalent in it is incident with a nonhexagon edge lying on a triangle or pentagon. The sum of bivalents of its disjoint components is therefore at most the size of the radius-ten neighborhood of T. Apply the no-girth boundary bound to each component and sum. The resulting estimate forces many nearby all-turn configurations; it does not show how to combine their physical cycles.

These are written arguments. No Lean check or new global enumeration is claimed.
