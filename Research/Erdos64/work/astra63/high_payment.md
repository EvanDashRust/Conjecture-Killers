# Paying the rounded defect only at large vertices

31 December 2026 UTC. This strengthens [the physical quota](rounded_quota.md) in two different ways. In the first conclusion the region stays 2-connected. The second lets us insist on high **internal** degrees for the charge at the cost of using a connected region. Both are written implications with unevaluated constants.

## 1. Two versions

Fix an arbitrary integer \(L\ge4\). Throughout, G is finite simple and dyadic-free, d its number of vertices below degree three, and n its order. Define
\[
     h(j)=\max(0,\lceil j/2\rceil-2),\quad
     h_L(j)=\max(0,\lceil (j-L)/2\rceil).
\]
For a region B let b count sites of B of degree two **in B**. There are constants \(K_L,C_L\) depending only on L as follows. If T is an edge set meeting all regions of order three through \(K_L\) in either one fixed version below, then
\[
                              n\le C_L(d+|T|).                  \tag{1}
\]
The required versions are as follows.

* **Exterior degree test.** B is a 2-connected subgraph and
  \[
                  b-2\ \le\ \sum_{\substack{v\in V(B)\\d_G(v)>L}}
                                       h(d_B(v)).                \tag{2}
  \]
  A degree just over four inside B can pay, but only at a site whose degree exceeds L in G.
* **Internal degree test.** B is a connected subgraph of minimum degree at least two, and
  \[
                  b-2\ \le\ \sum_{v\in V(B)}h_L(d_B(v)).         \tag{3}
  \]
  Here the charge begins only above L in B itself. An articulation may pay with incidences in different blocks.

In each case we get linearly many edge-disjoint actual regions at negligible d. The proof gives no uniform size bound while L grows. For L equal to four, (2) is precisely the original physical quota.

## 2. Which comparisons survive

It suffices to consider \(T=\varnothing\). Deleting edges increases d by at most \(2|T|\). In (2), any site paid in the remaining graph is paid in the host as well.

In the first version give a site v of G with \(d_G(v)>L\) the rounded cost function \(2-\lceil j/2\rceil\) at degree j in a subgraph. At every other site use its positive part, \(\max(0,2-\lceil j/2\rceil)\). In the second version use the latter positive part minus \(h_L(j)\) everywhere. Write \(c'\) for the sum in the chosen version. Both give costs two, one, one at degrees zero, one, two and nonpositive costs thereafter. The cost never increases when degree increases.

If there is no desired region of order through k then every connected subgraph of order three through k has \(c'\ge3\).

* In the first version use the block tree. Each cost function \(\phi\) at a shared site satisfies
  \(\phi(a+b)\ge\phi(a)+\phi(b)-2\). Indeed \(2-\phi\) is the rounded half-degree or its truncation at two, both subadditive. A bridge costs two. A tree of order at least three has \(c'\ge c\ge n'/2+1\) at its own order \(n'\). Every cyclic connected subgraph therefore has the claim by the nonbridge blocks.
* In the second version peel leaves of a connected cyclic subgraph. Each removal cannot increase \(c'\), since deleting a leaf removes one unit and raises the neighbor cost by at most one. The surviving core is connected and the order remains at least three. This proves the claim, using the same tree comparison separately. The inequality at a shared site can **fail** in this version. For instance at \(a=b=L=8\) the cost at \(a+b\) is minus four while the required lower bound would be minus two.

Conversely any graph of minimum degree at least two with at most two bivalents has \(c'\le2\). We will use the preceding claim in this direction for small full-star pieces behind one or two sites.

If the region is absent at **all** orders, order is at most \(C'_L d\). In fact
\[
                         \sum_{v}(d_G(v)-L)_+\le4d
\]
by the nonnegative total cost and the charge of at least \((j-L)/2\) above L in the whole G. Deleting at most \(4d\) edges gives maximum degree L and at most \(5d\) low sites. Any clean side with at most two outside sites would contradict the preceding claim after contact pruning in its original component. Complete the low sites as in [the smaller quota §2](rounded_core_quota.md#2-an-all-order-low-site-estimate) and use [bounded-degree linear loss](linear_loss.md). Small connected components of order one or two are paid for directly by their sites. This also proves that a denial sequence for (1) with growing cutoffs has unbounded orders.

## 3. Why the interior of a repeated map is unchanged

Take such a denial sequence with \(d=o(n)\). Use the exact setting of [the free-walk projection](rounded_walk_transfer.md#1-setting), with the following cost convention **in the limit only**. At each vertex of the limiting graph replace the cost by
\[
                    \psi(j)=\max(0,2-\lceil j/2\rceil).
\]
This weakens every lower bound \(c'\ge3\), so each connected finite test of order at least three still has cost at least three. Any finite nonbridge block thus has at least three bivalents. For the marked sum \(c^*\) use \(\psi\) at the internal sites counting one extra incidence at each selected mark.

If a specified selection of t marks has a common map into the sparse exceptional sites in arbitrarily large fixed multiplicity, the very same inequality
\[
                                 c^*\ge t/2                     \tag{4}
\]
continues to hold. Indeed take p different copies with this map, \(p>L\), and let a label receive \(p t_i\) actual edges. In the first version it is allowed to pay since its ambient degree is at least p. In both versions its cost is at most \(L/2-p t_i/2\). Thus the connected graph of copies and these labels has
\[
                     c'\le p(c^*-t/2)+L t/2
\]
when \(t>0\). Each copy has its own full selected paths and labels are counted only once. A strict failure of (4) is impossible at sufficiently large fixed p. For zero t the claim follows by nonnegativity of \(\psi\).

For precision here is the dependency check in [the full proof](rounded_quota.md).

1. The thinning by determination, the free walks and the two private classes refer to actual attachments, lengths and sparse projections. Only the final cost uses (4). At an ordinary bivalent the charges are still one if omitted and minus one half if used. A full base or interior charges at most zero. All figures in the cost rule are unchanged.
2. A terminal block in [the finite-side analysis](rounded_leaf_barrier.md) has precisely three bivalents with its two nonjoint bivalents marked. Indeed it has at least three, all but possibly the joint marked, and all marked bivalents can be selected together by comparability. By (4) there are at most two of them and an unmarked joint is necessary. **The other sites may now have arbitrary degrees.** In all subsequent uses of this conclusion only the full degree at such a site is used, including for the two helper menus. The two-branch exclusion, parent inequality and string counts use no negative cost. In the link graph estimate [congruent links (2)](rounded_congruent.md#1-two-pole-reduction) the equality \(\sum\psi(d_i)=N\) at nonisolated endpoints still gives maximum degree two in that link graph.
3. The tree phase, stationary recurrence and congruence tests refer only to the unchanged marks and physical arm prices. The exhaustion uses (4) and \(\psi\le2\) on boundary sites. Thus the limiting graph is unmarked as in the proof of the full quota.
4. The unmarked [least-exposure argument](absolute_window_edges.md#5-no-marks) uses the all-order bound of §2 and the exclusion of bounded sides behind at most two sites. Both hold here. This gives the same contradiction and proves (1).

## 4. Consequences and limit

Assume no actual subgraph of order through \(K_L\) has minimum degree two with at most two bivalents, including the full-degree possibility. This applies in particular **below** the corresponding two-defect minimum. Every counted region needs \(b\ge3\). In (2) it has some site with at least five internal incidences and more than L ambient incidences. In (3) some site has at least \(L+1\) incidences in the very region. Each such connected region also contains an ordinary 2-connected subgraph with the original rounded demand at most two, by the ordinary block sum. This last subgraph need not retain the site with \(L+1\) incidences.

In (3) let X be the sites of B with \(d_B(v)>L\). Then
\[
                \sum_{v\in X} d_B(v)\ \ge\
                         (L-1)|X|+2b-4.
\]
There is also a consequence in the original degree statistic. At a site in X the ordinary charge exceeds the one in (3) by at least \(\lfloor(L-4)/2\rfloor\). Consequently
\[
              c(B)\le 2-|X|\lfloor(L-4)/2\rfloor .
\]
Taking \(L=2s+8\) therefore gives the following statement for **every fixed integer \(s\ge0\)**. Even with no comparison order, the same packing conclusion holds for bounded connected regions which either have at most two bivalents or have \(c(B)\le-s\). Each region has minimum degree at least two. In the second case, if its nonbridge blocks are \(B_i\), then
\(\sum_i (2-c(B_i))_+\ge s+2\) by the ordinary block sum. Deficits may accumulate on separate blocks.

All these incidences can be counted separately across any packing in (1), even when the site itself is shared. Thus for every fixed L the high-degree incidence must recur in the same bounded pieces as an unbounded-degree obstruction, or a genuine small two-defect piece is already present. This implication does not reject the latter possibility at an unrestricted order minimum. Taking L past an unknown bound on the degrees while keeping \(K_L\) fixed is not licensed.

The [checks](check_high_payment.py) and [receipt](check_high_payment.txt) test the two cost calculations and the articulation obstruction. They do not compute the compactness constants.
