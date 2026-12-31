# An all-scale weight bound with the receivers on the traversed rim

31 December 2026 UTC. A finite use of [linked cycle traversal](linked_cycle_traversal.md). The pairing below permits arbitrary interlacing of the starts and their own receivers on the same rim. A second, private access to a linked base off the rim is required for the application. There is no assumption that all the distinguished sites are destinations off the rim.

## 1. Intervals avoiding their own labels

Suppose sites of a finite path of nonnegative length L carry different starts \(x_i\), each with a prescribed site \(y_i\) different from all starts. Give each start a positive weight \(w_i\) such that
\[
                  w_i\le \operatorname{dist}_P(x_i,y_i).
\]
The order used for an interval is the site order, even in case of equal metric coordinates. Permit a pair i,j if the closed interval between its starts misses **both** \(y_i,y_j\). Its profit is \(w_i+w_j\). Let B be the maximum profit of a family of pairs with mutually disjoint closed intervals. Then
\[
                        \sum_i w_i\le 9L+6B .                    \tag{1}
\]
In particular no factor logarithmic in the number of weight ranges is needed.

Here is the proof. Order the starts from left to right. On the first j starts write \(F(j)\) for the optimal interval profit there, \(F(0)=0\). Give each start site an extra toll \(F(j)-F(j-1)\), nonnegative. For any permitted \(i<j\), the total toll from i through j inclusive is at least \(w_i+w_j\), since the pair can follow an optimal collection through \(i-1\). Stretch the path by putting an interval for each toll at its site and locating the start at the center of that interval. The new total length is \(L+B\). Denote distances between its starts by d. A permitted pair has
\[
                            d(i,j)\ge (w_i+w_j)/2 .
\]
If \(d(i,j)<w_i/2\), the pair must therefore be forbidden. It cannot enclose \(y_i\), by the original length requirement, so it encloses \(y_j\).

Fix i. For all starts j to its right at distance less than \(w_i/2\), their own labels lie to their left, between i and j. Take these starts in order, starting with i as the predecessor of the first. For a current start k and predecessor j their distance is at least \(w_k/2\). This follows from the displayed inequality for a permitted pair. For a forbidden pair with \(j\ne i\), the label of j lies to the left of j, so the interval must contain the label of k, giving at least \(w_k\). For \(j=i\) we already proved the containment for k. Summing shows that this right neighborhood has total weight at most \(w_i\). The left one has the same bound.

On the stretched line choose intervals of radius \(w_i/4\) greedily from greatest weight, discarding later intervals with **intersecting interiors**. A discarded center charged to i has distance less than \((w_i+w_j)/4\le w_i/2\). The total charge including i is at most \(3w_i\). The surviving intervals are disjoint in length and lie within an extension of the stretched path of length at most \(L+B+\max w_i/2\le3L/2+B\). This proves (1).

## 2. From a pairing to truly private paths

Assume now that the \(y_i\) are distinct. A permitted interval may contain labels of other chosen pairs. Among a disjoint family of total profit B as in §1, direct an arrow from one pair to another if the latter's interval contains either label of the former. There are at most two outgoing arrows at each pair. The undirected conflict graph therefore has at most twice as many edges as vertices in every induced subgraph. A greedy five-coloring retains a color of profit at least \(B/5\) with no conflicts. None of its intervals touches any of its selected labels.

Take a simple cycle C in a graph G. Suppose C has nonnegative edge scores of total L and is score-maximal among simple cycles. At distinct starts on C outside a set of receiving labels on C we have mutually private proper C-ears with different recipients \(y_i\), of scores \(w_i>0\). Every ear score is at most each C arc score between its own tips, by the single replacement. Thus after cutting the cycle at any one edge, §1 applies to the path with the original budget L. It is enough that these individual inequalities hold, without global maximality.

Let W be a subgraph disjoint from C and the open ears. Suppose each considered \(y_i\) has an auxiliary path to a site \(t_i\) of W. Require these paths mutually vertex-disjoint, with distinct \(t_i\), missing C after their receiving sites, missing all open ears and meeting W first at their ends. If the \(t_i\) are node-well-linked within W, and every simple circuit of G has score at most U, then
\[
                            \sum_i w_i = O(L+U).                 \tag{2}
\]
Take the retained pairing above. Each pair has one simple path from \(t_i\) to \(t_j\), using their two auxiliary accesses, the two ears and the intervening section of C. Its weight can be taken as the profit of the pair, regardless of any extra steps on its accesses or on C. All these paths are mutually vertex-disjoint and miss W except at their tips. This is exactly why one must remove conflicts even between **different** permitted intervals. For at least ten such paths, [the weighted cycle test](linked_cycle_traversal.md#4-weighted-consequence-with-two-separate-bases-allowed) now gives \(B/50\le U\). Fewer than ten give \(B\le90L\) directly. Use (1). The completed simple cycle may use a receiving site between its incident ear and its one access. It never requires a simultaneous second visit along C.

One can instead assume a clipped circuit bill with J exceptional edges and remaining weight at most U, still with the single-replacement scores and path costs as specified. Every selected pair costs at most \(2L\) in its credited weight, so the right side of (2) becomes \(O(U+(J+1)L)\). With \(O(1)\) clipping as in [the circuit bound](clipped_routes.md#1-scope) this is again \(O(M)\) on the mixed rim, either using its score throughout or taking true price sums for ears known to meet the individual inequalities.

## 3. Distinct heavy labels in one decomposition

Use a [lean decomposition](https://www.math.uni-hamburg.de/home/diestel/papers/LeanTDs.pdf) of the off-rim W above. At a single bag the designated terminal sites in that bag are node-well-linked, by considering the two test sets at the same bag. Thus (2) holds **on every bag of one fixed decomposition**, for every admissible choice of one approach and one ear per distinct label to it. The number of labels of price at least D represented in a single bag is \(O(M/D)\) at score scale M, with the stronger sum bound across all scales. A weighted centroid bag gives this price bill on a balancing separator of W itself.

For the occupied-receiver bank in [individual clearance](individual_clearance.md#1-setting-and-conclusion), prescribe one offered route of greatest score at each selected label, maximizing over its different starts. Their open supports are private. Whenever each label has a **second** arm with a logical interior site, its first step away from the label on that other arm can serve as the auxiliary access, ending at an off-rim neighbor. Indeed the chosen second arms are disjoint outside their labels from every price ear, and these neighbors are distinct. One may use as W the whole logical graph off C and off the open price arms. Other unused arms can remain. Alternatively use any farther base off the supports using initial portions of the auxiliary arms. Membership of the tips in a single bag is only required for the subset whose prices are being summed.

The [sublinear treewidth conclusion](sublinear_opening_treewidth.md) and the [root extension](unqualified_treewidth.md) give such a decomposition of W with \(o(M)\) sites per bag in the stated ordinary settings. The bill conclusion for a bag can be stronger than this cardinality alone. It is one bill per different label, not a bill per repeated arm. A second arm with no interior logical site does not by itself give the indicated auxiliary access. A graph with the receivers still on C cannot be treated as a disjoint W without an additional argument.

[Checks](check_occupied_weighted_pairing.py) and [receipt](check_occupied_weighted_pairing.txt) run the interval scheduling and weighted local charge on all normalized start/receiver orders through five pairs, with sampled lengths, plus larger samples. They include the conflict coloring. They do not prove the graph or pricing inputs.
