# Joint geodesics behind the high-degree stars of a price gap

2 January 2027 UTC. In [the high-degree alternative](shared_metric_hubs.md) we can keep a long part of each donor interval protected even against much more expensive exits. The cost is a short interval of labels per region and a shared set of \(O_\delta(k^{3/2+\delta})\) further vertices. An auxiliary packing uses one end per source region. Its prices are optimized before selecting a small transversal of the short approaches. No general duality theorem for paths of bounded length is assumed.

## 1. Ordered donor intervals

Use the denial, test, m, g and constants
\[
      k,\ r,\ b,\ R,\ q,\ Q,\ D,\ G,\ W
\]
of [the star proof](shared_metric_hubs.md#1-finite-statement), and write \(J=k^{3/2+\delta}\) at fixed \(0<\delta\le1/2\). Assume \(WJ=o(g)\). Put \(u=\lfloor G/10^4\rfloor\). In particular \(u\ge rR\) with the constants there.

There are \(f\gtrsim_\delta g/W\) stars as in that proof with the following additional data. The bin partition of I is common. Extend it to the rest of P by adding \(O(k)\) more bins of diameter at most \(g/50\), allowing destinations anywhere on P. For each i we have a source bin \(A_i\), a different bin \(B_i\), and closed intervals \(L_i\subset A_i,\ K_i\subset B_i\). All \(2f\) intervals are mutually separated by P distances above W.

* \(L_i\) has length at most G and includes all D donors of i. It has a subinterval \(S_i\) of length at least \(100u\), with both margins also at least \(100u\). Every site within \(10u\) of \(S_i\) is within r of the start of a link of price at most r to \(K_i\), otherwise off P. The target interval has at most \(R+4r+2\) sites and contains the star's center.
* For each ordered bin pair A,B there is a fixed source interval \(F(A,B)\) in A, disjoint from those for other targets B of this source. Each \(L_i\) lies inside \(F(A_i,B_i)\). Two more links of price through r have their sources in this same F on opposite sides of \(L_i\), at least \(5u\) from \(S_i\), with two distinct tips in \(B_i\). These auxiliary links are individual witnesses. Joint selection of auxiliary links for different i is not asserted.

Here is how to obtain these requirements. Fix the second-list bin selection in [the proof §2](shared_metric_hubs.md#2-mark-whole-old-stars) **before** imposing the extra centers from earlier stars. The intervals F are the disjoint open source ranges of [the witness calculation](metric_price_power.md#3-centers-and-ordered-lists) at the doubled threshold, intersected with their bins. In the notation of that calculation use the ranges with \(400(2r)\) margins. They contain all paired tips, even with the further centers inserted. They may be empty.

Choose a maximal list of stars with the extra requirements, inside I. Put the closed W-neighborhoods of all of \(L_i,K_i\) in the distinguished part, at unchanged cost \(O(fW)\). If \(fW=o(g)\), the only additional check in [the star proof](shared_metric_hubs.md#3-long-steps-yield-two-ordinary-choices) is at a long step. Suppose there is **no** ordinary departure through \(4r\) to the distinguished part at any offset in \([9R,G/3]\) from one end. Use all integer sites in this offset range as the new L. Take S at offsets from \(G/8\) through \(G/6\), rounding inward. The margins follow from \(G=10^4DrR\).

Every short link at these sites supplied by coverage is paired, in this same rectangle, and has its opposite tip within the \(R+4r+2\) sites bounding the opposite initial position as in the cited proof. Take K to be the hull of these opposite tips, using links with sources in L.
 The projection misses the old distinguished intervals except possibly their endpoint neighborhoods, which are far from L. All the opposite tips miss them as well, so their hull of length below W still misses the old W-neighborhoods. The two bounding anchor links supply the auxiliary witnesses. Their source positions and L lie in the same F, and their two targets are distinct by the opposite advance of at least R and errors at most \(2r\). The grid argument there gives the new star with full privacy, contradicting maximality. Thus both ordinary choices still exist everywhere required. The [end and lifting argument](shared_metric_hubs.md#4-checkpoints-and-end-choices) now gives the contradiction. This proves the asserted lower bound on f by excluding any subsequence with \(fW/g\to0\).

## 2. Bounding a collection with one origin per source

A shortcut here means an allowed P ear through u strictly cheaper than its span, with open part off P. Its span is at least g. If it starts in \(S_i\) and lands in \(B_i\), it lands in \(K_i\). Indeed a landing elsewhere in that bin would strictly interleave with one of the short links near \(S_i\). Choose the short origin on the appropriate side of the tested start at distance between \(3u\) and \(5u\), possible by §1. An open meeting would connect the two origins at cost \(\le u+r\), impossible by direct shortening. Otherwise reverse the interior with the two links. The loss of old edges is at most \(2g/50\) and the gap on the source bin alone exceeds the price of both links. This proves the assertion.

Take shortcuts with one origin per \(S_i\) used, **distinct destinations**, pairwise disjoint open parts and destination outside the corresponding \(K_i\). No separation of destination sites is needed. Their number is
\[
                            O_\delta(J).                       \tag{1}
\]
First fix their ordered bin pair A,C. The associated opposite bin \(B_i\) differs from both A and C, by the preceding paragraph and the minimum span. Divide the records into two types according as the cyclic order of the three bins on P is \(A,B_i,C\) or \(A,C,B_i\).

Suppose there are four shortcuts of the first type, numbered in increasing order of their A tips. Keep numbers 3 and 4. Provide two auxiliary short links from A into **one** bin \(B_1\) with both their origins strictly before these two starts.

* If \(B_1=B_2\), use a donor link from each of the first two stars to its own center. Both centers are in \(B_1\), and they differ by separation.
* If \(B_1\ne B_2\), use both bounding links at the first interval. Both origins precede the second interval by disjointness and order of the two F ranges. They have different targets in \(B_1\).

The two auxiliary links miss one another openly. For the bounding links this follows since the separation of their origins exceeds \(2r\) and is below g. They also miss shortcuts 3 and 4 openly, as the separations from their two starts exceed \(u+r\) but stay below g. Otherwise two origins could be joined too cheaply. The two auxiliary links have reversed order in the two bins since otherwise the two-link reversal strictly shortens. Their tips and the two retained shortcuts now have the four interleaved groups of [the physical four-link test](shared_anchor_matching.md#4-actual-third-destinations). The same test works in any cyclic shift of the groups. One can add the pair joining the last position to the first only to **test connectivity**, then remove it. Each group has even size, so the alternating pairing used for the test is unchanged by shifting whole groups. The test gives one genuine path, dropping at most \(4g/50\) old edges. The distance between the starts of shortcuts 3 and 4 alone is above W and pays for all four link prices. Reflection handles the second type. There are therefore at most six records per ordered bin pair.

For distinct ordered pairs use [the record count](metric_channel_count.md). The following one-sided spacing variant suffices. Split at any cut of the bins and take the links crossing in one direction only. Use the source side as rows and the destinations as columns, reflecting the whole path to put rows first when necessary. All used tips are different, since the two kinds are now on separate sides. The four-link and eight-link tests in that argument use only the orders of tips for connectivity. Their savings are still strict. In each test there are exactly two tips per used row, with separation above W, and two different tips per used column. The row losses alone pay more than the number of selected links times u since \(W>2u\). The total loss is at most \(8g/50\). Thus the identical word count holds at this cut. Count both orientations and recurse at the first separating cut, as in the original argument. This proves (1), even if a destination is a source used elsewhere.

## 3. Paying one site rather than an entire blocking path

We give the finite separation argument since simply deleting all the interiors in (1) would cost a factor of u. An inter-interval path is an allowed simple P ear between two different \(S_i,S_j\), otherwise off P. In a family require disjoint open parts and no repeated interval among **all** its ends. Choose a family maximizing
\[
                            \sum_E (u-|E|),
\]
with \(|E|\) denoting its edge count. Omit all terms with nonpositive contribution. Each remaining path can be oriented either way in (1), by the separations in §1. Hence only \(O_\delta(J)\) intervals are used. Call the other intervals free.

For a chosen E inspect approaches of cost at most \(u/3\) from the free intervals to an open vertex of E. Require them to avoid P after their start and to meet the union of the chosen paths only at their final site. Then either just one free interval supplies approaches, all approaches end at a single site of E, or there are none.

In fact two approaches from different free intervals to different sites would miss one another. An earlier meeting would give an additional path between free intervals missing every previously chosen path, with positive contribution. If disjoint, cut E at the two landings and use its two outer portions, completing each with its own approach. Replace E by these two paths. The four intervals used are distinct, the paths respect all privacy, and their total length is at most \(|E|+2u/3\). Thus their combined contribution exceeds that of E, even before discarding any nonpositive term. This is impossible. The stated classification follows by considering all pairs of approaches.

For each E therefore drop one free interval if it is the only source, or mark its one receiving vertex for deletion. Write Z for the set of deleted open vertices. It has order \(O_\delta(J)\). No remaining free interval can reach the open part of the old family off P in the deletion at cost through \(u/3\), as seen by stopping at the first hit. Consequently there is **no** inter-interval path through \(u/3\) between remaining free intervals in the deletion. Meeting an old path was just excluded, and a disjoint one could be added.

Now form a bipartite graph from the remaining free intervals to actual P positions. At i use all shortcuts of cost through \(u/7\) in the deletion, starting in \(S_i\), ending outside \(K_i\). At different i their open parts are disjoint even before a matching is chosen. Any open meeting would yield the inter-interval path just excluded. Thus a matching satisfies (1). The endpoints of a maximal matching cover the graph. Drop its left endpoints, add its right endpoints to Z, and drop any interval touched by these new marks. Still \(|Z|=O_\delta(J)\), and at most \(O_\delta(J)\) intervals in total have been lost. At every remaining i, in \(X-Z\) every allowed shortcut of cost through \(u/7\) from \(S_i\) lands in \(K_i\).

## 4. Common deletion and physical payment

Use the **same** deletion
\[
                        B=Z\ \cup\bigcup_{\rm remaining\ i} K_i .
\]
Since \(J=o(g/W)\), we keep \(f-O_\delta(J)=(1-o(1))f\) of the intervals. Choose x in the middle of each retained \(S_i\), and y at distance \(t=\lfloor u/20\rfloor\) along P in that interval. Then
\[
 \boxed{\quad |B|=O_\delta(fR),\qquad d_{X-B}(x,y)=t,\qquad
                      d_X(x,y)\le R+10r+2 .\quad}              \tag{2}
\]
Moreover the open balls of radius t about the chosen x sites in the common deletion are pairwise disjoint.

Indeed every walk in the deletion of length at most \(2t\) starting at such x pays for the P displacement at all its P visits. Split at successive visits and simplify within a leg if necessary. Before the first cheaper leg all P positions are still in \(S_i\). No excluded edge or exterior step of the proper test could have been taken, since that would require an earlier P endpoint, outside this range. A first cheaper leg is excluded by §3 and deletion of \(K_i\). This proves the first distance assertion since the P interval itself survives. A meeting of open balls would connect two different chosen x sites too cheaply. In X the two sites reach \(K_i\) within \(2r\) by §1, giving the last assertion.

For a physical host under [the common repair hypotheses](expander_shared_metric.md#3-simultaneous-payments-for-disjoint-balls-without-a-common-surviving-component), let \(1/2<\beta<1\) be the available exponent and \(p=1/(1-\beta)\). As \(t\) exceeds twice the X bound already for \(r\ge200,D\ge1\), we obtain
\[
            fG\ll_\delta z+n^{1-\beta}(fR)^\beta .
\]
In particular at polynomial m and g with subpower z,T,
\[
                         n\ge g\, D^{p-1}m^{-o(1)}
\]
for each polynomial D satisfying \(WJ=o(g)\), by \(f\gtrsim_\delta g/W\). This is a joint cost in addition to the actual high-degree requirement on P. The numerical lower bound on n need not improve one already available from long paths by themselves. The geodesics in (2) are asserted only after the common deletion, which can have many sites. A statement about deletion of a single hub needs a different scale choice.

[Finite controls](shared_metric_screens_check.py) and [receipt](shared_metric_screens_check.txt) test the one-sided order exclusions, optimization of the short paths and the disjoint-ball arithmetic.
