# A repeated crossing target with one common terminal segment

31 December 2026 UTC. A one-cut variant of [repeated unpriced rails](repeated_unpriced_rails.md). Multiple paths to one receiving site need not be disjoint all the way to the rail.

## 1. Model

For every target y on Y, choose a center \(z_y\) off the rails and one fixed private tail \(z_y\) to y of price \(h_y\). One can also take \(z_y=y\), with \(h_y=0\). Different targets have disjoint supports. At y the rungs run from different X sites to \(z_y\) by pairwise internally disjoint paths of prices \(a_i>0\), missing the tail before that tip. All open supports avoid the rails. Let \(p_i=a_i+h_y\). Suppose that within a single target group both \(x_i+p_i\) and \(x_i-p_i\) are separately injective.

Then the crossing count K between prescribed rail ends satisfies
\[
                  K/m\ge 10^{-120}(1+Z/m)^{-2},
\]
where Z charges the largest total **actual** off-rail price in an X-end path. The cutoff conclusion at \(Z=O(H),\ m=\Omega(H)\) is the same as in [the repeated-tip theorem](repeated_unpriced_rails.md#1-setting-and-result), with either sublinear multiplicities or the individual cap \(H/8\). When making an X-to-X turn at \(z_y\), count only the two used arms, with no traversal of the tail.

## 2. Proof

The moment estimate [§2 there](repeated_unpriced_rails.md#2-the-weakly-ordered-list-estimate) uses one full crossing per target in a strictly ordered selection, and single-crossing prices within one group for the overrun estimate. It is unchanged. Strict pivot lists still charge their full prices.

In the last-Y case within a pivot block, take the pivot from first X to last Y at Y coordinate v. For a partner of coordinates \(x,y\) and the block's final X coordinate u, use the prescribed U,V choices of [the nonlinear proof](unpriced_rail_count.md#3-when-the-specified-y-end-is-last). At a tie \(y=v\), change the U choice to a turn through just the common center. Its price and the V price are now
\[
                 a_f+a_i+u-x,\qquad x+a_i+h_y .
\]
The paired difference \(a_f+u-h_y-2x\) distinguishes all ties at that pivot. The original formula \(p_f+u-2x\) distinguishes all untied partners. Therefore each block gives at least half its partner count in distinct differences. The loss of one in adding difference sets, summed over blocks, is still at most the pivot count.

In the first-Y case use exactly [the repeated-tip proof](repeated_unpriced_rails.md#3-descent-with-no-tied-end-penalty). All pivot comparisons after tie removal are between distinct groups. A singleton crossing menu has no target ties by the sign assumption. The use of three decreasing rungs and the charging of the resulting two monotone lists have no shared-tail issue. The smaller instances inherit the same type of data.

For clarity the initial discard of low prices requires a fixed-price bound in this model too. Here is a direct check that the common \(p_i=p\) sublist has at least \(10^{-18}m\) crossing lengths. Induct on m as in [the power-rail count](power_rail_count.md), with the same four ordered subcollections of size at least \(10^{-3}m\). A contrary count \(K<10^{-18}m\) permits the selections because one target group has at most K members. When the specified Y end is last, every consecutive triple of the ordered pivots gives a nonzero X detour change, using two distinct Y groups. The sum of the changes from disjoint triples can be tested on X before one final crossing. Hence there are at most \(3K\) pivots. Keep alternate nonempty partner blocks, using one spare between them. The preceding difference calculation gives at least \(10^{-5}m\) in \(|B-B|\), using the names A,B of the cited proof. Indeed \(\sum |T_i|\ge(10^{-3}m-3K)/4\), half is retained, the within-block difference count loses at most a factor two, and the total unit losses are at most \(3K\). Together with \(|A|\ge10^{-18}\cdot10^{-3}m\) by induction this contradicts \(K^2\ge |A|\,|B-B|\).

When the specified Y end is first, on every weakly increasing list of contacts \(x+y+p\) is strictly increasing. Thus at most K pivots, K pivot ties, and K weak prefix maxima need be charged in the corresponding tests. In the linkage construction of \(F_1\) a partner crossing menu after deleting ties cannot be a singleton with three or more members: there are no target ties, and equal single-crossing lengths at common price force strictly decreasing coordinates in the local prescribed axes, contradicting the decreasing-triple alternative. Drop partner blocks of size at most two, losing at most \(2K\) more. All remaining crossing menus have size at least \(10^{-18}|T_i|\) by induction and contribute at least half their sizes in excess. Hence \(|A|\ge10^{-18}\cdot10^{-5}m\). The unchanged running-maximum test gives \(|2B-B|\ge10^{-5}m\), contradicting \(K^3\ge |A|^2|2B-B|\). This proves the fixed-price assertion without any bound on the tails.

Now assume \(\epsilon=K/m\le10^{-120}\) and \((Z/m)\sqrt\epsilon\le10^{-10}\) and run the nonlinear descent, discarding prices below \(\epsilon^{-1/2}\). The fixed-price loss is at most \(10^{18}\sqrt\epsilon\,m\). In the last-Y case the retained difference bound still exceeds \(10^{-5}m\), even with the factor two just checked. All the other bounds of the descent therefore apply. The cutoff construction uses whole separate groups within the disjoint rectangles and its split at an X site does not break a traversal of a tail. This proves the claims.

## 3. A star application

Take a path and private subdivided stars with their distinct leaves on it, and suppose each branch to the center has an available power price. Cut the path into X and Y. From each straddling star take all feet on the larger side and one on the opposite side, passing to a common orientation. The latter branch supplies the shared tail. In a simple dyadic-free graph the sign assumption holds, since a coincidence uses the two initial branches and their rail interval to close at twice the larger branch power. This cycle never uses the tail. Thus the number of feet on the straddling stars is sublinear in a sparse window whenever every simple path in this union has price \(O(H)\) and the largest star size is \(o(H)\). One may replace that last condition by a bound \(H/8\) on all chosen two-arm prices. This is a test of all the contacts together at a cut. It is not a multiple use of a single center on one simple path.
