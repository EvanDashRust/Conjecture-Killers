# Correcting an arbitrary ladder modulus on the final approach

31 December 2026 UTC. This is the last step after [the common-modulus cells](ladder_station_modulus.md#3-one-common-modulus-on-prescribed-cells). Consecutive good rows need not form a long uninterrupted run. We keep a long **unary chain in the containment forest**, and use separate short pieces of that one chain. All changes prescribing the residue are made on a single approach to one endpoint label. They are not changes of the full through path.

## 1. Inputs on one parent

Use exactly §§1–3 of [the ladder modulus argument](ladder_station_modulus.md) with depth ten. There are disjoint good parents of one dyadic length \(J=1024L\), with total length \(\Omega(t)\), where \(t=n^{1-o(1)}\), \(n^{\alpha/32}/2\le L\le J\le n^{\alpha/8}\), \(|H|\le O(n^{1-\alpha})\) and \(Q=n^{o(1)}\). All positions count physical unit steps on the actual maximum passages. These parents avoid H. Work in just one parent, with common divisor \(1\le d\le Q\) for its 1024 cells on L sites apiece.

* Each cell has independent through choices at every saving divisible by d in \([Q^2,0.99L]\), with no exterior-label incidence used. All cells retain their original ends and join by the old edges. These choices use only rows of the cell and the intervening path.


* Within each cell keep the following rows: two matched sites \(x_i<z_i\), with span \(s_i=z_i-x_i\le Q\), unchosen alternative \(U_i\), proper through maximum \(\lambda_i\) satisfying
\[
                       d\le\lambda_i\le s_i/1000,\qquad
              u\equiv s_i\pmod d\quad
                      \text{for every proper price u of }U_i .       \tag{1}
\]
The retained rows occupy \(L-o(L)\) sites counting both matched ends. Their spans are laminar and their endpoints all distinct. No two distinct open alternatives meet outside the label set.
* From either endpoint of a row we have a real power arm of price at most Q to an actual site of H. It may visit the **other pole of this row**, but visits no other position of any of the maximum paths before reaching H. Its intermediate sites away from its own poles lie in the row's own unused support. Each such price is even, since both arms go through the nonempty open part and a power of one is impossible. We need only one arm per end row, never both at once. These assertions also follow by using the proper offer at the high pole and the merger of the low pole with the successful folded vertex, leaving the high pole as a possible bivalent.

If Q has to be enlarged by an absolute factor to include both powers or all selected open orders, use the enlarged Q from the outset in the cited construction. All o estimates can be uniform on the good parents.


## 2. Enough unit transitions on one chain

Use just the last cell. Form the forest by joining each retained row to the maximal proper retained subintervals within its span. Use the forest on the **retained** sublist; the original full tree and its old short runs are not needed.

There are at most \(L/(1000d)\) leaves, since their intervals are disjoint and each has at least \(1000d\) edges by (1). The number of branching vertices is no larger than the leaf count. The unary vertices split into at most twice the leaf count chains of consecutive unary vertices in parent-to-child order. In fact a chain ends just before a distinct leaf or branching vertex, giving that bound also in a forest.

If row i has just one child k, each position strictly between \(x_i\) and \(x_k\), or strictly between \(z_k\) and \(z_i\), is unmatched by the retained rows. An interval with such an endpoint would have to be a proper descendant of i but not of k, impossible. The two open margins are disjoint across all such steps. Thus only \(o(L)\) unary steps fail
\[
                         x_k-x_i=z_i-z_k=1 .                    \tag{2}
\]
We do **not** split the chains at these failures. Their number need not be \(o(L/d)\).

In each chain form consecutive disjoint triples, losing at most two final rows. Count a triple if the step from the first to its second member satisfies (2). There are at least \(L/8\) counted triples in all for large n. Indeed the initial row count is \(L/2-o(L)\); at most \(2L/(1000d)\) nonunary vertices and \(4L/(1000d)\) triple remainders were lost before dividing by three. The losses from (2) cost \(o(L)\) triples afterwards. Consequently some chain has at least \(d+1\) counted triples, since there are at most \(2L/(1000d)\) chains.


## 3. Spending the unused flank

Take d of these triples in chain order and the first two rows of a later counted triple. Call the latter two the end candidates. We will end a passage **from the left** by going from the left pole of one end candidate along its power arm to H. Before that pole use portions of the leftward list of x positions in the ordinary increasing direction on the path. The opposite z positions of every selected triple are strictly to the right of this final pole, and even to the right of the other pole of that end row. This uses strict containment along this one chain. Hence no old continuation on the z side is needed.

For one triple write its three rows as \(1,2,3\), so that
\[
                x_1<x_2<x_3<z_3<z_2<z_1 .
\]
Choose an actual proper price \(u_j\) in each \(U_j\). Use either of two passages on the old \(x_1,x_3\) segment. At \(j=1\) or \(2\), having reached \(x_j\) along the path, go across its alternative to \(z_j\), back along the path to \(z_3\), then across the third alternative to \(x_3\). The two costs above the straight price are
\[
                  G_{j3}=u_j+u_3+(z_j-z_3)-(x_3-x_j).
\]
These increments have magnitude at most \(3Q\), since the whole triple is in a span at most Q. By (1)–(2),
\[
    G_{13}-G_{23}
       =u_1-u_2+(z_1-z_2)-(x_2-x_1)
       \equiv 2(z_1-z_2)=2\pmod d .                            \tag{3}
\]
This is a comparison of **two real paths**, not an assertion that their absolute difference is two.


The x intervals used by different triples are disjoint, and so are the z intervals, in reverse order. All x intervals are before the chosen end pole and all z intervals are beyond its opposite pole. The only other uses of the path are the straight connectors on the x side, including all unselected gaps. The proper through paths have disjoint interiors and no other path visits. Consequently the d choices are independent, producing every translate of the subgroup generated by 2 modulo d on this access, with total change at most \(3dQ\le3Q^2\) in absolute value. A possible visit by the last arm to its own opposite pole cannot meet these choices.

## 4. One power per parent

Choose any retained row f in the first cell. Begin at its actual H label, take its power arm in reverse to \(z_f\) and proceed forward. An extra visit at \(x_f\) is before \(z_f\), hence unused by the rest. Use the current straight path to the last cell at first, then the choices of §3 and the power arm there.

If d is odd, either end candidate works. If d is even, use the candidate that gives an even total price when all d triples use their second option. Such a candidate exists: the two possible last x positions differ by one, the two end arms both have even price, and the d detours are the same in both comparisons. By (3), choose the d detours to make the resulting price P congruent to the dyadic \(J/2\) modulo d. The required residue difference was unrestricted for odd d and even for even d.


The nominal distance from \(z_f\) to the selected end pole is between \(1022L\) and \(1024L\). Hence
\[
                500L<P-J/2<520L
\]
for large n since \(Q^2=o(L)\). The 1022 whole intermediate cells retain all their independent saving grids. Summing the per-cell d-grid from \(\lceil Q^2/d\rceil d\) to \(\lfloor0.99 L/d\rfloor d\) gives every multiple of d between 500L and 520L. Use the value \(P-J/2\). The route now has exactly \(J/2\) edges.

This is a simple path between distinct actual H labels or a simple cycle for a coincident label. The cycle is impossible. Otherwise across different parents the interiors are private, using only the selected cell intervals and unused resources. No auxiliary label of a fold is used as an actual endpoint. The openings all have the **same** power price \(J/2\), independently of the modulus chosen at each parent. Their projection on H is simple by doubling and dyadic-free by lifting each cycle with that common multiplier. Its order is below N for large n. It has at most \(2|H|\) edges by the one-defect comparison. But there are \(\Omega(t/J)\gg |H|\) good parents by the stated bounds and \(t=n^{1-o(1)}\). This proves the contradiction.

In fact the orders \(J\) need not agree if there are only a logarithmic number of powers being used; projection then costs \(O(|H|\log n)\), still harmless. This proof requires the strong scale separation \(\lambda_i\le s_i/1000\) on almost all occupied sites, not just the inequality \(\lambda_i<s_i\). It is a written deduction with [separate local tests](check_ladder_final_turn.py) and [their receipt](check_ladder_final_turn.txt).
