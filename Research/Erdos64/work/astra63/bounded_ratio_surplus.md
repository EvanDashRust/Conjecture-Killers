# A proportional signed interval at bounded physical ratio

29 December 2026 UTC. Written argument using [uncapped logical detour](uncapped_logical.md), [linear width](toll_routing.md#consequence-for-price-width) and [stationary binary depth](stationary_depth.md), with their earlier inputs including the computer-assisted margins. The new comparison is at the actual [one-defect minimum N](terminal_comparison.md), allowing infinity. No raw interval predicate is assumed on any descendant or any fresh smaller body.

**Theorem.** There is an absolute \(c>0\) such that for every fixed finite R and every ordinary body Y of order below N with terminal minimum d and maximum p satisfying \(p\le R d\) and p sufficiently large in terms of R, its set of actual terminal lengths contains a full integer interval \([l,u]\) with
\[
                                 u-2l\ge c d.                   \tag{1}
\]
An ordinary body is finite, simple, 2-connected and dyadic-free, with two bivalent terminals and all other vertices of degree at least three.

In particular, in **any** growing-price sequence of ordinary bodies failing the raw test for \([l,2l+3]\), \(d/p\to0\). This is a statement about all such sequences. It neither rules out a bounded-price failure nor establishes that a single finite one-defect obstruction is impossible.

## 1. Getting past the two large alternatives

We first prove a route selection lemma with parameters \(R_0\ge1\) and \(0<\epsilon<\min(1/4,1/(4R_0))\) fixed. For a starting ordinary body of price b with minimum at least \(b/R_0\), set \(J=(1-\epsilon)b\). This threshold is **fixed throughout this stage**. We may choose an actual terminal route described as the independent sum of

* raw ordinary occurrences of maxima at most J,
* physical turns on nonsingleton cut shores with at most one spare bivalent, each of maximum at most \(\epsilon b\),
* unit edges, at most the number of listed raw ordinary occurrences plus \(o(b)\).

There are only \(o(b)\) cut-shore turns. Their count and the last error are uniform as \(b\to\infty\) for the fixed parameters. The sum of all maxima including unit prices is at most b.

Use the [actual openings](general_pole_geometry.md#physical-bodies-and-decomposition), including parallel nodes. Call an immediate raw child large when its own maximum exceeds J. Two large children cannot be in a common slot, or even jointly traversable on any terminal route, since \(2J>b\). Each child occurs on an actual route, and maxima decrease on descent.

If there are two large children, they are in the two alternatives at a parallel node, or in the two crossing slots of a three-edge cut with the marker at a rigid node. In the latter case use the [three-edge criterion](general_pole_geometry.md#a-maximizing-descent). There is no third large child, since distinct three-edge cuts cannot share two edges by 3-edge-connectivity. Each terminal path uses exactly one of the crossing slots, by parity and simplicity after opening the marker. The two sides are singletons or genuine 2-connected cut shores at the three indicated contacts, with full degrees away from them. Expansions retain those properties. For each crossing choice the approach from the original terminal to the crossing contact in each nonsingleton shore has a [unit change](spare_unit.md). All other raw bodies on the chosen crossing also have a unit change.

Thus this is exactly a split of [the stationary depth theorem](stationary_depth.md). A move is the independent sum of the other bodies on that slot, all its unit joins, and the two required shore turns. For parallel nodes there are just the remaining children and the actual joins. A move is positive. In the rigid case at least one shore is nonsingleton, as otherwise the simple skeleton would have two vertices. In the parallel case there are two unit leads. The only case without a unit change on at least one move is the plain parallel split, both moves of length two.

To close the two large children use both slots and in each nonsingleton shore a shortest path **between the two crossing contacts**. Its length is at most the sum of the lengths of the two approaches via that shore's original terminal. Fix the other children at minima and count the actual unit joins. This gives the required fixed closing price at most the sum of the two move maxima. The positions of any identifications are unchanged. On this circuit we use one turn in each shore, so no simultaneous disjointness of the two possible approaches inside a shore is needed. At a parallel node take both alternative series and the same fixed choices. Every pair of prices in the large children is thereby tested on a genuine simple cycle.

Follow both large children wherever such a split exists. All nodes reached in this way have terminal minimum at least \(b/R_0-\epsilon b\). Indeed the sum of all move maxima along a descent to a node, plus that node's maximum, is at most b. The node still has maximum above J. Lift its shortest passage to the root. These same inequalities show that the sum of all movement maxima on a descent is at most \(\epsilon b\).

There is a node with fewer than two large children at depth \(o(b)\). Otherwise we would get full binary trees to depths proportional to b at this fixed lower ratio, which [the stationary argument](stationary_depth.md) excludes. Choose the descent to such a node. Keep **all** the noncontinuing raw terms and the nonsingleton shore turns on its moves. Each is bounded by \(\epsilon b\). The number of unit costs on each move is at most the number of its other raw bodies plus two.

At the stopping node, choose a branch avoiding the possible large child in the parallel case. At a rigid node delete the whole slot of the possible large child and take a shortest **logical** terminal route. The skeleton remains connected by 3-edge-connectivity since just the marker and at most one other edge are absent. It has at most four damaged sites. Its maximum physical terminal price is at most b, so by [uncapped logical detour](uncapped_logical.md) this shortest route has \(o(b)\) steps. Indeed otherwise the physical-to-logical ratio would be bounded at growing logical distance. Expand its slots into the raw list with the actual joins. Each slot pays at most one more unit than its number of children. This proves the selection lemma, including the case where the first node is already a stopping node. No term from an unchosen alternative enters.

## 2. An arbitrarily small fixed fraction

Fix \(R_0\ge R\) and any constant \(\tau>0\) less than \(1/4\). Take the preceding \(\epsilon\) also smaller than \(\tau\). Use the lemma recursively at each selected ordinary term of maximum above \(\tau p\), unless its own maximum exceeds \(R_0\) times its minimum, in which case keep its minimum as a fixed cost. The starting body has price p. Every recursive call decreases the maximum by a factor at most \(1-\epsilon\). Only a bounded number of calls is made, depending on \(R_0,\tau,\epsilon\): the depth is bounded and at each depth the sum of maxima is at most p. Every call has price above \(\tau p\), tending uniformly to infinity. Its \(o(b)\) bill is thus harmless. All recorded shore turns already have maxima below \(\tau p\).

The remaining raw terms have maxima at most \(\tau p\). The number of unit costs is at most the number of all final ordinary terms, including the ratio stops, plus \(o(p)\), since only boundedly many substituents were expanded again. The number of nonsingleton shore terms is \(o(p)\). These choices are simultaneous. Each recursive call substitutes through its own two terminals while preserving the other parts of its current route.

## 3. Absorbing every remaining jump

Write \(a_i,b_i\) for the actual minimum and maximum of each final term. Decrease a fixed absolute \(0<\gamma\le1\) so that
\[
 \begin{array}{ll}
 b_i-2a_i\ge1+\gamma b_i &\text{on raw ordinary terms},\\
 b_i-2a_i\ge\gamma b_i-C &\text{on cut-shore terms}.
 \end{array}                                                    \tag{2}
\]
The first is the [charged margin](general_pole_geometry.md#physical-bodies-and-decomposition), and the second follows from [the damaged margin](damaged_margin.md) with at most one spare. These constants are independent of the permitted ratio.

Fix to their minima **all** terms with \(b_i>R_0a_i\), including the previous stops. Their cost plus one unit for each such ordinary term is at most \(2p/R_0\), using \(a_i\ge1\). Denote the sum of maxima on all remaining terms by B. There are at most B such terms. The whole length obtained at minima bounds d from above, hence
\[
                         d\le 2B+2p/R_0+o(p).
\]
Choose \(R_0\ge 100R/\gamma\), so \(B\ge d/3\) eventually.

By [linear width at this fixed ratio](toll_routing.md#consequence-for-price-width) and its one-initial-owner extension, each remaining term has an actual interval of width at least \(\kappa b_i\), for some \(\kappa>0\) depending on \(R_0\). This includes every bounded price by the unit pair, after decreasing \(\kappa\). Put \(\theta=\gamma/32\). In Section 2 take
\[
                          0<\tau<\min(1,\kappa)\theta/(4R).
\]
These choices are made before taking the sequence. Reserve terms until their total maximum reaches \(\theta B\), so their actual total maximum U is at most \(\theta B+\tau p\le2\theta B\). Use their indicated intervals. Their sum has width at least \(\kappa\theta B>\tau p\).

On every other remaining term use both extrema. Each new pair of translates overlaps, since its separation is at most \(\tau p\). Thus we have a true integer interval, with each nonreserved active term contributing **its whole** \(b_i-2a_i\) to the interval excess. The reserved ones contribute at least \(-U\). Their ordinary unit bills cost at most another U. Use (2) to pay one unit per other active ordinary term and absorb the \(O(1)\) error per shore. All fixed and unallocated unit costs described above are now charged. The resulting interval satisfies
\[
       u-2l\ \ge\ \gamma(B-U)-2U-2p/R_0-o(p)
              \ \ge\ \gamma d/8
\]
eventually. In the last inequality use \(B\ge d/3,\ U\le\gamma B/16,\ p\le Rd\), where R is fixed. This proves (1) with \(c=\gamma/8\).

## A form for arbitrary ratios

For any fixed tolerance \(\eta>0\) there is a finite \(C_\eta\) such that the best genuine excess s of any ordinary body below N obeys
\[
                         s\ge c d-\eta p-C_\eta .               \tag{3}
\]
Use the singleton d when \((1+c)d\le\eta p\), and otherwise (1) with \(R=(1+c)/\eta\), paying for bounded p in the constant. Thus the negative part of the best through excess is \(o(p)\) uniformly at large prices. This last statement does **not** pay for a single omitted slot of price arbitrarily larger than the entire remaining bill. Nor does (3) give an effective value for the bounded exceptional range.

The proof requires the physical one-defect license, the independent slot decomposition, the cited large-scale geometry and the earlier finite comparisons. It is a written proof and has not been verified in Lean.

Two separate readers checked the route and stationary steps, including the nodewise gauge requirement, the half-size choice for large turns and the use of one-sided exponent bounds. [Finite controls](check_bounded_ratio_surplus.py) exercise explicit path orders, zero-cost ties, offset signs and the reservation inequality. [Receipt](check_bounded_ratio_surplus.txt). These checks do not establish the compactness or moving-split inputs.
