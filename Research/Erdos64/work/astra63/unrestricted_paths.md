# Open logical path estimates without a hypothesis on descendant menus

29 December 2026 UTC. This is the open traversal version of [unrestricted tiles](unrestricted_tiles.md). Let M be the maximum opened circumference increased to at least three throughout an actual [ordinary derivation](general_pole_geometry.md#physical-bodies-and-decomposition) of order below N. Let P bound all physical simple paths and cycles in the given ordinary body and \(L=1+\lceil\log_2(2P+1)\rceil\).

Use an opening of a **proper** raw occurrence. In that opening every simple logical path has length
\[
                                  O(M L^2).                       \tag{1}
\]
Moreover after omitting \(O(L^2)\) **high-ratio** slots on that path, all the remaining high-ratio maxima have sum \(O(ML^2)\). Here high ratio means \(p_e\ge 2R d_e\) with \(p_e,d_e\) the true slot extrema and R from [the bounded donor](donor_trim.md#setup). The latter statement concerns only this class; no total true-cost assertion on bounded-ratio large slots is needed for (1).

As before \(L=O(\log^2(2M))\) by [rounded advances](rounded_advances.md), and a polynomial pricing theorem gives \(L=O(\log(2M))\). A root with no genuine exterior return is not included. Even failure of an interval test at the root does not automatically give a bound on the minima of all omitted terms.

## 1. Terminal traversals

Take a simple logical path of length r from marker end to marker end. Tile its edges using the hypotheses of [the circuit bound](unrestricted_tiles.md#1-statement-and-scale) on this linear path, allowing a tile to be the whole path. Write B for the upper bound on arc lengths, v the uncovered length and \(z_i\) the same charges. We claim
\[
                r=O\left(M+v+\sum_i z_i+B L^2\right).             \tag{2}
\]
It suffices to consider a rigid opening.

Use the same logical block decomposition, bridge count, charges, high-ratio tests and signed sum estimates as in Sections 2 and 3 of [unrestricted tiles](unrestricted_tiles.md). These arguments use only the order and full-star hypotheses within pieces. A selected block maximum indeed does not exceed P, by extending the through path across the tile and along the old terminal traversal.

For the analogue of inequality (3) there take an actual logical circuit containing the slot of this occurrence in its **immediate parent**. Keep all raw bodies and all unit connections on that circuit except for the one designated raw occurrence itself. This provides a genuine return for the whole terminal path. If the parent circuit has c slots, its number of actual units minus the number of retained raw bodies is at most \(c+1\le M+1\), since leaving out one raw occurrence increases this difference by one. The return retains every one of its actual choices independently of every price in the body, including when either flank join used an identification.

Thus with \((S,V_S,B_S,D_S,H)\) as in that calculation, and \(E(H)=2^{38}H(1+\lceil\log_2(H+1)\rceil)\), the order-based donor now gives
\[
           B_S/2\le B_S-RD_S
                \le (R-1)(V_S+M+1)+(R+1)E(H)+3a,              \tag{3}
\]
where a is the donor order. Indeed the other \(V_S\) edges on the path contribute at most \(V_S\) to the excess of units over retained raw bodies. The full parent circuit with the substituted terminal path keeps all the omitted bodies available and realizes the selected maxima simultaneously, justifying the order test as before. Shell summation is unchanged except for M on the right: use \(r+M+1\) for the rough tests on the tail and \(W+Y+M+1\) for the last test. The same small coefficient of r is absorbed, proving (2).

Every chord and every component off this path has contact span at most M. Otherwise close its extreme contacts along the path to exceed M. Partition into consecutive segments of at most B edges and include in each the off-path parts confined to that segment. Assign a component meeting just a shared end only once. All losses occur within M steps of a segment end. Thus \(v=0\) and \(\sum z_i\le2(M+1)\lceil r/B\rceil\). Take \(B=\lceil C_1(M+1)\rceil\) for a sufficiently large absolute \(C_1\), so (2) absorbs the term proportional to \(r/B\). This proves (1) on the terminal traversal.

On such a traversal take any collection of high-ratio slot maxima at most H. The same donor bound as in (3), now on the whole selected slots and with \(r+M+1\) for the rough test, gives a bound \(O(r+M+H\ell(H))\) on their sum. Each physical slot has a unit pair and the signed-count input, by the [slot calculation](donor_trim.md#a-bound-for-every-subfamily). Taking \(H=\max(1,\lfloor (r+M)/L\rfloor)\) and shells above as before gives a total \(O(r+M)\) outside \(O(L^2)\) exceptional high-ratio slots. When the cutoff is one there is nothing at or below it.

## 2. Arbitrary paths

The [covering step of the original proof](path_price_cut.md#other-paths) applies unchanged. Ten circuits of the rigid skeleton with its marker restored cover each edge of the given path at least four times. On circuits avoiding the marker use the length bound M and [ordinary donor trimming](donor_trim.md#trimming). On a circuit using the marker use the preceding open traversal, ignoring the marker itself throughout the price count. Taking the union of the exceptional sets on the ten circuits gives the stated bounds. No additional price has been assigned to the marker.

This is a written consequence of the cited results. The added expense in the comparison is solely \(M+1\) at the parent circuit.
