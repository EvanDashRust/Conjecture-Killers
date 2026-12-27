# No qualifying set inside an arbitrary union of chorded hexagons

**Written finite theorem.** Let F be the induced graph on the union of **any** collection of chorded hexagons in a finite simple dyadic-free subcubic graph. They may overlap. For \(X\subseteq V(F)\) put \(b(X)=3|X|-2|E(F[X])|\). Then
\[
                         7|X|\le9068\, b(X).                          \tag{1}
\]
In particular **no nonempty X qualifies** at \(b(X)\le |X|/(100\log_2(2|X|))\). This allows the hexagons to leave and re-enter X. It is enough for the graph induced on their union to be subcubic.

The argument uses [the overlap decomposition](overlapping_chords.md) and [the circuit lemma for repeated sites](rejoin_chords.md). It gives a separate proof of an explicit linear bound without assuming an order threshold or a comparison minimum. Its dependency on the short-cycle classification is as in the overlap argument. See the [independent review](rejoin_audit.md) and the [arithmetic controls](check_rejoin_chords.py). The [earlier overlap bound](overlap_intervals.md) gives a separate proof of a weaker estimate and records how correlations at small cuts enter the problem.

## Trivalent sites

Retain the notation R for the six-site pieces and L for the two seven-site types in [the decomposition](overlapping_chords.md#pieces). Write n and h for their counts. Write \(B=b(V(F))\). Pair all R turns normally, avoiding the use of a double seam in one pair. There are \(p=(B+3h)/2\) tracks, counting a missing L socket as a degenerate track with one L end and one hole end. Between endpoints each track uses distinct R sites. Two tracks meet in at most two R sites by [the intersection lemma](normal_tracks.md#two-paths-share-at-most-two-r-sites). Each R lies on two different tracks. One of its occurrences is a positive a turn, the other a neutral r turn.

Form the compressed graph K on L, with the L-to-L tracks as edges. Loops are impossible by the normal return rule. A simple circuit (including two parallel edges) expands to a trail of distinct seams with every repeated R using its two assigned pairs. By the [circuit lemma](rejoin_chords.md), the total score on the L sites alone is at most minus three. Indeed the additional singly used R scores are nonnegative. In particular parallel edges in K are impossible.

Consider one connected component of K. Cut all its bridges and retain the remaining components, including isolated vertices. In one such part let H be the order and d the missing incidences from degree three, now including the bridge ends. I claim \(H\le3d-6\). For a singleton this is immediate. Otherwise all vertices have degree two or three and every edge is on a cycle. Select uniformly an even edge subset of the part. It splits uniquely into vertex-disjoint simple circuits since the maximum degree is three. At each nonbridge edge the probability of use is one half by toggling a circuit. At a cubic vertex the three possible nonempty local pairs therefore have probabilities one quarter each. The expected contribution is \(1/4\) from scores \(1,1,-1\). At a bivalent the expected contribution is at least \(-1/2\). Thus the expectation of the total score is at least \((H-3d)/4\). But with probability at least one half the selection is nonempty. Each circuit contributes at most minus three. This proves the claim.

Summing in one connected component cancels the six paid for each bridge against the six saved for each additional part. Consequently, writing c for the number of components of K including isolated vertices,
\[
                       h\le 3B-6c,\qquad p\le5B .                       \tag{2}
\]
This use of B permits a track with two hole ends and no L end.

## A forest on the blue tracks

Independently color each track red, blue or white with respective probabilities \(7/20,\ 1/5,\ 9/20\). On each red track read its positive positions in one fixed order. Each position has a partner, the other track at that site. **Before seeing colors** retain just the first positive position per distinct partner. Since two tracks meet at most twice, the retained lists taken over all possible red tracks have total size \(L_0\ge n/2\).

On each actual red list make disjoint intervals greedily. Start at a position with blue partner. Wait for three subsequent positions with white partners. Stop at the next position with blue partner. Other positions are ignored. Restart strictly after this endpoint, discarding an incomplete last interval.

Every completed interval gives one edge between its two blue partners, labeled with the interval on its red track. This graph is a forest. Otherwise take a simple circuit on blue tracks, allowing a parallel pair. There are no loops because of the distinct partner rule. Use each red interval of the circuit, and on each blue track the segment between its two indicated endpoint sites. The two sites are distinct because every endpoint is a positive occurrence on just one red track, and red intervals are disjoint. This is a closed trail of distinct seams. Tracks have disjoint seam sets, and there is only one used interval on each participating blue track. If a red track occurs more than once its intervals are disjoint, including their ends.

Each joining site of this trail is used once. Its two occurrences in the system are exactly the endpoint on the red track and the endpoint on its blue partner. Every other repeated site uses two full assigned normal turns. This trail has no L visits since the segments lie between R sites. Per red interval we have three **singly used** positive turns. Their other tracks are white, and no such turn uses a parallel seam pair. Their score is six. The two joining sites cost at most six in all, and every other singly used turn is nonnegative. A nonnegative total contradicts [the circuit lemma](rejoin_chords.md). This proves the forest claim for every coloring, so the number of intervals is at most the number of blue tracks.

## Exact expected count

Conditional on the color of one track being red, the partner colors on its retained list are independent with the original three probabilities. No independence between lists is needed. Write \(q=1/5,\ w=9/20\) and \(\mu=2/q+3/w=50/3\). For a list of length l the expected number N of complete intervals satisfies
\[
                          l\le\mu\,\mathbb E N+\mu-1/q .             \tag{3}
\]
One direct proof gives the unfinished interval a progress value. Initially zero, it increases by \(1/q\) on the opening blue event, then by \(1/w\) for each of the three required white events. The next blue event increases the completed count by one and resets progress to zero. The expected increase of \(\mu N+\text{progress}\) per trial is exactly one from any state, including the final blue step. Unfinished progress is at most \(\mu-1/q\). This is a finite identity, with no assumption about what happens beyond the list.

Sum (3) over all lists, charging the last constant also to empty lists. The expected number completed on actually red tracks is at most \(qp\) by the forest claim. Thus
\[
         \frac n2\le L_0\le \left(\frac{q}{7/20}\mu+\mu-1/q\right)p
                    =\frac{445}{21}p .
\]
So \(n\le890p/21\). By (2),
\[
              |F|=6n+7h\le (8900/7+21)B=(9047/7)B .                  \tag{4}
\]

## Rounding arbitrary intersections

For an arbitrary X call a site partial if it meets both X and its complement. Each such piece costs at least two units of \(b(X)\) from internal cut edges, since the individual pieces have no bridge. Change each partial piece to either the full piece or the empty set. If at most two of its socket vertices were retained in X, discard it. Otherwise fill it out.

These changes can be performed one at a time in the original induced graph. Dropping the piece saves its internal cut and costs at most one at every old socket in the piece meeting a retained vertex elsewhere, hence at most two in total. Filling it also saves the internal cut. New losses can occur only at newly included sockets and there is at most one such socket, since every piece has at most four. Preexisting holes or seams linking two pieces being changed do not harm the calculation. Thus the rounded set Y has \(b(Y)\le b(X)\). At most six sites of X were lost per partial piece and there were at most \(b(X)/2\) partial pieces. Therefore
\[
            |X|\le |Y|+3b(X)\le (9047/7+3)b(X).
\]
Here (4) applies to the whole retained pieces of Y, with all connections between them. The proof of (4) uses their socket types only, so they need not be recomputed as clusters of a larger graph. This proves (1).

At orders at least 4096, qualification requires \(|X|\ge1300b(X)\), impossible by (1) for nonempty X. Below 4096 the increasing allowance above order two is less than four. As the [independent audit](rejoin_audit.md#shorter-small-order-conclusion) observes, a qualifying X would round to a union with at most three holes. In that union (2) gives \(h\le3\) since \(c\ge1\) when \(h>0\). Thus there are at most six tracks and at most \(2\binom62=30\) R sites by the pairwise overlap bound. Restoring the at most nine discarded vertices gives \(|X|\le210\), where the allowance is less than one. This contradicts (1). This proof uses the track pairing and intersection facts without requiring the whole three-hole classification.

## A concrete obligation on an actual core

In a dyadic-free subcubic qualifying region W of order at least 4096, let z vertices lie outside such a union, allowing hexagons anywhere in the ambient subcubic host. Apply (1) on the intersection. Its deficit is at most \(b(W)+3z\), giving
\[
                      27211 z \ \ge\ 7|W|-9068 b(W).
\]
In particular z is positive even at finite order. With arbitrary host degrees one can replace the \(3z\) term inside the deficit estimate by the actual incidences from the intersection to the omitted vertices, provided the selected hexagon union is subcubic. No argument here forces the required coverage at an arbitrary minimum.
