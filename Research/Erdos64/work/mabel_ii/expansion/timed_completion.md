# Transporting the local choices along the linkage

2 January 2027 UTC. Complete [the short-linkage test](timed_linkage.md#1-result). We make a finite random choice of permutations. It selects **one path** at the end. In particular, the temporary family is not required to be a disjoint linkage after a swap.

## 1. One update

Suppose \(H\ge n^\epsilon\) for a fixed \(0<\epsilon<1\), with \(M=M_j\ge jH n^{-o(1)}\). Put
\[
     \delta=\epsilon/1000,\quad L=\lfloor n^\delta\rfloor,\quad
         q=\lceil n^{\delta/4}\rceil,\quad K=L^5,\quad W=KL .
\]
Use full time intervals of length L grouped in consecutive blocks of K intervals. Do nothing on the final tail of length less than W. Reset the following process at the start of each block.

Run one trajectory on each incoming rail. At the start of a block, every trajectory is called unserved. Let \(x_i\in[0,1]\) be the probability that the trajectory currently at rail i is still unserved. The initial values are one. On the [transition graph](timed_linkage.md#2-time-intervals-rails-and-local-connections) in the next interval assign weights
\[
          w_{il}=|x_i-x_l|\quad\text{on ordinary edges},\qquad
          w_{il}=\max(x_i,x_l)\quad\text{on active edges and loops}.
\]
When both types are possible use the active type. Take a greedy matching in decreasing weight order, permitting loops consuming their one vertex. Let E be the sum of the squares of its weights. At an ordinary matched pair use an independent fair choice between staying and swapping via the ordinary connection. At an active matched pair always swap using the lower choice on the activated connection, in opposite directions on the two trajectories. On a matched loop take the lower replacement. Call each such active traversal served for the rest of this block. Unmatched rails stay. Membership in the matching depends only on the probability vector, not on the sampled choices.

On an ordinary matched pair this averages the two coordinates. On a matched active pair or loop it zeros the affected coordinates. Hence
\[
          \sum x_i^2-\sum (x_i^{\rm new})^2\ \ge E/2,\qquad
                            \sum_{\rm block} E\le2j .            \tag{1}
\]

In this interval with counts \(l_i\) we have
\[
          \boxed{\sum_i l_i x_i\ \ll\
                  1+z+r_0 f_I+r_0 q(jr+L\sqrt{jE}).}             \tag{2}
\]
For \(0<t\le1\) use \(J=\{i:x_i\ge t\}\) in [the local estimate](timed_linkage.md#3-expansion-or-a-supply-of-concentrated-arms). To cover crossing edges and active edges within J, take both ends of each chosen matching edge f that was responsible for such an edge e. Responsibility means e itself if chosen, or a first previously chosen incident matching edge, so \(w_e\le w_f\). This covers e at the common endpoint. For a fixed f, the values t on which it is needed have measure at most \(5w_f\). An ordinary crossing edge has t within \(w_f\) of the value at one of the two ends of f. An active edge requiring coverage has \(t\le w_e\le w_f\). The same covers a loop. Thus the integral of the cover size is at most \(10\sum_f w_f\le10\sqrt{jE}\). Integrating the local estimate proves (2).

## 2. Physical paths and the lost lengths

We check that the update rules are legitimate for single trajectories. On any rail use the contiguous part whose whole site durations belong to the current interval. At an ordinary or activated swap use the original prefix to the chosen contact and then the connector and the other rail's suffix from its own contact. A trajectory swapping in the other direction does the reverse connector, with the complementary rail portions. Both old segments can be retained between them. A loop replaces one old portion of length at most r. Each trajectory enters and leaves the interval exactly once. Empty rail portions or a long site duration straddling several intervals simply carry the incoming trajectory until the next usable site. There is no change at a straddler.

These prescriptions define simple A-to-B paths **individually**. Within one interval at most one connector or change is used by that trajectory. Different time intervals use disjoint sets of changed sites since each site's duration is positive and must be contained in the interval. Old rail steps between them occur in the original order on the then current rail. In particular a site skipped across a long duration is not reentered. The alternatives of any one trajectory can be chosen independently: an off-rail site of a connector is confined to that time interval, and an alternative meeting an old rail internally is permitted only in its own replaced portion. There is no requirement on intersection between two different trajectories.

Charge old edges by the start time of the **head** vertex in the oriented rail. Use half-open time intervals for these start times. Include the new connector or replacement edges in the interval that requested them. A changed portion lies in its assigned interval and all edge groups are consecutive on a trajectory, including when a straddling vertex carries it across an empty group. Across the j trajectories old edges are retained once except for the loop replacements. Each interval therefore costs at most \(jr\) in lost old edges. Counting the old \(M-j\) edges, the sum of trajectory lengths is at least
\[
                    M-j-O(jrH/L)=(1-o(1))M.                     \tag{3}
\]
In one interval the length on an individual trajectory entering at i and leaving at l is at most \(l_i+l_l+r+2\), allowing one extra crossing time per rail. For an unserved incoming trajectory an ordinary swap may send it to a longer rail. With a cost \(O(1)\) in the following bound, the expected length used in the interval by trajectories still unserved **at block end** is at most
\[
             O\left(\sum_i l_i x_i+jr+L\sqrt{jE}\right).
\]
Indeed upper bound by those unserved just after the step. Active transitions contribute nothing. The incoming count is weighted by \(x_i\), and the outgoing count by the new vector. Relative to using the old vector also on the outgoing side, an ordinary pair changes the sum by at most \(L|x_i-x_l|\), and zeroing at active ends does not increase it. Use Cauchy–Schwarz over the matching.

Call a trajectory's edge group in a block active if it used at least one activated transition there. Such a window has length at most \(4W\) and an available increase of one by using just one of its alternatives. The tail is regarded as inactive. By (1), (2) and \(\sum_{\rm block}\sqrt{jE}\le j\sqrt{2K}\), the expected total length **outside active windows** is bounded by
\[
         O\left(jW+\frac{H}{L}(1+z+jr r_0 q)
                    +\frac{jH r_0 q}{\sqrt K}
                    +r_0 \sum_I f_I\right)
                    =o(M)+O\left(r_0\sum_I f_I\right).            \tag{4}
\]
Indeed \(W\le n^{6\delta}=o(H)\), \(q/L=n^{-3\delta/4+o(1)}\), \(q/\sqrt K=n^{-9\delta/4+o(1)}\), while \(z,r,r_0,jH/M\) are all subpower. The argument charges actual length. A count of steps alone would not control rails of very different lengths.

## 3. Closing a long trajectory

We claim
\[
                         \sum_I f_I\gtrsim M/r_0.                 \tag{5}
\]
Otherwise take a subsequence with the left side \(o(M/r_0)\). By (3) and (4) an outcome of the permutations has length \((1-o(1))M\) or more with \(o(M)\) inactive edges, summing over trajectories. Discard trajectories of length below \(n^{\epsilon/2}\), losing \(o(M)\) since \(M/j\ge H n^{-o(1)}\). Choose a remaining trajectory P of length m with \(o(m)\) inactive edges. We now use **only this one path** and its independent unit changes.

Join its ends in X by a shortest path Q of length \(d=n^{o(1)}\) using the original metric hypothesis on A,B. Split Q at successive P visits. The corresponding intervals of P edges cover P since the coordinates of the visits begin at one end and finish at the other. Take an inclusion-minimal subcover. Its edge multiplicity is at most two: of any three intervals covering the same edge the leftmost and rightmost in extent cover the third, or one covers another. For each selected interval count as unusable its inactive edges, any active windows cut at its ends, and any window whose chosen alternate visits an open site of the corresponding leg of Q. Each leg misses P internally. The alternate paths are disjoint off P because we selected one per block of a single trajectory. Thus the total unusable cost is at most twice the old inactive length plus \(O(dW)\), which is \(o(m)\).

Intervals shorter than \(n^{\epsilon/3}\) together cost \(o(m)\). Consequently one remaining interval has only a vanishing fraction unusable. It and the corresponding Q leg give a simple cycle on at least \(n^{\epsilon/3}\) edges with a fraction tending to one covered by **intact** active windows of length at most \(4W\). Their replacement paths avoid the rest of this cycle and one another's open supports. Apply [the physical survival test](expander_surviving_units.md#2-two-variations), for example at exponent \(\epsilon/4\) and window exponent \(\epsilon/100\). We have \(16\epsilon/100<\epsilon/4\) and \(4W=o(n^{\epsilon/100})\), so even the first edit proof suffices. That test permits only a fraction at most \(1/2+o(1)\), a contradiction. This proves (5).

## 4. What is forced at large marginal cost

Take the selected groups counted by (5). Across different intervals the starts and open supports are disjoint by time, and all last sites lie on rails. There are at most \(\sum f_I/q\le M/q\) different last sites since each group sends q arms to one site. Delete from the list every arm starting at one of these sites, at cost at most one arm per such site. Also drop any resulting group of size below \(q/2\), costing at most as many again. Thus \(\gtrsim M/r_0\) arms remain, all starts different and away from all the retained last sites, with their open supports disjoint. Each last site receives at least \(q/2\) of them. The final incident edges are different, since open supports are disjoint and the starts are also distinct. This proves [the concentration alternative](timed_linkage.md#1-result). It holds at any maximum degree.

In particular if \(\Delta(X)\le n^{\epsilon/5000}\), the tested combination \(H\ge n^\epsilon,\ jH/M=n^{o(1)}\) is impossible at large n. This numerical version uses the same subpower ambient inputs.

## 5. Choice of rank

For a feasible rank p and any fixed \(0<\lambda<1\), on an interval \(\lambda p<j\le p\) one can find j with
\[
                      j(M_j-M_{j-1})/M_j=O_\lambda(\ln(2n)).
\]
This follows by summing \((M_j-M_{j-1})/M_j\), which totals at most \(1+\ln M_p\le1+\ln n\) by monotonicity and the integral comparison. The number of indices exceeds or equals \((1-\lambda)p\). Every path of the chosen minimizing linkage has order at most \(M_j-M_{j-1}\), by deleting that path. Thus when \(\Delta(X)=n^{o(1)}\), H cannot be polynomial along any subsequence and the result follows. In fact for any fixed \(0<\epsilon<1\) one can use \(\lceil\lambda p\rceil\) paths of order below \(n^\epsilon\) already when \(\Delta(X)\le n^{\epsilon/5000}\).

If we start with any two terminal sets with the assumed subpower cross distances admitting a linkage of size p but none of size \(\lceil\lambda p\rceil\) through that order, the same choice of j yields (5) with \(M\ge p n^{\epsilon-o(1)}\). The original linkage itself uses each rail vertex once. The large number of paid approaches uses actual different starting sites and individual unit choices, without a claim that many of the approaches ending together belong to one simple cycle.

The [finite checks](timed_linkage_check.py) and [receipt](timed_linkage_check.txt) test gate times, mixed changes, the integral cover argument, the squared loss and the extraction of actual simple paths. These are checks of the indicated interfaces. The time estimates above concern the whole graph, with no application of the metric input to a large arbitrary deletion.
