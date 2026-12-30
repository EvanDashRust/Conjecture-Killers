# Pass 587 — Shared exterior network, rather than per-witness charges

30 December 2026 UTC. Written conditional improvement using Mabel's new [odd strip price theorem](https://github.com/EvanDashRust/Conjecture-Killers/blob/e6964463e4e35dcbeb5441b23825cd686b1c6a49/Research/Erdos64/work/astra63/odd_strip_price.md), §§1–5, and the even-space approach of [Pass 586](Pass-586.md). The improvement is useful when many longitudinal witnesses share a hub, tree or long trunk. It does not yet bound the order of an unrestricted minimum.

## 1. The shared-network theorem

Keep the actual marker-free logical opening, private whole slots, disjoint closed reverse strips and rung price/cardinality hypotheses of the cited theorem. Write \(d\) for summed physical minimum price, \(C\) for its rim, and \(D_s\) for the possibly different scale on strip \(s\). Each strip has \(n_s\ge k_0\) rungs, where \(k_0\) is sufficiently large in those hypotheses. Let \(U\) be any logical subgraph disjoint from every closed strip, allowed to meet \(C\) elsewhere. For each strip suppose some connected component of \(U\) meets both of its complementary open rim arcs. There is no requirement of a collection of disjoint witnesses or a bound on how many times a witness uses \(U\).

For any spanning forest \(F\) of \(U\), the following holds:
\[
 \boxed{\quad
 \sum_s (n_s-1)D_s\ \le {2\over\gamma c_0}\,d(C\cup F).
 \quad}                                                     \tag{1}
\]
In particular use a minimum-\(d\) spanning forest, or any subforest retaining one two-side connection for each strip. Forest branches not needed to connect rim sites can be removed. All costs in the union count each real logical slot once. The condition is entirely a connectivity test, not a collection of independently paid shortest paths.

Proof. Put \(H=C\cup F\). For each required strip a forest path connects the sides; take successive rim visits on opposite sides to obtain a link with interior off \(C\). The link plus either rim arc gives a simple circuit whose rail-use bits differ on this strip. All vertices of both rails have only their rim incidences in \(H\); the full rail on each side is represented by a single bit. Sample uniformly from the binary cycle space of \(H\). The all-rim circuit toggles both bits at any particular strip, and the link circuit toggles their XOR. Thus the two bits are jointly uniform on \(\{00,01,10,11\}\). This is per strip, not an independence assertion across strips. Each nonbridge edge in \(H\) has marginal \(1/2\), and a bridge has marginal zero.

Simultaneously replace the sole used rail at each \(01/10\) strip by the increasing-rank zigzag of Mabel §3. The opposite orientation gives exactly the complementary choice of rail segment at each successive rank; both use \(2\lfloor n_s/2\rfloor\ge n_s-1\) rungs. The old and new boundary vertices agree. Disjointness and the absence of external edges meeting these strips ensure evenness and degree two throughout the inserted zigzags (apart from their attachment endpoints). Thus every such entire zigzag is carried on one simple circuit in any decomposition of the resulting even edge set. No assertion is made that all the zigzags are on a single circuit.

Let \(W\) be the total nonbare maximum price of the inserted rung slots, and \(T\) the total minimum price of all other slots on circuits containing one or more inserted rungs. Mabel §§4–5 gives \(T\ge\gamma W/2\): apply the uneven-sumset interpolation separately to the compulsory rung bank at each scale and strip on that circuit, add the intervals, and use the absence of dyadic lengths. Here \(k_0\) is precisely the threshold needed for absorbing the interpolation loss; every inserted whole bank has at least \(k_0-1\) rungs. Also
\[
 \mathbb E W\ \ge {c_0\over2}\sum_s(n_s-1)D_s.
\]

Importantly, the expected non-rung bill is not increased by the rethreading. Away from the strip rails an edge is unchanged from the original even set and has marginal at most \(1/2\). On a particular rail, an edge remains present in the 11 outcome (probability \(1/4\)), is absent in the 00 outcome, and belongs to exactly one of the two complementary zigzags (each probability \(1/4\)). Its new marginal is exactly \(1/2\), even for unequal physical rail prices. Hence \(\mathbb E T\le d(H)/2\), since \(T\) only counts a subset of all non-rung edges. Combining these expectations proves (1). It is not necessary to arrange a simultaneous disjoint set of links.

## 2. Witnesses meeting each other's strips

Now allow the individually supplied paths \(Q_s\) of Mabel §1 to meet other strips; each must avoid its own complete closed strip. For a visit inside another rung choose a route to a tip, with minimum cost at most the bound for that particular rung (the bound can vary by rung). As in Mabel §2, record such visits and visits to \(C\), and select consecutive recorded visits on opposite sides of \(s\). Extend the intervening portion to the chosen tips and erase loops. The resulting link \(L_s\) has no internal rim vertex, avoids its own strip, and hits at most two other closed strips. The endpoints may be on these other strips.

Let \(V\) be the union of all the original \(Q_s\), and \(A\) the union of the actual tip extensions used in these selected links. Form the directed conflict graph placing arcs from \(s\) toward the at most two other strips hit by \(L_s\). Every induced underlying simple undirected subgraph has average degree at most four, hence admits a five-coloring by a degeneracy ordering. Choose a color of greatest total weight \(\sum (n_s-1)D_s\), keeping at least one fifth of the original weight.

The union of links of this color is disjoint from all its closed strips. Take a spanning forest of that union (or any cheaper such network preserving the connections), and apply (1). Since this forest is a subgraph of \(V\cup A\), it follows that
\[
 \boxed{\quad
 \sum_s(n_s-1)D_s\le {10\over\gamma c_0}\,d(C\cup V\cup A).
 \quad}                                                      \tag{2}
\]
This is a union charge, not the sum of charges of the individual paths. In fact each extension along a particular rung is a prefix from one of the two ends. If its allowed bound is \(B_e\), then the union of all its selected extensions costs at most \(2B_e\): on either side, these nested prefixes charge only the longest. Thus one may also use
\[
 d(C\cup V\cup A)\le d(C\cup V)+2\sum_{\text{distinct used rungs }e} B_e .
\]
No need for common per-strip prefix bound. The sharper exact union can of course be much cheaper.

## 3. Application and scope

At a maximizing rim with \(d(C)=O(M)\), consider disjoint strips at possibly different scales. If a whole connected shared exterior forest has total price \(O(M)\) and touches both sides of each closed strip without touching the strip itself or the others, (1) gives total rung-scale mass \(O(M)\), even if the sum of individual witness lengths is arbitrarily larger. The more general (2) applies if witnesses interfere and the union of the actual witness network and its necessary tip extensions costs \(O(M)\). A single expensive access path used by many labels is not evidence of comparably many independent payment resources. The result therefore forces actual union cost when a bank of strips is large; it does not require using a congestion factor proportional to path count.

This is stronger than the earlier separate-path bill where overlap is substantial. It is not a global \(O(M)\) bound on the exterior union itself, nor does it construct disjoint strips, create two-side witnesses, or handle all occupied-receiver configurations without the stated rung pricing. In particular many reports of a bypass of one rail point need not provide a path through the complementary arcs of the whole strip. A global ceiling still requires that actual structural step or a different argument.

## 4. Independent checks and Mabel's mixed polygons

The separate [mixed even/odd polygon theorem](https://github.com/EvanDashRust/Conjecture-Killers/blob/e6964463e4e35dcbeb5441b23825cd686b1c6a49/Research/Erdos64/work/astra63/mixed_even_odd_bank.md) has now been inspected. Its finite joining inequalities were independently replayed by a direct descending scan of increments, rather than the binary increment selection of the original checker: all 1,617 integers \(783\le m\le2399\) admit parameters; the scan first fails at 782, which does not prove the theorem false there. At 783 the independent choice is \(r=162\), at 2399 it is \(r=479\). For its large-range substitution \(m=6r,\ldots,6r+5\), \(a\ge0.8r\), \(h=18,j=14\), the two neighboring joining left sides are at most \(347-9.2r\) and \(372-4r\), the no-neighbor joining left side at most \(239-2r\), and the neighboring radius lower bound is \(3.52r^2-152.4r-342\), exceeding \((r+9)(9r+9)/3\) for \(r\ge400\). The no-neighbor initial width lower bound \(2.25r^2-129r-423.25\) exceeds \(2m\) there, and the restored radius is at least \(5r^2-193r\). These checks depend on the cited pair-growth argument and sumset inputs, not an independent replay of those full written proofs. The distinct-exit/blocker counting has the stated scope: the single inter-polygon edge per pair prevents returning along an alternative edge to the predecessor. The factor must cover every vertex with the inter-polygon matching, with lengths in one common \([2m,3m]\) band. Pass 586's abundance of short disjoint cycles alone gives neither condition and does not invoke the theorem.

The independent XOR control enumerated 46,960 even sets on 200 generated rim/rail/shared-star systems, including 38 never-active strip instances, and checked marginal bills and 85,924 compulsory zigzags. It checks the parity and expected-price argument, not the uneven sumset theorem or existence of qualifying strips. See [control source](CheckForestStrips587.js), [arithmetic source](CheckMixedPolygons587.js) and [receipt](Pass587Controls.json). No unrestricted proof or counterexample.
