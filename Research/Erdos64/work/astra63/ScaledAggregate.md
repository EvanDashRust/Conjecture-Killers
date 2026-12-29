# Sparse occupied bins of minimum-reference tours at every price scale

29 December 2026 UTC. This version of [aggregate cycles](AggregateCycles.md) uses relative adjustment on every sufficiently long closed trail. It counts occupied portions at a chosen scale, without charging visits to the inside of a single gap.

## Statement

Use the common-end pair of spanning paths of [large diameter](LargeDiameter.md), with degree at most four, all gap prices at least \(100b\), total gap bill at most \(nW\), \(W\ge100b\) tending to infinity, and the reference conventions of [scaled projection](ScaledProjection.md). In particular every specified closed trail of reference \(F\ge K\) admits all even prices within \(F/K\), and the union avoids dyadic cycles. Take \(K=W^{c_0}\) for a fixed \(c_0\ge1\), enlarging that exponent if needed. This relative interval is a hypothesis here.

Put \(\lambda=\log_2 W\), \(V_*=2^{\lceil\lambda^{32}\rceil}\). For any \(s\ge1\), repeatedly remove edge sets of closed trails \(C\). Each minimizes reference above its own specified dyadic threshold in its current connected component as in [aggregate cycles](AggregateCycles.md#graph-order-and-statement), and has reference at least \(sV_*\). One can stop at any time.

On each removed trail record the cyclic cumulative reference coordinates of its visits, using gap prices and per-passage references. Partition into half-open bins of length \(s\), with any initial shift, shortening the final bin if needed. Then, for every fixed \(a>0\), the total number containing any actual visit is
\[
                                 o\left(\frac{n}{sW^a}\right).     \tag{1}
\]
This holds uniformly in \(s\) and the choices of removals. Equivalently it bounds the maximum number of \(s\)-separated actual visits on these ordered lists, to absolute factors. Nothing here asserts a count of all possible formal subdivision points of an edge.

For clarity, after a phase of removals one may keep using (1) on the original trails, with any cuts and shifts, even if further removals have taken place. The comparison for each minimizing trail is always at its own stage. The proof also applies to any prefix satisfying the displayed lower threshold.

## Scale and local comparison

Use a power of two \(r\) with
\[
                \max(s,10^7 K^3)\le r<2\max(s,10^7 K^3).
\]
It suffices to prove the assertion for \(r\), since one occupied \(r\)-bin covers at most \(O(1+r/s)\) of the smaller bins. The removed references are at least \(rD\) for large \(W\), where
\[
            X=2^{\lceil\lambda^{14}\rceil},\quad
            Y=2^{\lceil\lambda^{30}\rceil},\quad
            D=2^{\lceil\lambda^{31}\rceil}.
\]
Take a fixed initial cut of each removed trail, and use aligned \(r\)-bins on its cumulative coordinate. Each bin is occupied only if it contains a recorded occurrence. Let \(m\) be the total occupied count. Initial shifts and final cut conventions cost at most a constant factor plus the number of trails, which is \(O(nW/(rD))\). Assume for a contradiction \(m\ge n/(rW^a)\), increasing the fixed \(a\) as needed. There is at least one trail, so \(nW\ge rD/2\).

Group the nonempty lists of visits into portions by aligned coordinate intervals of length \(Yr\), and similarly at \(Xr\). At either scale \(Ur\) the number of nonempty portions is \(O(nW/(Ur))\) by the sum of prices, including initial cuts and allowing intervals skipped over by long gaps. Every portion of the larger size has the local shortestness comparison of [minimum-reference portions](AggregateCycles.md#minimum-reference-portions). Indeed the margin of \(C\) above its own power is greater than \(F(C)/K\gg Yr\) by relative adjustment. No site repeats within a portion since removal of the intervening arc would give a smaller trail still above the prescribed power. A connection available at that step and edge-disjoint from \(C\) cannot give a cheaper substitution along the portion. The coordinate inequality is therefore
\[
                           |\Delta x|\le |\Delta y|+100b
\]
on contacts of that portion with a second such trail. The actual two-trail closure has reference within \(100b\) of \(|\Delta x|+|\Delta y|\). These comparisons again change only the two endpoint turns. A shared site here has one occurrence on each trail.

We use the following multiplicity bound. Two such portions of span at most \(Ur\), in the earlier and later roles, have at most
\[
                              U\,2^{-c\sqrt{\log_2 U}}             \tag{2}
\]
shared contacts in a chosen bank with separation at least \(r\) on **one** portion, for an absolute \(c>0\). If spacing is on the earlier side \(x\), the inequality gives spacing at least \(r/2\) on the later \(y\). In either case use the [metric estimate](GeodesicContacts.md#a-metric-estimate) with both coordinates divided by \(r/2\), a dyadic containing interval of size between \(4U\) and \(8U\), and \(A=K^{10}\). The metric radius may be reduced to \((j-i)/(100K)\) since the intervening price on the later trail is at least \((j-i)r/2\) up to endpoint costs. Such a target lifts by the power multiplier \(r/2\). In the metric proof take \(\epsilon\) smaller by \(1000K\) and discard \(\lceil10000Kt\rceil\) end candidates per coarse interval instead of \(\lceil100t\rceil\), where \(t\) denotes that proof's child length. The total discard budget is still adequate. The result for \(k\) contacts in containing length \(N\) is
\[
              \log_2 N=O\big(\log_2(2A)+
                         (\log_2(2N/k)+\log_2(2K))^2\big).
\]
This proves (2). The same estimate works for an error \(O(Xr)\) before division when \(U=Y\), by replacing \(A\) with \(K^{10}X^{2}\), since \(\log_2 X=o(\sqrt{\log_2 Y})\).

On two portions of the **same** original trail, shared contacts must have reversed order. Co-ordered contacts permit the [two-interval deletion](AggregateCycles.md#which-occurrences-can-be-numerous). The cost decrease is positive by the lower gap bound, and at most \(2Ur+O(b)\). For the opposite order the sum of the two increasing coordinates, after reversal of the second, gives the same test with zero other coordinate. Spacing on one side suffices. Thus (2) holds also in this case.

## Exceptional bins

Call a total count negligible if it is
\[
                          O\big((n/r)2^{-\lambda^{6.5}}\big).
\]
We always charge an entire occupied \(r\)-bin if **any** occurrence in it fails a test. To bound the number of bins hit by a specified set of occurrences, choose one witness per such bin and retain every third hit bin on each list, giving \(r\)-separation. For a witness shared between two removed portions, keep at most one of its two occurrences and use a red-blue partition of the portions retaining at least a quarter of the oriented links, from red to blue. These are constant factor losses. For witnesses from removed to terminal portions use the original two classes. Here a terminal component means a component with edges remaining after all removals in this test, with one fixed Euler tour chosen on each.

Apply [scaled projection](ScaledProjection.md) first at \(U=Y\) to shared sites of two removed portions. All co-occurrences have just been covered by (2). Apply it also at \(U=X\) between removed portions and terminal tours of price \(>Xr\), divided into portions of span at most \(Xr\) in the same way. There are \(O(nW/(Xr))\) pieces including their initial cuts. The earlier comparison is available because the terminal edges survive the given removal. In each application the number of affected bins is
\[
                     O\big((nW/r)2^{-c'\sqrt{\log_2 U}}\big),
\]
negligible as claimed. The original common end sites of the two spanning paths cost only two further bins. A terminal component containing such a site will be addressed below.

## Mixed short terminal components

Use the fixed \(Yr\)-portions of the removed trails. Consider terminal tours of price at most \(Xr\) which touch two or more different portions. We show that all the \(r\)-bins they meet on removed portions have negligible count. Once more start with one witness per affected bin and thin on the removed side to spacing \(r\).

For each terminal tour choose an anchor portion among those it touches with fewest selected witnesses. Keep the witnesses on all its other portions, thus at least half. Choose one anchor contact on this anchor portion. Color the removed portions red or blue so at least a quarter of the retained witnesses lie on red portions with their designated anchor portions blue. Insert each such tour once in its blue portion at its anchor, exactly as in [aggregate cycles](AggregateCycles.md#short-terminal-tours-meeting-different-portions). Split the augmented blue portions to span at most \(Yr\) again. The total number of bins for scaled projection is \(O(nW/(Yr))\), since the insertion adds the tour price up to \(O(b)\) and initial cuts can be counted by the original blue portions. At each chosen witness we have a link from a red portion to its occurrence on an augmented blue portion. A single terminal tour can supply links to many different red portions.

For a fixed red and augmented blue bin pair, each terminal tour supplies at most \(O(X)\) witnesses. All its contacts on that particular red portion have coordinate span at most \(Xr+100b\), by the minimum comparison on the original red trail. The witnesses there are \(r\)-separated. For the **pairwise upper bound only**, keep one per terminal tour and thin by another factor \(O(X)\) so red separation is at least \(100Xr\). Use the original anchor positions on the blue portion before insertion. The retained contacts have actual private travels of cost at most \(Xr\) to these anchors on distinct terminal tours. In the cut blue bin there is just one original blue portion. No order assumption on the two original portions is needed.

* If the two original portions lie on different removed trails, take the earlier as \(x\) and later as \(y\). Along the earlier portion the shortestness comparison is against the two terminal travels and intervening later arc. The error in the coordinate inequality, and in the price of the two-arc closure, is at most \(3Xr\). All edges of the alternative are available at the earlier step. Whether the red portion is earlier or later, the \(y\)-spacing is at least \(r\), by the red separation and this inequality. Thus the enlarged-error version of (2) applies.
* If they lie on the same removed trail, co-ordering of two pairs would shorten it by the two terminal travels replacing the two intervals. The red interval alone pays over \(100Xr-O(b)\), more than both travel costs and all four changed turns. The decrease is less than the available margin. For opposite order use the sum of the red coordinates and the reversed anchor coordinates, again with the enlarged error in (2).

The factor \(O(X^2)\) lost inside this one bin pair is absorbed by decreasing \(c\) in (2) at \(U=Y\). The full family therefore satisfies the pair bound. Applying scaled projection gives the claimed negligible count. This reasoning places no global \(O(X)\) bound on the number of red portions served by a terminal tour. It only bounds contributions to one pair of bins.

Finally any remaining short terminal tour containing a common end site meets at most one removed portion. Its contact span there is at most \(Xr+100b\), so it costs \(O(X+1)\) occupied bins. There are at most two such tours. The bound is negligible since \(nW/r\ge D/2\).

## Rank by occupied bins only

We now have a collection of ordered axes, namely the original \(Yr\)-portions, and the retained terminal tours meeting them. Every retained tour has all its contacts with removed trails on a single axis. Its price \(w_i\) is at most \(Xr\). The retained tours avoid both common ends of the original graph. Ignore the terminal components with no contacts. Mark all the exceptional \(r\)-bins above and the two end bins of every axis. At every occurrence in an unmarked bin there is exactly one residual component, which is a retained tour. Its two other incident edges are the consecutive edges of the axis. No incidence in the original graph is being forgotten.

Use **ranks of occupied \(r\)-bins**, not ranks of all visits. Each axis has its own rank interval, with \(m\) positions in total. Keep the actual ordered visits within every bin, including those in marked bins, for later tests. The span in ranks of all contacts of one retained tour is at most \(w_i/r+3\), by the minimum comparison. Set
\[
             V=2^{\lceil\lambda^{2.05}\rceil},\quad
             J=\lceil\lambda^{1.05}\rceil,\quad
             t_j=V^{2j+1},\quad R_j=Vt_j,\quad
             g_j=t_j\,2^{\lfloor(\log_2 V)/2\rfloor}.
\]
All these ranks and \(t_{J+1}\) are at most \(2^{O(\lambda^{3.1})}\), negligible compared with \(m\) by \(nW/r\ge D/2\) and the assumed lower bound on \(m\).

At a dyadic rank size \(R\), including 1, the retained tours of price \(>VRr\) touch a total of
\[
                             O(nW^{1-c}/(Rr))                      \tag{3}
\]
rank blocks for **every** fixed \(c>0\). Count repetitions over tours. Indeed choose one contact from every fourth occupied block met by the tour, omitting one site at which the tour is cut. The coordinate gaps along the removed axis are at least \(Rr\) even for \(R=1\). They are also at least \(Rr/2\) along the terminal tour by the local comparison. Divide both coordinates by \(Rr/2\), a power of two. The basic metric argument in (2) applies with dyadic containing length \(N\) between \(2w_i/(Rr)\) and \(4w_i/(Rr)\). Its immediate implication is fewer than \(N/W^c\) chosen contacts, since \(\log_2 N\ge\log_2 V\). Summing gives (3).

Take aligned rank blocks of size \(R_j\) separately on each axis. A clean block is full, contains no marked bin, and meets no retained tour of price \(>t_{j+1}r\). Its central part omits \(g_j\) ranks at either end. Use the nested admissibility convention in [large diameter](LargeDiameter.md#nested-blocks-and-the-price-band), with doubled margins \(2g_k\) at strictly larger levels \(k\). Write \(G_j\) for the union of the ordinary central parts at level \(j\) of these admissible blocks. As in [total gap diameter](TotalGapDiameter.md#nested-eligibility-and-charge-densities), \(G_j\) increases and the entire \(2t_{j+1}\)-neighborhood of each admissible level-\(j\) block belongs to \(G_{j+1}\). All but \(o(m)\) ranks are retained in \(G_0\). Indeed (3) applies at \(R=R_j\), and excluding whole blocks hit by marked bins, ends or partial blocks costs \(O((J+1)R_J((n/r)2^{-\lambda^{6.5}}+nW/(Yr)))=o(m)\). The aligned margins cost \(o(m)\) as well.

Fix one representative contact per retained terminal tour. Let \(S_j\) sum the prices \(w_i\) of tours with \(w_i\le t_jr\) whose representative belongs to \(G_j\).

### Why the initial sum pays for a whole bin

There is no assumption that an individual occupied bin has many visits. We show \(S_0\ge mr/4\) for all large parameters. Inside \(G_0\) omit a further \(4V\) ranks at the ends of each level-zero central part and omit all bins meeting a retained tour of price \(>Vr\), using (3) at \(R=1\). This leaves \(m-o(m)\) occupied bins in \(o(m)\) runs. Every contact on these runs has its tour counted in \(S_0\), since the span in ranks is at most \(V+3\).

On one run, consider all the actual visits from its first through its last. At most one cut between successive visits is not covered by the spans of the tours meeting that run. If there were two, the visits strictly between the cuts and the residual components meeting them would have just two outgoing edges in the **original** graph. Indeed the components have no other contacts with removed edges, no site here is repeated on removed trails, and the two common end sites are avoided. This contradicts the four-edge test.

In a run of \(l\) ranks the covered portions of the axis have coordinate length at least \((l-4)r\), since one possible uncovered cut divides it into at most two lists, and a list using \(h\) distinct \(r\)-bins spans at least \((h-2)r\). Sum over all runs. The covered lengths are disjoint as portions of their axes. Each used tour has full span at most \(w_i+100b\le2w_i\) by the earlier comparison. Its contributions to several runs altogether are bounded by the same full span. This gives the stated lower bound.

## Closing one block

The rest of the argument uses the prices \(w_i\) in the original units. The sequence \(S_j\) increases to at most \(2nW\). Since \(J/\lambda\to\infty\), choose \(j<J\) with \(S_{j+1}-S_j=o(S_j)\). Write \(S=S_j\), \(t=t_j\), \(R=R_j\), \(g=g_j\). Charge each counted short tour, of price at most \(tr\), to its representative. For an admissible block \(B\) denote its total charge by \(S_B\). Medium tours have
\[
                         tr<w_i\le t_{j+1}r
\]
and touch an admissible block. Their total price is \(o(S)\) because their representatives are in \(G_{j+1}\) by the doubled margins and span bound. No larger retained tour touches an admissible block.

Apply [the full and partial overlap argument](LargeDiameter.md#paying-for-full-and-partial-overlaps). For a medium tour covering a whole block, close its extreme contact span on the axis by one of its Euler arcs. The reference lies between \((R-3)r\) and \(3w_i\), by the rank span and local minimum test. Insert the unused short tours assigned in all covered blocks. Each step increases reference by between \(w/2\) and \(2w\) for the inserted price \(w\). The lower gap bound suffices for that calculation. The usable radius is now at least \((R-3)r/K\gg tr\), so the combined short charge in all these blocks is at most \(6w_i\) or one of the insertions would pass a power. Blocks fully covered by any medium therefore cost \(o(S)\). Each medium can meet at most two of the other blocks.

Consequently there is a block \(B\) with \(S_B\ge Rr/20\) and summed prices of medium tours touching it \(o(S_B)\). Indeed blocks of smaller charge cost at most \(mr/20\). As in the initial sum argument, at most one cut between actual successive visits in \(B\) is uncovered. Use the run of visits on one side of the possible cut containing at least half the assigned charge. It has coordinate span at least \((g-2)r\), since an assigned visit is in the central part. The cut may occur inside one occupied bin and this argument still holds.

Take the [minimal covering chain and its three strands](LargeDiameter.md#three-paths-through-the-chain) on these actual visits. Every chosen tour touches the block. It is wholly available in this one test, with its full span on the same axis, even for an overlap extending outside \(B\). Write \(U_0\) for the sum of the chosen tour prices.

* If \(U_0\ge S_B/1000\), use the pair of strands with greatest gap sum. As in [the large-total case](LargeDiameter.md#two-ways-to-reach-the-target), the cumulative reference has final value \(F\ge U_0/3\). Medium layers have total length \(o(F)\). Pick a power in \([F/4,F/2]\) and two points differing by it in nonmedium layers. The resulting subchain closes with reference within \(O(tr)\) of that power. Its usable radius is \(\Omega(Rr/K)\gg tr\).
* If \(U_0<S_B/1000\), use the pair of strands retaining a third of the hull gap bill and a third of the unused assigned charge on the run. The gap bill on the hull is \(\Omega(gr)\), since a reference turn costs less than a gap. Thus this whole closure has reference \(F\gtrsim gr\), at most \(10U_0\). The unused short tours with retained contacts have price sum at least \((S_B/2-U_0)/3>2F\). Insert them one by one. The steps are at most \(2tr\) while the radius is \(\Omega(gr/K)\gg tr\).

Both cases force a real dyadic, proving (1). The construction never creates a visit at an unoccupied point of an expensive gap. This distinction remains necessary even when that gap can independently supply many internal price changes.

[Finite checks](check_scaled_projection.py) exercise the red thinning, occupied-bin accounting and ordered-coordinate error bounds. [Receipt](check_scaled_projection.txt). The two projection estimates and the asymptotic reductions are written proofs.
