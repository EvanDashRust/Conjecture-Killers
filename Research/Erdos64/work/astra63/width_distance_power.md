# A power bound at the width scale, including unbounded logical degrees

31 December 2026 UTC. This removes the maximum-degree restriction for a power saving in [shortest-route escapes §5](shortest_route_escapes.md#5-logical-version-without-the-signed-test). The key is to use both labels of a large private piece. If one label is close, use many different near visits simultaneously. If both are far, two simultaneous visits allow repetition with an independent menu set aside. The price of the latter visit need not stay at the same constant fraction of the original distance for unboundedly many generations.

## 1. Result

Let G be a connected logical subgraph of a simple 3-connected skeleton R. Use the genuine, private two-terminal slots of the [ordinary comparison](general_pole_geometry.md#physical-bodies-and-decomposition) on the edges of G. Require that the expansion is simple, dyadic-free and of order strictly below N. Count as damaged every logical vertex losing an R incidence. The other logical stars and all internal stars of slots are full. With distinct specified ends let d be their unweighted distance in G, and w the longest consecutive interval width of their true simple physical path lengths. Let L be the maximum length in logical steps of **any** simple path in G and let B bound every individual slot maximum.

Suppose
\[
 d\to\infty,\qquad z=o(d),\qquad w=O(d),\qquad
                   \log(2+B)=d^{o(1)},                         \tag{1}
\]
where z is the number of damaged sites. Then
\[
                          L\ge d^{3/2-o(1)}.                   \tag{2}
\]
The last hypothesis includes every fixed polynomial bound for B in d. The conclusion means that no sequence under (1) has \(L\le d^{3/2-\epsilon}\) for any fixed \(\epsilon>0\).

In particular write M for the maximum marker-free logical circumference in a genuine ordinary derivation below N and w for its initial terminal width. For the logical distance d between the two ports of **any** rigid opening, with its marker omitted,
\[
                    d=O_\epsilon\big(w+M^{2/3+\epsilon}\big)
                                     \quad(\epsilon>0).          \tag{3}
\]
The same bound applies to sparse-damage subgraphs as in (1) whose whole menus lift up to translation to the initial menu. In the subgraph formulation use (3) sequentially with \(z=o(d)\).

Indeed a contrary sequence would have \(w=O(d)\), \(M=O(d^{3/2-\epsilon'})\) for some \(\epsilon'>0\). Every slot is on a marker-free circuit of its opened skeleton by 3-connectivity before the marker was removed. Thus individual maxima are polynomially bounded by [circuit pricing](nearly_linear_prices.md), and \(L=O(M+w+1)\) by [the width bound](width_rank_budget.md#5-even-an-unqualified-root-now-has-a-linear-logical-bound-in-mw). For the latter the opening's own width is at most w by actual substitution. Apply (2), a contradiction. An opening itself has just the two possible damaged marker ends.

Logical distance in (3) is not the sum of physical slot minima. The inequality is a restriction within a width test, not an absolute bound on M.

## 2. The cut for long excursions

Fix a contrary sequence for (2), with \(0<\epsilon<1/2\). Throughout the proof one may pass to subsequences. Fix a logical shortest path P with the indicated ends s,t, and set \(f(v)=\operatorname{dist}_G(s,v)\).

For each fixed \(\rho>0\), at most \(O_\rho(d^{1-\epsilon})\) pairwise vertex-disjoint P-ears have length at least \(\rho d\) in logical steps. Here a P-ear has two different ends on P, with no other P site. To see this, draw the intervals between its contacts on P. The number of pairwise disjoint intervals is \(O_\rho(d^{1/2-\epsilon})\) since their ears can all be used in place of the intervals on one simple s,t route. The number passing through one point is \(O_\rho(d^{1/2-\epsilon/2})\). Apart from at most one with that point as endpoint, such a list consists of rungs between two disjoint subpaths of P on the two sides of the point. The [two-order traversal](almost_linear_rungs.md) uses \(r^{1-o(1)}\) of r rungs on a single path, each costing \(\rho d\) or more. For the second bound that path need only be a simple path in G. Greedily hitting intervals at their earliest remaining right endpoint uses at most the maximum number of disjoint intervals. Multiplying the two estimates gives the claim, even with slack.

There is a set S with
\[
       |S|\le d^{1-\epsilon/2},\qquad
       \operatorname{diam} f(Q)=o(d)
         \quad\text{for every P-ear Q avoiding S}.             \tag{4}
\]
This assertion controls excursions **even with nearby ends**. Here is the cut at any fixed mesh \(1/k\), before diagonalization.

* Divide P into k successive blocks of lengths \(d/k+O(1)\). For each pair of nonadjacent blocks cut all ears between them using Menger on the graph off P with just the two sets of terminal incidences, including any direct edges across. The minimum vertex hitting cost, endpoints permitted, is \(O_k(d^{1-\epsilon})\) by the long-ear bound.
* For each block B' use its union A with the next block, or just B' for the last block. In \(G-(P-A)\) take A as the terminal set. Mark the edges with at least one endpoint whose f-coordinate is farther than \(d/k\) from the coordinate range of A. Assign distinct independent basis vectors over the binary field to these edges and zero to all others. A simple A-path has nonzero group weight exactly when it contains a marked edge. The [nonzero A-path theorem of Chudnovsky, Geelen, Gerards, Goddyn, Lohman and Seymour, Theorem 1.1](https://www.math.uwaterloo.ca/~jfgeelen/Publications/paths.pdf#page=2) gives a hitting set of size at most twice the maximum vertex-disjoint packing. Every such path contains a P-ear of length at least \(d/k\), by splitting at its visits to A and using the marked edge. Hence the charge is \(O_k(d^{1-\epsilon})\).

The union leaves every unhit ear with f-diameter at most \(4d/k+O(1)\). Let k tend to infinity sufficiently slowly. No deleted power or incidence assumption is involved in (4).

## 3. Finding private pieces with two low-cost omissions

By the [disjoint escape argument](shortest_route_escapes.md#5-logical-version-without-the-signed-test), there are \(\Omega(d)\) mutually vertex-disjoint paths \(B_i\) from distinct \(x_i\in P\) to sites \(v_i\) with
\[
                        |f(v_i)-f(x_i)|\ge c d                   \tag{5}
\]
for a fixed \(c>0\), and no intermediate P site. Discard the \(o(d)\) paths meeting S. The remaining \(v_i\) are off P by (4).

In each component of \(G-S\) containing a surviving P site take the core consisting of such sites and all simple paths between them. With just one site use that singleton. Every component off the core attaches at a single joint. For instance adjoin a fresh vertex adjacent to all terminal sites of this component when there are at least two. The core with that vertex is the block containing it, since the original component is connected and the core is precisely the union, apart from the extra vertex, of the cycles through it.

Every core vertex on \(B_i\) has coordinate \(f(x_i)+o(d)\), uniformly. Indeed a core vertex off P belongs to an ear avoiding S, hence all vertices of that ear have essentially the same coordinate by (4). If \(x_i\) is not an endpoint of this ear, follow \(B_i\) from \(x_i\) to its first meeting with the ear and continue to a P endpoint. This is another P-ear avoiding S. If \(x_i\) is an endpoint the assertion is immediate. It follows that \(v_i\) is in a component \(D_i\) off the core. Let \(u_i\) be its joint. Retain the prefix from \(x_i\) to \(u_i\), possibly trivial. That prefix stays on the core since entering a hanging part and returning would repeat its joint. The prefixes are disjoint, as are the joints and the \(D_i\), since any path from the core into a given part must visit its joint. In particular
\[
                        |f(u_i)-f(v_i)|\ge c d/2.                \tag{6}
\]

Discard components containing an originally damaged site. This costs at most \(z=o(d)\) records. All open sites of a remaining \(D_i\) have their full R incidences. The only outside neighbors are the joint and a subset of S. The complement is large because of P, so at least two different S neighbors are needed by 3-connectivity of R.

For each such component individually restore every actual slot meeting it, including those to its joint and those to S. Include no edges between contacts. Identify just its S neighbors to one terminal. Failure by duplication or a new dyadic gives a true path of power price, allowing two, between two different S vertices, possibly through the joint. Its price is at most \(LB\) since all slots on a simple such path are traversed whole. These witnesses are private off S even when they use their joints. At one fixed power the projected graph on S is simple by doubling and dyadic-free by lifting at that multiplier. It has at most \(2|S|\) edges, since its order is below N, so every nonempty subgraph has a vertex of degree at most two. Thus failures cost
\[
                    O\big(|S|\log(2+LB)\big)=o(d)
\]
by (1), (4) and the assumed L bound.

At success the identified vertex has degree exactly two and the joint at most two in this comparison. This is the [three-contact degree argument](extremal_folded_apices.md#2-chambers-in-the-same-rigid-opening). Indeed all open stars are full and the order is strictly below N. More than two at the identified vertex would give a one-defect example, after pruning the joint if a leaf. Its neighbor in this case is an internal site. More than two at the joint would already give such an example. Hence there are exactly two S neighbors \(y_i,z_i\), one real incidence at each. The comparisons by identification are now finished.

## 4. Both real exit choices

For either label \(a\in\{y_i,z_i\}\) use the original logical subgraph \(H_{ia}\) on \(D_i\) with its joint and a, retaining only edges meeting \(D_i\), and all their real slots. Exactly one edge from the open part to the other label was lost. There are at most three damaged logical sites including the terminals. Let \(A_{ia}\) denote the full true \(u_i,a\) price menu there, \(p_{ia}\) its maximum. Then
\[
       p_{ia}\ge c d/2,\qquad |A_{ia}|-1\ge c' p_{ia},
       \qquad A_{ia}\text{ contains two consecutive integers}. \tag{7}
\]
For the first assertion, every open vertex, in particular \(v_i\), lies on a simple logical path in \(H_{ia}\) between the two indicated terminals. To see it, add the edge \(u_i a\). This gives a 2-connected graph. A component after a single deletion missing both surviving terminals would be separated in R by that deletion and the unused label. If one terminal is deleted the same reasoning uses the other surviving terminal. The added edge holds the terminals together when both survive. Two disjoint approaches from \(v_i\) now give the required path, which cannot use the added edge. By (6) it costs at least \(c d/2\) in unit logical edges, hence also physically. The [ordinary count](linear_terminal_unbounded.md) and [unit test](physical_tile_cut.md#a-through-core-either-varies-by-one-or-is-short) prove the other two assertions. The physical deletion here removed a whole slot and may damage just its open-side anchor besides the two terminals.

Each menu gives real transits from \(x_i\) to a by adding the price of its fixed prefix. Distinct records are private except possibly for their terminal labels in S, since prefixes are disjoint, all interiors are confined to their own open parts, and no path uses another label. A label on P cannot be treated as a fresh outside site.

## 5. Local or distant labels

After passing to a subsequence, we can keep a linear list with
\[
             |f(a)-f(x_i)|\ge c''d
                         \quad(a=y_i,z_i)                     \tag{8}
\]
for a fixed \(c''>0\). Otherwise on a linear list choose one label a per record with \( |f(a)-f(x_i)|=o(d)\) uniformly. Indeed if no fixed threshold works on even half the surviving records on a subsequence, decrease the threshold slowly. Take a linear sublist on which the chosen labels are all on P or all off P.

* On P, the \(x_i,a\) arc of P has length \(o(d)\). Choose arbitrarily many fixed, pairwise disjoint closed arcs of this kind, since the starts are distinct at linear density. Neither endpoint coincides with the other because \(x_i\notin S\). Insert the corresponding transits, reversing their direction as needed.
* Off P, the chosen labels number \(o(d)\). Singleton occurrences cost \(o(d)\) starts. Two starts at one label differ in coordinate by \(o(d)\), so even the whole coordinate hull of its starts is \(o(d)\). Select arbitrarily many fixed disjoint such hulls by the same argument. Use two starts per hull and join them at their common label, visiting that label once.

These selections are on one real s,t path, and the menus of (7) vary independently with a fixed overall translation. But the [list bound](width_rank_budget.md#1-bounded-rank-along-a-descent) permits only boundedly many independent menus with these densities, unit pairs and maxima at least \(c d/2\), since \(w=O(d)\). This proves (8).

We now obtain two independent menus with their corresponding terminal distances in \(H_{ia}\) at least \(c'' d/2\). This last property follows from (8), \(f(u_i)-f(x_i)=o(d)\), and the 1-Lipschitz condition on all retained edges.

* If linearly many records have an off-P choice, take two with the same such label, possible since \(|S|=o(d)\). Replace the segment between their starts via that label.
* Otherwise keep a linear list with both choices on P. Restrict the starts to one interval of length less than \(c''d/2\), at a fixed loss, and fix the number of choices to the left. The two choices of each record are different and outside the interval. Take \(x_i<x_j\) sharing one **same-ranked** choice in increasing P order, by pigeonholing their first choices for example. Take the first choice a of i and the second b of j, so \(a<b\).
  * If \(a<b<x_i<x_j\), follow P to a, take the transit to \(x_i\), go backwards along P to b, take the transit to \(x_j\), and continue forwards.
  * If \(x_i<x_j<a<b\), follow P to \(x_i\), take the transit to a, go backwards to \(x_j\), take the transit to b, and continue forwards.
  * If \(a<x_i<x_j<b\), use the two separate jumps on P.

All these are simple paths even when a or b is an original terminal. Any unused label of one record may lie on a used P segment because the proper transit omits it. This deals in particular with the case of an occupied label that is itself s. Joining at such a label in the off-P construction would not have worked.

## 6. Bounded repetition and contradiction

Keep both of the last two **unfolded** subgraphs. Each has new shortest logical distance \(d'\gtrsim d\), at most three damaged vertices, longest path at most L and individual slot maxima at most B. Its true menu has width at most w by the actual substitution, with the other transit fixed. Thus (1) and the contrary length hypothesis hold for each, decreasing \(\epsilon\) slightly if necessary to accommodate fixed constants. All repetitions take place in subgraphs of the same R. In particular the order and full-star hypotheses were restored before making the next test.

One may keep one menu and descend into the other. At each fixed stage the next distance is bounded below by a positive constant times the original d, with constants allowed to depend on that stage. Each reserved menu has maximum **divided by the original d tending to infinity** by [sparse logical detour](sparse_logical_detour.md) applied at its own two terminals. It has a unit pair and linear excess cardinality with an absolute coefficient by (7). Its independence from all later choices follows by substitution in the preceding single real path. The [list test](width_rank_budget.md#1-bounded-rank-along-a-descent) bounds the number of such menus with maximum above \(4w\) by an absolute constant. Choose a fixed number of stages larger than that constant. This is impossible and proves (2). No uniform lower bound for the product of infinitely many retained fractions was used.

The loss from 2 to \(3/2\) in the exponent is at the first cut. A collection of long returning ears could be split between many disjoint short stretches of P, with nested returns inside the stretches. A path using many returns inside one stretch need not continue across all the others. This proof does not sum such incompatible traversals.

The [layout and group-label checks](check_width_distance_power.py) and [receipt](check_width_distance_power.txt) verify the elementary route assemblies on small paths and the marking rule for simple paths through an exterior height in seven-site graphs. They do not check the external packing theorem or the asymptotic inputs. No formal verification is claimed.
