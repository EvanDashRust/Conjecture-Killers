# Converting a short traversal into a path covering both rails

29 December 2026 UTC. A physical path construction under a perturbation hypothesis on rung locations. Repeated endpoints are allowed on the original traversal. They are not used twice on the output.

## Setup and conclusion

Take disjoint subpaths A,B of the original physical path P immediately above a price gap g of size \(\Omega(p)\), with the notation of [gap isolation](gap_isolation.md). Orient A forward and B backward along P, exchanging their names if convenient. The two coordinate intervals have lengths m,n, with
\[
                         m+n<g,\qquad m+n=O(p).
\]
A rung is a physical proper P-ear with one tip on each rail. Its price counts its own edges. More generally only the two elementary tests below are needed for the internal construction.

* Joining distinct sites of either rail, internally off P, costs at least their distance on that rail.
* For two rungs of prices c,d with reversed strict coordinate orders, the sum of their two coordinate separations is at most \(c+d\).

The first is immediate by substitution on P. For the second, if the open interiors are disjoint, the original P order of the four tips interlaces. The saving by reversal is the separation sum minus \(c+d\). A positive value would be below g. If the rungs meet on their open interiors, use an interior meeting to join the A tips and separately the B tips, erasing loops. Their two lengths total at most \(c+d\). Apply the first test.

A **short traversal** here means motion from coordinate zero on either rail to the far end on either rail using rungs and within-rail moves, of total price \(o(p)\). Moves can go backward. Charge the absolute coordinate change for each within-rail move. The initial and final positions may thus be perturbed by \(o(p)\) at either end. In particular a real \(o(p)\)-path meeting P only on these two rails gives such a traversal if it starts and ends near the respective ends. Split it at P contacts and apply the first test. We may also use numerical motions framed this way, but every rung must be an actual proper P-ear. The number of rung occurrences is \(o(p)\) since each costs at least one.

Use the following perturbation input on either rail. For any family of disjoint open intervals of lengths \(L_i>0\), of total length \(O(p)\) and number \(o(p)\), and any fixed \(0<\delta<1/20\), all but \(o(p)\) **total length** admit a rung of price \(o(L_i)\) uniformly starting between \(2\delta L_i\) and \(3\delta L_i\) before the right end of that interval. Equivalently it suffices to require the conclusion with any fixed positive price tolerance times \(L_i\), followed by a diagonal choice. The opposite tip must lie on the other rail. There is no requirement that these candidate rungs be disjoint. In fact we need the input only on the specific families in Section 2 below.

With these hypotheses there is a simple passage covering all but \(o(p)\) edges of the two rails in total, with \(o(p)\) extra edges off them. The passage is increasing on each rail. With free choice of entry and exit rail, its initial and final sites are the respective ends of the chosen rails. Prescribed entry and exit are possible with the buffer condition in Section 4.

## 1. Ordering the switches

List all rung occurrences of the short traversal. A rung of price \(c_i\) meets coordinates \(a_i,b_i\). Order the list temporarily by nondecreasing \(a_i+b_i\), breaking ties arbitrarily. For every pair \(i<j\) in that order,
\[
                      a_i-a_j\le c_i+c_j,\qquad
                      b_i-b_j\le c_i+c_j .
\]
Indeed a strictly positive left side implies a strict inversion on the other rail, so the second test applies. Put
\[
     A_i=\max(0,\max_{t\le i}(a_t-c_t)),\qquad
     B_i=\max(0,\max_{t\le i}(b_t-c_t)).
\]
These new coordinates are nondecreasing, on the original coordinate intervals, with \(|A_i-a_i|,|B_i-b_i|\le c_i\). Use them **only for bookkeeping**. The original traversal in its original order still costs \(o(p)\) since each adjusted rung contributes at most \(2c_i\) of extra rail motion.

Remove descents in the traversal order at no additional cost. Suppose the first decrease in switch indices is \(i\to j\), with the index just before i denoted l, or a fictitious zero at the two left ends. If \(j\ge l\), remove the two switches i and j. The point at j on the rail entering i lies between those at l and i, so going directly from l to the switch after j costs no more than the two old movements on this rail, by the triangle inequality. Treat the final endpoint as a switch position when necessary. If \(j<l\), remove l and i instead. The new direct movement to j costs no more than the old movement to l plus the movement from i to j, since l is between j and i. In either case the opposite rail movement and two rung prices disappear. Iterating leaves strictly increasing switch indices. Positions can still coincide physically, so this is not yet the output path.

## 2. Long intervals and their interior rungs

Relabel the ordered list after those removals. Append fictitious positions at both left ends before it and both right ends after it, of cost zero and unchanged coordinates. Between each pair of successive positions, the short traversal pays the coordinate increment on one rail. Call the **other** increment \(L_i\), with its rail \(R_i\) and open interval \((l_i,r_i)\) of those coordinates. The intervals occur in their rail orders and are disjoint in their interiors on each rail. The rails of successive intervals alternate. With \(s_i\) the sum of the two bounding rung prices and the paid increment,
\[
        \sum_i L_i=m+n-o(p),\qquad \sum_i s_i=o(p).
\]
A bounded list or an empty list of true switches is included in this calculation.

Ignore intervals with \(L_i\le\epsilon_p^{-1}(1+s_i)\) for \(\epsilon_p\downarrow0\) sufficiently slowly. The ignored total is \(o(p)\), since the interval count is \(o(p)\). All retained intervals have \(s_i=o(L_i)\) uniformly. The original contacts bracketing each one are within \(o(L_i)\) of its ends on \(R_i\), and their two positions on the other rail differ by only \(o(L_i)\). The latter positions need not be distinct or in increasing order.


### The reference positions may be required to have bounded overlap

This paragraph is needed only when proving the perturbation input. Assume the initial short traversal came from a simple physical path. Then each actual site of either rail occurs at most twice as a rung tip (the two passages might switch there with no intervening rail edge). Removing a subsequence never increases this count.

Before requesting perturbations make one additional deletion of bands. Put \(K_p\to\infty\) slowly enough that \(K_p\sum c_i=o(p)\). For each adjusted switch coordinate on **either** rail, discard the bands on its own rail whose central half meets the interval of radius \(K_p c_i\) about that coordinate. Use the original surviving families of bands throughout. The switch is outside the open band, so each such band has length at most \(4K_pc_i\). For one switch and rail all affected bands lie within \(5K_pc_i\) of the switch and have disjoint interiors. Thus the additional discarded length is \(o(p)\). This deletion does not change any of the references or the bookkeeping traversal.

For a retained A band the two actual bracketing A coordinates are within \(o(L_i)\) of its two ends, with prices \(o(L_i)\), and bracket every fixed fractional interior portion for large p. Their opposite B coordinates are weakly increasing, since a strict inversion would cost at least \(L_i-o(L_i)\). The same holds with A and B exchanged. For two retained A bands with a third retained A band strictly between, the actual B coordinate of the earlier right bracket is at most that of the later left bracket. Indeed the intervening central half separates the two adjusted A coordinates by more than \(K_p\) times the sum of the bracket prices. The original coordinates still differ by more than the sum of their prices, forcing this order. Comparisons to the two fictitious end coordinates simply use the rail bounds.

Consequently a fixed B site can be in at most four of these closed B intervals. Pass to every other straddling A band. For each two consecutive retained straddles in this sublist the earlier right and later left brackets would both have to be that B site. Three straddles in the sublist would require at least four distinct true rungs with that B tip. Indeed distinct A bands never share a bracket, since the bookkeeping rails alternate, and none of the inner brackets is fictitious.

Between two A bands with at least eleven retained A bands strictly between them, there is a genuine intermediate switch with B tip **strictly** between the earlier right and later left B brackets. Take the left brackets of the second, fourth, sixth, eighth and tenth intervening bands. They lie in that closed B range, with at most two per site. Hence at least one avoids both bounding sites. Its price is \(o(1)\) times the A separation of the two original bounding bands, uniformly, by the length of its own intervening band and the filter at the central halves. The statement remains valid for any sublist. For a tested point in a fixed fractional subband, both brackets of its own band are at A distance \(O(L_i)\), with original prices \(o(L_i)\). No claim about the cost compared with a much smaller B separation is needed.

### Choosing new rungs

Use the perturbation input at a fixed \(\delta\), omitting another \(o(p)\) total length. For each remaining interval choose the permitted actual rung, with tip
\[
                    r_i-3\delta L_i\le x_i\le r_i-2\delta L_i
\]
on \(R_i\), its price \(q_i=o(L_i)\), and the other tip \(y_i\). Its opposite tip lies between the two **original** positions of the bracketing switches on that rail, in increasing order. Indeed its \(R_i\) coordinate is separated from each of their actual tips by at least \(\delta L_i\), precluding a strict inversion with either of them. At a fictitious endpoint the required inequality follows from the bounds of the rail. In particular for the **adjusted** right-hand opposite coordinate \(v_i\) we have
\[
                            |y_i-v_i|\le s_i .
\]
The chosen rungs and the old traversal are not to be installed together.

## 3. Removing interference without a scale-ratio condition

The uncertainty interval \([v_i-s_i,v_i+s_i]\) might reach very far into a much smaller next interval. Use all choices of Section 2 at once. For each i discard all opposite-rail intervals j whose core
\[
                     [l_j+\delta L_j,\ r_j-\delta L_j]
\]
meets this uncertainty interval. The point \(v_i\) is outside the **open** interval of every such j by the adjusted order. Thus \(L_j\le s_i/\delta\). The entire intervals thereby discarded are disjoint on their rail and within \(s_i+s_i/\delta\) of \(v_i\). This costs \(O(\sum_i s_i/\delta)=o(p)\). We do not restart the ordering after discarding intervals. In particular this calculation needs no bound on the ratio of lengths of adjacent retained intervals.

For surviving opposite-rail indices \(i<j\), the tip \(y_i\) lies strictly before the core of j, and \(y_j\) strictly after the core of i. The candidate rungs are now pairwise disjoint on their open interiors. For two choices on the same rail, their \(x\)-separation is at least \(2\delta L_i+(1-3\delta)L_j\) in the earlier-to-later order. For opposite choices, the two separations are at least \(\delta L_i\) and \((1-4\delta)L_j\) by the core test. In either case one separation exceeds \(q_i+q_j\) for large p. An interior meeting contradicts the first elementary test. The unused candidate rungs may still share tips on the side opposite their starts.

Process the surviving intervals in order. Start on the first interval's rail. Traverse each interval at least from \(l_i+\delta L_i\) through \(r_i-3\delta L_i\). At successive intervals on the same rail, simply continue. When the next interval is on the other rail, switch at the chosen rung of the **last** interval before the change. Its arrival on the new rail is before the new core and after every earlier core there, by the preceding calculation. All departures were themselves inside their own cores. Hence the motion is strictly forward on each rail, with no repeated tip. Finish at the far end of the last rail. If no interval survives the two lengths already total \(o(p)\) and no positive-length conclusion is needed.

The actual path has used at least
\[
                         (1-4\delta)(m+n)-o(p)
\]
rail edges. Its off-rail cost is at most \(\sum q_i=o(p)\). Taking \(\delta\downarrow0\) sufficiently slowly proves the assertion. It is important that we kept all retained intervals. In particular the original short traversal may have switched twice in a row at a single apex of one rail. The constructed path never does so.

## 4. End and support conditions

One may prescribe the entering and exiting rail with a little room at each end. For example assume that after trimming a total \(o(p)\) of the two rail lengths from their ends, the hypotheses hold in the remaining box and there is one extra rung at each end inside the discarded strips. Require that the extra rungs have price \(o(p)\), miss the open interiors of all used internal rungs and one another, and meet both rails strictly between the corresponding original and trimmed ends. Then the initial and final pieces of straight rail and optional extra switches give any prescribed orientations between a left and a right end, with no visits to either unused endpoint. All errors are still \(o(p)\). One may first use fixed positive margins times p and let them tend to zero sufficiently slowly. At fixed margins, if the extra rungs have price \(o(p)\) and their tips have positive normalized separation from the trimmed rails and from one another, their disjointness from the interior choices and each other follows by the first elementary test.

The same construction applies to trimmed subboxes with their own short traversals and interior perturbations. In particular if the usable trim margins at the two ends can be chosen small positive fractions of p, one may ensure a strictly positive loss of arbitrarily small normalized size. For example at the left end let the nearer optional switch have both its coordinates between \(\eta p\) and \(2\eta p\), and start the internal calculation after \(3\eta p\) on each rail. Whether or not the optional switch is used, the unused left endpoint's first \(\eta p\) rail edges are omitted. The corresponding upper bound on the loss is just the total size of the trims plus the internal error. These endpoint assertions require the indicated availability of such rung locations and boxes. They are not deduced for arbitrary prescribed positions of a correspondence.

No cross-strip disjointness is inferred from separate input hypotheses. One sufficient test for finitely many boxes is that any internal rung of one box and any of another, both at the price cutoffs used, would have two tips at positions of P separated by more than their summed prices but less than g. An interior intersection would immediately violate the gap. More generally an extra simultaneous-support condition may be supplied separately. Endpoint buffers alone do not imply it for widely separated boxes.

This is a written conditional argument. [Finite controls](check_corridor_conversion.py) and their [receipt](check_corridor_conversion.txt) cover the ordering, tie removals and interval filter with explicit examples.
