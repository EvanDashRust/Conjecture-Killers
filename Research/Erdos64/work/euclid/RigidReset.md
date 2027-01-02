# Renewal using the exterior of one slot or a pair of slots

2 January 2027 UTC. These are conditional extensions of [V1002](https://github.com/EvanDashRust/Conjecture-Killers/blob/4ad10ca4e873bd7e397b38bf3edcb0fc308f38ec/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-1002.md) to rigid openings of **unbounded** logical order. There are two different hypotheses that suffice. Neither uses AngularTransfer. In particular this work does not depend on the proposed square-root mesh.

## 1. What suffices

Let X be a genuine ordinary 2-connected body of order below N with two bivalent ports, all other sites full and no dyadic. Write P for its real port maximum. Use a genuine rigid opening R with marker e. Let p denote the **largest true maximum of one immediate raw child anywhere in this opening**, taking zero if there is none. Fix one child Y with this maximum, in logical slot g. A slot can have many raw children. Write h for the unique bridge of \(R-\{e,g\}\) if present. Define
\[
       E=\text{physical expansion of }R-\{e,g,h\}
\]
where missing h is ignored and **all** logical vertices remain. Let \(v=|E|\) in physical vertices. Thus the whole internal mass of g and of the possible h has disappeared from this order test. No root exterior is part of E.

Fix width \(W\ge1\), and take \(\delta=1/2000\) from [EarlyBank](EarlyBank.md), or use any smaller positive fixed clearance certified by [Mabel bank_all_prices](https://github.com/EvanDashRust/Conjecture-Killers/blob/65d01d0f9dc77c6dd91b829629027ceb3dbebdc2/Research/Erdos64/work/mabel_ii/expansion/bank_all_prices.md) by decreasing its clearance to pay W. There is a fixed B, depending only on W and the indicated fixed marked and private constants, with this property. At \(|R|>B\) and sufficiently large p, **either** of the following conditions suffices for Y to have a fresh actual exterior interval of W steps at upper price at most \((1-\delta/2)p\).

1. For a fixed \(K\ge1\), \(P\le Kp\). This uses [PriceAccess](PriceAccess.md) with its fixed marked-slot and signed inputs.
2. For a fixed \(a>0\), \(p\ge v^a\). This uses [Mabel shared_damaged_diameter](https://github.com/EvanDashRust/Conjecture-Killers/blob/65d01d0f9dc77c6dd91b829629027ceb3dbebdc2/Research/Erdos64/work/mabel_ii/expansion/shared_damaged_diameter.md) and its local comparisons with a bounded number of low vertices on the remaining physical blocks. The upper price here can be taken \(o(p)\). There is no assumption on the orders of g,h or X in terms of p.

All constants are chosen before p grows. The common size cutoff B need not depend on K,a. Actual joins are counted, and only the choices along one physical cycle are required to be simultaneous. In a large parent containing a traditional exterior as in V1002 we may therefore use this step on the same fixed margin. The new exterior is wholly inside X outside Y. There is no further use of the parent's exterior or marker for the reset.

## 2. Two elementary cycle bills

Use the actual slot formulas and individual uniform charged margin of [Mabel §1](https://github.com/EvanDashRust/Conjecture-Killers/blob/1c4a417258809646a8dfac3f49a30de111aa7089/Research/Erdos64/work/mabel_ii/expansion/radial_uniform_logical.md). With actual raw terms of maxima \(b_i\) and minima \(a_i\), we use
\[
      b_i-2a_i\ge 2+\nu(b_i+1),\qquad
          b_i\le C_1(|A_i|-1)
\]
with fixed positive coefficients and a unit step in each menu \(A_i\). The count combines ordinary linear cardinality with the unit at small prices. In a nonbare slot of k terms the total j of actual joins and leads satisfies \(j\le k+1\le2k\). Thus for its maximum M and minimum d,
\[
          M-2d=\sum (b_i-2a_i)-j\ge\gamma M                 \tag{1}
\]
for some fixed \(\gamma>0\), for instance \(\nu/2\) decreased below one.

On a real marker-free circuit flatten every nonbare slot on that circuit, leaving the b bare edges and all actual joins fixed. Write \(U,D\) for its sum at maxima and minima. By the independent uneven sum calculation of [V980 §§2–3](https://github.com/EvanDashRust/Conjecture-Killers/blob/ceeb182bd377df32e973cee7b0ec664c1835d710/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-980.md) covering the nonempty and empty central interval, and (1),
\[
        \gamma(U-b)-b\ \le\ U-2D < 36 C_1p+3.                \tag{2}
\]
For an entirely bare circuit this is automatic. These inequalities work as well on a list of one or two slots closed by an arbitrary fixed true remainder of cost b, now counting **only** those slots as variable. The upper inequality follows by summing the true integer intervals with trim \(\lceil12 C_1p\rceil\). If the central interval is empty we have the same upper bound from the width alone.

For later use, if the logical length of a circuit is \(o(P)\), the minimum sum on that circuit is \(o(P)\). Indeed \(U\le 2P\) by two disjoint approaches from the ports to the lifted cycle. The even-set estimate of [Mabel radial_uniform_detour §4](https://github.com/EvanDashRust/Conjecture-Killers/blob/1c4a417258809646a8dfac3f49a30de111aa7089/Research/Erdos64/work/mabel_ii/expansion/radial_uniform_detour.md) gives \(\gamma_0 D\le \eta U+C_\eta|C|\) for every fixed \(\eta>0\), with the last count in logical links. Let P grow and then decrease the tolerance.

## 3. Reopen the logical test at the prescribed g

Work under \(P\le Kp\). Choose a fixed \(J\ge1\) such that a slot of maximum above J either has a raw with W steps or has at least W nonrich raw terms, each bounded in maximum by a fixed \(J_0\). Indeed a raw with no such interval is bounded by finite_private and there are at most one more joins than terms. Use for example \(J=(W-1)J_0+W\).

In \(R-\{e,g\}\) color all remaining slots of maximum above J green. If none exist, the fixed marked-slot bound, marking only the endpoints of e,g and padding when necessary, bounds \(|R|\) by a fixed constant. Choose B above that bound. Every green link can be on some route between the ends of g, since \(R-e\) is 2-connected. This is just the common-cycle property there, before deleting g.

Use PriceAccess **in its logical form** at the ends of g after both edge deletions. The four possibly damaged sites suffice, even if g has a very long expansion. The same R and marker e supply the \(5P\) arbitrary path cap. Thus one simple route through a green link f has \(o(P)\) logical steps. Restore g, obtaining one real logical circuit **without e**, and apply §2 to get total cost \(o(P)=o(p)\) at its genuine minima. No logical short-link conclusion was invoked at the scale p without the bound K.

Use the indicated raw in f if available. Its maximum is at most p by the choice of Y. If that maximum is at most \(p/2\), use any of its W-step intervals. Otherwise apply the fixed clearance at that maximum. In the remaining case choose W of the bounded nonrich terms, using their unit steps, at cost through \(WJ_0\). Take every other raw at minimum and leave the traversal of Y out. Opening at Y gives the required actual independent return of upper price through \((1-\delta)p+o(p)\). This proof even handles highly unequal minima at slots not used in that particular circuit.

## 4. Geometry after deleting the other cut edge

We detail the other condition. Since R is simple and 3-connected, deleting e,g leaves it connected. Any bridge h gives a three-edge cut with e,g, unique by symmetric difference. With h present the two shores after deleting all three edges are each a singleton or 2-connected with distinct cut contacts on each nonsingleton shore, by [Astra's ordinary shore calculation](https://github.com/EvanDashRust/Conjecture-Killers/blob/4f1a319211d98f46e67c367a7af6d2ab3ade29e9/Research/Erdos64/work/astra63/general_pole_geometry.md#nonplain-steps-and-the-possible-third-edge). On each shore take paths between the g and h contacts, zero on a singleton. Inserting the two slots joins the choices in one genuine circuit. The marker e has not been restored.

If there is no bridge, the marks e,g are disjoint since any shared end is a cubic marker end. Each articulation of \(R-\{e,g\}\) separates the ends of **both** deleted edges into exactly two components and is none of those ends. Indeed restoring either edge leaves a 2-connected graph. Consequently the blocks form a chain with the g ends at its extremes. If there were two consecutive articulations, their intervening block would have an internal vertex, by absence of bridges. The two articulations would separate it in R since none of the four deleted edge ends is internal there. Thus there is at most one articulation. Use the path from one g end to the other through these one or two blocks.

Whole-slot expansion preserves 2-connectivity of each nontrivial block: an edge can be bypassed within that block and after a deletion every surviving portion of its through-complete slot reaches a surviving contact. The block passages concatenate in the original order. Therefore the real E needed for the circuit is a sum of at most two 2-connected block choices at different ends, allowing a trivial singleton. Each actual block has at most seven low vertices. Only the at most six ends of the deleted edges and the possible articulation can lose incidences. This low count is **inside E**. Two 2-connected blocks in the no-bridge case can share their one articulation. No bound is being assumed on the number of blocks in g or h.

## 5. Only the remaining exterior needs a price versus order estimate

Assume \(p\ge v^a\). There is a W-step interval in the §4 exterior contribution of E with upper \(O_W(1)+v^{o(1)}=o(p)\). Here and below the bounded-v case uses the additive constant. To verify this at unbounded v, each large block has subpower diameter in its own order even after one vertex loss by the stated damaged diameter input. This holds at all blocks with order at least a fixed power of v by the same worst-sequence argument and trivially at the others when testing any fixed exponent. Thus all the shortest lengths and one-loss diameters are bounded by a common \(s=v^{o(1)}\).

The largest block exceeds a fixed threshold once B is chosen large enough, since \(v\ge |R|\) and at most two blocks are involved. In that block apply [finite_private](https://github.com/EvanDashRust/Conjecture-Killers/blob/65d01d0f9dc77c6dd91b829629027ceb3dbebdc2/Research/Erdos64/work/mabel_ii/expansion/finite_private.md) with all its low sites and its two indicated passage ends marked. Use this block itself as host. A true W-step adjustment in a bounded open network results. Choose a physical edge at an open site. There is a passage between the indicated ends through this edge of price at most \(O((s+1)^2)\). Indeed join the set of two passage ends to the two edge ends. One short path exists, and after removal of any one vertex of it a short path exists between surviving sites of those sets. Take all these paths. Menger in their union gives two disjoint approaches including their endpoints, allowing trivial approaches. Join across the chosen edge. Neither approach can use it since its two ends terminate separate approaches. The passage must use the entire bounded network between its only two contacts as its own endpoints lie outside the open set. Change that transit as required at bounded additional cost. Use a shortest path on the other block if present.

This also gives a linear number of **separate** possible supports in the largest block, as v grows. Repeat with the open sites of each selected network and both its contacts marked for every later choice. Each step adds only a bounded number of marks. Until a fixed positive multiple of the block order has been selected the private inequality still holds, after decreasing that multiple. The open sets are disjoint. Their different application paths may intersect arbitrarily and the marked rule does not prohibit reusing a contact. The price bound holds for each network because these extra marks constrain only the selection. None is removed in the Menger calculation.

It remains to pay **all** terms in g and h other than Y. Fix one shortest E contribution of price b, so \(b=o(p)\). Write \(U_*,D_*\) for the summed maximum and minimum on g,h alone, including their actual joins and any bare h. Equation (2) applied on this genuine circuit, with at most one bare h, gives
\[
                     U_* = O(p+b+1)=O(p).
\]
For the two slots the signed estimate at arbitrary fixed tolerance gives \(\gamma_0 D_*\le b+\eta U_*+2C_\eta\) after increasing \(C_\eta\) for a bare link. Indeed one can close their two independent intervals by the very same fixed remainder, and the total signed excess is negative. Hence \(D_*=o(p)\). The serial siblings and the joins of Y therefore cost \(o(p)\) together at minima, even if they are very numerous. Use these fixed flanks with the W steps on E constructed above. This proves §1(2).

## 6. What a failure would force simultaneously

Suppose X itself has an independent true bank with lower \(\ell\le(1-\beta)P\) and fixed \(\beta>0\) as in V1002. Use [Mabel path_sections §5](https://github.com/EvanDashRust/Conjecture-Killers/blob/65d01d0f9dc77c6dd91b829629027ceb3dbebdc2/Research/Erdos64/work/mabel_ii/expansion/path_sections.md) with its uniform comparisons at X. Writing c for its physical circumference and d for its terminal minimum, its actual menu contains the central interval \([d+C(c+3),P-C(c+3)]\) after integer rounding. Closing with the one exterior price \(\ell\), or using the same weaker inequality if the central interval is empty, yields
\[
       P<2d+\ell+3C(c+3)+3,\qquad c\ge c_\beta P
\]
eventually, with some \(c_\beta>0\), since \(d=o(P)\). In particular this step requires neither a physical-order exponent nor a purported upper circuit bound on every arbitrary path.

On any sequence of openings with \(|R|\to\infty,\ p\to\infty\) where the specified Y fails to reset as in §1, necessarily
\[
                 p=o(P),\qquad v>p^A
                  \quad\text{eventually for every fixed }A .
\]
All of this is for the **same** slot and physical remainder. A longest cycle of X cannot now be entirely in one slot: a simple cycle inside a serial slot lies in one child and has length at most \(2p\) by disjoint approaches in that child. Thus it projects to an actual marker-free simple logical circuit. Its price is maximized on each selected slot, by independence and longestness. Write b for its number of bare logical links. By (2),
\[
                       b\ \ge\ \frac{\gamma c-36C_1p-3}{1+\gamma}
                                    \ \gtrsim_\beta P .           \tag{3}
\]
In particular it contains a fixed positive fraction of bare links measured even against its **physical** length.

In fact it needs \( \Omega_\beta(P)\) bare links **outside every two prescribed logical links**. Suppressing two removes at most two of the bare links just counted. It follows that E itself contains a true path of length \(\gtrsim_\beta P\), by taking a longest remaining arc after removing g,h. This does not imply that the particular exterior passage used at Y can traverse that whole path. If p stays bounded and the parent maximum grows, the same final cycle and path conclusions hold. That case alone gives no growing raw eligible for the two resets.

Thus a rigid escape in the sense of V1002 requires all of large bare extent, poor raw-to-root price ratio, and superpolynomial remaining exterior order measured against the **largest** immediate raw price when this grows. The bounded-opening clock of that pass and its unreset spacing still apply as written between fresh resets. At a large Y its own minimum is \(o(p)\), so the newly asserted bank gives a genuine internal price gap as in [Renewal §2](Renewal.md). A complete-star owner outside its low hull has not thereby been obtained. Neither these size conditions nor the comparisons prove an unrestricted ceiling.
