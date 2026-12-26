# Finite descent by cycle rank and the exact obstruction to splitting a hub

This reduction works at one finite counterexample of arbitrary order. It does not use the growing embedded assumptions or an unevaluated asymptotic bound. It is a change of minimizing measure. No claim is made that the minimizer has minimum **order** in the same class.

## The measure

For \(k=1,2\) consider connected nonempty simple dyadic-free graphs with every degree at least two and at most k bivalents. Minimize
\[
                           r=|E|-|V|+1,
\]
then minimize order. Write \(R_k\) for the first minimum, with infinity if the class is empty. By [the one-defect construction](terminal_comparison.md#exact-reduction), the unrestricted conjecture is equivalent to \(R_1=\infty\). A counterexample implies \(R_2<R_1<\infty\): at a genuine bivalent delete that site and take a component, and if there is none delete an edge on a cycle. The first alternative leaves at most two bivalents and decreases the connected rank by one if the graph stays connected. Connectivity here follows from the cutvertex proof just below.

Rank is well founded. Degree summation gives
\[
                  |V|+\sum_{\deg v\ge4}(\deg v-3)=2r-2+b
\]
with b the number of bivalents. A useful consequence is that any connected dyadic-free comparison in the class of rank strictly below r is forbidden **even with more vertices**. The order tie-break still permits contractions that preserve rank and strictly reduce order.

The minimizer has no cutvertex. Keep a component away from the bivalent vertices at a cutvertex and restore the cutvertex, pruning it if a leaf. For \(k=1\) there is always such a component. For \(k=2\) keep instead a component with at most one bivalent. The only extra deficiency is the restored cutvertex or the one neighbor affected by pruning it. If that neighbor was itself bivalent, continue pruning leaves. To verify nonemptiness, any side restored at the cutvertex must contain a cycle: a tree with at least one edge has two leaves and at most one could be the joint. The ranks of the restored sides add to the original rank, and pruning a leaf preserves rank. A retained side would therefore have strictly smaller rank. This proves the assertion for both k. In particular there are no bridges.

For \(k=2\) there are exactly two bivalents by the same deletion as above. In either class no two high sites are adjacent, by edge deletion. In the one-defect class without a bivalent every vertex must be cubic for the same reason. The rank convention supplies no automatic right to use the order tests at N or M on arbitrary other graphs.

## An exact test at a vertex

Take a vertex y of degree \(d\ge6\). A port means one of its d incident edges. For any division into two classes S and its complement, each of size at least three, replace y by \(y_0,y_1\), taking the S edges to the first and all others to the second. Add **no** edge between them. Every other degree is unchanged and both new degrees are at least three. The graph is simple because every neighbor was distinct. Removal of y left a connected graph, so the result is connected. Its order has increased by one, the edge count is the same, and its rank has decreased by one.

There is a dyadic in the split graph **if and only if** in the original graph there is a pair of simple cycles through y, meeting only at y, such that

* their lengths sum to a dyadic, and
* each cycle uses one port on either side of the division.

Indeed a dyadic using at most one new site would give the same simple dyadic before the split. Otherwise the two arcs between the new sites are internally disjoint. Closing each at y yields exactly the stated cycles. Each arc has length at least three because the clones are nonadjacent and have disjoint neighborhoods. Conversely the two cycles open into two internally disjoint paths between the clones, giving a simple cycle of exactly the sum of their lengths. In particular an arbitrary detachment is **not** a valid descent just because no single original cycle has a power length.

Thus *every* division of the indicated sizes at the rank minimizer has such a pair. This statement can also be used before a minimum is chosen: a division avoiding all such pairs gives a strictly smaller rank witness in the same class. If starting with a connected witness having a cutvertex, use the cut reduction first.

## Two simultaneous large systems of turns

There is a common coloring of all possible cycle lengths which separates the two members of every witnessing pair. Write \(l=2^\nu b\) with b odd. Color by \(b\bmod4\), which is 1 or 3. In a witnessing pair the valuations must be equal, since with unequal valuations the sum has odd part larger than one. Neither odd part is one by dyadic exclusion. Their sum is thus a power divisible by four, so they have opposite colors. One may interchange the two colors **independently at every valuation** without losing this property.

For each such choice of interchanges, form two simple graphs on the ports. For each witnessing pair (whether or not already needed for a particular division) put the two ports of each cycle together as an edge in its color. For every balanced division in the sense above, both graphs cross the division, and the two crossing edges can be required to be disjoint and realized by cycles of the **same valuation**, disjoint off y.

If \(d\ge7\), each color graph has a connected component on at least \(d-2\) ports. Otherwise, if a component has size between three and \(d-3\), use it as S. If every component has size at most two, take their union until its size first reaches three. It has size at most four and again supplies S. Both contradict crossing. At \(d=6\) the only extra component profile is \(2+2+2\). This proves a finite split criterion: if even one choice of the independent interchanges violates this component condition, a rank-reducing division is available. It suffices to build the color graphs using all possible participating turns, with no assumption about simultaneous compatibility among distinct pairs.

For a second graph on the same d ports, join a port of one cycle to a port of the other whenever the pair witnesses some division. This graph has independence number at most two. Any three ports as S would otherwise have no disjoint crossing pair. Consequently at least
\[
                           \binom d2-\lfloor d^2/4\rfloor
\]
port pairs occur this way, by the triangle-free edge bound on the complement. To see that bound, in a triangle-free graph with e edges the sums of endpoint degrees on an edge are at most d, so the sum of squared degrees is at most de and at least \(4e^2/d\). Each witnessing pair accounts for at most four such port pairs. This lower bound counts different incidences; distinct witnesses need not have private supports across the count.

## Contracting a set of spokes at the same minimum

The order tie-break makes a second test available without leaving this framework. Let P be any nonempty collection of neighbors of y with the edges to y lying on no triangle. Contract y and **all** these neighbors into a single site. There are no edges within P and no edges from P to any other neighbor of y by triangle exclusion on the chosen spokes. Two members of P cannot have a common further neighbor by square exclusion. Thus the contraction produces neither loops after removing the contracted edges nor parallel edges. The merged degree is
\[
                       d-|P|+\sum_{v\in P}(\deg v-1)\ \ge d .
\]
Other degrees do not change. The result is connected with the same rank and strictly smaller order.

A forced dyadic through the merged site lifts to a simple original cycle meeting the star in a **single** passage. If the two attachments were at the same old vertex, this was already a physical dyadic. Otherwise the internal route in the star uses either one or two contracted spokes. Hence a cycle of length \(D+1\) or \(D+2\) through y is forced, with *exactly* the corresponding one or two neighbors from P on that cycle and no other visit to P. For a singleton this gives the first price. For P equal to the entire neighborhood when y lies on no triangle, it gives the second price with no other neighbors of y on the cycle. The statements concern different quotient graphs, so their witnesses need not agree.

## What is still missing

A useful cut may be found from the actual compatibility relation or from its valuation color projections. The proof does not show that one must exist. A cubic graph has no such hub. Even for high hubs the cycle pairs can overlap between different divisions. The split and contraction tests preserve all degree and simplicity requirements at the indicated minimizing measure. They do not give a growing family satisfying the order comparison assumptions of the separate linkage argument.
