# A bounded private adjustment from fixed small-slot tests

2 January 2027 UTC. A second local input for [both sides](two_shores.md), and a variant of [the cycle-neighborhood activation](cycle_reach.md) for unit changes. This proof only uses a marked-region calculation with an **absolute cap on all actual slot maxima**. No count or width estimate on moving bands, proof concerning unbounded actual slots on a partial graph or path power estimate is needed here. It gives whole bounded two-contact networks, which may have articulation vertices.

## 1. Local lemma

Fix an integer \(k\ge1\). For computable \(D_k,C_k\) under the procedures below, let G be simple and dyadic-free of order \(n\le2N\), with the strict numerical one-defect tests, and X any real subgraph. Mark sites Z of X covering every G-low site in X and **all** sites missing any G incidence. If
\[
                              |X|>C_k(1+|Z|),
\]
there is a connected unmarked nonempty U of order at most \(D_k\) with exactly two different exterior neighbors x,y in G. The network consisting of U and its true edges including those to x,y has a proper x,y traversal carrying k disjoint full ordinary bodies with unit changes, wholly inside U. The choices are independent and their nonport stars are true G stars. The two exterior labels of U may themselves be marked.

Only the selected bodies must avoid the two exterior labels. A chain with true articulation joints suffices. If desired we can require all k ordinary bodies to have the same oriented type.

## 2. Constants chosen before the extraction

By [the effective leaf scores](shared_mark_scores.md#3-actual-open-shores), choose B so that in any full connected two-contact open set of order above B, at closed order strictly below N, one actual through route visits at least \(4k+12\) independent ordinary leaf sections. This already suffices without the type condition.
The leaf-type order bound is absolute by the same computation at score one. Thus for the stronger type conclusion increase the requested score first by the finite number of ordered types and then choose B. Along an actual route only consecutive occurrences can share a port, since the route is simple. Discard the first and last visits, select one oriented type if requested, then take every second occurrence. This proves the assertion about k disjoint bodies once we have a shore above B.

Fix \(J=2B+2\). Use the small-slot linear bound \(M(J)\) of [the numerical marked test](radial_rank_cutoff.md#3-two-finite-order-functions). This is an additional proof dependency. More explicitly use the search at the fixed data \(J_*=J,\delta_*=1,\Lambda=2J\) of [the regional audit](../../astra63/regional_rounds.md), imposing \(p_e\le J\) throughout. On a circuit its mean price is then automatically at most J. At unmarked anchors and in true slots one retains the required full incidence sets. The proof used for termination is the [written marked theorem](../../astra63/marked_slot_loss.md) on this bounded subclass only. When a round is empty the inherited-local-region construction is numerical. No empty round is claimed evaluated here.

Here is the exact consequence. In any graph F of strict order, with nonempty marks Y covering all low sites, suppose every connected nonempty unmarked open set with at most two exterior neighbors has order at most B. Then
\[
                          |F|\le A_B |Y|                         \tag{1}
\]
with for example \(A_B=3+3M(J)(1+4B)\). Indeed pad to at least three marks if possible. A connected unmarked part with at most one exterior contact would already fail strict comparison, restoring that contact and pruning it if a leaf. Thus the [maximal-shore compression](../section_packing.md#2-local-compression-after-a-packing) applies.
In detail, the maximal unmarked sets are disjoint and nonadjacent. For intersecting sets use submodularity of the exterior size and the two-neighbor lower bound on any nonempty intersection, including a disconnected one. For disjoint adjacent sets each absorbs a contact of the other in the union. Group those at the same pair together, including any direct contact edge in the slot. Each contact has at most two incidences toward the group, or that literal graph would fail strict comparison after possible pruning at its other contact. Thus there are at most two open sets in the group, giving at most \(2B\) private sites and \(p_e\le J\). Its block chain is the true one in the compression proof. Unmarked sets in the logical graph with fewer than three exterior sites would restore to an unmarked part with at most two outside neighbors containing retained unmarked sites, contrary to maximality. Apply \(M(J)\) and then the two-degeneracy edge count by restoring a putative minimum-degree-three logical subgraph. There are at most \(3M(J)|Y|\) retained sites, and at most twice this many edges. Adding the open sites proves (1).

## 3. A single bounded order test

Choose an integer \(s>\max(2^{20},2A_B)\), set \(K=2^{s^{40}}\), and take \(D_k=K,\ C_k\ge\max(2K+20,2s^5)\). Thus \(N>K+3\) whenever the input size is large enough, by \(|X|\le n\le2N\). Use [weighted extraction](shared_weighted_cutoff.md#1-finite-lemma) with constant weight one, \(\mu=1/2\), at this s. The original mark fraction is at most \(1/(2s^5)\), and the required finite tests through \(s^9+3\) are strict. It gives a nonempty subgraph F induced in X of order at most K with at most \(2|F|/s\) marks Y counting both old marks and all new losses. At each other site every G incidence is still present. The strict test forces some mark in F.

Inequality (1) is impossible since \(2A_B<s\). The resulting unmarked shore of order above B has exactly two distinct exterior neighbors, in F and in G. Its closed order is at most K, strictly below N. Section 2 now supplies the claimed support. None of the chosen constants needed an estimate on a nonempty failed search, an assumption of comparisons at order N, or a numerical value of an asymptotic exponent.

## 4. Marker applications

In [the large-block step of the two-side proof](two_shores.md#3-moving-a-second-designation-inside-a-large-block), use this lemma at the carrier P. Its mark count is at most \(b+r_K\). On success choose an edge at an open site of U. Its common cycle with the exterior marker must traverse the network from end to end, since the marker has no endpoint in U. Activate all k choices there, then hold a red edge touching the open part when expanding on the opposite side. The opposite-side insertions use no open site here, so even possible coincidences of outer labels leave the two interior choice lists disjoint. This proves the same two-side conclusion with this finite local premise.

For [many reachable supports](cycle_reach.md#3-a-low-loss-stage-and-actual-alternatives), the same method at \(J_0=1\) allows a weaker body type. Use this lemma repeatedly with all previously selected open sites and contacts marked. Each selection has bounded order. At small enough final frontier fraction there are linearly many open supports with pairwise disjoint **designated bodies**. Their outer contact names can repeat. The conclusion for whole closed 2-connected bodies with any prescribed J in the original proof uses the stronger section packing statement. No claimed linear number of independent choices lies on one cycle here.
