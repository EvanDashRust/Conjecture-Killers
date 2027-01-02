# Subpower width of an incidence graph with arbitrarily large proper minima

2 January 2027 UTC. This combines [the weighted circuit edit](shared_port_weighted.md), [a small price for retained exterior routes](shared_port_return.md), and [a cut disabling marked link passages](radial_anchor_core.md). At each step the largest remaining scale drops by a fixed power. Only a subpower price **density** and one unit difference are required at a turn. There is no individual or aggregate short-price condition on the turns.

## 1. Statement

Let X be connected, simple and dyadic-free, of order n, with ambient bisection at \(T=n^{o(1)}\) in the sense of [the projection lemma](shared_power_cut.md#1-a-projection-lemma). Let Y be an independent set of X vertices and \(U_i\) the components of \(X-Y\). Write \(Y_i\) for the actual neighbors of \(U_i\) in Y. Use the simple bipartite incidence graph F with the names i and the actual vertices Y, one edge per adjacency. Assume
\[
                            \max_i |Y_i|\le n^{o(1)}.
\]
For every two different labels \(a,b\in Y_i\) use just the prices \(A_i(a,b)\) of simple paths with nonempty open part entirely in \(U_i\). Denote their minimum and maximum by d and p, with indices implicit. Assume each such menu contains a unit pair and
\[
                           |A_i(a,b)|-1\ge p\, n^{-o(1)}.        \tag{1}
\]
Use fixed scales \(1\le m_i\le n+2\) and an absolute constant c with
\[
                    d\le c m_i,\qquad m_i\le c p               \tag{2}
\]
at **all** the different-label turns of i. Both incidences at a label may be chosen freely inside their corresponding regions. No degree bound is made on Y. Then
\[
                    \boxed{\quad 1+\operatorname{tw}(F)
                                                    \le n^{o(1)} .\quad} \tag{3}
\]

In particular the hypotheses hold under the following physical conditions. Use the [bounded private test](finite_private.md#1-local-lemma), with its original numerical comparisons on \(n\le2N\), and the inputs of [the proper count](shared_cell_count_global.md#1-strengthened-count-and-transverse-version). Suppose each region having at least two labels is 2-connected, has \(z_i=n^{o(1)}\) sites low in X, and satisfies
\[
                         |U_i|\ge C_*(1+|Y_i|+z_i)
\]
for a sufficiently large fixed constant. Require distinct feet to be available for each pair. This last requirement follows, for example, when Y consists of high sites of degree at least four and high sites are independent. Indeed a sole common foot for both would itself be high. As in [the through-core unit check](shared_cell_compact.md#2-a-unit-on-the-same-actual-pair), every open site is on a proper passage between a specified pair by 2-connectivity at distinct feet. Marking all actual labels permits the fixed private test, and the proper price count applies with all other labels omitted. This gives (1) at polynomial p. A failure of uniformity would itself imply polynomial p since the count minus one is positive. Take \(m_i=2+\operatorname{circ}(U_i)\) at the relevant regions. The diameter of \(U_i\) is at most half its circumference, by a cycle through any two sites. Disjoint approaches to a longest cycle from the two selected feet also give \(p\ge m_i/2\). Thus (2) holds even when the maxima at different turns are not comparable to one another.

The conclusion bounds the width of the **incidence graph**. It does not bound the internal widths of the different regions. Section 6 gives the separator in X.

## 2. A uniform circuit estimate in the presence of exterior edges

We use the following consequence of the weighted edit. Let G be a connected simple graph of order at most n with subpower bisection bound. Some vertices, called active, are independent in G and have the menus (1) and scales (2) at every actual turn. Require that on **each** simple cycle C all the corresponding choices lift independently to a single simple physical cycle, adding one unit for each ordinary edge of C (an edge not incident to an active site).
All such physical lifts are dyadic-free and have length at most n. Assume each C has at most \(\Lambda\) ordinary edges. If the active scales are at most M, put \(A=\max(1,M,\Lambda)\). Then
\[
                        \sum_{i\ {\rm active\ on}\ C}m_i
                                                    \le A n^{o(1)}
                                                                    \tag{4}
\]
on every simple cycle. The blanket bounds here and below can be read by contradiction on sequences, so they are uniform over all choices of the graph and its circuits meeting the same estimates.

Write \(B(C)\) for the number of ordinary edges plus the sum of the turn minima. To check \(B(C)\le A n^{o(1)}\), fix \(0<\epsilon<1/4\) and suppose \(B=B(C)\ge A n^{2\epsilon}\). Charge each ordinary edge one and each of the two edges at an active turn half its minimum d. These sum to B, each of size at most \(cA+1\), so the length of C is at least \(n^\epsilon\) eventually. Apply [the weighted shortening](shared_port_weighted.md#1-weighted-edit) at \(\delta=\epsilon/20\). In the shorter circuit every changed old turn has at least one lost edge. All new costs are nonnegative. Therefore
\[
                     B(C')\ge B(C)(1-2 n^{-\delta}).            \tag{4a}
\]

The interval argument of [the weighted proof](shared_port_weighted.md#3-a-circuit-with-large-baseline-has-a-long-interval-above-it) works directly on all active terms of C, since there are no variable connector prices. For clarity, use common density \(c'=n^{-o(1)}\le1/2\) in (1). Split maxima into bands of ratio \(1+c'/2\). The largest gap of an individual menu is at most \((1-c')p\), so each band meets the common range criterion of [finite overlap](price_overlap.md#1-equalizing-the-short-windows-of-unequal-menus). Use \(\theta=n^{-\epsilon/4}\) for trimming. Discard bands smaller than the overlap threshold \(O((c')^{-2}/\theta)\), holding these terms at their minima. This discards at most \(n^{\epsilon/4+o(1)}\) terms.
Their total minima and the ordinary costs sum to \(o(B)\). The remaining summed maxima P satisfy \(P\ge B/2\), and the full interval on C has
\[
               \min I\le B+\theta P+n^{o(1)},\qquad
               \max I\ge (1-\theta)P-n^{o(1)},\qquad
                          \max I-\min I\ge c' P/2
\]
eventually. Indeed the widths before trimming sum to at least \(c'P\) and the total rounding loss is at most two per band. Dyadic exclusion implies \(P=O(B)\). Thus this interval begins at most \(B n^{-\epsilon/4+o(1)}\) above B and reaches at least \(B+B n^{-o(1)}\).

Repeat the strict shortening at this baseline threshold. If initially \(B(C)>A n^{3\epsilon}\), take a power of two in \([2A n^{2\epsilon},4A n^{2\epsilon})\). At the first crossing below \(1-n^{-2\delta}\) times that power the new baseline is still at least \(1-O(n^{-\delta})\) times the power, by (4a). The corresponding interval contains the power, impossible. Such a crossing must occur since a strictly shorter cycle is always available above threshold. This proves \(B(C)\le A n^{o(1)}\).

Finally repeat the overlap test on any cycle, now at trimming \(\theta=c'/10\). Set aside at most \(n^{o(1)}\) terms. The retained bands have nonempty intervals by their widths and threshold, increasing the latter if necessary. The comparison of upper endpoint to twice lower gives \(\sum_{\rm retained}p_i=O(B(C)+n^{o(1)})\). Each omitted scale \(m_i\) itself costs at most M. Thus (2) gives (4).

## 3. A block that persists after small deletions

Suppose (3) fails along a sequence. By [the width selection](expander_width_carrier.md#1-a-width-lower-test-always-gives-terminals) on F there is a set of h terminals for some \(h\ge n^\epsilon\), with fixed \(\epsilon>0\).
After deletion of at most \(h/10\) vertices a component contains at least h minus the deletion count in terminals. A terminal at this point is a **vertex of F**, possibly a region name. It is not necessarily a label of X.

For every list D of \(t=o(h)\) deleted vertices in F use the terminal majority and its [two rounds of suppression](expander_terminal_majority.md#2-geometry-with-terminal-weights). Write \(B(D)\) for the central 2-connected block before the second round, \(T_D\) for the resulting simple 3-connected skeleton. We record the details needed here.

* In the majority remove maximal sets with at most half the original h terminals and at most one exterior vertex. Each has at most \(t+1\) terminals by retention. Unions at intersections, adjacency or identical boundaries again qualify, by submodularity at a nonempty intersection and by the small total mass. The removed sets are thus disjoint, nonadjacent and grouped at their single attachment. The remaining vertices are precisely those still reaching the majority after any one additional loss other than themselves. Any vertex cut off at that loss would lie in a removed set. The remaining induced graph \(B(D)\) is 2-connected, since paths between two surviving sites after such a loss cannot go through a one-joint region. It has more than three vertices since each retained site receives at most \(t+2\) terminals including itself when the removed groups are assigned to their joints.
* In this block with the assigned terminal weights do the same at two exterior sites. Every low-mass set behind two vertices has at most \(t+2\) terminal mass by restoring its attached groups. The maximal sets are disjoint and nonadjacent with distinct boundary pairs, as in [the simple skeleton proof](width_cycle.md#2-a-genuine-simple-skeleton). They represent links, with any corresponding direct edges included, and the remaining block sites are anchors. There are more than three anchors since the mass per anchor and per link opening is \(O(t+1)=o(h)\). A separator of at most two anchors in \(T_D\) would give a remaining component of at most half mass, even after including all its incident openings. That enlarged set still contains an anchor, contradicting maximality. This proves 3-connectivity.
* These blocks are nested under further \(o(h)\) deletions. Earlier majorities contain later ones, and a later central site still reaches its later majority after one loss, hence also the earlier majority. Later anchors are earlier anchors. Indeed surviving anchors reach the majority after any two losses avoiding them, by mixed edge and vertex connectivity in the skeleton. The resulting component of anchors must be the majority, since any other component lies in an old opening or one-joint group. An earlier removed site would fail this test by removing its one or two contacts. These comparisons use the real retained terminals in F only.
* \(1+\operatorname{tw}(B(D))\gtrsim h\). Use a centroid bag with the terminal weights assigned to block sites. Deleting fewer than \(h/20\) sites in that bag would leave a majority of more than half the original terminals. Each remaining component projects to one branch of the decomposition, unless confined to one removed group of at most \(t+1\) terminals. This contradicts balance. In particular \(B(D)\) has a simple cycle of length \(\gtrsim h\), by the depth-first decomposition charging the span of each nontree edge to its fundamental cycle.

## 4. The charge in a surviving block

Now let \(D\subseteq Y\) consist only of actual labels. Suppose every region name i in \(B=B(D)\) has \(m_i\le M\). In the **original X** contract just the \(U_i\) named in B to single vertices and take the underlying simple graph \(F_*\). Leave every other actual site of X uncontracted. It has bisection at \(O(T)\) by [the connected projection](shared_power_cut.md#1-a-projection-lemma). The induced graph on the sites of B is exactly B by the incidence convention.

Every component off B and D in \(F_*\) has at most one neighbor in B. Indeed under the further projection to F its image is connected, misses D and B, and has the same indicated neighbors in B. Two different neighbors would yield a path in \(F-D\) enlarging the 2-connected block B, impossible. Apply [the exterior support lemma](shared_port_return.md#1-statement) in \(F_*\) to B and D.
Its result G contains B and has subpower bisection. Take **all** the region names of B as active sites, even on a circuit leaving B. Every edge of G away from the active names is a real edge in X, and every edge within B is incident to an active name. Thus (1) of the exterior support lemma bounds the number of ordinary edges of any G circuit by
\[
                         \Lambda=(1+t)^2 n^{o(1)} .
\]
A circuit at an active vertex enters and leaves through **two different actual label sites**. This remains true when the sites lie outside B. Choose an arbitrary proper passage there, using the complete original menu in X. These choices are independent on this circuit, since the private interiors are disjoint and unavailable elsewhere in \(F_*\). Thus the required lifting hypothesis of §2 holds. In particular one may not drop the test of pairs outside the surviving block from the hypotheses of §1.

It follows from (4) that every simple circuit C in B satisfies
\[
                       \sum_{i\in C}m_i
                       \le \big(M+(1+t)^2\big)n^{o(1)} .        \tag{5}
\]
The sum is over its region names. The bisection allowance in this proof is recalculated from X, without iterating a metric error after each earlier deletion.

## 5. Disabling all the most expensive names

Suppose that every simple circuit in B visits at most k specified region names, here called marked. There is a further deletion of \(O((k+1)^4)\) vertices of F which leaves the new central block with **no** marked names, whenever all these deletion budgets are \(o(h)\).

To verify the assertion, mark a skeleton link of \(T_D\) if its open part in B contains a marked name. Mark also every skeleton edge incident with a marked anchor. On a skeleton cycle, through each link of the first kind one can choose a passage visiting a marked site. Indeed every site of the opening belongs to some through passage, by 2-connectivity of B and its two contacts. This follows also by connecting the site to the two contacts disjointly until first hits. The passages can be lifted simultaneously. Thus the number of marked skeleton edges on a cycle is at most \(2k\), using at most two for each marked anchor. Every simple path in the skeleton uses at most \(5k\) marked edges by [Locke's covering theorem](https://www.sciencedirect.com/science/article/pii/0095895682900363), since ten cycles cover each path edge at least four times.

In B designate all incidences of each marked link at one chosen pole, including the possible direct edge. A simple path in B meets at most \(5k+4\) designated edges. Between successive anchors it takes a whole link and the projected path is simple. Its two partial ends can each use at most two incidences at one pole. With no anchor there is no designated edge. Apply [the rooted marked-edge lemma](radial_anchor_core.md#1-a-graph-lemma) in B with the subsequent central blocks, using their nesting from §3. It gives the stated cost in vertices, with no designated edge remaining in the new central block.

This also excludes marked names. Any remaining site in the new block lies on a path between two of its new anchors, by 2-connectivity. These anchors were both old anchors. A marked old anchor on that path forces use of a full incident marked link. A marked site in an old opening forces use of the whole corresponding marked link. Either would use one designated edge in the new block, a contradiction.

### Iteration

Choose \(0<\gamma<\epsilon/20\) and take \(M_j=(n+2)n^{-j\gamma}\). Start with \(D=\varnothing\), \(j=0\). While \(M_j>n^{10\gamma}\) keep D a set of labels of order at most \(n^{4\gamma+o(1)}\). Let every region name in the current block have scale at most \(M_j\), as holds initially. By (5) every circuit there visits at most \(n^{\gamma+o(1)}\) names with \(m_i>M_{j+1}\). The exterior term is absorbed since \((1+|D|)^2\le n^{8\gamma+o(1)}\).

Use the preceding deletion with exactly those names marked. For every deleted vertex that is a region name, delete **all its incident labels in F** instead, retaining each originally deleted label as a deletion. This costs at most \(n^{4\gamma+o(1)}\) labels by the subpower bound on \(|Y_i|\). In this change of deletion the replaced region names become isolated, hence cannot affect the majority or its central block. Formally add both lists of deletions first to obtain a subblock by nesting, and then restore the isolated names. Thus all scales at the next step are at most \(M_{j+1}\).

There are only \(O_\gamma(1)\) steps, so the size bound on D holds cumulatively and all intermediate lists cost \(o(h)\). At termination (5) bounds every circuit in the current block by \(n^{10\gamma+o(1)}\) in length, since every other vertex is a region name and every scale is at least one. This contradicts the lower bound \(\gtrsim h\) in §3. This proves (3). The procedure does not claim a bound uniform in an unbounded number of scale changes with n.

## 6. Transfer to actual sites

Use a tree decomposition of F with bags of subpower size. Replace every site name in Y by that site and every region name i by its entire label set \(Y_i\). Attach at its name bag an optimal decomposition of \(X[U_i]\), adjoining \(Y_i\) to all of those bags. These are valid bags of X, since every incidence is now present, and the occurrence sets at a label are connected along all its old neighboring region names. Consequently
\[
  1+\operatorname{tw}(X)\le
       \max\{ n^{o(1)},\ \max_i(1+\operatorname{tw}(X[U_i])+|Y_i|)\}.
\]
For arbitrary nonnegative vertex weights on X, assign each open region's mass once to its name and every label's mass once to its own name in F. At a centroid bag of that decomposition delete the real labels in its expanded bag. Every surviving component has at most half the weight, except possibly one contained in a single \(U_i\), as in [the shared-label separator](shared_cell_portals.md#4-a-physical-separator). This uses \(n^{o(1)}\) sites independently of the total number of overlapping occurrences or the incidence degrees.

The hypotheses on all relevant physical turns and on the number of different labels at a region are substantive. A large closed block need not stay 2-connected on removing the shared labels. This proof does not supply such a partition of an arbitrary minimum.

[Finite checks](shared_port_recursion_check.py) and [receipt](shared_port_recursion_check.txt) test the layered prices, the inherited block and the accounting at full and partial link passages. The general argument also uses the [exterior checks](shared_port_return_check.txt) and [weighted edit checks](shared_port_weighted_check.txt).
