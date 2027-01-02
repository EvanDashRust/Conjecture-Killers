# Pass 842 — Broken Chain: protected low-path segments and a powered projection for dense hub reuse

**Status: two further finite physical constraints on the remaining receiver escape.** The first strengthens Mabel's individual low-path coverage to prescribed small-star-loss segments, even after deletion. The second is an exact bound on the number of exterior hub labels needed for dense private powered spokes along a physical rail. It handles repeated terminal labels, unlike the full matching hypotheses of Passes 839–841. Neither result supplies an unconditional upper bound on the series class.

## 1. Robust low-path coverage under a prescribed deletion

Use a simple dyadic-free receiver G strictly below numerical minimum N, terminals s,t, attained adjacent terminal prices a<b, true maximum P and g=b-a, W=P-b. Take one actual high terminal path Q of price at least b. Delete any chosen vertices or edges without destroying Q. Let F be the resulting connected component containing Q, retaining all its remaining edges. Its actual low count off s,t is z_F, and define its full site deficit
\[
 k_F=(2-\deg_F s)_++(2-\deg_F t)_+
                 +\sum_{v\ne s,t}(3-\deg_F v)_+ .
\]
Suppose the two finite numerical conditions hold:
\[
 \boxed{\quad \lfloor3k_F/2\rfloor<2b+1-P,\qquad
                         g>W+8+3z_F .\quad}                   \tag{1}
\]
Then **every edge of the retained Q lies on some actual s-to-t path in F of length at most a**.

For the first assertion of existence, every path in F is a path in G so the original open gap remains. If F has no low path, its terminal minimum is at least b and its maximum at most P. The finite [site-deficit theorem](https://github.com/EvanDashRust/Conjecture-Killers/blob/4f1a319211d98f46e67c367a7af6d2ab3ade29e9/Research/Erdos64/work/astra63/site_deficit.md) requires maximum ≥ twice minimum plus 1 minus floor(3 deficit/2), contradicting the first inequality of (1). Hence at least one actual low and high path survives. Use the actual greatest surviving price ≤a and least surviving price ≥b. Their gap is at least g and their headroom at most W. Apply [Mabel II radial_release.md, §1](https://github.com/EvanDashRust/Conjecture-Killers/blob/b7e14cfe3e55edcac35d57645da9352011ce1d06/Research/Erdos64/work/mabel_ii/expansion/radial_release.md) with z_F: every through edge is low-covered. That comparison uses the finite same-pair label bound through an actual component off the low union; its stated finite dependencies are retained here. It does not require a 2-connected completion of F. The original Q is still a through path, so each of its actual edges is low-covered.

This is a uniform deletion statement conditional on two exact finite budgets, not merely coverage before making any deletion. We do not assume that all the low witnesses can be realized simultaneously.

## 2. Protecting an entire segment, counting distinct damaged sites

Let I be the internal vertices of one specified Q subpath, or the union of internal sites of several such segments. Erase every incidence at I except actual consecutive Q edges. Retain all vertices and all other edges; call B the set of distinct sites outside I incident to an erased edge. Take the component F containing Q as before. Write k_0,z_0 for the corresponding quantities in G. Then
\[
               k_F\le k_0+|I|+3|B|,\qquad
               z_F\le z_0+|I|+|B|.                            \tag{2}
\]
Indeed every site in I retains its two rail edges and therefore gains at most one deficit. Each outside damaged site has at most three total units of new deficit (at most two at a terminal), even if it loses a very large number of incidences. All other sites retain their stars. Removing disconnected discarded components after the edge deletions creates no additional incidence loss on the surviving component. Different incidences at high-degree vertices are not counted as different sites in (2).

If (1) holds with these upper bounds, each of the protected segments is wholly contained in **some** low path in F, separately for every segment. Pick an edge of the segment. It has a low witness by §1. The internal sites of that segment now have degree precisely two, and neither is s or t. The witness using the edge must continue along the whole segment, in one direction, without revisiting vertices. The endpoints themselves were never required to lose nonpath incidences. The low path can therefore traverse the prescribed segment exactly, in the original G as well.

For an ordinary receiver or one with the single allowed additional bivalent, \(k_0,z_0\le1\). In the top-gap case W=0 a convenient simple sufficient condition is
\[
                  g\ge24,\qquad |I|\le g/12,\quad |B|\le g/12 .
\]
Indeed k_F≤1+g/3 and z_F≤1+g/6, so both inequalities of (1) hold since b≥g+1. More generally (1),(2) give the exact incidence-free test. In particular a near-top-gap receiver cannot evade the specified low-path witness by merely having arbitrarily many incidences from the chosen short subpath to a *small* set of outside hubs: the protection costs distinct damaged sites, not raw degrees. If a candidate high subsegment has no low witness, at least one of these loss budgets has to be exceeded. This does not show a single low path covering many such disconnected segments at once.

## 3. A powered-spoke projection with repeated labels

Here is an independent exact graph comparison useful for the high-degree concentration obstruction. Let X be any actual simple dyadic-free graph of strict order below N and Q any simple path with n vertices in it. Let Y be a set of actual label vertices, of size y. At m distinct marked positions x_i of Q suppose we have one chosen actual simple path (spoke) to a label \(\lambda_i\in Y\), of positive powered length \(p_i\le M\) for a power M (price one is allowed). Require that the starts are outside Y, the open spoke interiors avoid Q and Y, and these interiors are pairwise disjoint. End labels may repeat arbitrarily and may be on Q. No bounded-degree assumption occurs.

Take a consecutive block of L Q positions that avoids Y. A pair of marked starts i<j in it is called compatible if
\[
                             p_i+p_j+(j-i)
\]
is a power of two. Each compatible pair gives an actual connector: reverse the first spoke, follow the Q segment, then use the second spoke. Its open vertices avoid Y. If the two labels coincide, the connector is itself a forbidden simple cycle (its length is at least three, so a power is at least four); hence in the actual graph the two labels must differ.

There is a simple interval packing test for the existence of a compatible pair. Translate the block to indices 0,...,L−1. If it has no compatible pair, the left endpoints \(i-p_i\) are all distinct, as are the right endpoints \(i+p_i\): a duplicate gives respectively the genuine connector price \(2p_j\) or \(2p_i\). Moreover the left set and the right set shifted down by \(4M\) are disjoint, since equality forces j>i and connector price \(4M\). Both lie inside \([1-4M,L-2]\). If m_B records are marked in this block,
\[
                    \boxed{2m_B\le L+4M-2}                    \tag{3}
\]
whenever no powered pair exists. This uses the coefficient one in the real rail traversal price, not the coefficient two for paired nested ears in Pass 839.

The same local test allows multiple distinct private powered spokes at a start, counting them separately. An endpoint collision at the same start is already a connector of price \(2p\) through that actual start; its labels must differ, except that duplicate unit edges to the same label are themselves unavailable in a simple graph. In this variant one must control the number of spokes per block before turning the local statement into a global density count. Below use one per marked start.

## 4. A linear bound on distinct reused labels

Partition Q into consecutive blocks of L positions, omitting the final incomplete block. Discard all blocks touching Y. From each remaining block exceeding the threshold in (3) take one compatible pair and its actual connector. These connectors have private interiors: chosen Q segments are in disjoint label-free blocks and the spoke interiors were private. A spoke unused in these paths does not cause any identification of vertices. For every single power D represented by the connector prices, form the ordinary graph J_D on actual labels with an edge for each connector of price D. There are no loops or duplicate edges: two duplicate physical connectors would give a real simple cycle of power length \(2D\). Any simple cycle in J_D of power length lifts exactly to a simple physical cycle in X of length D times that power, which is again dyadic. Thus J_D is a simple dyadic-free graph of order below N.

In particular J_D is 2-degenerate by the true minimum: a nonempty subgraph of minimum degree at least three would itself contradict N. It has at most \(2y\) edges, a deliberately weak form allowing isolated labels and tiny orders. The number of possible connector prices is at most \(J=\lfloor\log_2(2M+L)\rfloor\). If G denotes the number of eligible compatible blocks after discarding those touching Y,
\[
                              G\le2Jy.                         \tag{4}
\]
This is a physical exact lifting comparison performed separately for each power; it never treats a cycle with unequal connector powers as a powered original cycle.

Suppose for some fixed \(0<\epsilon\le1/2\) the marked coverage is \(m\ge(1/2+\epsilon)n\). Choose integer \(L\ge4M/\epsilon\). At most y blocks were discarded because they hit Y. Counting sites in all complete blocks under the upper bound (3) on the others, and allowing L for the incomplete block, gives the loose but convenient estimate
\[
 m\le n/2+2Mn/L+(G+y)L+L .
\]
Consequently
\[
 \boxed{\displaystyle (2J+1)y\ \ge\ \frac{\epsilon n}{2L}-1 .}  \tag{5}
\]
For any fixed powered spoke cutoff M, coverage exceeding one half by a fixed amount forces **linearly many different actual labels**. They cannot be concentrated on o(n) reused hubs. There is no requirement that labels have comparable degrees, or that a chosen spoke be the only available path to its label.

The use of label-free blocks matters when Y is itself a subset of the rail, as in Mabel's concentrated fan alternative.

### Sharper unit-spoke special case

When every marked start is adjacent to its selected label, take consecutive triples of Q vertices with marked first and last positions. Each such triple is a price-four connector. With h=n-m unmarked positions there are at least \(n-2-2h\) eligible starts. Divide them into the three phases by the index of the first position modulo three. One phase gives at least a third of this many private triples. Discard at most y triples meeting Y. The single-power quotient has at most 2y edges. Therefore
\[
                      n-2-2h\le9y .
\]
When all labels are outside Q, no triples have to be discarded and the stronger \(n-2-2h\le6y\) holds. This handles unbounded hub degrees directly; the graph on actual hub labels witnesses the order comparison.

## 5. How the two results constrain the ensuing receiver attack

For a true near-linear completed ball, if a family of actual private spokes of powered length is anchored S sites deep, its private-prefix price sum is bounded above by the ball volume plus the number of spokes, exactly as in Pass 839. If the number of anchors is linear in the ball radius, a fixed large S makes most of those prices bounded at some fixed M. Therefore, if these anchors cover more than half of a real rail, (5) prevents their endpoint labels from concentrating on o(n) Q sites. This addresses a different residual from Pass 841, which needed distinct endpoints and complete inversion blocks. Here repeated labels are permitted and charged by a smaller physical comparison.

[Mabel's radial_rigid_fans proof](https://github.com/EvanDashRust/Conjecture-Killers/blob/b7e14cfe3e55edcac35d57645da9352011ce1d06/Research/Erdos64/work/mabel_ii/expansion/radial_rigid_fans.md) obtains adjustable private passages from a positive fraction of a rigid path to o(p) actual labels under its separate hypotheses. The present projection explains why dense **powered** coverage into such a small set would be impossible. But the stated Mabel result provides variable supports, not necessarily a power price for each passage, and its fraction need not exceed one half. Thus this is a concrete remaining extraction target, not a claimed contradiction to Mabel's full residual case. Sparse marked locations (for example one residue class modulo four for unit spokes) can escape the local powered-pair argument, so a positive fraction alone is insufficient.

The protected-segment statement of §2 provides a different tool for working on that coverage: a proposed thin interval with small distinct star loss cannot simply be absent from all low paths, even after erasing its competing incidences. Next combine genuine low-witness recombinations with the rigid path's concentrated contact geometry, or find a variable-price projection that works at lower density. The absolute terminal-gap and class-size bounds remain the main goal.

## 6. Verification and scope

[Exact controls](check_pass842.js), [receipt](check_pass842.txt). 72,890 endpoint-packing configurations, 6,000 real protected-segment deficit checks and 19,656 through-path witness checks, plus 1,677 actual powered connectors on finite synthetic path-plus-spoke graphs. 265 loop, 55 duplicate-pair and three quotient-cycle lifts were checked directly as real cycles. The synthetic fixtures may contain dyadic cycles; they verify local geometry and bookkeeping, not existence of a true minimum. The protected-segment theorem uses the named finite same-pair and deficit dependencies; the power-specific quotient argument is independent of their quantitative analytic extensions.
