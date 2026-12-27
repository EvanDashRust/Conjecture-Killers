# Seven finite obstructions to prescribing a matching edge

**Theorem in the subcubic comparison class.** This localizes the cyclic-shore alternative of [Vivian 271](https://github.com/EvanDashRust/Conjecture-Killers/blob/3492b64156b65db3c586168d87f066f6860e9231/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-271.md). We also analyze the opposite prescription by deleting a physical edge in the Tutte test.

Suppose W is finite, simple, subcubic and dyadic-free. Exactly two vertices s,t are bivalent and the rest are cubic. Every nonempty proper induced subset has truncated deficit at least three. Write \(M_3\) for the minimum order allowing at most two bivalents in this **subcubic** class, and assume
\[
                             n=|W|<3M_3-4 .                                \tag{1}
\]
In particular the result applies to a least graph at \(M_3\) with edges minimized second. The general two-defect order M and the unrestricted minimum need not coincide with this parameter. The size hypothesis licenses only actual smaller projections.

Write \(C=W+st\) for the simple 3-edge-connected cubic cap from [the strict test](minimal_cap.md). Write J for [the residual graph](defect_flexibility.md#actual-residual-graph), obtained by removing s,t and, when they have a common neighbor x, also x and its third neighbor z. An integral cover means a spanning 2-factor in W. Equivalently its complement in C is a perfect matching containing the marked edge st.

Assume first that no three-edge cut with cycles on both sides of W has a shore disjoint from s,t. Then

* Every edge of J **belongs to some integral cover**.
* An edge \(f=uv\) of J belongs to **every** integral cover exactly when it is trapped by one of the seven configurations below.
* Any such trapped edge lies on a pentagon, and the four sites \(s,t,u,v\) have pairwise distance at most four in W. In particular if \(d_W(s,t)>4\), every edge in J can be given either integral status, one edge at a time. The same holds if W has no pentagon.

In the second bullet, the tested absence requires the matching to contain both st and f. In the first bullet it must contain st and omit f. The assertions differ. We give a separate alternative below when genuine three-edge shores are allowed. Neither assertion assigns arbitrary statuses simultaneously, and a cover can have only nondyadic cycle lengths.

## The exact local test

A configuration consists of a set A of independent cubic vertices outside \(X=\{s,t,u,v\}\), with **all their neighbors** in the listed triples. Write B for their union of neighbors. Distinct labels below are distinct sites, with A disjoint from B. The table prescribes the unordered pairs \(\{s,t\}\) and \(\{u,v\}\) up to renaming the symbols. It requires the actual edge uv. The virtual st is never a physical W edge.

| Number of sites | Neighbor triples, one per A vertex | \(\{s,t\}\) | \(\{u,v\}\) |
|---:|---|---|---|
| 7 | 012, 034 | 13 | 24 |
| 9 | 013, 124, 025 | 03 | 45 |
| 9 | 013, 124, 025 | 04 | 35 |
| 9 | 013, 124, 025 | 34 | 15 |
| 11 | 123, 014, 025, 036 | 14 | 56 |
| 11 | 123, 014, 025, 036 | 15 | 46 |
| 11 | 123, 014, 025, 036 | 45 | 16 |

Thus \(|B|=|A|+3\) and \(X\subseteq B\). The obstruction is immediate. A perfect matching using st and uv would have only \(|A|-1\) possible neighbors for the \(|A|\) vertices of A. This direction needs no assumptions about the rest of the graph. It is not asserted that every pattern is realized at a minimum.

## A small incidence certificate

We use the following form of [the binary packing argument](incidence_packing.md#the-projection-and-its-budget). Take a vertices in A supported on b middle sites B, with each branch having two or three neighbors in the chosen relation. Pad every bivalent branch by a distinct formal unit position to make a triple. Call their number l. Assume
\[
                           2b+2<3M_3 .                                      \tag{2}
\]
In the binary vector space on \(b+l\) positions, the a triples are independent and the coordinate images in the quotient by the triples are distinct and nonzero.

Indeed a nonempty selection giving a parity vector of weight at most two would incur at most two losses. Every odd formal position counts the actual missing incidence. At every odd real middle drop one incidence. The remaining middle degrees are zero or two because W is subcubic. Project each pair to one edge. This gives no loop, and a repeated edge would be a physical square. Every cycle lifts to a physical simple cycle of twice its length by disjointness of the branches and private middles. Each chosen branch has degree at most three, and the total deficit is at most two. No isolate is possible. A leaf costs the whole deficit and can be pruned, keeping a nonempty graph with at most one bivalent. With j vertices remaining we have \(3j-2\le2b\), contradicting (2) at the subcubic minimum. Thus all the claimed forbidden binary relations are impossible.

Consequently \(b+l\le2^{b+l-a}-1\). In dimension three every branch triple is a line of the binary projective plane. Any two such lines intersect. An intersection cannot be a formal position since only one triple uses each. In dimension two at most three positions are available.

In all applications below \(2b+2\le n+4\). We use (1) only via (2). Thus a failure of the local argument on a larger host would instead give an actual smaller subcubic two-defect comparison of order at most \(\lfloor(2b+2)/3\rfloor\), unless the same alternatives already hold.

## Start with Tutte

Use the [perfect matching criterion](https://www.math.kit.edu/iag6/lehre/graphtheory2019w/media/main.pdf#page=21) with all required degrees one. The parity of the number of odd components after deleting k sites of an even-order graph is the parity of k. Hence an obstruction requires at least \(k+2\) odd components. Cubicity gives even order for C.

With only st fixed there is always a matching. Delete s,t and take any k further vertices. Each odd component has at least three cut edges to the deleted set by 3-edge-connectivity. There are at most \(3k+4\) such edges since st uses two incidences. This proves existence. Every integral cover uses all the edges incident to s or t. In the common-neighbor case it omits xz and uses both other edges at z, which explains the definition of J.

Whenever a component K below has cut three in C and contains at least three sites it is cyclic, since it has \((3|K|-3)/2\) edges. Its cut avoids st because both s and t lie outside K. If its complement has at least five sites it too is cyclic in W, since for complement size g it has \((3g-3)/2-1\) edges after deleting st. The size test for the complement is used explicitly below.

## Making f absent from the cover

Suppose no matching contains both st and uv. Remove X in C and take a violating set U of size k. Put \(B=X\cup U\). Write q for the number of odd components of \(C-B\). Every odd component has odd cut size at least three, and every even component has even cut size at least four. There are at most \(3k+8\) available edges as B contains the two fixed edges. Thus \(q=k+2\) and the spare budget is two. The alternatives, exactly as in Vivian 271, are

1. three edges internal to B and only odd components, all of cut size three,
2. two edges internal to B and only odd components, all of cut size three except one of cut size five.

In particular if the cut-three hypothesis holds, every component of cut size three is a singleton, since the complement contains B and another odd component. Let r be the number of nonsingleton components. If \(r\ge2\), there are two disjoint nonsingleton regions of cuts three and three or three and five, both avoiding X. For the cut-five region of order three, which could be a path, only the cut-three region is guaranteed cyclic. We will not need a cycle on that possible exceptional path.

For \(r\le1\) take A to be the singleton components. Then \(a=k+2-r,\ b=k+4\). All their neighbors are in B, and \(2b+2=n+(b-a)+2-\sum |K|\le n+4\), summing over nonsingletons. At \(r=0\), dimension two would require \(b\le3\), impossible. At \(r=1\) we have dimension three, so \(b\le7\) and \(a\le4\).

If \(a=1\) its one triple contains u,v or both s,t and one of u,v. The latter would make the triple's center the common neighbor of s,t and the third neighbor an endpoint of f, excluded by the definition of J. The former gives a triangle through uv disjoint from s,t, excluded under the cut-three hypothesis. Indeed the complement of a triangle in this setting is large enough by [the known \(M_3\) bound](cap_order.md).

For \(2\le a\le4\), every pair of A triples meets at a unique point and their union is B. For two triples this is immediate. Three concurrent triples would use seven points, so three at \(b=6\) have three distinct intersections and use all six points. For four, if no three are concurrent all six pair intersections are distinct, giving a physical eight-cycle by any cyclic ordering of the four triples. Thus three are concurrent. The fourth cannot use the common point, as the middle degree is at most three. It meets the three at distinct other points. The union has size seven. All vertices of B consequently have pairwise distance at most four through A. In particular u,v share a triple and lie on a triangle, or they meet different triples whose common point gives a simple pentagon through f.

## Why just these seven

Under the cut-three hypothesis u and v never share a triple. Among the A triples retain as few as possible still covering X with the number of neighbors equal to the number of retained triples plus three. One triple cannot cover X. The following choices now exhaust the possibilities.

* With two triples, u,v are private points of opposite triples. If one defect were the common point, it and the other defect would meet the same center with u or v as third neighbor, forbidden by J. Thus s,t are the other private points.
* With three nonconcurrent triples, all three private points belong to X. Otherwise the other two triples already work when the triple carrying the unused private point is discarded. The fourth point of X is a double intersection. The uv pair consists either of its two incident triples' private points, one of those private points and the opposite one, or the double intersection and the opposite private point.
* With four triples, each of the three concurrent lines has a private point. All three private points are in X since removing a line with unused private point leaves three nonconcurrent lines. The remaining point in X cannot be the triple intersection, as it already sees three branches and must also be incident to st or uv in C. It is one of the three double intersections on the fourth line. The uv pair either comprises two private points (including or excluding the one on the same concurrent line as this double intersection), or comprises the double intersection and one of the other private points.

These give the seven displayed rows. They require no assumption that a path in a quotient can be lifted through an external component.

## Making f present in the cover

Now suppose no matching contains st while omitting f. Apply Tutte after deleting s,t and then **deleting the edge f**, and let U again be a violating set of size k. Here \(B=U\cup\{s,t\}\) has \(b=k+2\) vertices. The sum of the C-boundaries of all remaining components is at most \(3k+4+2\). The first terms count the maximum available from B after st, and f can contribute at most two more. At least \(k+2\) odd components each cost at least three.

Every inequality is an equality. There are exactly \(k+2\) components, all odd of cut size three. The only edge within B is st. The edge f joins two different components, neither endpoint in B. A nonsingleton component K is cyclic and its complement has at least five vertices. Indeed the latter size is odd. In the only smaller possibility it has size three, so \(k=0\), B consists of s,t and the other component is a singleton. That singleton has both s and t as neighbors and its third edge is f, inconsistent with f in J.

Thus without cyclic three-edge shores disjoint from s,t, every component is a singleton. More generally suppose there are \(r\le1\) nonsingletons. Let A consist of the \(a=k+2-r\) singleton components. Take incidences only to B. The sole losses at these singles are the l endpoints of f belonging to A, so pad those branches. Here \(2b+2=n+r+2-\sum |K|\le n+2\). The dimension of the binary quotient is \(r+l\).

* For \(r=0\), \(l=2\) and dimension two cannot accommodate \(b+2\ge4\) distinct nonzero labels.
* For \(r=1,\ l=1\), dimension two gives \(b+1\le3\). Thus \(k=0\) and the single endpoint in A touches both s,t, again impossible for f in J.
* For \(r=1,\ l=2\), dimension three forces the two padded endpoint triples to intersect at a real middle. Thus **f lies on a triangle**.

This proves the inclusion assertion, and also gives an alternative with no restriction on cyclic cuts.

## Scope if the small cuts are present

The proofs give the following useful localizations at the same finite order threshold, allowing arbitrary cyclic three-edge cuts.

* If f cannot belong to an integral cover, f is in a triangle or there are at least two disjoint cyclic three-edge shores avoiding the defects.
* If f belongs to every integral cover, f is in a triangle, or f lies on a pentagon with all of X pairwise within distance four, or there are two disjoint nonsingleton regions avoiding X as above. At least one is a genuine cyclic three-edge shore. In the last case the second region has a cycle unless it is a three-vertex path with five exits.

The seven local witnesses are sufficient in any graph with their stated matching setup. They give a necessary list under the additional cut-three exclusion, not in place of the alternatives for arbitrary cuts. The argument relies on Tutte's criterion and exact binary projections. It does not approximate an integral factor by a fractional one. A comparison at \(M_3\) alone cannot be applied to the analogous arbitrary-degree minimum M without proving that the smaller projected graphs have all required degrees.

## Verification and replacement test

[Independent finite enumeration](check_fano_obstructions.py) · [receipt](check_fano_obstructions.txt). The checker enumerates line families on seven nonzero binary vectors in dimension three, locates minimal covers of X and checks these against the listed patterns. It independently checks the deficiency in available matching targets and the pentagon through f. These are controls on the proof, without enumerating W or the unbounded exterior.

A narrow [replacement search](fano_replacement.md) yielded no automatic exact replacement from the seven local menus alone. This does not preclude reductions that use the exterior. I read Vivian's normalization and additionally replayed all 26 top-level theorems in her Pass 271 source using Lean 4.38.0-rc1 and a fresh-kernel audit adapted from Pass 266, obtaining 1,690 transitive declarations and the three standard axioms. Her original arithmetic build was on Lean 4.19.0. Neither run covers the full graph argument or the new local classification.
