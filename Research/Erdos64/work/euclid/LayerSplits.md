# Missing two successive prices forces a large degree loss on a new layer

2 January 2027 UTC. This uses the common real tree of [AccessTree](AccessTree.md) to test many geodesic choices simultaneously. The crucial test is at two physical edges with the **same initial direction** in that tree. Unless stated otherwise there is no minimum-order hypothesis.

## 1. Statement

Work in the actual finite simple unweighted two-pole graph C. Use least through-site ages and induced hulls as in [PathVariation](PathVariation.md). Let m above the shortest price be any attained **site age**. Write a for the preceding attained age and let
\[
        Y=F_m-F_a,\qquad X=N_C(Y)\cap F_a .
\]
Take G with vertices \(X\cup Y\) and precisely the edges at Y inside \(F_m\). Let n count sites of Y, k count sites of X and B count sites of Y of degree two in G. There are no lower degrees on Y. Suppose **no simple terminal path of price \(m+1\) or \(m+2\) visits Y**. The absence of just those two prices in the whole menu suffices.

Every nonempty connected component of G contains at least two X sites. With c components one has
\[
                                  n\le k+5B-2c.                 \tag{1}
\]
For each \(x\in X\) let \(h_x\) be the length of its pendant segment in the access tree on **all of \(F_a\)** at parameter m. Use \(h_x=m/2\) when that hull consists just of the two original poles. Then
\[
      \boxed{\quad
          \sum_{x\in X}\max(0,\lceil h_x\rceil-1)
                           \ \le\ 3B .\quad}                    \tag{2}
\]
When \(m-a\ge3\), in particular
\[
       k\lfloor(m-a-1)/2\rfloor\le3B,\qquad
                 n\le8B-2c,\qquad B\ge2.                       \tag{3}
\]
For an ordinary degree-two old contact in \(F_a\), its individual \(h_x=(m-\mu(x))/2\) retains the actual age, not just a. All these inequalities concern physical sites. Distinct sites can have the same tree image.

## 2. Tight edges at the new price

By (2) of AccessTree, each edge of G belongs to a path of cost at most \(m+1\): take the two opposite approaches inside \(F_m\) at its ends and join by that edge. The path visits Y, so its cost must be exactly m. By PathVariation it makes just one excursion outside \(F_a\). That excursion has cost \(m-\tau_{xy}\) for its old ends x,y. Every edge of G is therefore on a **tight** path between two old names, where tight means that its cost equals their distance in the common tree, with all interior sites in Y.

Use one nonexpanding map on the entire collection of outside owners at this level, as in AccessTree §4, and restrict to G. The images of the old labels are distinct leaves; a site of Y cannot map to an old leaf, since it is strictly internal to a tight path. Every G edge maps to a segment of length one, and every tight path moves monotonically along a tree segment. From either end of an edge an extension away from the edge along such a segment to an old endpoint is always available. It can come from the edge's own witnessing path.

Conversely, if a simple passage between different X sites, internally in Y, exceeds their tree distance by exactly one or two, it gives a forbidden old price \(m+1\) or \(m+2\). Indeed attach the two optimal disjoint old flanks in \(F_a\). This test is applied only to paths proved simple below.

## 3. Repeated directions

At the image of u, two edges \(uv,uw\) have the same direction if their two image segments overlap in a positive initial length. In a tree this is an equivalence relation. Call u a source of repetition if any direction there is used at least twice. Direct an arrow from u to **each** neighbor in such a repeated direction.

**First rule.** If u points to v and w in one direction, v and w map to the same point, and both are in Y. Otherwise their unit segments have common initial length \(0<h<1\). Extend beyond v and w away from the two edges as in §2. The two outward tails go into separate components beyond the divergence point and are disjoint. They miss u and the opposite tip. Using \(v,u,w\) between them gives a simple X-to-X passage whose excess is \(2h\). This is a positive integer less than two, since distances of named leaves are integers. This contradicts §2. With identical images the two different tips cannot include an old site by the leaf property.

**Second rule.** For an arrow \(u\to v\), v has only one edge back in the direction of u. Otherwise, writing w for a second tip at u and x for a second tip at v, the first rule gives the two pairs of identical images \(v,w\) and \(u,x\). All four sites are distinct, and in Y. The passage
\[
                                  x,v,u,w
\]
can be extended beyond x away from v and beyond w away from u. The tails have images on the two different sides of the common unit segment. They cannot meet or meet the other inner sites: they move strictly away from their starting images. This gives a simple passage whose tree distance counts one central step whereas the passage used three. This contradicts the price-two test of §2 (two units of excess).

**Third rule.** At such a v all edges other than vu have just one direction, and this is the same forward direction as at every other tip w of u in the same group. There is a forward choice at each by tightness. If a choice at v and one at w had different forward directions, extend these choices to old leaves. To justify the extensions, each chosen edge is on some tight path, so it and its continuation move monotonically from the corresponding tip. The two forward directions lead to different components off the common image of v and w, neither containing the image of u. Thus the two continuations are disjoint and give a simple passage through \(v,u,w\). Its excess is two since the images return to the same point. Again this contradicts §2. The proof does not need a common old endpoint for the original paths witnessing the different edges.

## 4. Counting and termination of the arrows

Write S for the number of sources and R for the number of arrows. No arrow ends at an old site. At a site in Y receiving an arrow there are exactly two directions by the second and third rules. If its degree is at least three it is a source with at most one incoming arrow, since the only back edge is single and all forward edges are in one repeated direction. A bivalent can have at most two incoming arrows. Consequently
\[
                     2S\le R\le S+2B,\qquad S\le2B .
\]
Delete all but one edge in each repeated direction at each site. This costs at most \(R-S\le2B\) edges. The result is a forest: a simple cycle would map to a nonconstant closed walk in the tree with no backtracking at any vertex, which is impossible. For example root the tree at one image on this walk and take a farthest visited image. Both adjacent edges must head back in the same direction there. Thus
\[
             3n-B+k\le 2|E(G)|\le 2(n+k-c)+4B,
\]
proving (1).

At each old contact take a tight route from that contact. Every integer depth \(1\le j<h_x\) on its pendant segment is occupied by a distinct site in Y. Its image has just two directions, so the site is bivalent or a source. These sites are disjoint across contacts because we used the **open** pendant portions, also with the stated convention for a two-point hull. This proves (2). Since \(h_x\ge(m-a)/2\), the first two inequalities in (3) follow.

There can be no directed cycle of arrows: the second and third rules again give a nonbacktracking closed walk. If there is any source, take a last one in a topological ordering. At least two of its tips are nonsources, so both are bivalent sites of Y. Hence if \(B\le1\) no arrow exists. In that case G itself is a forest and \(n\le k+B-2c\). When \(m-a\ge3\), every old contact has at least one site in its private open pendant portion, giving \(n\ge k\), impossible. This completes (3).

## 5. Consequences for a true receiver

Assume now every ordinary site of C retains its whole host star and all but possibly one have degree at least three. If \(m-a\ge3\) and the two prices are absent as stated, at least \(B-1\) of the B sites are genuine new frontier sites, each requiring an incidence to a site outside \(F_m\). If m is the greatest finite age and every ordinary site lies on a terminal passage (for instance under two-connected completion), this is impossible. Thus in that case
\[
       m-a\le2\quad\text{or an actual terminal passage visiting Y
                              has price }m+1\text{ or }m+2 .
\]
A terminal maximum m at the last site age cannot have its last site-age jump of size at least three.

If there is a later site and its least age is \(m'>m\), then every passage between distinct sites of \(F_m\) with nonempty interior outside it costs at least \(m'-m\). Thus take from each of the \(B-1\) actual new frontier sites a route to some different contact through an outside component and use the first \(\lfloor(m'-m-1)/2\rfloor\) ordinary steps. This requires two contacts per component, automatic with a through completion. The open prefixes for distinct starting sites are disjoint by loop erasure and the lower price bound. Thus when \(m-a\ge3\) the exterior must purchase at least
\[
                        (B-1)\lfloor(m'-m-1)/2\rfloor
\]
new sites. At integral prices the forbidden next two costs for paths visiting Y do not preclude births elsewhere that miss Y; the use here is of the actual next global age.

These conclusions use a missing pair of prices **after** the new layer. A large hole ending just before m does not supply that second hypothesis. Nor can a high maximum through a contact be substituted for an age.
