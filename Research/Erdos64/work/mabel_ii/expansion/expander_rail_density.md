# The number of short activated approaches from any positive fraction of a path

2 January 2027 UTC. This extends [the two-order distance estimate](expander_rail_distance.md) to an arbitrary placement of the starts and gives a tradeoff with the actual maximum landing count. In the subdivisions we charge both the order of a donor fragment and its **number of arrivals**. The high landing count is then needed only for a single site or for one endpoint cut by a bypass.

## 1. Statement

Take a simple dyadic-free X with the hypotheses of [the cycle density test](expander_donor_density.md). A simple path P of m edges has at least \(cm\) distinct internal sites offering activated arms to a list of disjoint external donor paths, with the separation conventions of that test. Here \(c>0\) is fixed, the two consecutive prices of each arm are at most \(n^{o(1)}\), and the donors have total order at most \(m n^{o(1)}\) with \(n^{o(1)}\) different paths. Let b count the greatest number of arms to any single donor vertex, using only one arm per start. Put \(d=d_X(P_0,P_m)\). Then
\[
                         \boxed{\quad m\le d b\, n^{o(1)}.\quad}   \tag{1}
\]
The same result holds for disjoint supports of more general types if their two options obey these hypotheses; a private network is one way to obtain them. The count b tests an **actual** degree since the last incidences of the arriving arms are different.

In particular if \(m/d\) is polynomial then one actual donor site must receive \((m/d)n^{-o(1)}\) or more arms. No monotonicity, shortest-path condition on P or local density in P intervals is required.
## 2. The local exclusion

Suppose \(m\ge d b n^{8\eta}\) on a sequence for fixed \(\eta>0\). Set \(A=m/d\), so \(A\ge n^{8\eta}\). We may assume \(c\le1\). Use the [cycle density bound](expander_donor_density.md#1-result) with length exponent \(3\eta\), density \(c/1000\) and landing saving \(\eta/10\), and let \(\delta>0\) be its allowance on donor order and count. Fix \(0<\alpha<\min(\eta,\delta)/100\).

In a current interval of N **sites** of P with \(N\ge A n^{-3\eta}\), suppose each original start there has a destination on a current list of at most \(n^{5\alpha}\) disjoint donor fragments of total order at most \(N n^{\alpha/4}\). Use
\[
              t=\lfloor N n^{-\alpha}\rfloor,\qquad
                              u=\lfloor N n^{-2\alpha}\rfloor.
\]
On each donor fragment give every site weight one plus the number of starts of this current interval ending at it. The maximum weight is \(1+b=o(u)\). Partition each fragment in order into disjoint consecutive pieces of weight at most u, taking each as long as possible.

No two starts landing on one such piece can bound an interval of at least t sites with a proportion at least \(c/100\) of starts. Otherwise close this interval by their two arms and the donor portion between their tips. It is a simple cycle of length between \(t-1\) and \(N+u+n^{o(1)}\). Remove the entire donor piece, losing at most u of the starts. The remaining arms at internal positions still avoid the cycle off their starts. The remaining donors have total order at most \(N n^{\alpha/4}\), with at most one more fragment. Their volume and count satisfy the cycle bound at this length, and \(b\le A n^{-8\eta}\) satisfies the required per-site saving. This proves the exclusion.
## 3. Discarding sparse portions only once

Start with P and the full donors. At a retained interval as in §2 delete the **union** of all subintervals of at least t sites whose proportion of starts is below \(c/100\). These deletions cost at most \(2c/100\) times their total number of sites in starts, by a minimal interval cover of multiplicity at most two. Each connected interval of the deleted union has at least t sites. Thus there are at most \(1+N/t\) remaining intervals.

Split each remaining interval from the left into successive children of t sites. Allow one last child shorter than t if its size is at least \(t n^{-\alpha}\). Drop shorter tails. This last cost is \(O(Nn^{-\alpha})\). Every retained child still has all its original starts, including boundary positions.

Assign each donor piece of §2 to every child needing it. By §2 and the sparse removal, starts reaching one piece in the retained part span fewer than t sites in the old order. Indeed otherwise their intervening interval either was sparse and deleted both of them, or gives the prohibited pair. Thus the piece meets the demand of at most **two** children. Two different remaining parent portions have a deleted interval of at least t sites between them, and within each portion all but the last child have t sites.

Consequently the volume summed over a level of the recursion is at most twice that on its preceding level. The increase in the number of fragments on any one branch is at most
\[
             2(N n^{\alpha/4}+N)/u=O(n^{9\alpha/4})
\]
per step, since each full piece has weight at least \(u/2\). Drop any child whose donor volume exceeds its own order times \(n^{\alpha/4}\). Continue until the current order is below \(A n^{-3\eta}\). Depth is \(O(1/\alpha)\), since child sizes drop by a factor at least \(n^\alpha\). The fragment cap \(n^{5\alpha}\) in §2 is preserved at every step. The total size of children dropped for excess donor volume is at most \(m n^{-\alpha/4+o(1)}\).

Since the **deleted unions** at all levels are disjoint, their combined cost in starts is at most \(2c(m+1)/100\), independently of the depth constant. Thus at least \(0.9cm\) original starts survive through this partition for large m. This is why the cycle density threshold was fixed before the number of levels was chosen.

## 4. Closing on a surviving set of starts

Use [the projection onto P and the arms](expander_rail_distance.md#4-a-jump-between-positions-with-inexpensive-access) along a shortest path between the ends of P. Its d edges supply a cover by projected intervals. Endpoints on the open parts of arms map back to their start by an actual prefix, and any landing maps to one fixed start at that site. Between successive visits to this union the leg misses all arms and P internally. At a span above one, the two access paths to the projected positions and the leg give a simple bypass, including when an access has length zero. The accesses to different starts are disjoint even if the two arms would have shared a landing, since an open-site projection does not use the landing.

Take a minimal cover of the P edges, so summed spans are at most \(2m\). Intervals of span below \(A n^{-2\eta}\) cost at most \(m n^{-2\eta}\) edges in all, and intervals with leg length above their span times \(n^{-2\eta}\) cost at most \(d n^{2\eta}=o(m)\) edges. Discard starts at endpoints of any of the intervals at cost at most \(2d=o(m)\). Thus some remaining interval of H edges contains at least \(cH/4\) surviving starts strictly inside. Close it at cost \(O(H n^{-2\eta}+n^{o(1)})=o(H)\).

For each surviving start in the interval take the first of its retained subintervals with size at most H, which exists since the stopping size is below H. The distinct intervals so obtained are disjoint. Each has size at least \(H n^{-2\alpha}/2\) by the lower child threshold and the larger parent size. Thus at most \(O(n^{2\alpha})\) such intervals occur, of summed size at most \(4H\). Taking the union of their assigned donor fragments and removing repetitions gives at most \(O(n^{7\alpha})\) disjoint fragments of total order at most \(4Hn^{\alpha/4}\).

Remove any donor sites on the bypass from this list, splitting fragments where needed. Only the two **end** visits can be occupied landings by the projections on the entire original arm system. Thus at most \(2b=o(H)\) retained starts are lost. The remaining arms are disjoint from the bypass including the two access prefixes, since their starts are strictly inside the projected interval. The number of fragments is at most
\[
                  O(n^{7\alpha}+H n^{-2\eta}+n^{o(1)}).
\]
This is less than \(H n^{-\eta/10}\), since \(H\ge A n^{-2\eta}\ge n^{6\eta}\). The same bound holds for the largest multiplicity b. The donor order bound is through \(H n^\delta\). Thus the cycle of length \(H+o(H)\) with at least \(cH/4-o(H)\) valid starts contradicts the cycle test with the original constants of §2. This proves (1).
