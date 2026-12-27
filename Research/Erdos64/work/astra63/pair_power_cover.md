# Pair charges on a set of actual labels

Use [Vivian's Pass 285](https://github.com/EvanDashRust/Conjecture-Killers/blob/b7c30d99721f211a164368092681107541037c3b/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-285.md) with the [earlier anchor inequality](rigid_connector_budget.md#distinct-anchor-costs-without-a-bound-on-the-slot-orders) and [the mean circuit cost](nested_success.md#a-circuit-test-that-survives-a-fold). The following finite versions keep separate the cost of a route in logical edges and in physical vertices. Use opened rigid bodies of order below N, as at an actual lowest large skeleton in the one-defect decomposition.

## Interior charges with arbitrary terminals

Suppose the slot maxima satisfy \(\sum_{e\in Q}p_e\le L|Q|\) on every simple logical circuit, for \(L\ge1\). Let Y be any k actual logical sites. Take paths between two **different** sites of Y, with at most r logical steps each, with no Y internally and with disjoint logical interiors and distinct edges across the paths. Use positive integer r. Suppose each path can realize one power price, choosing one such price per path and allowing one and two.

* At each price p the chosen pairs form a simple graph on Y. Repeated pairs give a dyadic \(2p\), except that two distinct price-one paths cannot share ends by simplicity. Any projected dyadic lifts with multiplier p. The graph is 2-degenerate by the order comparison. Thus it has at most \(2k\) edges.
* **All prices above \(Lr\) together form a forest** on Y. A multigraph cycle of such paths lifts to a simple logical circuit, including a parallel pair, and its total maximum price would exceed L times its length. Consequently they cost fewer than k paths if k is positive. This does not use equality of these prices or the power condition on the expensive ones.

In particular the count is at most
\[
                       k\big(3+2\lfloor\log_2(Lr)\rfloor\big).
\]
This also counts failed side openings bounded in **logical** length even when their real prices have no a priori cutoff. If the logical lengths have sum at most V and \(k\ge1\), setting \(r=\max(1,\lceil V/k\rceil)\) and charging the longer paths directly gives \(O(k(1+\log(2+LV/k)))\) total. This is sublinear in V when L is fixed and \(k=o(V)\). At a path scale m replace V by m only if such a total length bill has been proved. Private distinct vertices with matched final labels do not guarantee that bound.

For a center outside Y with three incident slots to Y, choose one pair charged as in Pass 285. The local comparison works because two bare slots already give price two, and otherwise merging the three distinct outer ends leaves at least three physical incidences at both ends, with no duplicated direct edge. All intermediate sites are full. A forced dyadic must cross two different arms, as individual arms were physical. This is the case \(r=2\) of the estimate. The argument allows only one chosen pair per center here. A general simple cycle in a pair projection reusing the same center need not lift simply.

## From a cover to an order bound

For a vertex cover of k sites of the real slots enlarge the cover by the two marker ends if needed. Write b for the resulting size. For the number v of logical vertices and e of real slots,
\[
                       v\le3b,\qquad e\le 2v .
\]
Indeed the incidence subgraph from the outside centers to the cover is 2-degenerate since restoring every slot of a minimum-degree-three subgraph would contradict N. Every center has at least three real neighbors in the cover, so \(3(v-b)\le2v\). This version avoids the choice of any price, and the earlier anchor test sharpens it at N. Every nonbridge costs its maximum in the uniform even-set average of the mean circuit bound, so \(\sum p_e\le Le\) since the complete opened graph has no bridges.

If all child orders on these slots are at most h, use the unit and detour inputs of Pass 285 to set \(T=3h^2+1\) and \(J=hT+1\). A slot with t children has maximum at most \(ht+1\). For \(t\ge T\) the h independent unit changes seed a width-h interval and the remaining bounded menus extend it fully. The loss in excess is at most \(3h^2\), and the translation costs at most one. Since each charged menu has excess at least two, the slot has excess at least t, hence at least \(p_e/(h+1)\). The other slots have price at most J. Thus \(L=J(h+2)\) works by the mean cost proof. There are at most \(p_e\) children on a slot by their positive uncharged prices. Even allowing all their physical vertices, the expanded body has order at most
\[
                   v+h\sum p_e\le 3(1+2hL)b .
\]
This is linear in cover size for fixed h. A maximal matching of r edges supplies a cover on \(2r\) sites. Conversely in the large-skeleton regime a bounded vertex cover is not the remaining obstacle. The coefficients here still depend on h. In the true-slot class without a child order cutoff, only the price and logical counts follow.

These are written deductions. No extremal bound on the number of disjoint real ancestors at an actual unrestricted minimum is assumed.
