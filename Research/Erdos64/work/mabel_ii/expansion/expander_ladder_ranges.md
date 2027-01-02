# Keeping several rungs from one long path

2 January 2027 UTC. This improves the exponents in [the width ladder](width_ladder.md#1-result). We retain a common number of long ears from each of the selected paths until after the nested lists are fixed. A system of distinct representatives at the deep tips recovers the terminal retention needed for Menger. At the last replacement either side can pay, as the two available costs add to at least two rung lengths.

## 1. Result

Keep the finite 2-connected graph, retention constant and terminals of the width ladder. For its **same selected terminal set** on a simple cycle, the conclusion
\[
       \#\{\text{paths of order at least }p^{1/2-a}\}
                                    <p^{1-b}                     \tag{1}
\]
in every vertex-disjoint family joining its terminals holds for all fixed
\[
                  a,b>0,\qquad 5a+5b<1/2 .                       \tag{2}
\]
Here p is the circumference and the bound holds at all sufficiently large terminal counts. No minimum-degree assumption or restricted relation between graph order and circumference is used.

Use the [maximizing physical score path](width_ladder.md#2-one-maximizing-path) P of the 3-connected skeleton T with its greatest passage weights. We recall the facts used below.

* Every simple T path has weight at most \(5p/2\) by the [path-cover theorem used in the selection](width_cycle.md#2-a-genuine-simple-skeleton). The score of P is \(O(p)\). A traversal between the two ends of a parent interval, avoiding P elsewhere and using only that interval and outside sites, has weight at most its score.
* The selected terminal set A lies on P and has constant-loss retention in T. In particular it is the set of sites selected **before** looking at the proposed family in (1). Disjoint physical paths between its sites project to disjoint simple paths in T with at least their true edge lengths in weight.
* Between two disjoint subpaths of P, disjoint rungs of weight at least r missing both rails internally number at most \(p^{1+o(1)}/r\), by [the two-order traversal](../../astra63/almost_linear_rungs.md#1-statement). On a single path, disjoint ears of weight at least r number at most \((p/r)^2p^{o(1)}\), by splitting it in halves and charging one ear for each occupied parent at a common depth.

## 2. Common length and multiplicity

Suppose (1) fails along a sequence, keeping \(\lceil p^{1-b}\rceil\) such paths. Write
\[
                  R=1/2-a,\qquad \kappa=R-b .
\]
Omit paths visiting P more than \(C p^b\) times at a sufficiently large fixed C. The discarded count is at most one quarter of the list since P has at most \(5p/2+1\) sites. Omit also the \(O(p^{1-R})=o(p^{1-b})\) paths spending \(p^R/4\) or more weight on P edges. The remaining paths each supply ears of summed weight at least \(p^R/2\). Here take each portion between consecutive P hits that is not a P edge. Include chords.

Cap each such ear weight at \(p^R\) for counting only. On each path choose a dyadic band whose total capped weight is at least a constant times \(p^R/\ln(2p)\). The cap preserves this argument even when a single ear is longer than the threshold. Keep every other ear of this band along that path to ensure disjointness including both tips. At some single band with lower price r, at least \(p^{1-b-o(1)}\) paths give this construction. On each keep a common integer s of its ears with
\[
          s r\ge p^{R-o(1)},\qquad s\le C p^b,\qquad
                                    s r\le p^{R+o(1)} .
\]
Indeed take at least one and otherwise the floor of a sufficiently small fixed multiple of \(p^R/(r\ln(2p))\).

Pass to a subsequence with \(s=p^{\sigma+o(1)}\), \(0\le\sigma\le b\). Thus \(r=p^{R-\sigma+o(1)}\), and we have \(p^{1-b+\sigma+o(1)}\) mutually disjoint ears. Each has its true weight at least r. The same original path is recorded at most s times.

## 3. Choose parent occupancy before the score cutoff

Group each ear at its first split in a binary bisection of P. Take a common depth, then a common dyadic band \([N,2N)\) in the **number of ears per occupied parent**, still retaining \(p^{1-b+\sigma+o(1)}\) ears. Both selections cost only logarithmic factors. Write m for the number of parents in this band. By the two-rail count on each parent,
\[
                    mN=p^{1-b+\sigma+o(1)},\qquad
                    N\le p^{1+o(1)}/r,\qquad
                                   m\ge p^{\kappa-o(1)} .
\]
Discard parents of score above \(L=C' p/m\), with \(C'\) a sufficiently large fixed constant to retain at least half, since at this depth the summed score is \(O(p)\). We can use m for the remaining count at a change by at most a fixed factor in L.

As in [the ordered lists](width_ladder.md#3-many-long-paths-would-give-many-nested-systems), no increasing list on a retained parent has more than \(1+L/r\) members. The alternating traversal of an odd number of such rungs preserves the exterior and has to fit the score. By sorting on the first tips and grouping by the ending lengths of longest increasing subsequences, some decreasing list has size at least \(N/(1+L/r)\). Here \(r\le L\) by the one-rung traversal, so
\[
              N/(1+L/r)\gtrsim mNr/p=p^{\kappa+o(1)} .
\]
Take a common \(k=p^{\kappa+o(1)}\) rungs of reversed order per ladder. The m ladders are disjoint, including all rung interiors.
## 4. Deep tips with different original witnesses

Order the tips in each ladder \(x_1,\ldots,x_k,y_k,\ldots,y_1\). Let
\[
                              t=\lfloor k/(5s)\rfloor .
\]
Choose t first tips per ladder among indices at least \(3k/4\), each with a **different original path over all ladders**. Indeed any j ladders supply at least \(jk/4\) such occurrences. Each original path supplies at most s of them, so there are at least jt different paths. Hall's theorem with t copies of every ladder gives the selection.

The chosen tips have mutually disjoint approaches to different A sites by taking portions of the recorded original paths. These approaches serve only to prove retention. They need not be simultaneously usable with the subsequent traversal. Specifically after a small deletion list, at most that many approaches are hit and at most a constant times that many A endpoints miss the A giant. Thus the selected tips have constant-loss retention at their own size. Split the ladders into two equal lists, ignoring at most one. Menger supplies \(\Omega(mt)\) disjoint T paths joining their respective chosen first tips.
## 5. Pair incoming contacts on one destination ladder

Use [the original ranks](width_ladder.md#4-short-rank-changes-within-a-ladder) with the actual L and r. A step between successive visits to the union W of P and all the selected rungs, within one ladder, changes rank by at most
\[
          q=\lceil10+L/r\rceil\le p^{2a+b+\sigma+o(1)}=o(k).
\]
A site of rank at least \(k/4\) is deep and has the [open approach](width_ladder.md#4-short-rank-changes-within-a-ladder) from an outer tip using weight at least \(D=kr/10\) and missing the outer rung except there.

As in [the exit argument](width_ladder.md#5-deep-departures-cannot-serve-many-different-ladders), read each disjoint path until its first W visit outside its own source ladder, keeping the step to that visit. Among those with deep departure take one per different source ladder. Let \(P'\) replace every ladder interval on P by its outer rung. Append the open approach at each source to its departure. The result starts on \(P'\), has weight at least D and ends at the first indicated destination. Its open part misses \(P'\) and, within W, uses only sites of its own ladder. Distinct sources give disjoint open parts. When the end is on \(P'\) we already have a disjoint ear, provided we count these alone. Thus at most \((p/D)^2p^{o(1)}\) of this kind occur.

For the others each destination is in a different ladder from its own source, outside \(P'\). Independently color the ladder names by two colors and retain only departures from the first color to the second one. Some coloring keeps at least one quarter. At each destination ladder two simple paths **off \(P'\)** cover its available destination sites. Take the original interval with its two end sites omitted, and the zigzag through rungs \(R_2,\ldots,R_k\) in inward order. Use the path containing more of these arrivals. Only one such path will be used in each destination.

At a destination with two or more arrivals on its chosen path, pair consecutive arrivals in that path order, leaving at most one unused. The intervening segments and their two incoming paths give disjoint \(P'\) ears. At a destination with just one chosen arrival, connect it in that ladder to its first hit on the outer rung or one of its ends. This gives one more ear. All ears are disjoint including tips, because destinations and sources have separate colors, there was just one departure per source, and the original arriving steps had distinct tips and interiors off W. Each ear has weight at least D. This captures a fixed positive fraction of all the deep departures kept before coloring. Thus the entire count of starting ladders with any such deep departure is at most
\[
               (p/D)^2p^{o(1)}\le p^{4a+2b+2\sigma+o(1)}
                  =o(m)
\]
by the one-path ear bound and \(5a+5b<1/2\).

At most t paths started in each discarded ladder. Thus some source ladder has \(\Omega(t)\) paths reaching rank below \(k/4\) before departing it. Retain their prefixes only until that first shallow visit.
## 6. Paying long rank changes together

Consider steps of these prefixes crossing some level between \(k/3\) and \(2k/3\), between successive W sites. To a change between ranks \(i<j\), \(j-i\ge6\), assign the closed interval \([i,j+1]\) in rank coordinates. Both ranks are internal, with room for the extra rank, by the bound \(q=o(k)\). We claim the union of these intervals has length \(O(L/r)=o(k)\).

First take any subcollection of disjoint such intervals. Make the following local replacement in each. Between the two outer tips of rung i and the two tips of rung \(j+1\) we need two disjoint paths, in either pairing.

1. From one outer tip reach the first site of the step along its side, or use the indicated portion of rung i if the site is internal to it. Follow the step. From the second site continue inward on its side to rank \(j+1\), first using a portion of rung j if needed. This path misses all interiors on either side strictly between ranks \(i+1\) and j, and misses all the rungs with indices \(i+1,\ldots,j-1\).
2. From the other outer tip go inward and alternate on the whole rungs of indices \(i+1,\ldots,j-1\) in order, going from the current side to its opposite each time. Continue inward to the remaining rank-\((j+1)\) tip. If the last side would be wrong, omit the last rung. The starting and finishing side portions avoid those of the first path, since they are opposite at both margins of the replacement. The two paths are disjoint and at least \(j-i-2\) whole rungs were used.

For this construction a rail position between two rung tips has the rank of the preceding tip in **inward** order. Thus the fixed side at a step end never forces use of a skipped rung. The step has no internal W site, and steps in disjoint intervals are disjoint even if they occur on a common prefix.

Use these replacements together. Between them continue along both old sides. They supply two disjoint paths covering the distance from outside to inside the ladder, possibly exchanging the roles of the sides. Join the two innermost ends by the original central interval. This gives **one** simple traversal between the outside ends, extendible to the parent ends. Its weight is at most L. Thus the sum of interval lengths over this disjoint collection is \(O(L/r)\). Taking disjoint intervals greedily longest first covers the whole union by their threefold dilates, proving the claim.

Consequently one can choose \(\Omega(k)\) half-integer levels between \(k/3\) and \(2k/3\), separated by at least 20, such that every step crossing one of the chosen levels has rank difference at most five. Indeed only \(O(L/r)\) half-integers lie in the excluded union, by the same dilation estimate.

## 7. A simultaneous single-side replacement

At each chosen level take on each retained prefix its first step crossing down through that level. These steps all have distinct endpoints, by the bounded rank displacement, the spacing and disjointness of the prefixes. At most \(O(L)\) use a site of the original ladder interval. But
\[
                 kt\ge p^{1-2a-2b-\sigma-o(1)}
                       \gg L
\]
because \(L\le p^{1-\kappa+o(1)}\) and \(3a+3b+\sigma<1/2\). Thus on \(\Omega(k)\) levels one can choose a step with both ends internal to two different rungs.

From each of the two left tips take its rung portion to the selected step, joining them by that step. This gives a replacement between the left tips. The same from both right tips gives a replacement on the right. The two weights sum to at least \(2r\), so choose one of weight at least r. At least half the chosen levels use a common side.

Their rank ranges are disjoint, so those replacements have disjoint old intervals and disjoint new open parts, avoiding both the other side and the center. Installing them together gives a simple traversal across the parent of weight \(\gtrsim kr\gg L\), using \(r/t\ge p^{b-o(1)}\). This contradicts the score bound, proving (1). No particular step needed an endpoint far from a prescribed side of its rung.

## 8. Diameter renewal with the stronger exponents

In [the puncture width proof](expander_puncture_width.md#3-producing-and-renewing-the-small-diameter-support) use the same hosts, cycle bound and estimates but now suppose \(\Delta(X)\le w^\delta\) with \(1/2<\delta<5/9\). Take \(\lambda_0>\delta\) sufficiently close to it, with
\[
                      \delta+\lambda_0<10/9,\qquad
                             7\delta+2\lambda_0<5 .
\]
At the current \(\rho=\delta+\lambda_i>1\), choose \(1-1/\rho<b<1/10\) and \(0<a<1/10-b\). The same retention and Menger step now gets the next individual matching and diameter exponent arbitrarily close from above to
\[
             \rho(1/2-1/10+1-1/\rho)=7\rho/5-1 .
\]
Choose \(\lambda_{i+1}=7(\delta+\lambda_i)/5-1+\zeta\) for a sufficiently small fixed \(\zeta>0\). The decrement is bounded below by \((5-7\delta-2\lambda_0)/5-\zeta>0\). Thus the half threshold is reached after finitely many steps, with the same terminal count in powers and the same final contradiction.

Under the hypotheses of that proof, including short surviving distances for all subpower deletions, we therefore obtain
\[
                            \boxed{\quad
                   w\le (1+\Delta(X))^{9/5} n^{o(1)} .
                                 \quad}
\]
In [the associated local count](expander_puncture_tail.md#2-deleting-the-high-names-once) replace the conditions there by \(\tau+\lambda<10/9,\ 7\tau+2\lambda<5\). The same argument applies directly with \(\rho=\tau+\lambda_i\), including the case at or below one. For \(5/9\le\delta<1\) this gives a count of \(\Omega(w/\ln^2(2w))\) distinct sites of X-degree at least \(w^\tau\) in one compact support at every \(\tau<10/9-\delta\). This last comparison on degree requires the puncture assumption, unlike the finite ladder estimate (1).
[Finite checks](expander_ladder_ranges_check.py) and [receipt](expander_ladder_ranges_check.txt) test the orientations of simultaneous two-track traversals and the Hall and exponent budgets. The [displacement and promotion variant](expander_ladder_promotion.md) uses additional arguments and further improves (1).
