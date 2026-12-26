# Thin triangles from a physical circumference bound

Let X be a finite connected dyadic-free subgraph of a finite simple 3-connected H, of order at most the [one-defect minimum](terminal_comparison.md) N, infinity allowed. Write z for the number of sites in X missing some H incidence. Use the inputs of [the polynomial interval theorem](polynomial_interval.md). None of the arguments require cubicity. All distances are vertex distances, and path and cycle lengths count edges.

**Theorem.** Let c grow and bound the circumference of X from above. Fix \(C,\delta>0\). If \(z\le Cc^{1-\delta}\), put \(\nu=10^{-13}\min(1,\delta)\). Eventually every geodesic triangle in X is \(c^{1-\nu}\)-slim. That is, every vertex on any side is within that distance of the union of the other two. Allow arbitrary geodesics and coincident corners.

Thus every geodesic whose ends are joined by another path of at most c edges is within \(O(c^{1-\nu}\log c)\) of **that path**, in the direction from the geodesic. Split the other path in half, using a geodesic triangle on the ends and midpoint, and iterate until reaching individual edges. This applies after any vertex or edge deletions for which the stated bound on damaged sites still holds, within each surviving connected component. In particular a growing isometric cycle of length l with \(z=O(l^{1-\delta})\) forces circumference greater than \(l^{1+\nu/2}\) eventually. Otherwise take that upper bound as c, and use the two halves and a middle vertex of the shorter one.

## Separating two arcs in the presence of the cycle

Here is the graph input without the dyadic hypothesis. Let A,B be disjoint subpaths of a simple cycle T in X and have distance at least \(L\ge 4\) from one another. Clean X off T, retaining T and marking at most \(2z\) vertices in total to cover the remaining incidence losses. In the cleaned graph \(X_0\) there is an A,B separating set K, possibly on the arcs, of size
\[
                         O((1+c/L)^4).                        \tag{1}
\]

Use [cleaning off a geodesic](distant_rails.md#cleaning-off-the-geodesic) with the whole vertex set of T protected. Its proof needs only that every nonempty set off T behind at most two sites contains a mark. This follows by 3-connectivity since some site of T survives. Every surviving site off T has a three-fan to T in the original X.

For clarity, take disjoint passages in the cleaned graph with interiors off both arcs. Extract a monotone subfamily of h rungs and index the ladder on A,B as in [ordered rungs](distant_rails.md#ordered-rungs). Each rung has length at least L. In X every additional path with ends on this ladder and interior outside it has index span at most \(J=\lceil c/L\rceil+4\). Otherwise cross along all strictly intervening rungs except at most one to fix the destination side, using partial end rungs as needed, and close a cycle longer than c.

For indices farther than \(J+1\) from both ends, find a long return to either one of the two rails, internally off both. If a rung interior connects to another through X off both rails, use the first such connection, which spans at most J indices. Adding the two subrungs to either rail gives two returns of combined length at least \(2L\). Otherwise its component in X off A,B is private to that rung. Omit the at most **two** such indices whose components meet the rest of T. Every other such component has rail contacts within J of its rung as seen by paths up to the first hit of the rung. A vertex of that rung at distance \(\lfloor L/2\rfloor\) from A is at least that far from B. Its original fan to T ends on the rails, so two arms to the same rail give a return of length at least \(2\lfloor L/2\rfloor\). These returns only use ladder sites within J of their indices.

Take a maximal selection of these indices spaced more than \(3J\) apart. No component off the ladder can be used twice, by the additional-path bound on its attachments. Their returns are thus simultaneous replacements on the cycle of the outer rungs and the rails between them, so the number selected is \(O(c/L)\). This gives \(h=O((1+c/L)^2)\). Erdős–Szekeres and Menger give (1).

## A wide simple return would yield a controlled terminal maximum

Suppose P is a geodesic in X of length d growing, Z an internally disjoint return of length \(O(d)\), and some site of P has distance at least \(\lambda d\) from Z for fixed \(\lambda>0\). Write
\[
 z=O(d^{1-\tau}),\qquad 0<\tau\le1/2,\qquad
 e=\min(10^{-8},\tau/100).
\]
Then eventually
\[
                           c>d^{1+e/1000}.                   \tag{2}
\]

Suppose otherwise. Take A to be the segment of P within \(\lfloor\lambda d/3\rfloor\) positions of that site, B all of Z and T their ambient cycle \(P\cup Z\). Apply (1) with \(L=\lfloor\lambda d/2\rfloor\) using a **minimum** separating set K. Write \(k=|K|=O(d^{4e/1000})\). Each K vertex has a link to B meeting no other K vertex, possibly trivial for a site on B. Indeed a maximum disjoint family uses each separator site exactly once. All the links are disjoint.

In \(X_0-K\) drop all components meeting \(B-K\), retain all other components and put back K, with all edges of \(X_0\) among retained sites. A remains. Extend A outwards along P up to and including the first site of K on each side, stopping immediately if already at such a site. These sites exist since P ends on B. The resulting geodesic \(P'\) is retained, of length \(d'\asymp d\). Let G be its component in this retained graph. It has at most \(2z+k=O((d')^{1-\tau})\) incidence losses counted by site.

Every simple path in G between the ends of \(P'\) splits at K into at most k pieces. **Each piece has length at most c.** For a piece of length at least two use the links from its K ends and the intervening B arc to close it. Truncate links on their first B hits. Link interiors are in dropped components and all of B outside K was dropped as well. The use of additional K sites on B is harmless since the piece avoids K internally. This gives a simple cycle. A single edge satisfies the bound directly. The terminal maximum in G is therefore at most \(kc\le(d')^{1+e/10}\) for large d.

The complementary arc of T to \(P'\) is an actual simple return in X of length \(O(d')\). The middle half of A has distance \(\Omega(d')\) from that return in X, by geodesicity for the two P tails and by the original distance bound for B. This contradicts [metric shadowing](metric_shadow.md) with G inside X. This proves (2).

## Obtaining a wide cycle at the scale of a thick triangle

Let R be the largest distance of a site p of a geodesic side AB from the other two sides AC, BC, over triangles in X. Assume R grows. There is a geodesic subpath through p of length \(\Theta(R)\) with a simple internally disjoint return of length \(O(R)\) at distance at least \(R/2\) from p.

On AB take x,y at distance \(4R\) on either side of p, or the corresponding endpoint if nearer. Join each to the other two sides by a shortest link of length at most R, using the trivial link for a clipped endpoint. The links stay at distance at least R from p. For landings on the same side join along it at cost at most \(10R\).

For landings on different sides put
\[
             a=(|AB|+|AC|-|BC|)/2,\qquad b=|AB|-a .
\]
For an AB point with coordinate u from A within R of an AC point at coordinate h from A we have \(|u-h|\le R\) and \(u+h\le2a+R\), the latter by a B,C shortcut. Thus \(u,h\le a+R\), and symmetrically for a landing on BC measured from B. Consequently p lies within \(5R\) positions of a. The landings are within \(10R\) positions of a and b respectively, even if the sides occur in reverse order.

If \(|AC|-a=|BC|-b\le 2R+1\), join through C. Otherwise take the point of AC at coordinate \(\lceil a\rceil+2R\). By the preceding inequalities it is farther than R from AB. Thus it is within R of BC by maximality of R. Its partner on BC has coordinate within R of \(b+\lceil a\rceil+2R-a\), by distance from C. Join through this bridge at total cost \(O(R)\). The bridge stays at least \(R/2\) from p by the distances of **both** ends, each at least R away.

The resulting x,y walk avoids the open ball of radius \(R/2\) at p. Take two successive AB contacts changing sides of p, and erase loops in the portion between them. This gives the asserted return. The AB segment between its ends has length at least R and at most the length of the walk by isometry.

Finally if \(R\ge c^{1-\nu}\) along a growing sequence, this last geodesic has length \(d\ge R\), so \(z=O(d^{1-\tau})\) with \(\tau=\min(1,\delta)/2\), and \(c\le d^{1/(1-\nu)}\). This contradicts (2). The result is a written asymptotic deduction, with no fresh Lean replay. Thin triangles by themselves allow long cycles made of two nearby paths.
