# Ordered adjustable ears force many short exits to a bounded list of actual sites

2 January 2027 UTC. This is a finite consequence of the metric condition and the absence of a local adjustment. Mabel's [matching](https://github.com/EvanDashRust/Conjecture-Killers/blob/f1e9df061cb0d5b1ffc3bdc0fc296f8d7b2be181/Research/Erdos64/work/mabel_ii/expansion/shared_anchor_matching.md) and [rank](https://github.com/EvanDashRust/Conjecture-Killers/blob/f1e9df061cb0d5b1ffc3bdc0fc296f8d7b2be181/Research/Erdos64/work/mabel_ii/expansion/shared_anchor_rank.md) arguments supply the local order rules. The new ingredients are forcing exits in **each** long rank block using a crossing and the geodesic, making their destinations simultaneous over different matchings, and using one of two possible pairs of rungs after a change. Here a rank just counts earlier tips.

## 1. Physical setup

Let P be an m-edge simple path in a finite simple connected graph X with geodesic bound T as in [PowerMesh](PowerMesh.md). We use one of the following working graphs.

* All of X for an ordinary fixed pair.
* X missing a specified closing edge between the endpoints.
* A genuine two-contact opening, retaining every edge touching the ordinary interior, with just the two P ends as its actual exterior labels. A competitor must have a nonempty open part there.

Consequently a walk starting at an internal P site must meet a P end before leaving the working graph. A P link is a simple path joining different P sites with no other P visit and using the working graph. Include chords and single P edges, and omit direct label-to-label edges in the opening test.

Fix \(0<\eta<1/4,\ d=\eta m/100,\ 100T\le R,\ 100R\le d\). An active link includes a distinguished private two-contact network traversed once with k independent unit changes, all its \(2^k\) prescribed paths allowed with total prices at most R. Its open support consists of the open part of the approach and the entire network off P, and has order at most R. In particular its variable open part avoids P. The network has no access from outside except through its two contacts. We keep all ordinary approaches including unadjustable ones. Assume **no** allowed path with the same ends carries such k changes with all choices priced in \([m-\eta m,m+\eta m]\). The exhibited network in a competitor need not lie in an ear of that competitor. Then every active link has P span greater than \(\eta m\) by direct substitution.

Take disjoint short P bins A,B, in this order, of lengths at most d. Use a matching of active links between them, disjoint on **closed** supports including their tips. Such a matching may be chosen separately for each query. Denote its size by t.

## 2. Local rules

Here are proofs for the needed parts of Mabel's rules.

1. Read A forward and B backward. Write \(a_i,b_i\) for paired tips, increasing in those orders. Indeed a strict interlacing in P order would permit the two-link reversal, keeping all the changes in one link at price error at most \(2d+2R\).
2. Off P, the open supports of two different members have distance above \(20d\) in the working graph. Otherwise take a shortest connector. It cannot end inside a variable open network, since an entrance contact would already have been met. At its end on the first support either the A-arm or the B-arm contains the entire variation, including when the end is a gate. Join to the other tip in the **same** bin by that connector and the corresponding arm of the second member. This simple link of price at most \(20d+2R\) with all variations replaces at most d P steps, impossible. Thus a link of price at most \(2d\) meets at most one of these open supports internally.
3. Write \(r(v)\) for the number of tips strictly preceding v on its own oriented rail. For any ordinary link of price at most \(2d\) between rail sites, rank displacement is at most three within one rail and at most two across the rails. Indeed a same-rail span with three matched tips strictly inside admits two of them with private arms away from the link. In P order on A then B use the link \(14\) and the active pair \(26,35\). The order \(1,4,5,3,2,6\) retains the interior P sections \(45,32\) and the two outer tails, using all changes in one active arm. Reflect for B. For a transverse displacement above two, at least two matched pairs strictly interlace the link, using the convention that a tip at the lower-rank endpoint can cost one index. One such pair misses its interior, giving the two-link reversal. All price errors are below \(\eta m\). The bounds extend to walks between successive P visits by erasing loops, or ignoring a repeated coordinate.

The rules concern links in the working graph, without any geodesic assumption after deleting high-degree vertices.

## 3. A crossing gives an exit in every long block

Suppose the matched tips are in smaller intervals I inside A and J inside B. Suppose **every** matched link has a crossing, namely an ordinary link of price at most \(10R\) with interlacing coordinate pair and both tips outside I and J. The crossing is independent of the matching, and may meet its open supports.

Take any consecutive block of at least \(1000T\) matched indices \(i,\ldots,j\). Then there is a P link of price at most \(10R\) from one of the two closed trims between the corresponding tips to a site outside \(A\cup B\). It can start at a rank between \(i-1\) and \(j-1\).

**Proof.** Suppose there is no such link. Let D consist of P off the two open trims, one fixed choice of the first and last matched links of this block and one crossing of a middle matched link. The outer tails are connected by the first link and the middle part is intact. The crossing joins that middle to an outer tail because its tips avoid the two small intervals. Thus D is connected. It has no extra P sites on the open trims.

Let \(a_u,a_v\) be tips one third and two thirds of the way along the block, rounding down in the index differences. The entire A section between them is at X-distance greater than \(4T\) from D. Otherwise follow a shortest path to D and if necessary continue along the hit connector to its nearer P end. Before hitting D the only P visits are on the open trims. Until then rank changes by at most three per step, by §2. The last leg to P, including any continuation, costs at most \(4T+5R<10R\) and changes rank by at most three if it stays in A and B. A landing in A or B outside the open trims requires displacement greater than \(3(4T+1)\) from the initial rank, impossible. A landing outside the bins gives precisely the prohibited exit. The first P end cannot have been passed earlier, so leaving the working graph before this argument finishes is impossible. Loops on the last leg can be removed.

Now take an X geodesic from \(a_u\) to \(a_v\). Comparing with the direct A section, every geodesic site has distance greater than \(3T\) from D. Compare also with the route following A outward in the two directions, connecting the two ends through D, erasing loops. Thus every geodesic site lies within T of one of those two flanks. The first and last sites can be assigned to their respective flanks. Two successive sites with different assignments give a walk of price at most \(2T+1\) connecting the flanks and missing D (each approach to its assigned flank has length at most T). It visits P only on the open trims. Its rank displacement is at least \(v-u>3(2T+1)\), contradicting §2.

This proof needs a crossing only to give a connected exterior away from the trims. It does not need the crossing to be disjoint from the boundary rungs. It does not pay \(R\) in rank units for reaching the end of an isolated connector.

## 4. Actual common destinations across different queries

Keep the same A,B and partition the rest of P into at most \(H=300/\eta+4\) bins of coordinate length at most d. For every query with the hypotheses of §3 take disjoint blocks of \(1000T\) matched indices, leaving 20 indices between consecutive blocks and dropping the first and last 20 indices. Use one exit from each block. Each exit has at least five matched tips strictly on either side of its start on the start rail. Within a query, exits on the same rail from different blocks have distinct starts and disjoint open interiors. A common interior site would give an ordinary link of price at most \(20R\) between starts of rank difference above three.

Fix a start rail and an outside bin C. Any two of the indicated exits, **even in different queries**, with different starts and different targets must intersect off P. Indeed take the earlier of the two starts, in forward order on A for start rail A. When C precedes A or follows B, take five active tips strictly earlier than both starts from that earlier start's own matching. When C is between A and B, take five strictly later than both from the later start's matching. Two of the five active links can be used privately with both exits by §2. The four groups of two tips interleave, the active pairing reversed. In cyclic order with the first two groups in A, the possible contact sets and traversals are
\[
\begin{array}{c|c}
16,25,38,47&1,6,7,4,5,2,3,8\\
16,25,37,48&1,6,7,3,2,5,4,8\\
15,26,38,47&1,5,4,7,6,2,3,8
\end{array}
\]
with a final return over the retained outside arc. One can add a formal closing edge and then cut it again. Each omitted interval lies inside one bin. No endpoint lies inside an omitted interval, and the network used on one active link stays private. The old price lost is at most \(4d\), the new price at most \(22R\). This contradicts the band denial. For starts on B reverse P first.

Within one query, therefore, the exits from different blocks for this direction all have the same target whenever there are at least two. If there are at least five, that target works for **every** other selected exit in this direction. Otherwise take a different-target exit. Its start equals at most one of those five starts. Its open part can meet at most one of the five open parts, since two meetings yield a link between two separated starts via all three paths of price at most \(30R<2d\). This leaves a forbidden disjoint pair. This argument does not require different queries to be mutually private.

Consequently there is a fixed set of at most \(2H\) actual destinations, one per direction having a query with at least five exits there. Every query with \(t/T\) sufficiently large in terms of \(\eta\) has a direction with \(\Omega_\eta(t/T)\) exits from separate blocks to **one** such physical destination. Their open parts are pairwise disjoint. For choices of the two bins from a fixed finite grid take the union of these destination sets. Grid intervals can overlap between queries. In particular one can center bins of length at most d around each of two much smaller boxes, with a margin of at least \(d/5\) at any end that is not an end of P. To obtain a finite list use a grid of step at most \(d/10\) and extend each home cell by \(d/4\) on both sides, clipping at the P ends. Include a neighboring home cell if necessary, still staying below d. The two resulting larger bins are disjoint by the active span.

## 5. Using the exit on an actual changed path

Consider one such choice at an interior rank with at least ten matched tips on either side. Say it leaves from x on the first rail for a hub h outside the two bins, and a proposed simple path uses this exit. Suppose throughout the tiny first box it retains P on one side of x and omits P on the other, switching exactly at x. Suppose on the tiny opposite box it either retains the whole P section or misses the box entirely. The boxes here may be widened to include their bounding matched tips, provided these statements hold.

* If the opposite box is retained, take two rungs whose first tips are strictly on the omitted side. Replace the P section between their opposite tips by these two rungs joined by the unused section on the first rail.
* If the opposite box is absent, take two rungs strictly on the retained side of x. Replace the P section between these two first tips by the two rungs joined on the unused opposite rail.

In either case choose rungs with both open supports disjoint from the other operations, including the exit. The first two rules of §2 show that the exit itself spoils at most one rung. More generally in the application take four tips on **each** side close to the start in rank. Their supports, together with the exit, constitute one reserved set. Such sets in the same direction can be taken disjoint off P by the intervening twenty indices and the rank rule. Indeed an exit meeting an arm from a different reserved block would join its start to that arm's tip on the same rail at cost at most \(11R\) with rank displacement above three. The reserved set costs \(O(R)\) vertices. Earlier choices with bounded total size can be avoided by discarding at most that many sets from the list.

The replacement is simple even if the retained portion was read backward. All its k changes are private in one of the rungs. It changes the resulting price by at most the sum of the box lengths plus \(2R\). Only one such operation is required on the whole path. **A turn at an isolated departure suffices.** The status of the opposite box must be uniform. Landing on a checkpoint inside that box is a distinct case and cannot simply be assumed harmless.
