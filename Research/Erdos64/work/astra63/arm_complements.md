# Power complements in a private arm menu

Use the actual vertex-disjoint arcs and private approaches of [the signed test](signed_arm_access.md). There are V integer positions on q arcs and h labels off the arcs. The same label can receive many arms. Now the menu \(A_i\) of arm i is **any** set of available positive prices on its private support. It need not be an interval. The endpoints of the arm are fixed across all choices. No independence is required between two options of the same arm.

Fix an integer \(K\ge1\). Count the prices having a complement at the **same arm**,
\[
    C_i(K)=\{p\in A_i\cap[1,K]:\ \exists q'\in A_i\cap[1,K],
                             \ p+q'\text{ a power of two}\}.
\]
Two is allowed in this last test. The two summands are not used simultaneously to make a graph cycle.

**Finite claim.** Discard at most \(48Kh\) arm starts. On the remaining list
\[
                       2\sum_i |C_i(K)|\ \le\ V+4Kq .            \tag{1}
\]
In particular at \(V=O(m)\) and \(q+h=o(m)\) one can take **growing** K with \(K(q+h)=o(m)\), keeping all but \(o(m)\) starts. The estimate remains true for the remaining arms' actual prices up to K, with no bound on how many vertices those arms could use at other prices.

## Removing the conflicts once

On each arc use coordinates from zero. For any two different starts i,j on the same arc record a conflict if a choice at each and the arc between them gives a power \(D\le4K\). Here i,j also stand for their coordinates. Its sum is at least three, so \(D\ge4\). Same-label connectors at such prices are impossible. Every other conflict gives a real path between two different labels, with no label internal. Charge its closed span \([i,j]\), ordering the starts if necessary.

Greedily choose a maximum-span remaining conflict and remove all conflicts whose spans meet it on this arc. Use all arcs together. Selected spans are disjoint, so the chosen connectors have private interiors outside the labels. At any one D there are at most \(2h\) of them by the [fixed-price projection](signed_connector_packing.md#interval-connectors). This does not need an interval on the connector. On each selected span of length d remove arm starts on it and up to d positions farther on either side. This removes both endpoints of every conflict, since a discarded intersecting span was no longer than its selected witness. The number removed is at most
\[
                \sum_{4\le D\le4K,\ D\ {\rm dyadic}} 2h(3D)
                            \le48Kh ,
\]
using \(d\le D-2\) and one arm per coordinate. This charge sums the **lengths** at their own powers.

## The two placements

Take P the least power strictly above \(2K\). On each arc put two points per remaining price \(p\in C_i(K)\) at
\[
                             i+p,\qquad i+P-p .
\]
All points on one arc are distinct.

* If \(i+p=j+r\) for \(i<j\), take a complement \(q'\) of p on i. The price \(q'+j-i+r=q'+p\) would be a conflict. Equality of two second placements uses the same argument with the other endpoint and reversed order.
* If \(i+p=j+P-r\), then \(i-j=P-p-r>0\). Taking p and r themselves gives a connector at P, also a conflict.
* On one arm the first placements are injective, as are the second. The two lists are separate since \(P>2K\).

Each arc of length n in vertices gives at most \(n+P\) possible positions. Summing and using \(P\le4K\) proves (1). No label is attached to an artificial location and every actual test uses one intervening arc.

## A count from individual intervals

If an arm contains \([a,2a+c]\) up to K with \(a\ge1,\ c\ge0\), at least \(c+2\) of its prices are counted. Put \(u=2a+c\) and use the largest power \(D\le2u\), so \(D>u\). If \(2u-D\ge c+1\), then also \(D-2a\ge c+1\) and \(u-a\ge c+1\), giving at least \(c+2\) choices at D. Otherwise put \(r=u-D/2\in[0,c/2]\). The price pairs summing to \(D/2\) cover the first \(c-r+1\) positions, and those summing to D cover the last \(2r+1\). Their union has size at least \(c+2\), including if the two ranges meet.

In particular on any growing family with \(q+h=o(m)\) and \(V=O(m)\), a positive-density set of arms cannot have an unbounded number of these **bounded-scale** complementary prices, in the following precise sense. For each fixed r the upper density of starts having at least r such prices at any fixed cutoff is at most \(\limsup V/(2rm)\). One may first pass to the upper limit at fixed cutoff and then increase it. Alternatively (1) works simultaneously at growing cutoffs in its displayed range. Prices beyond that range are not counted. If an actual bounded interval occurs on every arm with signed cost at most minus one, (1) gives three prices per such arm before any further compatible price is used.

This extends the [two placements for power arms](armed_slots.md) and uses the projection at repeated actual labels in [Vivian 365](https://github.com/EvanDashRust/Conjecture-Killers/blob/c65e60af7fc7f06efedf3fa3562c8aefe73bb845/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-365.md). A fixed lower bound on the number of prices of the whole arm alone does not imply a large number of complements. Nor does an arm containing just one interval of growing width automatically give many witnesses to (1). For instance \([2^k,2^{k+1}+1]\) has just four such prices for \(k\ge2\), even when the cutoff admits the entire interval. The [signed-window argument](signed_arm_access.md) addresses that example by a different comparison.
