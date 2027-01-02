# A separator charging only one site for a repeated port

2 January 2027 UTC. A weighted version of [the contraction separator](cell_separator.md) that handles very different cell sizes. The search order matters. A cell whose two incidences in a traversal are at the same physical site may have many other boundary sites. There is a depth-first order in which those other sites need not be carried down the branch.

## 1. A finite graph fact

Take a graph on disjoint cells \(K_i\), with any internal graphs, and all edges between the cells. Name \(B_i\) the actual vertices of \(K_i\) incident to intercell edges, or any chosen superset within \(K_i\). Write \(b_i=|B_i|\), \(R=\max(1,\max b_i)\). Compress each cell to one name in a multigraph Q, keeping different edges as different edges with both actual incidences recorded. Omit loops within a cell. On a simple circuit C, including two parallel edges, charge
\[
       c_i(C)=\begin{cases}
           b_i &\text{if the two incident sites in }K_i
                                             \text{ are distinct},\\
           1 &\text{if they coincide}.
                 \end{cases}
        \qquad T=\max_C\sum_{i\in C}c_i(C) .
\]
Take \(T=0\) with no circuit. For the union graph F one has
\[
    \boxed{\quad 1+\operatorname{tw}(F)\le
        \max\{2R+T,\ \max_i (1+\operatorname{tw}(K_i)+b_i)\} .\quad} \tag{1}
\]
For arbitrary nonnegative vertex weights a set of at most \(2R+T\) **physical vertices** leaves every component carrying at most half the total weight, except possibly components contained in one cell. In a parent graph containing F as the graph induced on its sites one may add the distinct outside neighbors of F to that separator. No degree or connectivity assumption enters these statements.

Run depth-first search in the undirected Q, one tree per connected component. At a nonroot name v, let x be the actual inside site of v on its discovery edge. Scan **every edge at v not incident with x before every remaining edge incident with x**. Ignore the parent occurrence itself. All parallel edges are retained.

In the bag at a name v put \(B_v\). For every strict ancestor u put in just the sites of \(B_u\) that have some intercell edge reaching a name in the subtree of v, including v. This covers each intercell edge since edges join comparable names. Each site's bags are connected, being its own bag and paths from that bag to the bags of its descendant neighbors. Attach at the name bag a decomposition of each internal graph, adding its \(B_i\) to every internal bag. This deals with edges in the cells and with any sites that are not ports.

For the bound take the highest contributing ancestor u of v, if any. Without any strict intermediate name the cost is already at most \(2R\). Otherwise choose an edge from u to the subtree of v. This is a nontree edge. Together with the tree path it gives one simple circuit. Every strict intermediate w between u and v has the same two tree incidences on this circuit as on that chain. If they use different sites, charge its entire \(b_w\). If they use the same x, then w reached its indicated child only **after scanning all edges at other sites**. An earlier such edge into that child's subtree would already have discovered its destination, preventing the destination from becoming a descendant of that child. Thus the contribution of w to the bag at v is at most the single site x. The two names u,v cost at most \(2R\). This proves (1). It is unnecessary for the several possible back edges of one ancestor to be usable on one chosen circuit.

Put the entire weight of each cell at its own name bag. Join the root bags arbitrarily in a tree if necessary. At a weighted centroid name bag remove its actual sites. A surviving component not confined to that cell projects to just one branch with respect to the name weights. Indeed the centroid cell itself now has no intercell edges. For any other cell, all its surviving port occurrences lie in the branch of its name bag by connectedness of those occurrences. Every intercell edge between surviving sites has a common bag, as required. This proves the separator claim.

For comparison, in a chain of k names joined through one identical port at each and closed cyclically, each name may have \(b\gg1\) genuine other ports to pendant leaves. All circuits here have total cost k. Replacing every visited name by all ports can cost \(kb\) on the chain. The order rule is also needed locally. If edges at the repeated port were scanned first, each ancestor could have earlier unexplored edges at its other ports to descendants. The [finite tests](port_depth_check.py) include this failure.

## 2. A circuit estimate across all price scales

Use an edge-minimized 2-connected physical minimum X, ordinary or one-defect, of order n. It suffices here to assume that high sites are independent, X has a binary generating set through cost s, and X obeys the local dyadic-free and strict order comparisons used below. In a growing minimum \(s=n^{o(1)}\) by [the rank test](restart_power.md#3-a-hierarchy-of-rank-bounds-with-a-direct-start) on its inputs, for instance by diagonalizing fixed exponents. For G with original low count at most one the strict numerical guard is still below N. Work with **vertex-disjoint induced 2-connected** cells \(K_i\) of orders strictly below N. Use all sites missing X incidences as \(B_i\), allowing more, and count the actual internal lows \(z_i\).

On any one simple circuit of Q, prescribe the two actual ports in each cell. The menu of a coincident visit is \(\{0\}\). At distinct ports use the list of all lengths of simple paths in that cell between the prescribed sites, with minimum \(d_i\) and maximum \(p_i\). The following are uniform constants, for a sufficiently large fixed \(C_*\) and some fixed \(\delta,c>0\). When
\[
                           p_i\ge C_*(1+z_i),                    \tag{2}
\]
one has
\[
       p_i-2d_i\ge\delta p_i,\qquad
           |\mathcal L_i|-1\ge c p_i,\qquad
                            1\in\mathcal L_i-\mathcal L_i .     \tag{3}
\]
Use the [uniform damaged slope](shared_margin_damage.md#1-statement) with at most \(3z_i\) deficit, [linear terminal cardinality](../../astra63/linear_terminal_unbounded.md#1-statement) and [the fixed unit test](shared_label_connectivity.md#1-the-statement). For the last test the whole 2-connected cell is in the through core. The fixed threshold also absorbs order divided by N. The only order comparison for the cell is its own strict order. At every visit, including when (2) fails,
\[
                              d_i\le s b_i                       \tag{4}
\]
by [the interior distance computation](cell_turns.md#1-the-interior-distance-at-actual-ports), using the rest of this circuit as a real exterior path. For coincidences use \(d_i=p_i=0\).

Call a visit paid when it has distinct sites and satisfies (2) **and** \(b_i\le C_1 p_i\), with any fixed \(C_1\ge1\). Let \(\mathcal E(C)\) be the other visits with distinct sites. Write
\[
                   D(C)=\sum_{i\in\mathcal E(C)} b_i .
\]
Then for a fixed constant \(C_2\),
\[
                  \boxed{\displaystyle
           \sum_{i\in C}c_i(C)\le C_2\big(sR\ln(2n)+sD(C)\big).} \tag{5}
\]
In particular a very large cell used at the same site at entry and exit does **not** enter the last sum.

To prove this, a menu with (3) has largest successive gap at most \((1-c)p_i\). Indeed in its span at least \(|\mathcal L_i|-2\) other unit steps are already used by the other gaps. Group paid visits in half-open bands of ratio \(1+c/2\), starting from one. In each band the largest gap is at most the smallest maximum. Use [the finite overlap result](price_overlap.md#1-equalizing-the-short-windows-of-unequal-menus) independently in each band, at \(0<\xi<\delta/6\). Set aside bands of fewer than its fixed threshold of visits. This sets aside \(O(\ln(2n))\) visits and every other band supplies all integer prices between \(\sum d_i+\xi\sum p_i\) and \((1-\xi)\sum p_i\) in the band. Increasing the fixed threshold ensures the intervals are nonempty even after rounding. No power gap or proportional mesh theorem is needed in this argument.

Add those intervals and use every other visit at its minimum. Denote the sum of the retained maxima by P and the circuit edge count by l. Its lifts are genuine simple cycles because all open choices are disjoint, use the same two actual edge incidences, and no name is revisited. For a parallel pair of edges, both visits cannot use the same sites by physical simplicity. Dyadic exclusion on the resulting integer interval gives
\[
       (\delta-3\xi)P \ \le\ l+O(sR\ln(2n))+sD(C).
\]
Indeed if the upper endpoint were at least twice the lower one a power would occur. Formula (3) supplies the left side, (4) pays all minima off the retained lists and the number of bands pays the rounding. For no retained band the bound holds with \(P=0\).

Coincident visits cannot be consecutive. Their repeated site has two internal and two exterior incidences, and high sites are independent. Thus
\[
       l\le 2\big(P/C_*+O(\ln(2n))+D(C)\big).
\]
Choose \(C_*\) large after \(\delta,c,\xi\), increasing the threshold without changing those constants. Absorb the P term. Each retained port bill is at most \(C_1p_i\), the set-aside bills total \(O(R\ln(2n))\), and the coincidences cost at most l. This proves (5).

## 3. Consequences for the lower selection

Suppose that each cell has
\[
               b_i+z_i+1\le C_3(1+\alpha(K_i)|K_i|)              \tag{6}
\]
for fixed \(C_3\). This is the scale in [the nested selection](nested_lower.md#1-physical-statement-and-the-returned-alternative), whenever one has obtained disjoint closed cells. There is no assumption about a common power for these quantities. In every 2-connected cell of circumference \(p_i^*\), any turn with distinct ports has \(p_i\ge p_i^*/2\), by two disjoint approaches to a longest cycle. The bag size \(w_i\) is \(\gtrsim1+\alpha(K_i)|K_i|\) by the ordinary unit-weight centroid argument. Also \(p_i^*\ge w_i-1\) by a depth-first decomposition, using the fundamental cycles of nontree edges to bound ancestor spans. Thus \(b_i\le C_1p_i\) at all true turns for a large fixed \(C_1\).

In particular every exceptional cell, meaning a cell able to contribute to \(D(C)\) on some circuit, must satisfy
\[
                p_i^*<2C_*(1+z_i)\le C_4 w_i .                  \tag{7}
\]
By [the combined width and circumference test](width_wave.md#1-the-comparison-to-be-proved), **uniformly on the exceptional cells**, \(p_i^*,w_i,b_i,z_i\le n^{o(1)}\). This step uses the additional inputs of that theorem. In the notation of (5), if every cell has either \(b_i+z_i\ge n^{\epsilon_0}\) or circumference at least \(2C_*(1+z_i)\), for fixed \(\epsilon_0>0\), then \(D(C)=0\) at large n. The same holds if the family has a common fixed polynomial upper bound on order in terms of \(1+b_i+z_i\) and every cell has polynomial order in n. There is no common lower exponent needed for the price in the second, direct circumference test.

More generally write \(d_*=\max_C D(C)\), zero in a forest. Let a parent H contain the cells, S the **different** neighbors of their union outside it in H. Suppose H is induced, of order m, with at least \(3m/4\) sites in the cells, each of order at most \(m/2\). Then
\[
             \boxed{\quad \alpha(H)m/8
                         \ \le\ |S|+C_5 s\big(R\ln(2n)+d_*\big).\quad} \tag{8}
\]
This is (1), (5) and the [component union test](cell_separator.md#2-width-actual-separation-and-a-lower-bill). Delete S and the centroid port sites. All components have order at most \(m/2\). If fewer than \(m/4\) sites were used, take a component or union of them of order in \([m/4,m/2]\). Its entire boundary is in the deleted set. Otherwise use \(\alpha(H)\le 2\). In (8) the price of the whole name decomposition at \(d_*=0\) is \(R n^{o(1)}\), even when an arbitrarily large port list is used only at one site and other cells have much smaller order.

For instance if \(H\) has \(\alpha(H)m\ge n^\epsilon R\), fixed \(\epsilon>0\), and \(|S|\le\alpha(H)m/16\), (8) forces one simple circuit with
\[
               d_*\ \gtrsim\ \alpha(H)m/s .
\]
Under (6)–(7) it visits at least \(\alpha(H)m\, n^{-o(1)}\) **different** exceptional cells. All those visits are at distinct entry and exit sites in their respective cells. At any polynomial lower order \(v_i\ge n^\mu\) the exceptional cells must thus simultaneously have order larger than every fixed power of \(1+b_i+z_i+p_i^*\), as well as the small ratio (7). This identifies a specific obstruction in a multiscale family. The nested selection need not itself provide disjoint closed cells, a polynomial separation between the parent expansion bill and R, or the small exterior S assumed in this example. None of these missing conditions is taken for granted.

[Finite checks](port_depth_check.py) and [receipt](port_depth_check.txt) test port occurrences and separator costs including repeated ports, edge multiplicities and the band rule.
