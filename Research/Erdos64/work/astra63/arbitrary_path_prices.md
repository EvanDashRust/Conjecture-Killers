# Simultaneous interval prices on arbitrary disjoint physical paths

29 December 2026 UTC. An asymptotic consequence of [no linear packing of long paths](no_lines.md), [the charged margin](general_pole_geometry.md#physical-bodies-and-decomposition) and [unit variation](unit_passage.md). The graph need not be 2-connected. There is no bound on its circumference, degrees or order relative to the total path length. The error below is **relative to ambient order**, with no effective rate.

## Result

Let \(n\to\infty\) and take simple dyadic-free graphs R of order at most n strictly below the one-defect minimum N. Suppose the number z of vertices below degree three is \(o(n)\). Give any family of \(k=o(n)\) vertex-disjoint paths, including singletons if desired. At another set A of \(o(n)\) designated sites require that all original visits are preserved, with no new visit. Write \(\ell_P\) for the original length of P in edges.

For some absolute \(\eta>0\) one can give each P an interval \([a_P,b_P]\) of genuine simple passage lengths between its actual ends, with
\[
                  \sum_P (2a_P-b_P+\eta\ell_P)_+=o(n).           \tag{1}
\]
A price of zero is used for a singleton. The alternatives for different paths have disjoint supports, and visits to A stay in their original order. All modifications are inside ordinary 2-connected blocks avoiding A and every prescribed endpoint. In particular the interiors for different changed parts are private.

Here the hypothesis about N can also be read as eventual availability of the indicated comparisons at each bounded order, with the finite comparisons to exclude whole full blocks or full leaf blocks kept separately. The conclusions concern growing sequences. No sequence in the application has one particular fixed finite order.

## 1. A block account

Use the ordinary block-cut forest with bridges included as blocks. Every leaf block of a nonsingleton tree contains a deficient vertex away from its joint, by the one-defect test, and every component itself contains a deficiency. Thus the sum of degrees in the forest at the nodes of degree at least three is \(O(z)\). Also \(\sum_B(|B|-1)\le n\), so there are at most \(2n/M\) blocks of order above M.

The total number of articulation incidences of blocks larger than M is \(O(z+n/M)\). The same bound holds for their total number of internal degree-two sites, counting all block occurrences, since at a nonarticulation such a site is deficient in R. A simple path can traverse edges of each block only in a single segment. The number of nontrivial segments of the prescribed paths inside all large blocks is \(O(k+z+n/M)\). Each segment uses a path endpoint or an articulation incidence, and the paths are disjoint.

Fix \(\epsilon>0\). Use the [no-lines theorem](no_lines.md) with tolerance \(\epsilon\), writing \(\delta,B_0,L_0\) for its small-defect tolerance, local test order and path length. Choose M above these fixed order and length thresholds. In every large nonbridge block with at most \(\delta |B|\) internal bivalents the hypotheses hold. The two local tests through \(B_0\) follow from the order comparison, the margin and unit pair. Long segments within such a block cover at most \(\epsilon |B|\) sites. The other large blocks have total order \(O((z+n/M)/\delta)\) by the internal bivalent count. Hence, writing X for the total **length** of the portions of the prescribed paths in all large blocks,
\[
          X\le 2\epsilon n
                +O\big((z+n/M)/\delta+L_0(k+z+n/M)\big).       \tag{2}
\]
Here \(\sum_B|B|\le2n\) for blocks on at least two vertices. With \(\epsilon\) fixed we may take M sufficiently large to make the limsup of \(X/n\) at most \(3\epsilon\).

## 2. Small blocks and bridge payments

Among nonbridge blocks of order at most M discard from the pricing

* those not having exactly two cutvertices of R,
* those containing any vertex of degree below three in R,
* those meeting A or a prescribed endpoint.

There are \(O(z+|A|+k)\) such blocks. Leaf and isolated blocks cost \(O(z)\) and so do the branch nodes. In counting incidences of a small set of exceptional sites, count at most two at every nonbranch site and again use the sum of all branch degrees. Thus the prescribed length in discarded small blocks is \(o(n)\) for each fixed M.

Every remaining nonbridge block met by the paths is traversed between its two actual cutvertices, precisely once. It has both terminals bivalent by the one-defect test. Every other vertex is full in the block. We may use the actual through menu with minimum d and maximum p for the traversal, independently across all such blocks. The substitutions fix the original poles and the interiors avoid all other blocks, A and other paths. There is a unit step and for a fixed \(\gamma>0\) the [ordinary charged bound](ordinary_margin.md) gives
\[
                             p-2d\ge 1+\gamma p.
\]
Equivalently one may weaken \(\gamma\) by combining the raw proportional bound with [the three-unit bound](full_third.md). Fix \(0<\eta\le\min(1,\gamma/3)\). For a retained traversal of original length \(r\le p\),
\[
                       2d-p+\eta r\le -(1+\eta).               \tag{3}
\]
Thus its full extrema can pay one bridge in addition to their own price.

On each path the number of bridge traversals is at most one plus the number of nonbridge traversals plus the number of consecutive bridge pairs. At each consecutive pair the joint is deficient or a branch of the block-cut forest, so the total last count over the paths is \(O(z)\). Every nonpriced nonbridge traversal can be charged to an edge in (2) or in a discarded small block.

## 3. Actual intervals

On each path reserve M retained blocks for their unit steps if available. Their sum gives an interval of width M. All other retained blocks add their two extrema, preserving a full interval since each price difference is at most M. The reserved costs and the missing bridge credit total \(O(M^2)\) on this path. If there are fewer than M retained blocks, keep them fixed at their original prices with the same bound. On all unpriced pieces keep the original passage.

By (3) the total positive-part cost in (1) is at most \(O(kM^2+z+X)+o(n)\), with an absolute coefficient at X. First hold \(\epsilon\) and M fixed in (2), then let \(\epsilon\) tend to zero. The available choices may be optimized at each finite graph, so this proves (1) as stated. No uniformity in a diverging local test order is needed.

For comparison, [Steiner forest prices](steiner_prices.md) gives a geometric proof in the minimum-forest case, without invoking the full no-lines theorem. The older [sublinear forest theorem](short_forests.md) and [no double chains](no_chains.md) are stronger than the conclusions about connection order and double rays in a 2-connected ambient graph. They in turn are inputs to no_lines. The argument here imposes no 2-connectivity or length minimality on the paths. It does not yield a uniform error proportional to \(z+k\) when the path coverage is a vanishing fraction of n.
