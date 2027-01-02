# A complete product of adjustable pairs across a weak physical cut

2 January 2027 UTC. The [adjustable expansion bound](adjustable_expansion.md) gives a matching across a weak physical separation. The cyclic distance on **edges** actually yields a complete bipartite relation of comparable order in the balanced case. This squares the number of distinct demands for **pairs of first exits**. Witness cycles for different demands can still have considerable common parts.

## 1. The comparison

Use X of order n and all hypotheses of [adjustable expansion §1](adjustable_expansion.md#1-the-simultaneous-statement), including the [guarded growth input](cycle_reach.md) and the [bounded private network test](finite_private.md). Write
\[
       C\Phi(n)\le R\le n,\qquad H=\min(n,H_R)
\]
in its notation, increasing C by a fixed factor when needed. Fix \(k\ge1\). Use a physical cut \(A,S,B\), meaning a vertex partition with no X edge from A to B. For fixed \(a>0\), suppose
\[
                 \min(|A|,|B|)\ge a n,\qquad |S|\le c_k H        \tag{1}
\]
at sufficiently small \(c_k\) and sufficiently large n.

There are two lists of at least \(c_{a,k}H\) genuine, pairwise disjoint adjustable supports, one list in A and the other in B. Each support is a connected open network with two exterior contacts, containing k independent ordinary bodies of bounded order, wholly in the open network, on a proper through route. **Any two different supports in the union of these lists** can be served on one simple physical cycle with all prices at most R, and with all \(2k\) choices independent. We may choose a designated port on each support occurring for every variation.

Only the open sets and chosen bodies are required disjoint. Exterior contacts can repeat. This assertion is for one requested pair at a time, without a simultaneous traversal through several prescribed pairs. It gives a clique in the adjustable relation of [§3 there](adjustable_expansion.md#3-a-lower-bound-and-the-cost-to-project-it) and a complete cross product of order \(\Omega_{a,k}(H^2)\) in the physical cut.

## 2. The size and colors of a cyclic ball

Use the metric \(c(e,f)\) of the [short-cycle argument](cycle_neighborhood.md#2-the-short-cycle-separating-the-two-sides), the least physical cycle length through different edges and zero on the diagonal. It satisfies the triangle inequality by union along an edge. All physical edges form a connected system of steps of size at most \(\lambda_1(X)\le R/10^5\), by a minimum-length cycle basis and 2-connectivity. Let r be \(\lfloor R/50\rfloor\).

Every ball of radius r in this metric contains all edges of a subgraph P of order at least \(c_\epsilon H\), with at most \(\epsilon |V(P)|\) sites missing X incidences. Indeed if the ball is all edges use X. Otherwise starting from its center e go in basis steps to an edge outside the ball. At the first crossing of \(r/4\) the attaining cycle through e has price between \(r/4\) and \(r/4+\lambda_1(X)\). Apply [the single-seed growth and low-frontier stopping rule](cycle_reach.md#2-growth-within-the-price-allowance) with \(d=D=\lfloor r/4\rfloor\). All its edges still occur on cycles through e of cost below r. The growth scale is comparable to H because the coefficient in r is fixed and \(R/\Phi(n)\) is bounded below. In particular the required ratio \(D/F\) tends to infinity even at the lower endpoint. Take P without isolated vertices. Each such ball contains \(\Omega(H)\) different edges.

Fix \(\epsilon\) small enough for the private network test at k. On P mark the missing sites, S sites, the possible one low site and, at each step, all previously selected open sets **and their contacts**. For \(|S|\le c_k H\) with sufficiently small \(c_k\), this can be done for \(\Omega_k(H)\) selections, using the bounded support order. All selected open networks are internally in P and retain their true X stars. They lie entirely in A or entirely in B by connectedness. They are disjoint and pairwise nonadjacent, since all previous contacts were marked. As marker of each network take an actual edge incident with an open site. It belongs to P. In at least one of the two colors there are \(\Omega_k(H)\) such marker edges in the ball.

Independently the graphs of all edges meeting A or meeting B each provide a list of \(\Omega_k(|A|)\) or \(\Omega_k(|B|)\) such markers whenever the respective side has order at least \(K_k(1+|S|)\) for a sufficiently large fixed \(K_k\). Here the boundary sites and the one low site suffice as initial marks. We may always decrease \(c_k\) depending on a for (1).

## 3. Covering one entire color

In the separate A list take a maximal subset of centers with pairwise disjoint closed r-balls. Since each ball has \(\Omega(H)\) edges and X has \(O(n)\) edges, at most \(O(n/H)\) centers were chosen. Every A marker from that list lies within \(2r\) of one of them, by maximality. Hence one \(2r\)-ball contains at least \(\Omega_k(H|A|/n)\) of the disjoint A list. The corresponding assertion holds separately for B.

For (1) call an edge a center of a given color if its \(2r\)-ball contains \(c'_{a,k}H\) such disjoint, pairwise nonadjacent markers in that color, decreasing this coefficient as necessary. Every edge has at least one color by §2, and each color occurs by the preceding count. In the basis-step system there are two centers of opposite colors at distance at most \(\lambda_1(X)\), allowing one center with both colors. Take their two lists. The distance between any two different designated edges of these lists is at most \(4r+\lambda_1(X)<R/2\). Even at the same color this bound holds using its one ball.

The open supports at opposite colors are also disjoint and nonadjacent by the physical cut. A simple cycle through the two marker edges has to traverse both networks, since it uses an open incidence of each and neither network can be entered or left except at its two contacts. Even when the contacts of both coincide, this gives two independently replaceable paths on a single simple cycle. Replace them at additional cost \(O_k(1)\), within R. This proves §1.

## 4. Arbitrary sides and a pair-load test

Write \(u=\min(|A|,|B|)\). If \(u\ge K_k(1+|S|)\) and \(|S|\le c_k H\), the number of distinct, ordered adjustable cross pairs of actual ports admits the lower bound
\[
                     \boxed{\displaystyle
                          \Omega_k(H\min(u,H)).}                 \tag{2}
\]
Indeed suppose A is smaller. If some \(2r\)-ball has a linear-in-H disjoint list in A, use §3 with B, which has linear order. This gives the full product. Otherwise every r-ball has a linear-in-H disjoint list in B by §2. At each marker of the separate large A list, take that ball's B list. These yield \(\Omega_k(|A|H)\) pairs, since the A ports are distinct and for each one the B ports are distinct. The support lists at different A requests in this second alternative need not be the same.

For an actual set A of order \(u\le n/2\), let \(S=\partial_X A\) and \(B=V(X)-(A\cup S)\). Use any witnessed pair \((x,y)\in A\times B\) from the adjustable relation at price R. Read both x-to-y arcs from x until the first S site on each. They give an **unordered pair** of different S sites, and the intervening portion through x has all its interior in A. Its two incidences at the labels are actual. If the witnessing body at x is part of a designated A network, that entire traversal is in this portion, with its exterior labels allowed as ends.

Suppose for each A with
\[
             |S|\le c'_k \min(u,H)
\]
one can select \(c''_k H\min(u,H)\) distinct ordered cross pairs and one witnessing first-exit pair per selection at maximum reuse K. Take \(c'_k>0\) sufficiently small for (2) to apply to the two actual sides, using \(|B|\ge u-|S|\). The supply of port pairs is automatic by (2), while the reuse condition is additional. Then
\[
           |S|^2\gtrsim_k H\min(u,H)/K,\qquad
           \alpha(X)\gtrsim_k H/(n\sqrt K).                    \tag{3}
\]
The second estimate uses \(H\le n\) and \(H\min(u,H)\ge H^2 u^2/n^2\); cuts above the displayed threshold already satisfy it. At the [fixed-power scale](adjustable_expansion.md#3-a-lower-bound-and-the-cost-to-project-it) \(R=\lceil n^{1/2-\delta/16}\rceil\), any uniform \(K=O(n^\nu)\) with \(\nu<\delta/8\) therefore gives an actual exponent above the physical ceiling rate and would give a vertex ceiling by [the sub-half exclusion](expander_half.md#1-result). This formulation allows two ordered port pairs to share one or both ports. It counts distinct demands, not distinct cycles.

For one A, build a bipartite graph of candidate cross pairs against the possible first-exit pairs. Include all witness choices satisfying the given price limit. Failure to select L demands at reuse K gives a set of fewer than L exceptional demands and a list of fewer than \(L/K\) separator pairs which together meet every edge of this graph. Use K copies of each separator pair and a minimum vertex cover. A separator pair with any copy outside the cover has all its demand neighbors in the cover, so only the fully selected bundles count. This criterion is finite and concerns actual separator vertices.
