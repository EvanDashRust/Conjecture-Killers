# The laminar alternative closes at polynomial costs

2 January 2027 UTC. This is the end comparison on [the almost complete matching](radial_ap_match.md). We obtain interpolation on each of many cells and allow its step to depend on the cell. A succession of strict gcd drops has length only logarithmic. A cell after the last necessary drop can be used for the adjustment on an approach to a real exterior vertex. The whole construction works on unit rails with genuine private alternatives and without any order comparison between the size of an individual alternative and the length of its crossing.

## 1. A physical exclusion

Let D tend to infinity, \(1\le q\le D^{O(1)}\). Use the following data in a simple dyadic-free graph.

* There are \(qD^{o(1)}\) pairwise disjoint unit paths with \(m=qD^{1+o(1)}\) sites in total, and a set Z of \(qD^{o(1)}\) actual vertices. A simple dyadic-free graph on Z has at most \(2|Z|\) edges by the strict order test, for instance when \(|Z|<N\).
* On each path take a laminar matching of pairs i of sites \(x_i<z_i\) in rail coordinates, outside Z. Its intervals are disjoint including ends, or one lies strictly inside the other. Across all paths the endpoints cover at least \((1-10^{-6})m\) sites.
* Each i has a menu \(U_i\) of at least two distinct **positive** prices of actual crossings with its two poles and no other rail visit. Their interiors miss Z. With \(r_i=\max U_i,\ s_i=z_i-x_i\), require for some fixed \(0<\rho<1\)
\[
                         r_i\le s_i/1000,\qquad
                            r_i s_i\le D^{1-\rho}.               \tag{1}
\]
* At **each** of the two sites there is a physical path to Z with a positive even price at most \(D^{1-\rho}\), possibly visiting the opposite site on its own row, otherwise missing all rails before the last label. It stops on first reaching Z. The open supports of all choices on different rows are disjoint away from the rails and Z. No disjointness between choices on one row is required.

**Claim.** These conditions are impossible for all sufficiently large D. The conclusion is uniform on sequences with any fixed positive \(\rho\). We use [the product-scale integer lemma](ap_grid.md) and the final-turn geometry of [the earlier modulus argument](../../astra63/ladder_final_turn.md#3-spending-the-unused-flank). The powers used in the terminal application are at least two since their paths first enter a genuine open owner. No assumption about the relative orientation of high poles is used.

## 2. Different steps on the intervening cells

Use \(\tau=\rho/100,\ L=\lceil D^{1-2\tau}\rceil\) as in the integer lemma, and \(K=128\lceil\log_2(2D)\rceil\). Split each path into disjoint parents of \(K L\) sites, dropping its last incomplete parent, then each parent into K consecutive cells of L sites. Omit parents containing a site of Z. The order loss is \(o(m)\) since
\[
        (\text{number of rails}+|Z|)K L=qD^{1-2\tau+o(1)}.
\]
Retain only rows wholly within individual cells. Every row crosses a cut only within \(D^{1-\rho}\) of that cut, so the lost endpoints within the retained parents number \(O((m/L)D^{1-\rho})=o(m)\). We have no reason to delete a retained row if it contains a tip of an omitted row. The latter is unused in any crossing.

Call a cell good if its retained rows cover at least \(0.99L\) of its sites. At most \((10^{-4}+o(1))m\) sites in the retained parents are in other cells. Thus at least \(m/(2 K L)\) parents have at least \(0.98 K\) good cells. In each such parent apply [the integer lemma](ap_grid.md#1-data-and-conclusion) separately in the good cells. Write \(d_j\) for the step at good cell j. Each \(d_j^2\le D^{1-\rho}=o(L)\).

Number the cells starting at one. Choose the first good cell l (so \(l\le0.03K\)). In the cells after l take the running gcd of the successive good-cell steps, ignoring other cells. A strict drop at least halves this integer. There are fewer than \(1+\log_2 D\) strict drops. Hence among the good cells with index above \(0.9K\) there is a cell h where the running gcd does not decrease. There were already good cells strictly between l and h. Write
\[
           d=\gcd\{d_j:l<j<h,\ j\text{ good}\},\qquad
                                d\mid d_h .                    \tag{2}
\]
Thus the right endpoint cell may be tested at its **own** step \(d_h\). It is not necessary that all the good cells on this parent have the same step.

Let G count the good cells strictly between l and h. We have \(G\ge0.84K\) for all large D. With simple changes confined to these G cells every multiple of d in
\[
                              [0.1GL,0.85GL]                    \tag{3}
\]
is attainable as a saving. Here are details of the rounding. For each cell start with the multiples of \(d_j\) in \([0.05L,0.90L]\). When summing an existing progression of step a and another of step b, the result contains every multiple of \(\gcd(a,b)\) between the sum of their lower ends plus \(ab\) and the sum of their upper ends minus \(ab\), provided both widths are at least \(ab\). Indeed for a target solve for the first summand modulo a and b. Its interval of allowed values has length at least \(ab\), and the congruences are consistent with common period at most \(ab\). Use this successively, rounding endpoints inward. Every step, including an intermediate gcd, is at most \(D^{(1-\rho)/2}\). The rounding and joining losses per step are at most \(3D^{1-\rho}=o(L)\) on either side. This proves (3), since the initial widths are at least \(0.84L\) and each step increases the available width for large D. All these through options join on the old edges between cells, preserving the cell ends.

## 3. Correct the end residue without changing a through option

Use the list covering at least \(0.98L\) sites in the last cell h on which **every** \(u\in U_i\) satisfies \(u\equiv s_i\bmod d_h\). Order this list by containment, as a forest. Every span is at least \(1000d_h\) since \(d_h\le r_i\). There are at most \(L/(1000d_h)\) leaves and at most as many branching nodes. The unary nodes form at most \(2L/(1000d_h)\) chains when continued only down a sole child. For a unary node the gaps strictly between its ends and its child's corresponding ends have only unmatched sites. These gaps are disjoint across all unary nodes. Hence at most \(0.02L\) steps fail to move by exactly one rail edge on each side.

Divide each chain of unary nodes into consecutive disjoint triples in order from outside in. Keep triples whose **first** step moves by one on each side. There are at least \(L/8\) retained triples. Indeed from at least \(0.49L\) rows subtract the at most \(0.002L\) nonunary nodes and at most \(0.004L\) remainders before division by three, then lose at most \(0.02L\) triples. One chain therefore has at least \(d_h+1\) retained triples. Take the first \(d_h\) in this chain, and reserve the first two rows of a later retained triple as alternative final stations.

In each of the first \(d_h\) triples write the rows as \(1,2,3\) in containment order. Fix actual \(u_j\in U_j\). On an approach from the left choose \(j=1\) or \(2\), turn across on j, go backwards on the rail from \(z_j\) to \(z_3\), cross back on 3 and continue from \(x_3\). Compared with going straight the two increments are
\[
             G_{j3}=u_j+u_3+z_j-z_3-(x_3-x_j).
\]
As \(x_2=x_1+1,\ z_2=z_1-1\), we have
\[
                G_{13}-G_{23}=u_1-u_2\equiv 2\bmod d_h .       \tag{4}
\]
This uses a different row in each direction, once only. The used left and right parts of successive turns are disjoint except for the indicated straight continuations. Every right-side site used by a turn is strictly to the right of the opposite pole of either final row. Thus one may stop at the **left** tip of either final row and take its arm, even if that arm also uses the other pole. The switches are independent in one true passage. Their summed increments in absolute value are bounded by
\[
                     2d_h D^{(1-\rho)/2}+2L_{\rm out}
                              \le4D^{1-\rho}=o(L),               \tag{5}
\]
where \(L_{\rm out}\le D^{1-\rho}\) is the outermost span among these triples. Indeed each through price in a retained row is at most \(D^{(1-\rho)/2}\) by (1), and the left and right rail changes telescope on disjoint portions of that outer interval. In particular no product of the final step with a large exterior arm price is charged.

## 4. Project at a single chosen power

Fix a dyadic P in \([0.3KL,0.6KL]\), the same for all successful parents. Start in cell l on the actual label of the **right** endpoint of any of its retained rows. Use the arm backwards to that tip and continue right along the rail. Any visit to its opposite pole is earlier along the rail, outside the portion we now follow. In cell h use the preceding turns and finish at the selected final label.

Before making any intermediate savings, choose the price to be **congruent to P modulo d**. By (4) the independent turns fill one coset of the subgroup generated by two modulo \(d_h\), hence also modulo d. For even d, the two candidate left tips differ by one and their arm prices are even, with the same choices of preceding turns. One candidate supplies the required parity. For odd d just use one candidate. A different choice of final station can select a different true label, which is permitted. This does not require d to divide P.

If B is that actual price, then by (5), the two arm bounds, and the separation of the endpoint cells, we have
\[
                     0.85KL\le B\le 1.01KL .
\]
Indeed the tip separation is between \((h-l-1)L\) and \((h-l+1)L\), and all additional changes are \(o(L)\). Thus \(B-P\) belongs to (3). It is a multiple of d, at least \(0.25KL\), and at most \(0.71KL<0.85 GL\). Make exactly that saving between the two endpoint cells.

This gives a **single** physical passage of price P. If the final labels coincide it is a forbidden simple dyadic cycle. Otherwise it is a simple path between two different labels. Distinct parents produce paths with disjoint interiors outside Z. They use disjoint rail intervals missing Z and the supports of disjoint sets of rows. A second path of the same P on the same two labels would give a cycle of length \(2P\). A simple dyadic cycle in the projection on Z would lift to a simple dyadic at multiplier P. This permits at most \(2|Z|\) parents, whereas \(m/(2KL)\gg |Z|\) with ratio tending to infinity. That contradiction proves §1.

[Controls](ap_grid_check.py) and [receipt](ap_grid_check.txt) test the two end choices, path privacy and nonconstant steps. The [transfer to a physical puncture](ap_turn.md) records the upstream assumptions separately.
