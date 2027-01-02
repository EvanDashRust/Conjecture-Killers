# Pass 935 — Leviathan: uniform degree-repair closure of bounded 2-connected physical cells

This is a different, qualitative attack on the obstruction left by Pass934. A bounded 2-connected base can have arbitrary-degree exterior roots. Naively contracting it could collapse several incidences at a cubic outside site. However a closure operation absorbing exactly the endangered sites must stop at an **absolute size depending only on the base size**, not the maximum degree, the unknown order N, or the number of original incidences. The proof uses the uniform qualitative narrow-region theorem of Pass806, not the disputed quantitative exponent of Pass804. Moreover for a separated bank of such bases we can choose a positive fraction of closures and contract them simultaneously with no new low sites. We apply this to the genuine twelve-site extensions of Pass934.

## 1. An absolute closure bound

Let B be an actual 2-connected vertex set of order k<=K in H. Maintain an actual induced region S, initially B, and repeatedly absorb any outside site x that has at least two neighbors in S and at most one neighbor in the complement of S. This is precisely a superset of the ordinary sites that would become low when S was contracted as one vertex. The rule may also be used on the unique defect. Some specified vertices are allowed to be excluded from the closure; the size bound applies even to this partial process. Assume the final set misses at least one vertex of H (in applications it misses both original hubs). At each addition the new site has at least two distinct neighbors in the preceding 2-connected set, hence the growing induced region remains 2-connected.

Let A be the added vertices in their chronological order. Direct every actual edge between two added vertices from earlier to later. Every added vertex has outdegree at most one, because it had at most one neighbor outside at the moment of addition. The orientation is acyclic, so the undirected graph induced by A is a forest: an undirected cycle in this orientation would require every vertex of the cycle to use exactly one outgoing edge along the cycle, forming a directed cycle. Every source of the oriented forest had no earlier added neighbor at its addition, so it had at least two distinct neighbors in the ORIGINAL base B. By C4 avoidance, a fixed pair of base neighbors cannot be used by two such sources. Thus the number of sources is at most
```
                     q = binom(K,2).
```
Each tree component of the oriented forest has exactly one sink (outdegree zero): its edge count equals its order minus one and each outdegree is at most one. There are at most q sinks. A site of A with any neighbor outside the final S must be a sink, since its one allowed outside neighbor at addition could not then have become a later-added site. Consequently at most q added vertices can lose an incidence when restricting H to S. In particular its low-site count is at most K+q+1 (include the original defect if it is among A).

Use one initial slab B and singleton slabs for A in their addition order. Across any cut between slabs, every crossing edge in the final S has either an endpoint in B or is one of the directed forest edges from earlier to later additions. The latter number is at most q: trace each earlier source of such a crossing edge backward to a source in the forest; the forward paths from one source cannot support two distinct edges crossing the same cut, since outdegree is at most one. Thus a vertex cover of the crossing edges has size at most K+q, using B and those at most q earlier frontier sites. This is a physical cut cover in the actual induced region, not a statement about contracted quotient distances.

Apply the fixed-slab-size, fixed-crossing-cover local narrow-region consequence of [Pass806 §4](Pass-806.md#4-consequences-for-the-current-campaign-with-old-numerical-claims-qualified) with its strictly finite-test qualitative inputs. There is just one nonbridge block, since S is 2-connected. This gives
```
        |S| <= C_(K,K+q) * (K+q+3) =: F(K).
```
The order convention is safe (S is a physical proper subset of H, not an enlarged graph with unknown uniform bounds); its actual low count is bounded above as just proved. All constants depend only on K and those fixed qualitative inputs. Thus every such absorption sequence has an absolute bound. No n-dependent power estimate or degree bound has been used. If the cited qualitative local theorem is invalid this last bound is conditional; the orientation, source count, cut-cover and low-site deductions are all finite unconditional facts.

## 2. Simultaneous closures for a separated bank

Suppose there are m disjoint actual 2-connected bases of order <=K, with no interbase edges and no shared outside neighbor apart from two true hubs s,y. Every base actually attaches to both hubs. Reserve three original untouched bases, excluding them and both hubs from every closure process (their original incidences keep the hubs full). Sequentially close each other base, excluding all other original bases and all prior completed closures. These exclusions cannot block a required absorption: every vertex in another 2-connected base or completed closure retains at least two neighbors in that outside set, so it has at least two neighbors outside our current set. Each hub has at least its three retained neighbors in reserved bases. Therefore after processing, each closure is genuinely closed for the low-degree absorption rule, not merely closed on an arbitrarily restricted set. They are disjoint, each has size <=F(K), and each added vertex has at most one actual incidence outside its own final closure. Original interbase separation is the only extra bank assumption; the grown closures need not be separated.

Each closure has at least three distinct actual exterior neighbors. It retains its original s and y boundary incidences. If its only exterior neighbors were s,y, delete the entire closure: those hubs remain full via the three reserved bases, all other degrees remain unchanged, and any original defect inside the deleted closure disappears. This is a strictly smaller admissible graph with no new dyadic, contradicting true minimality. So contraction to one vertex can give it degree at least three.

Make a conflict graph on the disjoint completed closures:
* regard any pair with a joining edge as conflicting;
* regard a pair as conflicting if an ordinary vertex outside all completed closures has **all** its true neighbors in precisely these two closures and at least two in each.

The number of conflicting pairs is at most 2mF(K), a deliberately loose bound. Every joining edge of two closures has at least one endpoint in their added material (no original interbase edge); such a vertex has at most one outside neighbor. For a conflict of the second type, the outside vertex must see added material, since no ordinary vertex shared two original bases. Charge it to one such added neighbor, which has that vertex as its unique outside incidence. Each charged added vertex can account for at most one such outside site and one joining-edge pair. This proves the linear count even if specific closures have very high-degree base vertices.

A graph with m' vertices and <=2mF(K) edges has an independent set of size at least (m')^2/(4mF(K)+m') (random ordering: keep each vertex earlier than all its neighbors, then apply the reciprocal-degree inequality). Here m'=m-3 if all nonreserved bases are processed, so this gives a positive fraction for arbitrarily large m.

Contract the closures of that independent set simultaneously. No edges join two selected closures. For an ordinary site outside the selected closures, the following exhaustive check shows that its needed degree survives:
* it sees zero selected closures, or has one incidence to a single selected closure: its degree is unchanged;
* it sees one selected closure with several incidences: individual closure ensures at least two other actual neighbors, hence degree at least three after suppression of duplicates;
* it sees at least three selected closures: it retains at least three distinct new neighbors;
* it sees exactly two selected closures: if it has any actual neighbor outside those two, it retains at least three. Otherwise it cannot belong to another unselected 2-connected closure/base, where it would have at least two internal neighbors. If it is an ordinary external site with all neighbors in those two selected closures, either it has at least two neighbors in each (the excluded dangerous pair), or one inside one and all others inside the other. In the latter case if its original degree was at least three, the closure rule would have absorbed it into the latter closure (it has at most one outside), contradiction.

The original unique defect, if outside selected closures, retains degree at least two: losing both its neighbors to one closure would have forced its absorption by the same rule. If inside a closure, the new vertex has degree at least three and the defect disappears. The hubs retain their three distinct actual reserved incidences irrespective of any duplicate suppression on the selected closures. Each contracted site has at least three distinct actual exterior neighbors and none in another selected closure. All graphs here are simple after suppressing duplicate incidences.

Thus a positive fraction of the bank can be contracted simultaneously in a strictly smaller admissible comparison, with no new low sites, and no order- or degree-dependent coefficient. It has a forced genuine dyadic cycle by true minimality. Its internal cell passage lifts must still be analyzed: preserving degrees does not establish that the quotient is dyadic-free.

## 3. Apply to the private eight-edge extensions of Pass934

For the bare-cell singleton C8 escape, take the actual twelve-site 2-connected bases consisting of the diagonal pentagon and the private exterior p-c eight-edge path Q_i. They are pairwise disjoint by Pass934. Write a_j for the j-th of its seven interior path sites, 1<=j<=7, measured from p. To the two hubs there are these certified minimal path menus, regardless of additional chords or contacts:
```
a_j to s: {j+2,j+5,11-j,12-j}
a_j to y: {j+3,j+4,10-j,13-j}.
```
They follow by going along Q_i to p or c and then along the actual pentagon-to-hub paths (p to s2/5,y3/4; c to s3/4,y2/5). The route to the chosen Q endpoint does not visit its other endpoint, so even if the ensuing cell route visits that other endpoint, the concatenation is simple. These paths stay inside their own physical base until the final hub. The ordinary vertices of the original pentagon p,c,w use the same old menus; v,b are cubic and have no outside incidence except s,y.

Between any two possible exterior-contact roots in different extended bases, use these real menus at a common hub, or at opposite hubs with a spare original arm of price three or a spare actual diagonal route of price six. The finite exact table (ten root types in each base, 100 pairs) establishes:
* every pair has an exterior price of seven or fifteen;
* every pair has an exterior price of six or fourteen.

Hence a direct interbase edge makes C8 or C16, and a shared ordinary outside neighbor makes C8 or C16. The reserve used is from a third actual arm/cell different from the endpoints and chosen not to contain the proposed outside neighbor (at most one additional forbidden index because the original cells are disjoint). With many actual diagonal cells this is possible. These statements also apply if a supposed neighbor lies in a different base: the exterior route can be chosen away from it. Thus the twelve-site bases are genuinely separated as required in §2. No claim that additional contacts inside one enlarged base are absent is needed.

We can now close each with K=12, q=66, and apply the simultaneous independent set contraction. This establishes an absolute bounded-size physical replacement region even when the extended eight-edge paths have unbounded degree at some sites, and a whole simultaneous true-minimum comparison. It directly addresses the previous degree-repair obstacle in extending the diagonal-cell calculations. It does not give a bound on the number of such regions, which would require a new argument about the physical paths in the quotient. BC-WEAK, BC-STRONG and Erdős #64 remain open.

[Controls](check_pass935.js) and [receipt](check_pass935.txt) verify the 100 exact external price pairs, finite closure forest/frontier accounting and simultaneous degree case analysis. The use of the qualitative narrow-region bound is stated separately.
