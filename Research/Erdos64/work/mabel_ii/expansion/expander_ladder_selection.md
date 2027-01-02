# Several short traversals yield one nearly complete longitudinal path

2 January 2027 UTC. This is an alternative to [the fine-scale rung perturbation](metric_jump_bands.md). It uses several short crossings but **no lower bound on the length of an individual coordinate increment** in terms of any generator scale. The cost of very short increments is charged to the crossings themselves.

## 1. Data

Take the two real rails A,B of positive limiting lengths in an isolated trim, oriented as in [the crossing proof](metric_jump_crossing.md). Let \(g\to\infty\), both lengths \(O(g)\), and their sum below g. A rung is a simple passage from one rail to the other whose open part misses P. A rung record has integer coordinates \(x,y\) and cost p in edges. We use just two physical facts from [the conversion setup](../../astra63/corridor_conversion.md#setup-and-conclusion):

* Every simple path between different points of the same rail otherwise off P costs at least their coordinate separation.
* For any two rungs with strict opposite order in the two oriented coordinates, the sum of their two absolute separations is at most the sum of their prices.

The second applies across different routes too, even when two open interiors meet. In that case use their respective approaches to a common open site, as in the cited proof. Distances between the rails refer only to the stated rung costs. Do not identify coordinates of different rails.

Fix K. Assume K lists of real rungs, each coordinate nondecreasing on each list. Put the two first rail ends and the two last ends into each list as fictitious corner positions. Require
\[
                    \sum p+\sum\min(\Delta x,\Delta y)=o(g)    \tag{1}
\]
on every list, including gaps to its two fictitious corners. Require also that each actual rail site is a rung tip in at most \(\nu\) of the lists, \(1\le\nu\le K\). It can be repeated within one list.

For example K short simple physical traversals meeting P just in the two rails and reaching the two paired ends up to \(o(g)\) give these ordered lists by [the disjoint interval selection](jump_ladder.md#2-ordering-with-a-total-error) separately on each path, with [the corner check](metric_jump_core.md#5-a-restriction-on-any-such-instance). No disjointness of the traversals is needed. A bound on the number of traversals using each site as a tip transfers to their sublists.

When \(K>\nu\) there is a simple longitudinal passage, increasing on each rail, using all but \(o(g)\) of their summed length and \(o(g)\) additional rung edges. Its entering and leaving rails are free. In particular [sparse deletion at bounded degree](expander_ladder_persistence.md#4-different-switch-sites) supplies the needed route lists already with \(K=2,\ \nu=1\).

## 2. One ordered reference over all the lists

Include the two common fictitious corners at price zero. In increasing order of p, starting with those corners, keep the closed real interval
\[
                           [x+y-p,x+y+p]
\]
of each rung of the union if it misses all retained intervals. Associate each rejected record to a conflicting retained one at no larger price. This is the [ordering calculation](jump_ladder.md#2-ordering-with-a-total-error), now on the union. In sum order the retained coordinates \((X_i,Y_i)\) are nondecreasing in each coordinate: a strict inversion would violate the second physical fact since the two retained sum intervals are disjoint. Each original rung e is projected to a retained index \(\pi_e\) with both coordinate errors at most \(2p_e\), by the inversion bound or the sum difference. End corners project to themselves.

For a gap i between consecutive retained positions define
\[
                      L_i=\max(\Delta X_i,\Delta Y_i)
\]
and select the interval of this length on its own rail, choosing a side at a tie. Call these bands. The summed smaller increments are \(o(g)\). To see this follow any one of the original lists in its original order, using just its projected positions. Every reference gap is crossed, since the two corners are fixed. On a projected step the sum of the smaller increments of all gaps crossed is at most the smaller of the two absolute net coordinate changes. This holds even on a backward step by monotonicity of the reference, and the sum over these steps is bounded by (1) plus four times the total rung price. Thus the band lengths sum to the two rail lengths up to \(o(g)\).

Fix \(0<\delta<1/20\). In band i take its closed core after trimming \(\delta L_i\) from either end. Choose \(Z\to\infty\) slowly enough that \(Z\sum_e p_e=o(g)\) on the union. For each true rung on either rail, discard bands of that rail whose core meets the interval of radius \(Zp_e\) about the rung's actual tip. The corresponding projected tip lies outside the open band, so a discarded band has length at most \((Z+2)p_e/\delta\). All such bands for this one tip lie in an interval of length \(O_\delta(Zp_e)\). Interiors are disjoint on a rail, hence the total lost length is \(o(g)\). Discard also bands of bounded size if needed for rounding, since there are \(o(g)\) records.

Consequently every original rung, on the rail of a surviving band, has its true tip on the side of the core indicated by the projected index, at distance greater than \(Zp_e\) from the core. In fact changing side would force a displacement larger than its allowed \(2p_e\). For every original list the cut between its rungs before and after a fixed core is therefore well-defined. It comes between consecutive records of the list with corners included. As the band index increases, the cut can only move forward: each before/after classification uses the **same** index \(\pi_e\) for both rails. We do not need global monotonicity of the individual projection errors.

Also omit the bands whose cores touch margins of \(\delta^2g\) from either rail end. Each such band has length at most \(\delta g\); disjointness bounds the total cost by \(O(\delta g)\). This step only ensures that a switch will not require an unused end of the physical trim.

## 3. A set of K options at every change of rail

For any original list and any gap on that list, group the surviving bands whose cuts are at this gap. Their A cores lie inside the A coordinate gap between the true endpoints, and their B cores within the B coordinate gap. End gaps with a fictitious corner satisfy the same statement. Discard all bands of the color with smaller **summed length** in this group, breaking ties arbitrarily. Their total is at most
\[
                         \frac{\min(\Delta x,\Delta y)}{1-2\delta}
\]
using disjointness on each rail. Perform the discards for every list, at combined cost \(o(g)\) by (1). The reference order is unchanged. Now any two surviving bands of different colors have **strictly different** cuts on every list.

Make runs of successive surviving bands on the same rail in reference order. Between each two consecutive runs, take one candidate rung from each list between the cuts of the last band of the first run and first band of the next. This is a real rung since the cuts are distinct and the corners are at the two extremes of the lists. It is strictly after every core in the first and earlier runs and strictly before every core in the next and later runs, compared on each core's own rail. The candidate rungs belonging to one original list occur in its original order.

These rungs have no trim endpoint as a tip for sufficiently large g. For example at a change from A to B, the A position is beyond the initial A margin and the B position before the final B margin. Any limiting boundary tip would have its partner at the corresponding boundary, by isolation and the two interior approximations. The two margins prevent either such pair. All prices of candidates are \(o(g)\) by (1).

## 4. Every next choice has a strict predecessor

At two consecutive changes, the intermediate run has a core on one rail. Thus **every** earlier choice is strictly before **every** later choice on that rail. Its separation from the later choice exceeds the sum of their two prices, by the filter in §2. The second physical test then forces weak ordering also on the other rail, even between different lists. There are at least two different values on that other rail among the earlier choices, since \(K>\nu\). Hence **each** later choice admits at least one strictly smaller earlier choice on both rails. Choose from last to first. This gives strict increases on both rails throughout. In particular it suffices to have two different tip values on the rail in question at every earlier choice, without any further surplus.

## 5. Simplicity on the physical rails

Start at the actual beginning of the first run's rail, use the selected switches in succession and finish at the actual end of the last run's rail. Their positions increase strictly on each rail by §4. The open parts of any two chosen rungs are disjoint: there is a core between the changes in the reference order. On its rail the two true tips straddle the core, at distances above \(Zp_e\) and \(Zp_f\) from it respectively. An open meeting would give an off-P path between those tips at cost at most \(p_e+p_f\), contrary to the same-rail test. This checks simultaneous use even when the original short traversals met at many off-rail sites.

The lifted route is one simple physical path. It uses the core of every run in full, and every change has been made away from the unused endpoints. Its added price is at most the summed cost of all K lists, \(o(g)\) at fixed K. The combined loss is at most \(O(\delta g)+o(g)\), including rounding. Taking \(\delta\) down to zero sufficiently slowly gives the conclusion. Repeated use of the same physical hub as a switch tip in every list is still an obstruction.

[Finite checks](expander_ladder_checks.py) test 2,332 strict predecessor steps with ties within the original lists, 6,334 list gaps and 120 simple lifted paths. [Receipt](expander_ladder_checks.txt). These are controls of the finite geometry, not tests of the limiting comparison inputs.
