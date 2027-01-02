# Robust terminals on one physical cycle, with a circumference budget for their paths

2 January 2027 UTC. A graph-theoretic lower selection. It uses a depth-first path, [Locke's path covering theorem](https://www.sciencedirect.com/science/article/pii/0095895682900363) and [the two-order traversal estimate](../../astra63/almost_linear_rungs.md). Neither a minimum-degree hypothesis nor a dyadic restriction is needed for this part. In particular, the selection of terminals does not rely on a power estimate for a physical disjoint-path family.

## 1. The terminal and path assertions

In a simple 2-connected graph K of circumference p take h distinct terminals Y satisfying the following retention property at fixed \(C\ge1\):
\[
 |D|\le h/(10C)\quad\Longrightarrow\quad
    \text{a component of }K-D\text{ contains at least }h-C|D|
                                      \text{ members of }Y .     \tag{1}
\]
For h sufficiently large depending only on C, there is a simple cycle in K with a subset A of \(a=\Omega_C(h)\) of its sites having the following properties.

* A satisfies (1) at its own size and coefficient \(C+1\). In fact there are \(|A|\) mutually vertex-disjoint paths from A to Y with different endpoints in both lists, allowing trivial paths. The new terminals are actual sites. The original Y need not itself lie on a cycle.
* **Every** family of mutually vertex-disjoint simple paths with both endpoints on A satisfies
\[
             \boxed{\displaystyle
             \sum_R |V(R)|\ \le\ p^{3/2}\,\exp\big(
              O(\sqrt{\ln(2p)\ln\ln(4p)})\big).}                \tag{2}
\]
The bound also holds in any subgraph after any deletions with the retained ends still in A. There is no restriction on visits to A internally.

In particular every 2-connected block of bag size \(w=1+\operatorname{tw}\) tending to infinity admits this conclusion at \(h=\lfloor(w-1)/2\rfloor\) by [the elementary terminal selection](expander_width_carrier.md#1-a-width-lower-test-always-gives-terminals). We may also start from [the expansion selection](mass_terminals.md#1-integral-selection-with-a-prescribed-pool) with \(h=\lfloor\alpha(K)|K|/16\rfloor\) at vanishing expansion. We track the low sites and sizes of induced subgraphs separately in [the lower transfer](width_support.md).

## 2. A genuine simple skeleton

Use terminal weights to suppress all small two-neighbor parts as in [the terminal construction](expander_terminal_majority.md#2-geometry-with-terminal-weights). We check the needed features without assumptions on the positions or degrees of the terminals. Call a nonempty set small if it contains at most half of Y and has at most two exterior neighbors. It then has at most \(2C\) terminals by (1) on deleting the neighbors. Its boundary has size exactly two by 2-connectivity. Any nonempty intersection of two small sets also has at least two exterior sites. Submodularity of exterior size (the coverage function of closed stars minus the set size) shows that the union of two intersecting small sets is small, since \(4C<h/2\). Two disjoint adjacent small sets absorb a boundary site each, so their union is small. Sets with identical boundary also have small union.

Hence the inclusion-maximal small sets are disjoint, nonadjacent and have distinct boundary pairs of remaining vertices. Each connected component inside one meets both outside vertices by 2-connectivity. Form the simple graph T on the remaining vertices, called anchors, by keeping their edges and representing each removed set by a link between its two contacts, grouping any direct edge on that pair into the same link. This models **actual** two-terminal passages. Open parts of links are disjoint. Their orders are not bounded. If there are v anchors then \(h\le v+2C\binom v2\), so \(v\ge4\) eventually.

The graph T is 3-connected. Otherwise remove at most two anchors to disconnect it. Take any resulting component together with all open parts of links incident with that component. The resulting enlarged components are disjoint, with exterior contained in the removed sites. At least one has at most half the terminals and so should have been suppressed, a contradiction. A path in K between distinct anchors projects to a simple T path by reading successive anchor visits, each intervening portion lying on its own link. In the other direction a T path or cycle lifts with arbitrary independent choices for its links. Give each link the greatest price of its possible passages. The weight of every T cycle is at most p by lifting, and the weight of every T path is at most \(5p/2\) by the ten cycles covering each of its edges at least four times in Locke's theorem. Only T is required to be 3-connected.

## 3. One hitting path, then one cycle

Take all deletions D of fewer than \(j=\lfloor h/(20C)\rfloor\) vertices of K. In T consider the anchor sets of their majority components. Each set is connected by projecting actual paths and nonempty since a component without anchors lies in a single small part. They intersect pairwise. Indeed deletion of the union of two lists retains a component with at least \(9h/10\) terminals, necessarily contained in both majorities, and it too contains an anchor.

In a depth-first spanning tree of T a connected vertex set has a unique highest vertex, an ancestor of the rest. This follows along any path within that set by comparability of adjacent sites. The highest sites of intersecting sets are comparable because they are both ancestors of a common site. A path from the root to a deepest one of these highest sites therefore meets all the indicated anchor sets.

By vertex Menger, j disjoint paths of K join Y to distinct anchors on this tree path, since fewer losses leave an actual majority meeting both sets. These anchors are not projected copies of extraneous sites. For large h the tree path is nontrivial. Cover its edges in T with Locke's ten cycles. At least one contains at least \(4j/10\) of the linked anchors since each of those anchors lies on at least one path edge. Use these as A, taking just one simple physical lift of this cycle. The paths to Y used for this count can intersect the cycle. After \(d\le a/(10(C+1))\) vertex losses at most d of the disjoint paths to Y are hit and at most Cd of their distinct Y endpoints miss the original majority. At least \(a-(C+1)d\) of A are in that same component. This proves the first assertion.

## 4. The price of all disjoint returns

Work in T with the maximum weights and let P be the original tree path of §3. Consider any vertex-disjoint family of T paths between its sites. Split them at every P visit. The portions on P cost at most \(5p/2\) together. The other portions are P ears, including chords. Split the ears into two families disjoint even at their tips, by alternating their indices along each original path. Each family has at most \(O(p)\) members by distinct tips. For brevity let
\[
                 B(p)=\exp(C_1\sqrt{\ln(2p)\ln\ln(4p)})
\]
for a sufficiently large absolute \(C_1\) in the two-order bound. It can increase by a fixed power throughout this proof.

Bisect the ordered vertices of P repeatedly into halves. Assign each ear at the first split separating its two tips. At one depth the parent intervals are disjoint. Restrict also to one price class \([u,2u)\) of ear weights, using powers of two u. In one parent interval, the two child subpaths supply disjoint rails and the assigned ears are disjoint rungs between them. The [two-order theorem](../../astra63/almost_linear_rungs.md#1-statement) gives a single path between the two ends of the **first child** using at least a fraction \(1/B(p)\) of its rungs. When it uses the second rail, it need not retain the remainder of that rail.

Write \(j_B\) for the number of ears in a parent block B of this split and price class. We obtain
\[
               j_B u\le (5p/2)B(p)
\]
from the single-path bound in T. At zero or one rung the bound is immediate by the same price bound applied to a rung alone. There are at most \(5p/(2u)\) occupied parents, by substituting **one** ear from each on P. These substitutions are disjoint and give a single simple T path. We do not combine the more expensive traversals of the first children across parents. For a nested decreasing matching even a single parent can have no traversal between its two outer ends using two of the rungs.

Each ear family has \(O(p)\) members in total. Thus its price in the class and depth being tested is bounded by
\[
           2u\sum_B j_B
                \ \ll\ \min\{pu,\ p^2 B(p)/u\}
                \ \le\ p^{3/2}\sqrt{B(p)} .
\]
The logarithmic counts of depths and price classes are absorbed by the allowed factor in (2). Projection of the physical disjoint family to T preserves vertex disjointness, and pricing all traversed links at their maxima only increases the sum. The number of trivial paths and the correction from edge counts to vertex counts are at most a plus the number of trivial sites on P, hence \(O(p)\). This proves (2).

More locally, for any fixed two disjoint intervals on P the ears between the intervals have total price \(p^{1+o(1)}\) by the same two-order estimate on these rails. A family all crossing a single point costs at most this also, by discarding the at most one having the point as a tip before dividing P. These stronger estimates concern **ears with no other P visits**.

## 5. A warning on the exponent

There is a purely graph-theoretic obstruction to summing all the first-child paths without a second connectivity argument. Start with t disjoint groups of \(2t\) positions each in order on a path, adding a nested matching of t rungs within each group. Between consecutive groups retain just the original intervening edge. Each rung can be a path of t edges with private interiors. A traversal between the two outer ends of a group using a rung has to skip everything strictly between its tips. Indeed neither an old edge nor a nested or disjoint rung crosses that span, and the two endpoints of the used rung cannot be revisited. So at most one rung can be used in a through traversal. In a simple path with arbitrary ends at most two end groups may be exempt, and each costs \(O(t^2)\) even if every rung is used. Every such path therefore costs \(O(t^2)\), although the total rung price is \(t^3\). Closing to a cycle on the original path ends leaves the cycle length bound \(O(t^2)\) as well. This is a warning for the joining step alone. It does not supply a linear number of robust terminals or a dyadic-free minimum.

The [controls](width_cycle_check.py) and [receipt](width_cycle_check.txt) test terminal selection, lift prices and both rung orders. This argument guarantees neither a long **induced cycle** nor a bound on the sites of a small support that lose a neighbor.
