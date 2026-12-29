# The form of a dense matching of slots with very large true maxima

29 December 2026 UTC. A restriction on actual chord positions of an arbitrary logical cycle in an opening. It combines the polynomial density estimate for power links with an adaptive reassembly. It does not assert that the obstruction exhibited here is necessary in every first failure.

Use the [ordinary comparison and price bounds](absolute_prices.md) throughout a least derivation. Let \(C\) be any actual logical circuit, \(M\) the global opened circumference, and \(L=\lceil\log_2(2M)\rceil\). Put
\[
              B=\left\lceil 2^{(\log_2 L)^{1000}}\right\rceil,\qquad J=B^{10}.
\]
Thus \(B=M^{o(1)}\), growing faster than every power of \(L\). Suppose a matching of at least \(M/L^a\) direct logical chords of \(C\), at fixed \(a\), has true maxima above \(J\). A large value far outside a chosen weak interval is allowed.

## A large family of ordered windows

There is a fixed \(c\) such that for sufficiently large \(M\) one can choose at least \(M/(B L^c)\) **disjoint** pairs of disjoint rail intervals on \(C\), each pair carrying at least \(B/L^c\) of the given chords in matching order after independent orientations of the two rails. The two rails have at most \(B\) logical sites apiece and each can be realized at its weak lows on at most \(B\) physical sites. The different pairs may be interlaced on \(C\). All claims on chord prices are for the matching specified in the hypothesis.

Use [the trim](route_trim.md) on \(C\), cutting the \(O(L^2)\) exceptional edges and opening once as needed. The remaining chosen lows have total \(O(M)\). Make path bins on at most \(B\) physical sites by skipping each next step that would overflow the bin. There are \(O(M/B+L^2)=O(M/B)\) bins. Each contains at most \(B\) anchors. At most \(O(BM/J+BL^2)\) of the matching chords have tips in one bin, since one chord per such bin could replace the intervening arc independently in the original cycle. If this replacement leaves a single direct edge duplicating an old one it would violate simplicity. The price bound on the total number of such expensive slots on any simple circuit is \(O(M/J+L^2)\).

Each remaining chord is nonbare. Those with selected lower above \(32 B\) number at most \(O(M/B^{1/3})\) by [the two-bin estimate](rim_ears.md#parallel-ears-at-two-bins) with logical length one. That argument needs only these disjoint bins and their price bound. The remaining chords admit a power price through \(64B\) in their actual weak intervals. For \(A>1000(a+2)\) apply [the power-link bound](SignedTripodSaving.md) with bin size \(64B\) to just the chords belonging to bin pairs with fewer than \(B/L^A\) of them, with \(h=\lfloor B/L^A\rfloor\). Then \(z\ge L^A\), so \(\log_2(128B)\le z^{.0001}\) eventually. This discards only \(O(M/L^{A/1000})\) chords. The chosen powers are used only in this projection. The true maxima in the order comparisons are unchanged.

Choose a maximal disjoint collection of surviving bin pairs. Each pair accounts for at most \(2B\) remaining chords, giving \(\Omega(M/(B L^a))\) pairs. Only \(O(M/J+L^2)\) can be nonmonotone. Traverse \(C\) and process nonmonotone pairs one at a time. Both unused bins in any later pair are still whole, possibly reversed or in a different order. Nonmonotonicity survives these changes. In the current orientation choose two chords \(a_1b_1,a_2b_2\) in order \(a_1,a_2,b_1,b_2\), since the second list is not decreasing. Replacing the two short intervals with the chords gives one simple cycle retaining all previously inserted chords. The price bound on that cycle gives the count.

For each remaining pair orient its two paths so the order agrees. These are ladder windows as asserted. The original cyclic order can be either nested or crossing. The two extreme direct rungs and the intervening rails close to a simple local cycle, on which the internal rungs are nested. Only the two local rail orders enter this assertion. The original \(C\) is retained for the global reassemblies. No pair discarded above contributes a presumed connection to another one.

## Almost no distant access of modest length

Trim each window to its extreme rung contacts and call the number of windows \(p\). Give the positions of its rungs consecutive integers and interpolate strictly along the two rails. For any **fixed** \(b>0\), the number of different window and integer-position pairs from which one can reach a distant rim site along a path of at most \(K=\lceil 2^{(\log_2 L)^{10}}\rceil\) logical edges, with open interior off \(C\), is
\[
                                 o(M/L^b).                         \tag{1}
\]
Here distant means either outside that window's two rails, or at longitudinal displacement at least 20 in the same window. Only extra edges and genuine ears are counted. No disjointness of the original witnesses is assumed. A separate argument is needed for contacts at unrestricted distance through long resources.

First test **disjoint** families with coordinate separation at least six between starts on a given ladder, omitting positions within six of its ends, and using the weaker cutoff five on displacement for a same-ladder link. Allow lengths at most \(2B^2\). By [six ports](six_ports.md#true-prices-on-a-disjoint-window-family), with \(t\le B,\ p=O(M/B)\), their size is at most
\[
         O\left(B(M/J+L^2)+p L^2\right)=O(ML^2/B).             \tag{2}
\]
The term from their total length is absorbed since \(B^2/J\to0\). The exceptional end positions themselves number only \(O(p)\).

Suppose the asserted bound fails. Take a fixed fraction of the starts separated by at least 32 indices inside each window, omitting bounded end neighborhoods. For each such start fix a witness of length at most \(K\). Take a maximal vertex-disjoint family of links of length at most \(2K\) with sources among those starts and displacement at least five on returns to their own window. Its union \(Z\) has order \(O(KML^2/B)\) by (2). Omit any start within ten coordinates of a site of \(Z\) on the rails, at cost \(O(|Z|)\). Every remaining witness hits \(Z\). Truncate at its first hit. The prefixes are private off \(Z\), since an earlier intersection of two of them would give a link of length at most \(2K\) between their starts, disjoint from \(Z\). Distinct windows are separate and starts within a window were spaced. These accesses have signed cost at most \(K\).

Apply [the shared-contact block test](shared_ladder.md#disjoint-small-windows) with parameters rescaled as follows. Split the windows at all \(Z\) sites in either rail, removing a constant number of adjacent indices at each break to avoid using a split rung. Count the \(p\) original windows as separate pieces too. Restrict to a common source rail by swapping the names within each window if needed. The total rail low cost is \(O(M)\) by construction, and
\[
       U=\left\lceil 2^{(\log_2 K)^4}\right\rceil,\quad
       P=K^{10(b+3)},\qquad (p+|Z|) U L^{b+2}=o(M).
\]
Retain \(\Omega(M/(U L^b))\) blocks of \(U\) consecutive starts with combined rail bill at most \(UP\), omitting partial end groups and paying \(O(M/P)\) for over-budget groups. Arms in these blocks are private off \(Z\), and every simple connecting path along the specified rails with a selection of their own rungs is genuine. A block needs no support outside its two rail portions and its chosen incidence arms.

In the cited proof the four-position argument loses \(O(U/P+P^2)=o(U)\), since \(K\le P^2\). Groups of five and the two-role test then give the actual switches for the last interval comparison. The density check still holds since \(\log U\) grows faster than \((\log P)^2\). The full-price multiplier count over all blocks is \(O(|Z|L)\) by absolute pricing and the one-defect comparison. The block count is larger, so one block violates dyadic avoidance. This proves (1).

## The unresolved alternative

In the absence of long resources [local closure](ladder_closure.md) controls dense ladders. In applying that idea here the size scale matters. A single window has only about \(B\) sites, which can be negligible compared with the global \(M\). The sum of the orders of disjoint local arms entering different windows need not be bounded by \(M\) solely by disjointness. Formula (2) pays for a simultaneous assembly including its actual total lengths. It gives no bound if most of that length is spent on a collection of extremely long connectors. In particular (1) is a short-return assertion, with \(K\) specified above, not a cut for all paths through a giant component.

## One small cut hits even the arbitrarily long returns

The [ordered-pair lemma](even_word.md#back-to-the-ladder-windows) now bounds the matching size in (2) by \(O(ML/B)\) **without a length cutoff**. Indeed \(p=O(M/B)\), \(t\le B\), \(J=B^{10}\), and \(B^2 L^2=o(M)\). Here is the resulting version of the [large-ladder cut](ladder_closure.md#distant-contact-theorem).

Retain any family of sources on the two rails, in each window mutually spaced by at least 32 in longitudinal coordinate and at least 32 from the two ends. A source is to be joined to an arbitrary distant rim site as above by a path internally off the rim. Keep only extra edges for a direct path. There exists a set \(Z\) of
\[
                             O(ML^2/B)
\]
original vertices, including both marker ends, meeting **all** these paths. Randomly take half the sources independently and allow a rim vertex as destination only when outside the longitudinal radius-five neighborhood of every sampled source in its own window. Sites off all windows need no such test. Each requested ordered pair has probability at least \(1/4\) to be permitted, because at most one other source can interfere. There are at most \(M^2\) pairs. A list of \(O(L)\) choices covers them all by the union bound. Direct the links out of sources and into permitted destinations, prohibiting any internal visit to the rim. A rung cannot be a permitted direct link. Each integral packing of vertex-disjoint paths in one test meets the spacing and displacement conditions of the ordered-pair lemma. Vertex Menger with endpoint cuts now gives a set of order \(O(ML/B)\) per test. Union the sets and add the marker ends.

This cuts **paths**, not whole stars. A high site in \(Z\) may still touch many of the protected positions in different windows. Truncating a very long path at that site does not bound the signed price of its prefix. That is why the full positional exclusion in (1) is still stated for the shorter witnesses.
