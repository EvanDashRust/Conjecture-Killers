# One return budget across every level of a search

1 January 2027 UTC. We combine the [whole-cut order](shared_cut_returns.md) with the [superquadratic decay of the basis tail](expander_basis_moment.md). The same basis pays every level of a search, including components which split into many further components. The bound also tests arbitrary families of nested weak cuts. It uses absolute physical length, with no equality of the menus of different sectors.

## 1. Charging a family of cuts

Let G be a finite connected graph and let \(\mathcal B\) be any simple-cycle basis over the binary field. Take a family of nonempty proper vertex sets S, with at most \(\kappa\) occurrences of each physical edge among their edge boundaries. This is a condition on the **cuts**, not an assumption about repeated vertices. For one S write \(m_S\) for its cut size and \(a_S,b_S\) for the component counts on its two sides.

Order the \(m_S\) crossing edges in at most \(a_S+b_S-1\) lists, with actual paths on the S side connecting the S feet of consecutive crossing edges. Count the two crossing edges in the price d of each such path. A common S foot has price two. Coincident opposite ends give a simple cycle. These orders and paths can be chosen so that for all \(s\ge1\)
\[
         \boxed{\displaystyle
         \sum_S\sum_{\rm transitions} d^s
                         \le 3^{s-1}\kappa
                                  \sum_{C\in\mathcal B}|C|^{s+1}.}        \tag{1}
\]
Within each cut the actual edge load is at most two. The same result applies independently in the reverse direction, possibly in a different order. A bond (both sides connected) has one list in each direction.

The refinement of [the single-cut proof](shared_cut_returns.md#1-finite-comparison-with-any-simple-cycle-basis) is to count just the basis members hitting the cut. Indeed for a threshold L the map on the cycle space recording the parities on the classes of crossing edges under prices at most L has rank at least the number of classes minus \(a_S+b_S-1\). Every basis member of length at most L maps to zero, and **every basis member missing the cut** maps to zero as well. Thus the forest of token pairs in that proof after dropping the \(b_S-1\) most expensive tree edges, or all of them if fewer, has no more costs above L than the number of basis members hitting the cut and longer than L. Use the same physical tree and contour order, which costs a factor \(2\cdot 3^{s-1}\). Each basis member meets each of its charged cuts at least twice, so it is charged for at most \(\kappa|C|/2\) cut occurrences. This proves (1). It does not assume that the paths for different cuts can be realized disjointly.

## 2. Application to radial separators

Root a true minimum G of order n at any o. For every integer \(i\ge1\), take **each** component S on the vertices at distance at least i. Every such cut is a bond. The complementary ball of radius \(i-1\) is connected, and every other component at this stage has an inward edge to it. Every cut edge joins consecutive layers and is paid at just the one layer of its higher endpoint, for just its component. Thus \(\kappa=1\). The same property holds with an arbitrary connected initial root set, using distance to it.

Put \(p=1/(1-\delta)>1\) with \(\delta\) from [the basis theorem](expander_basis_moment.md#1-statements). At \(1\le s<p\) we have, together,
\[
             \sum_{i,S}\sum d^s\ll_s n,\qquad
             \sum_{i,S}\sum_{d>L} d^s
                         \ll_s n L^{s-p}\ln^{2p+1}(2L)
                          \qquad(L\ge3).                         \tag{2}
\]
For the tail a contour price above L is at most three times the largest of its at most three tree prices, one exceeding \(L/3\). Each tree price can be the largest at most twice. Apply the cutwise threshold comparison above only to tree prices exceeding \(L/3\), then the basis tail at \(L/3\). This yields (2), increasing the constant for bounded thresholds.

Each actual minimum is bridgeless by [the one-defect and ordinary cutvertex comparisons](../../astra63/unrestricted_anchor.md#an-unrestricted-minimum-with-a-cutvertex). Therefore \(m_S\ge2\), and there are at least \(\frac12\sum m_S\) transitions, in particular at least \((n-1)/2\) for a single root. This supplies a positive fraction of actual bounded-length transitions, uniformly over the root. The cheaper transitions on the S side of cost at most L stay in the slab between levels \(i-1\) and \(i+L\). At each fixed level the S sides are disjoint. Consequently an edge can occur on at most \(2(L+2)\) of these cheaper transitions **across all levels combined**. No bound on the degree at a repeated site is used.

On deleting the more expensive transitions, the original one list per component breaks at most \(O(n L^{-p}\ln^{2p+1}(2L))\) extra times, summed over all levels. We may therefore connect the corresponding runs of incoming incidences inside the slab by genuine paths. We do not interpret the succession of paths as one simple traversal. The arms arriving from far below the level have no disjointness guarantee.

## 3. Physical edges outside triangles and pentagons

For a bond S and a crossing edge e let \(d^-_S(e),d^+_S(e)\) be the minimum prices to any other crossing edge using respectively the two sides, including the two crossings. Their sum minus two is a lower bound on the length of the shortest cycle through e. The two minima could involve different other edges, so there is no converse without matching the returns. For an actual test on e take the same second edge f on both sides. The two paths are then private off the endpoints, and give a genuine closing cycle of length \(d_S^-(e,f)+d_S^+(e,f)-2\), where the arguments denote the individual prices, not the separate minima. A path may be trivial on one side when the two feet agree. Both cannot be trivial in a simple graph.

The entire family thus admits a second type of control, by a full cycle through **each** individual crossing edge rather than a contour transition. If \(l(e)\) is the shortest ordinary cycle length through e, then for every \(s<p\)
\[
             \sum_{e\text{ in cuts}} l(e)^s\ll_s \kappa n .
\]
Here the sum counts occurrences. Use a shortest basis covering all the edges, assigning each edge to one member containing it. This test can use cycles crossing a given bond several times. For precisely two crossings we give a sharper statement below.

## 4. Matched crossings of small cuts

For each bond S let \(\lambda_S\) be the maximum over two different crossing edges of the **minimum** length of a cycle using exactly those two crossings. Such a simple cycle exists by connectivity of both sides. The two contour orders need not agree. Concatenate the physical paths along the list on each side **without the crossing edges**, obtaining walks between the two designated feet. Erase loops separately on each side and restore the two edges once. Thus \(\lambda_S\) is at most the sum of the two full price bills at S. For \(1\le s<p\), Hölder gives
\[
             \boxed{\sum_{S} m_S^{1-s}\lambda_S^s\ll_s \kappa n .} \tag{3}
\]
For instance the number of bonds of size at most k requiring length greater than D for even one prescribed pair is \(O_s(k^{s-1}\kappa n/D^s)\). In each realization the two paths are on opposite sides. No joint pairing of several passages inside the same side is inferred.

For \(m_S\in\{2,3\}\) there is a direct basis bound. The restriction of all cycle vectors to a bond is the full even space. Each basis row hitting this bond has exactly two crossings. Thus its pairs connect the edge names. For two names a single cycle serves, while for three names at most two members connect all three. The sum of those two lengths bounds every exact-pair price, by the previous concatenation on each side. These bounds can again be summed with the same multiplicity \(\kappa|C|/2\).

What remains is a comparison that changes the prices enough to hit an exact dyadic. The orders above do not give an interval of return costs. In particular even the existence of both short inward and short outward paths does not imply that their sum has the right length. For the complementary information from **ports of nested cuts** see [the rank count](turn_nesting.md).

[Checks](check_bonds.py) and [receipt](check_bonds.txt) compare both spanning price lists and enumerate 45,602 prescribed pairs in 8,549 bonds at 3,677 roots. They also verify the rank accounting on laminar sets and the simultaneous assignment of all series classes.
