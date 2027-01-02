# Nearly monotone short rungs on the minimum cycle through two prescribed edges

2 January 2027 UTC. This uses the [aggregate interval estimate](aggregate_intervals.md#1-statement-with-a-reusable-input) directly on the two rails of **one shortest cycle with both marks**. Neither rail is required to be a geodesic of the whole graph. Unlike a conclusion just about the ordinary distance between the two edges, this also controls where actual contacts to the opposite side have to occur.

## 1. The scale and the two rails

Use the hypotheses of [the packing argument](radial_thin_packing.md#1-the-distance-test-and-the-count), including a strict upper factor \(2+\xi\), \(0<\xi\le1/2\), and sufficiently small fixed starting tolerance below \(\xi/8\). The input we use is
\[
          \sum_{\rm failed}d_i\ll 1+z+n r^{-p}\ln^C(2r)
                                   =:B(r)
\]
for disjoint guarded tests of distance at least r in the 2-connected X of order \(n\le2N\), with z original low sites. Use the global logarithm when only that version of the input is available. All constants may depend on these hypotheses.

Take different real edges e,f and **any** minimum-length simple cycle C containing both. The complementary paths after removing e,f are P,Q, oriented from e toward f. Their vertex sets are disjoint. One can be a single vertex. Use edge coordinates along each. A rung joins a P site to a Q site by a simple path otherwise off C. Include e and f themselves as rungs at the two ends. For integer \(r\ge1\), let \(I_r\) be the P coordinates at which some rung of length at most r starts. Take the corresponding list on Q as well.

There is a fixed \(A=10^4/\xi\) such that
\[
   \boxed{\displaystyle
     \sum_{\substack{a<b\ \mathrm{successive\ in}\ I_r\\ b-a>Ar}}(b-a)
                                    \ll B(r).}                         \tag{1}
\]
The same estimate holds on the other rail. A vertex case follows by first taking a shortest cycle through the required sites x,y, then choosing one edge at each along it. They may be chosen different, and the cycle is still shortest through those two edges.

## 2. A geometric restriction on order and intersections

P is geodesic in \(X-V(Q)\), and conversely. Otherwise reclose using e,f and the other unchanged path. This remains true for adjacent e,f with one singleton rail.

Two rungs of lengths at most r meeting at any common **open** site have P tips at coordinate distance at most \(2r\), since they connect those tips off Q in that cost. The same holds for their Q tips. In particular rungs at P separation greater than \(2r\) have disjoint open parts. For two rungs at pairs \((a,c),(b,d)\) with \(a<b,\ c>d\) and disjoint interiors,
\[
                                (b-a)+(c-d)\le 2r.                    \tag{2}
\]
Indeed these are four different tips, and neither rung can be e or f. Use P from e up to a, the first rung and Q from c to f. Separately use Q from e up to d, the other rung and P from b to f. The paths are disjoint and reclose with both designated edges. A violation shortens the actual cycle. Thus a strict inversion of the Q order is impossible whenever either pair of coordinates is separated by more than \(2r\), even if disjointness of interiors was not initially assumed.

Fix a gap \((a,b)\) in (1). Among all length-at-most-r rungs starting at P positions no greater than a, choose one with largest Q position c, using the largest P position \(a'\) to break ties. At the other end choose the smallest Q position d among rungs starting at or after b, with smallest P position \(b'\) to break ties. Then
\[
        c\le d,\qquad a-2r\le a'\le a,\qquad b\le b'\le b+2r .
\]
For instance at \(a'<a\) a rung at a must have strictly smaller Q coordinate, giving the bound by (2) or the intersection test. There is no short rung at any Q site strictly between c and d. Such a rung would contradict one of the two extremal choices, since its P contact cannot be strictly between a and b.

These rungs have disjoint open parts, and together with \(P[a',b']\) and \(Q[c,d]\) they form a genuine simple cycle, including the case \(c=d\) of a common terminal. This last case is why a claim that the Q contacts have to be distinct would be too strong. For different long gaps the **open** Q intervals so obtained are disjoint and ordered. A rung at the end of an earlier P gap is among the candidates on the right of that gap and on the left of the next one.

## 3. Charging failures simultaneously

Assume r sufficiently large and take \(l=\lfloor r/10\rfloor\). On P take consecutive full l-edge intervals in \([a+3r,b-3r]\). On Q do the same in \([c+3r,d-3r]\), taking none there when too short. Use the guarded intersection of two open l-balls with the ends restored at each interval, as in [the triangle test](radial_thin_packing.md#2-one-type-of-failure-is-entirely-local).

Here is the distance check. Any P site inside the indicated range has X-distance greater than r from the whole Q. Otherwise follow a shortest approach to Q up to its first hit. Its last P visit has P coordinate within r of the starting position by geodesicity off Q. Its remaining portion supplies a prohibited short rung in \((a,b)\). The analogous statement on Q follows from the absence of short rungs in \((c,d)\). Consequently each tested l-edge interval is a geodesic in X as well. Every variable open site stays within distance less than l from both ends in the graph with the opposite rail removed.

The chosen supports avoid the rest of their own rail, and their open sites are disjoint for all intervals on that rail by the [strict open-ball calculation](protected_interval.md#1-tiling-sections-whose-small-balls-stay-inside). Opposite-rail supports are disjoint since \(2l<r\). They also miss the selected end rungs. A meeting in an open rung would join a tested position to the corresponding rung tip off the opposite rail at cost at most \(r+l<3r\), impossible. The endpoint cases are already excluded by the rail checks. The same argument applies to every gap even if the chosen end rungs at **different** gaps meet one another. They are never required simultaneously.

One cycle of §2 has at most \(20r\) fixed edges outside the selected intervals, counting all flanks, the two possible overhangs, remainders and rungs. Its total price before substitution is at least \(b-a\). A successful interval contributes excess at least \(\xi l/2\). If the summed length of its failed intervals were less than \(\xi(b-a)/4\), using the original choices at the failures would still give positive excess in the cycle interval since \(b-a>Ar\). All these choices are independent on this **one** cycle, a contradiction.

Across all the long gaps, two colors suffice to make the tests vertex-disjoint. Alternate consecutive intervals on each rail, whose selected portions in different gaps are ordered with the stated margins. Any nonadjacent intervals have disjoint two-ball tests, including restored ends, by the same geodesic calculation. Opposite rails are always separate. Applying the aggregate input twice at l proves (1). For bounded r the trivial order bound covers the assertion.

## 4. A moment of actual rung costs

For each site u of either arm, set
\[
    R(u)=\min_{\text{rungs }T}
             \big\{|T|+\operatorname{dist}_{\rm arm}(u,\text{its tip of }T)\big\},
\]
where \(|T|\) is in edges. This price permits a short initial walk on the same rail to a genuine departure. By (1) the number of sites with \(R(u)>(A+1)r\) is \(O(B(r))\). In particular
\[
                 \max_u R(u)
                       \ll 1+z+n^{1/(1+p)}\ln^{C/(1+p)}(2n).
\]
For if there is any gap in (1), it pays at least \(Ar\) against that bound. At the local logarithm and \(z=O(1)\), for every fixed \(0<s<p\) one gets
\[
                            \sum_{u\in C}R(u)^s=O_s(n)
\]
by summing dyadic price levels. In particular for the bounded-low case and \(B(r)=o(|P|)\), there are \(\Omega(|P|/r)\) rungs at P-tip spacing greater than \(2r\), with pairwise disjoint open parts and weakly increasing Q tips. Indeed the radius-\(Ar\) neighborhoods along P of the original short-rung tips cover all but \(o(|P|)\) sites. Greedily space the tips and use §2.

Thus a long minimum joint cycle with scale \(D\gg n^{1/(1+p)}\) by a fixed power has a polynomial number of separated starts at prices \(r=o(D)\) by a fixed power. The conclusion permits plateaus in the opposite order. It makes no unconditional assertion about a matching of the rungs on **both** arms. A shortest joint cycle and a longest terminal path have opposite extremality in these price tests.

## 5. When ordinary distance is much smaller than the cycle

Use an ordinary shortest path G joining the endpoint sets of e and f, of length d. Among shortest choices minimize its number of edges off C. The case of a common vertex uses a one-site path. Let m be the length of P. There are at most \(O_\xi((1+d)r)\) exceptional P coordinates, besides the \(O(B(r))\) long-gap cost in (1), such that **every other position** has a rung of cost at most r starting within \(Ar\) on P and landing at a site of \(G\cap Q\). In particular
\[
 \boxed{\displaystyle
 m\ll B(r)+r\Big(1+d+\sum_{u\in G\cap Q}\deg_X u\Big) .}           \tag{3}
\]
The contact set on the right is on the *other* rail and has at most \(1+d\) sites, with the exact same ordinary path G usable for either direction.

Indeed the successive visits of G to C on a common rail are adjacent along it. An off-cycle excursion with ends there could be replaced by the intervening rail portion by geodesicity off the other rail. Erasing loops would contradict shortestness, or the replacement uses fewer edges off C. Between different rails every successive-visit portion of G is a rung.

Take any rung of cost at most r with tips \((i,j)\). Either one of the tips is on G, or the successive C visits of G must go from a coordinate below the corresponding tip on its own rail to one above the corresponding tip. The first visit has coordinate zero, the last has terminal coordinate, and equalities were already counted. Such a transition cannot stay on a common rail, so is a G rung, of some cost t. Its two endpoints are strictly inverted relative to \((i,j)\). By the two tests of §2, now adding costs r and t, i lies within \(r+t\) in P coordinates of that rung's P tip, even if the rung interiors intersect.

Thus all short-rung starts **except** those reaching \(G\cap Q\) are on \(G\cap P\) or in these \(r+t\) ranges. There are at most d such G rungs and their t sum is at most d. Enlarging all the exceptional ranges and individual sites by \(Ar\) still costs \(O_\xi((1+d)r)\). Outside that bill and the long gaps, the required rung to \(G\cap Q\) exists. Keep a maximal list of such starts at spacing greater than \(2r\). Their open supports are disjoint by §2, so their last edges are different, also at a common Q hub. Their \((A+2)r\)-neighborhoods on P cover the remaining sites. This proves (3).

In particular if \(B(r)+(1+d)r=o(m)\), there are \(\Omega(m/r)\) short rungs with separated P tips, private open supports and **all** other ends among at most \(1+d\) positions on G. At least one actual site on the other rail has \(\Omega(m/(r(1+d)))\) such approaches. They can be chosen inside a single coordinate interval on P because the list of their other tips is nondecreasing. For a single joining vertex, all these paths end at that same vertex when Q is stationary. This conclusion still allows repeated visits to that vertex on different cycles. Only one pair of such disjoint approaches is used in closing any one cycle.

Under [the difference-count iteration](price_difference_seed.md#3-iteration-consequence) any fixed \(1<p<2\) is available. In particular \(B(r)=o(m)\) at \(z=o(m),\ m\gtrsim n^b,\ r=\lceil n^\rho\rceil\) whenever \(\rho>(1-b)/p\). For fixed bounded d and \(b>1/3\) this gives a polynomial number of approaches to one of the boundedly many actual hubs (choose \(p<2\) close enough to two, then \(\rho<b\)). Their individual cost may still grow.

[Finite checks](radial_rung_check.py) and [receipt](radial_rung_check.txt) test 359 bracketed physical cycles (152 sharing one opposite hub), 140 reversed pairs, 2,304 ordinary distance tests and 3,287 forced contacts on the ordinary connector. Run `python -B radial_rung_check.py` with NetworkX. These graph tests use no strict interval input.
