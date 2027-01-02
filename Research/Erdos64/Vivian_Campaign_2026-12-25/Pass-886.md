# Pass 886 — Broken Chain: local exact identification credit and a forced imbalance on literal parallel rails

The dirty-path ledger of Pass 885 is needed for general two-site separators. There is a worthwhile exact specialization when the receiver consists of two literal independent serial rails. In that case all the price comparisons are clean, and any internal dyadic caused by the split must use two genuine terminal prices lying on opposite sides of an entire forbidden interval of the original bank. This pass also transfers the exact deletion credit of Pass 883 to **private open chains**, which need not themselves be maximal physical series classes.

## 1. Local identification credit without a maximal-series-class assumption

In true minimum H let an actual private connected two-terminal region C consist of a serial list of m≥3 nonsingleton nonbridge blocks. Interfaces of successive blocks are either real bridge edges or identified bivalent ports; no ordinary region site has exterior incidences other than the two genuine end terminals. The original other-site defect, if present, is retained. We assume ordinary block ports are exactly bivalent (the exceptional block if any retains its allowed original low site); the whole region closes to the rest of H at its two true terminals, which remain unchanged as interface sites and have positive exterior incidence. Keep all actual exterior edges. In particular this applies to a true serial rail even if the two exterior terminal sites have further neighbors in another rail.

Write f for the number of identified internal joins, e=m−1−f for the number of real joining edges, L_i for true uncharged terminal menus and w_i for true orders before identifications. For simplicity no singleton interior defect is included in this displayed ledger; a sole retained two-edge exceptional link can be charged separately both before and after in exactly the same way. The exact actual terminal-price set and physical order of the region are
$$\mathcal L=e+\sum_i L_i,\qquad w=\sum_i w_i-f.$$
End terminals are included in w in both comparisons.

Take an ordinary block B_j, with charged shortest price p=d_j+1, where d_j=min L_j. As in Pass 883, w_j>p since a shortest path visiting all its ordinary block's vertices would make the block itself a bare path, impossible for a nonbridge block. If f≥p, delete the block and rebuild the remaining **actual** blocks in an ordinary open chain with f'=f−p identifications. Since f≤m−1 and p≥2, this leaves a legal chain of at least two blocks. Its new link count is
$$ e'=(m-2)-(f-p)=e+d_j.$$
The remaining order is w'=w−w_j+p<w, and the entire new menu is
$$\mathcal L'=e+d_j+\sum_{i\ne j}L_i\subseteq\mathcal L.$$
Thus the new chain is an actual strict smaller replacement, fixing the deleted ordinary block at its true minimum in every old counterpart. Its degrees fully qualify; if the removed block was at one end, identify the appropriate retained end port with the same original exterior terminal (degree at least two in the chain and at least one true exterior incidence). No exterior ordinary site or edge changes. Internal cycles stay those of the retained blocks and any cycle using the new chain uses one true terminal passage, so has an old simple counterpart at exactly its price. This requires no reassembly of the rest of the actual graph H.

Therefore for **every** ordinary block of any such private chain,
$$\boxed{f<d_j+1.}$$
The bound does not require that the chain interfaces are a whole maximal series class. In particular any bounded-minimum ordinary block on a literal serial rail bounds the number of genuine identified joints throughout that rail. If a rail admits at least q identified joints and contains only ordinary blocks, it has at least q+1 blocks, and every actual uncharged minimum satisfies d_i≥q. Its actual shortest total transit is at least q(q+1) (real joins can only increase it). For a rail containing one exceptional block, at least q ordinary blocks remain, so the analogous safe lower bound is q², without using a detour estimate for the exceptional block. This is simultaneous with the later virtual-credit comparison: many legally splittable joints in an individual rail cannot be paid for by a collection of bounded-minimum ordinary blocks hidden locally.

## 2. The clean two-rail branch

Suppose the retained receiver is exactly a union of two genuine serial rails G_A,G_B with shared true s,t and otherwise disjoint interiors and edges; there are no cross-rail incidences or other ordinary exits. Each is a genuine chain of nonbridge physical blocks as above (fixed real joining edges allowed). The other side of the series ring is the actual ordinary bank. With this explicit physical assumption:

* every proper s,t path in the receiver traverses just one rail;
* an internal cycle is either wholly in an individual block or consists of a genuine s,t path in each rail, joined at the two endpoints.

Indeed a cycle using edges from both rails must use both shared terminals, once each, and has no further way to change rail. Cycles within one serial rail occur in its own blocks. No path in a rail can revisit its articulation joint.

Choose q distinct identified ordinary joints of each rail and pair them in order. Each joint is genuinely splittable by the operation of Pass 883: every side contributes at least the two actual incidences from its adjacent nonbridge block, so both split vertices have degree at least three after the new joining edge. Every rail terminal passage increases price by exactly q; every internal individual-block cycle is unchanged. Every internal cycle using both rails increases price by exactly 2q. There are no dirty terminal projections at all in this specialization. Pairing the two lists of joints is a convenient description only: the actual independent single-joint splits already prove the claimed translation, so even the nonadjacency hypothesis for the general two-site band model of Pass 884 need not be imposed here.

If either rail contains an ordinary block of uncharged minimum<K, §1 bounds its available q below K. Thus the long clean-parallel branch with many such layers can only survive with all its ordinary rail-block minima large, despite the actual bounded-price ordinary bank elsewhere in H. The true two rails can be far from the initial thin ball; no geometric distance from that ball is used.

## 3. Choose a split count strictly inside the actual old outside interval

This specialization attacks the case where the **entire complementary arc** of the receiver consists of real-joined bounded-price ordinary bank pieces. There is no additional large receiver hidden in that exterior arc. Let B be that list of pieces, each actual charged menu X_j=1+L_j with minima a_j and maxima b_j≤K, genuine unit pairs and the previous ordinary finite margin b_j≥2a_j+2. Write A_B, B_B for their summed minima and maxima. The full outside s,t path includes **one extra joining edge beyond the charged sum**, since its endpoints are the receiver ports outside these pieces. Therefore the genuine outside interval [l,u] supplied by the bounded bank seed is
$$ l\le 1+A_B+K^2,\qquad u\ge1+B_B-K^2.$$
Use this actual inclusive-end convention. An optional original special defect in the exterior, or other pieces with fixed passage cost, would require adding their actual fixed price to the lower/upper interval; this simple bounded-bank specialization requires no such extra term.

Delete a batch J of h ordinary bank pieces, leaving a nonempty real exterior path of bank components with charged minimum A_R=A_B−A_J. Keep the original receiver and its two actual rails. Assume h is large enough compared with K²+A_R (e.g. leave a fixed nonempty number of bounded pieces, and take h sufficiently large). Every integer q in
$$\boxed{
1+A_B+K^2\ \le q\ \le A_J+h-1
}$$
simultaneously has the following properties.

1. q is an actual attainable **charged price** in the deleted batch menu: its lower bound is ≥A_J+K² and its upper bound ≤B_J−K², since B_J≥2A_J+2h. Use the same true bounded-pole seed. Thus the exact crossing-menu compensation is licensed.
2. q itself is in the **old actual s,t exterior interval [l,u]** by the lower bound and B_B≥B_J. This interior choice is useful even though the old bank contains more than the deleted batch; the preceding +1 charge is explicit.
3. The order of the omitted actual block batch is at least 2A_J+2h, strictly greater than 2q. Consequently the q independent real splits on **each** rail are affordable together, decreasing overall order strictly.

As above each bank-crossing simple cycle of the new graph is a genuine old ring cycle at the same price: its unique rail passage lifts cleanly, losing exactly q, while the deleted bank batch can be restored at its actual charged price q. Individual internal cycles of the unchanged blocks also remain old. H's true minimum therefore forces an internal cycle made of both rails in the new smaller comparison, if both rails provide at least q identified joints. Its price must be
$$\boxed{D_*=X+Y+2q}$$
for some dyadic D_* and actual original rail terminal prices X∈M_A, Y∈M_B. Here M_A and M_B are their entire true menus in H, not their independent extreme bounds. The original bank and both rails remain distinct alternative supports; no old cycle crosses more than two of these three s,t networks.

## 4. The cross-rail witness must straddle the entire original bank window

Every true old terminal price X on either rail, when added to a true outside price in [l,u], forms a simple actual old cycle. The same holds for Y. From the forced internal dyadic and q∈[l,u], assume X≤Y and put D=D_*/2 (a power at least four in the regime above). Then
$$D-X=q+(Y-X)/2,\qquad D-Y=q-(Y-X)/2.$$
Both targets are integers (X+Y is even), and neither may be in the old exterior interval. As the first is ≥q and the second ≤q, we obtain
$$\boxed{\frac{Y-X}{2}>\max\{u-q,q-l\}.}$$
In particular |Y−X|>u−l=W. The witness cannot be two comparably close rail traversals. More exactly one lies below the entire forbidden translated window [D−u,D−l] and the other above it:
$$X<D-u,\qquad Y>D-l.$$
The same statement with labels A,B reversed holds without the ordering assumption. No equality of dyadic powers across different q is assumed.

Consequently if for some q in the indicated actual batch range both clean rails have at least q splittable joints but **every pair of actual rail transit choices differs by at most 2 max(u−q,q−l)**, the minimum is impossible. It is enough to have this bound on the cross pairs whose sums could lie at D_*−2q; the rest are irrelevant. A simpler sufficient bound is |X−Y|≤W for all cross pairs. This is an actual balanced-price comparison rather than a numerical assumption about one independent maximum and minimum.

More generally, whenever both rails have enough identified joints for an interval of candidate q's, every such integer q must have a true cross-rail witness straddling a genuine bank-forbidden window as above. The variable order-preserving deletion choice has removed both earlier escapes (a dirty terminal projection and an internally local near-power cycle). The surviving parallel branch must pay **only** this simultaneous two-rail price imbalance at each q. Individual ordinary block minima must also pay the joint count of §1. This classification does not imply the two rail menus can be arbitrarily manufactured; it provides a direct target for their true structure.

## Limits

A general giant receiver need not consist of two independent serial rails. In a literal such receiver, actual transit choices can still differ by more than W and witness a different dyadic for each q; the exact imbalance lemma does not prohibit this. In the general nested two-site case the dirty-loop/near-power test of Pass 885 is still required. The local chain credit is unconditional finite reassembly. The batch paid split count uses precisely the previous ordinary unit and full-third margin inputs; the price comparison at the old bank is exact. **BC-WEAK, BC-STRONG and the absolute class-length ceiling remain open.**

[Finite controls](check_pass886.js), [receipt](check_pass886.txt) test exact ordinary open-chain deletion spectra and order, shifted two-rail dyadic price/imbalance arithmetic and the bank-centered split count with paid order. The test sets are arithmetic and physical interfaces, not a census of genuine minima.
