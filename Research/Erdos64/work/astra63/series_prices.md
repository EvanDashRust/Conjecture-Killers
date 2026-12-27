# Required prices under simultaneous changes of series lengths

Use [the interface comparison](series_interfaces.md) on a finite simple 2-connected logical support D of cycle rank at least two. Use a simple dyadic-free original physical realization of order **at most** the one-defect minimum N. Its constituent pieces and all crossing prices must be real. This permits D to be the entire physical graph of a minimizing witness, with bare edges, and permits a physical marker path where the support has one. There is no growth or extra order test.

For each series class C let \(k_C,t_C\) count its pieces and ordinary edges as there. Let \(a_C\) be the number of nontrivial components of \(D-C\), and \(b_C\) the number of their cyclic blocks. Thus \(a_C=|C|-\beta_C\), counting \(\beta_C\) isolated bivalents, and \(b_C=a_C+q_C\), counting \(q_C\) articulations. Use a new vector of nonnegative integer charges u. Assume
\[
  u_C+k_C\ge a_C,\qquad
  \sum_C(u_C-k_C-b_C)_+\le1,\qquad
                                  \sum_C u_C<\sum_C t_C .              \tag{1}
\]
Then there is an original physical cycle crossing a simple circuit F of D, with length
\[
           D_0+\sum_{C\subseteq F}(t_C-u_C),\qquad
                             D_0\in\{2,4,8,16,\ldots\}.                \tag{2}
\]
Here \(D_0=2\) is needed only if the new contacts would produce a duplicate edge. In particular if the graph after suppression and splitting has no parallel links, \(D_0\ge4\). If every logical circuit has at least three named pieces or paid edges under u this exception is likewise absent.

The direct minimum-order use is that **every** u satisfying (1) must be covered. When the sum of deletions and additions is zero, require an independently justified earlier trial instead. In a support already strictly below N one may also permit an increase of less than its order slack.

## The lift and the exception

Expose exactly
\[
             \min(q_C,(u_C-k_C-a_C)_+)
\]
of the possible articulation positions in C. [Simultaneous splitting](series_interfaces.md#simultaneous-splitting) preserves the circuits as sets of series classes. The number of resulting links of this class after suppression is its exposed count plus \(a_C\), so each link has distinct ends and there are at most \(u_C+k_C\) links. Distribute the pieces and the u units by the same joining procedure, paying for the empty links first. At full branch sites a crossing identification leaves at least the original number of incidences. A piece terminal incident to a joining edge gets a third edge, an identified pair of terminals has degree at least four, and the only remaining degree-two sites are subdivisions beyond the available joining positions. Their number is exactly the sum of positive parts in (1). These counts precede the simplicity test.

Each actual piece is used once and no piece has its terminals merged with one another. Up to incidences in a possible parallel pair the graph has order
\[
            |V(D)|-|E(D)|+\sum_i(|V_i|-1)+\sum_C u_C ,
\]
where i runs over the pieces, by the vertex and edge accounting of the interface argument. The original count has t instead. So the order drops strictly. The new graph is connected. No loop is created since no link has its own two ends equal. If there is no duplicated physical edge this is a strict one-defect comparison. Its forced dyadic cannot be internal to a piece. It projects to a single crossing circuit. If two edges coincide, take the two distinct edges as a formal digon instead. They are not internal to one piece, and still trace a crossing circuit. There is no application of simple-graph minimality to the graph with a duplicate.

Every lifted crossing uses each involved class in full. Use the same actual terminal passage in every named piece, now at its original place in F and reversed if necessary. Its interior has no contact with another piece, and the original independent traversals use all the original ordinary joins. The result is a **simple original cycle**, with length (2). The formal digon, if used, has original length at least three by original simplicity. No lift of a shorter comparison cycle as an original dyadic is asserted unless its total adjustment is zero.

## Finite consequences

Write \(s_C=(t_C-k_C-b_C)_+\), \(S=\sum_C s_C\). For a support that is itself a strict one-defect comparison by size **if made admissible at the same order and edge count**, the [unchanged-charge test](series_interfaces.md#the-test) requires \(S\ge2\). Define the capacities
\[
      l_C=\max(0,a_C-k_C),\qquad h_C=k_C+b_C,\qquad
      w_C=\min(t_C,h_C).
\]
Then \(l_C\le w_C\). Every independent selection \(l_C\le u_C\le w_C\) satisfies (1). One may raise one of the upper limits \(w_C\) by one and choose afresh. Both conclusions also hold on a support of order N whenever \(S\ge2\), without any edge tie-break, since at least one unit is still saved.

For example with \(S=2\), put one of the saved units back in either originally excessive class (or in the only such class). This forces an original cycle at one above a power through the class still charged. The conclusion concerns a power of at least four if the duplicate possibility is absent. When the support already qualifies at equality of prices by order or edge count, one may simultaneously put a unit into any other class j with \(h_j>t_j\). The resulting hit is one of the following.

* The cycle uses the class still charged but misses j and has price \(D_0+1\).
* It misses the charged class and uses j at price \(D_0-1\).

A cycle using both or neither cannot hit, since the original graph is simple and avoids dyadics. This is an either-or for each j, without a fixed exponent. The test allows transferring the unit to an interface that is remote in D.

## Equal total cost in a graph with high sites

Here is another license for the same calculation. Let H be an actual order-N minimum with bivalent q, edge count minimized second. Write \(E^+=\sum_{v\ne q}(\deg_H(v)-3)\). Suppose the chosen support is the whole graph, \(E^+\ge2\), and use \(\sum u_C=\sum t_C\) in place of the last strict inequality in (1). Require **zero** total bivalent budget after moving the charges. Then (2) still holds.

Indeed after ruling out a duplicate as before, the comparison has minimum degree at least three. Its edge and order counts equal the original, so its degree sum exceeds three times the order by \(E^+-1\ge1\). Delete an edge at a vertex of degree at least four. There is now at most one bivalent, all other sites are full, and the edge count is strictly smaller. Hence a dyadic existed before the deletion. The original lifting argument applies unchanged.

In particular take a [rigid root](rigid_connector_budget.md) with q the true marker path of length two. The logical cap is 3-connected, so all edge classes are singleton with \(a_C=b_C=1\). In every real slot e let \(k_e\) be its number of ordinary pieces and \(z_e=k_e+1-t_e\). For any e with \(z_e\ge1\), move one unit from the marker to e. The comparison has no bivalent and the cap is simple, so no digon is possible. Thus either there is an original s,t traversal of length \(D_0-1\) **avoiding e**, or there is an original cycle of length \(D_0-1\) through e avoiding q. The first alternative uses the original marker in a cycle of length \(D_0+1\). When \(E^+=1\) this edge-deletion license is absent: a full trial can itself be cubic.

## A computable necessary covering inequality

Let \(\mathcal U=\prod_C I_C\) be any nonempty finite box of integer intervals meeting the hypotheses for every choice. For each circuit F write \(A_F\) for its original physical cycle lengths, and \(I_F=\sum_{C\subseteq F}I_C\). Let
\[
    T_F=\left\{v\in I_F:\quad
        (A_F+v-\sum_{C\subseteq F}t_C)
                   \cap\{2,4,8,16,\ldots\}\ne\varnothing\right\}.
\]
One may omit 2 for F if its new number of named pieces plus ordinary units is always at least three. Put \(N_F(v)\) equal to the coefficient of \(x^v\) in \(\prod_{C\subseteq F}(\sum_{i\in I_C}x^i)\). Then
\[
        1\ \le\ \sum_F\frac{\sum_{v\in T_F}N_F(v)}
                                 {\prod_{C\subseteq F}|I_C|}
           \ \le\ \sum_F \min\!\left(1,
                  \frac{|T_F|}{\max_{C\subseteq F}|I_C|}\right).
\]
The first bound averages the compulsory hit over independent uniform integer choices. The second fixes all but a longest interval. Both retain only the true sum of paid edges on F. The full test is that the hit conditions cover the entire box. A numerical upper bound on the average cannot be substituted for proving that every admissible vector is covered.

This is a necessary condition at an actual minimum. To use it for descent one must find an admissible uncovered vector, which is not established in general.

Run `python -B check_series_prices.py` and compare [the recorded output](check_series_prices.txt) for [finite controls](check_series_prices.py) of the interface budget and the covering formulas. This imports [the graph helpers](check_series_interfaces.py). The tests use small bare supports with extra subdivisions. They check (1), the covered vectors, the duplicate exception and the coefficient calculation, without assuming these graphs are minima.
