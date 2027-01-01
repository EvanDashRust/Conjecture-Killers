# A linear packing or a growing number of switches on a linear family of arms

1 January 2027 UTC. This strengthens [growing prices](shared_large_arms.md) using [connectivity of adjustable label pairs](shared_label_connectivity.md). The logarithmic division in the first alternative is unnecessary when no bound on the length of an approach relative to the adjustable portion is demanded.

Let H be simple, 2-connected and dyadic-free, of order at most \(2N\), under the numerical one-defect comparison strictly below N. Prescribe a simple cycle S of length \(m\to\infty\), and suppose the number z of sites below degree three in H is \(o(m)\). After extraction on any input sequence one of the following holds.

* There are \(\Omega(m)\) disjoint simple paths between distinct S sites, internally off S, each traversing a whole genuine ordinary body with a unit adjustment. The adjustable supports are disjoint as in [the one-switch selection](radial_near_arms.md#2-marking-one-switch-interiors-and-taking-the-cut).
* There are \(\Omega(m)\) simple arms from different sites of S to a set Q of \(o(m)\) actual labels, with all supports disjoint except at final labels. Open parts miss S and Q. On **each** arm a number \(r\to\infty\) of pairwise disjoint copies of one ordinary type of bounded absolute order can be varied independently. The copies of one arm are oriented alike. One may keep the same type across the arms by finite pigeonhole. Its length set contains an integer interval of width at least r. One can require at least two arms per used label.

In particular in the second case, if S is a longest cycle and a linear number of arms end outside S, [the top interval conclusion](shared_longest_rail.md#1-result) applies. The maximum price of each arm is at least r. We do not deduce that many arms have these off-cycle labels.

## 1. Flagging large nonqualifying components

Take the disjoint-path test through the minimal shore interiors of [the one-switch proof](radial_near_arms.md#2-marking-one-switch-interiors-and-taking-the-cut). Pass to the first alternative or to a subsequence with packing \(o(m)\). The stated transversal theorem gives Q of order \(o(m)\). Take its return core R in \(H-Q\), including all of \(S-Q\). Every site off S in R lies internally on a path between surviving S sites. Components outside R in \(H-Q\) meet R at at most one attachment. Let D consist of **all** sites v of R with some such hanging component and choose one \(V_v\) at each. It has a Q neighbor by 2-connectivity. There is no fold test at this step.

For fixed positive integer r call v good when a path from v to a real Q site, open interior in \(V_v\), gives the r copies above with every port inside \(V_v\). For some fixed \(B_r\), all but \(o(m)\) nongood v satisfy \(|V_v|\le B_r\).

Indeed consider just the list I of nongood v with \(|V_v|>B_r\). Take the actual subgraph on all these \(V_v\) with Q and the sites of I restored, and the labels \(Q\cup I\). The low count of this graph is at most \(z+|Q|+|I|\). The labels of \(V_v\) split into v and its Q labels with no qualifying crossing. Every site of \(V_v\) is on some crossing path. One can merge the latter labels to one end and insert a formal edge to v. The completion is 2-connected since after an open site is deleted every part still reaches a terminal by 2-connectivity of H, and either terminal alone can be removed. Take a path through the requested site and restore its actual last label.

Apply the arbitrary-connectivity through-core estimate of [the label theorem §1](shared_label_connectivity.md#1-the-statement). It gives
\[
                 \sum_{v\in I}|V_v|
                      \le C_r(z+2|Q|+2|I|+2).
\]
The labels and damaged count are measured on this restricted list. Its order is at most \(2N\). Taking \(B_r>4C_r\) gives \(|I|=o(m)\), even if the total count of all attachments is much larger than m. This is why a loss for each failed single-label fold, or a sum over possible powers, is avoidable.

## 2. The localized line argument with no folding

Use \(H_0\) induced on Q, R and all the selected \(V_v\). All its sites outside Q and old low sites have degree at least three. At a base v use the chosen group and two incidences of R, or at v on S use the two original cycle neighbors in \(R\cup Q\). Sites off R in the groups have all their H incidences. No cap is needed on their number of edges to their base.

For any fixed r, a subset U of R avoiding good v and the exceptions I of §1 has
\[
                            |U|\ll_r m+|\partial_R U| .
\]
This follows exactly from [the boundary induction](shared_large_arms.md#2-a-local-size-bound-after-excluding-large-arms). Every selected group at a base in U now has order at most \(B_r\), and reaches Q. On restoring the whole groups, marks, Q and the exterior of U in R, every site far from those labels has all its H incidences, avoids the minimal shore interiors, and admits the same embedded-loss comparison. No bound on degree at a base was used there. Also (5) of [the near-arm proof](radial_near_arms.md#4-expansion-away-from-the-successful-attachments) holds here with D the full attachment set and E empty. Its proof is on U disjoint from D, and then there is no hanging loss at its sites.

Take a subsequence with limits of all the ratios of maximum disjoint path counts from \(S-Q\) to good v divided by m, for each fixed r. If the infimum of these limits is zero, at each fixed positive integer j choose \(r_j\) so a Menger separator off which no good site can be reached has order at most \(2^{-j-1}m\) eventually. Add also the \(o(m)\) exceptional sites at that \(r_j\). The reachable components from the surviving S sites in R now have order \(O_j(m)\). Restore their selected hanging groups. This still costs \(O_j(m)\) sites. Every missing exterior neighbor is in Q or the indicated separator. Only \(|Q|+2^{-j}m\) of the prescribed cycle sites are missing.

This is precisely the localization in [the line argument](shared_large_arms.md#3-a-single-coefficient-at-every-cap-on-a-subsequence). The oriented path on S with one edge omitted yields a limit with no mark. But at one sufficiently large fixed j the small-boundary prohibition away from D gives linearly many disjoint approaches to D inside the reachable region. A fixed positive proportion are short by its order bound. Their final groups have order at most \(B_{r_j}\), bringing the starts within bounded distance of marks. This is the same contradiction.

The limiting infimum is positive. Along a slow diagonal choose \(r\to\infty\) and linearly many disjoint approaches to good v. Trim each to its last site on S. Restore the chosen exterior arm from that v through its own \(V_v\). Each such open component has just its specified attachment in R and all the copies are wholly inside it. Thus the stated real simultaneous choices hold, even at repeated final labels. Singleton labels cost only \(o(m)\) arms. The assertion gives no simultaneous physical cycle using several arms at one label.

The finite interfaces are tested by [the label restoration checks](shared_label_check.py) and [the localization controls](shared_longest_check.py). The subsequence and embedded-loss arguments are written proofs.
