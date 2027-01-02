# No difference modulus needed for short windows

2 January 2027 UTC. Assume X is simple, 2-connected, dyadic-free of order n. Assume every finite distance in X after any subpower site deletion is subpower, uniformly at prescribed subpower bounds. Use the [tunable edit](edit_target.md#1-a-tunable-edit). In the presence of a cycle of polynomial length assume that for each prescribed \(h=n^{o(1)}\) there is an h-reserve K of order \(n^{o(1)}\) as in [the reserve theorem](expander_reserve.md). This last premise is where its earlier guarded inputs enter. The deductions here do not require any expansion or maximum-degree assumption.

## 1. Statement

Let C be any simple cycle or path of length \(m\ge n^a\), fixed \(a>0\). A window is a proper subarc together with a list of genuine simple alternative passages at its two tips. Include the unchanged subarc. A list must have **at least two different prices**. There is no restriction on their difference gcd. Different windows are edge-disjoint, their supports meet only at possible common tips of consecutive arcs, and each passage avoids the rest of C except at its own tips. It may visit its own old section freely.

For prices at most \(n^{o(1)}\) in every window,
\[
                          \sum |\text{old arc}|=o(m).          \tag{1}
\]
Consequently at any fixed \(c>0\) there is \(\lambda>0\) such that even at prices through \(n^\lambda\) the total is less than cm for large n. Otherwise take violations at exponents tending to zero. This upgrades [the positive coverage result](shared_positive_windows.md) at the additional metric and reserve hypotheses here.

## 2. Installing a formal edge on an exterior portion

Suppose (1) fails, initially on a cycle at a fixed fraction \(c>0\). Take h a common subpower price bound for the windows, and take one K as above. First discard every window whose support meets K. This costs at most \(2h|K|=n^{o(1)}\) edges. Simultaneously put the longest option on each remaining window. The length and covered fraction cannot decrease, since all increases are in covered length. The simultaneous choices and the subsequently considered individual choices are simple by the support condition. We need consider only two options per window, of costs differing by an integer between one and h.

Let a current genuine cycle of polynomial length M and coverage \(d\ge c/2\) be given, with all retained supports avoiding K. We install a marked return consisting of a **new two-edge path** between two different K sites, with its own degree-two middle vertex.

* At two or more hits of K, take all consecutive portions of the cycle between hits, closing each by its own marked return. All windows stay whole, missing every end. Ignore portions of length below \(M^{0.99}\), of combined length \(o(M)\).
* With one hit x, in \(X-x\) take a shortest approach from the remaining K sites to the remaining cycle sites. It has subpower length, is internally off both sets, and its two ends are y in K and z on the cycle. Use both x-to-z arcs, closing each by that approach and the marked return between x,y.
* With no hit use two disjoint approaches between K and the cycle, stopping at first hits. Such a pair exists by 2-connectivity. One can take total length subpower by [the rank-two argument](expander_local_modulus.md#2-a-uniform-guard-for-the-rooted-decomposition). Indeed take one shortest path and for each hit on it a shortest one avoiding that site, all subpower. Their union has the required rank. Use both arcs between the arrival sites, with the two approaches and the marked return between the two K starts.

Drop windows meeting any approach in their supports, at subpower total cost, and ignore portions below the same threshold in the latter cases. Total order, counting all retained portions with their approaches and markers, is at most \(M+n^{o(1)}\). One resulting cycle has polynomial length \(L\ge M^{0.99}\) and coverage at least \(d-o(1)\). Its windows still have longest realizations and valid alternatives.

Edit **only** in the connected component containing this synthetic cycle in
\[
                       X-(V(K)-\{x,y\})
\]
with that single marked return added, where x,y now denote its two K ends. This component is simple and has subpower diameter: old connected components have this diameter by the metric hypothesis and the new path joins at most two of them. Thus its bisection bound is subpower. Every activated alternative used on the synthetic cycle stays in that component because its support avoids K and its tips are retained. The [edit operation](edit_target.md#1-a-tunable-edit) needs no dyadic exclusion on this graph. Requiring an edge at the new vertex in every edit keeps **both** marker edges. It will be only after the numerical choice that we replace them by a genuine passage inside K.

## 3. Arithmetic at a single stop

Put \(G=\lceil L^{0.90}\rceil\) and let D be the greatest dyadic at most \(4L/5\), so \(D>2L/5\). Starting at L, shorten until the first length \(m'\le D+3G\). At each step of current length l apply the tunable edit with its comparison order l, \(\nu=1/100\), bound G and the specified marker edge. All lengths here are comparable with L. Thus the ratio of old edges dropped to new ones inserted is at least
\[
                             G^3/l^{2+\nu}\ge L^{0.69}.
\]
The total V of inserted edges over these steps is \(O(L^{0.31})\), by summing net decreases, and \(D+2G<m'\le D+3G\).

Discard every window with a support hit by any inserted edge endpoint throughout the edits. This costs at most \(4hV=o(L)\). Each undiscarded window remains whole until all its edges disappear together. Indeed an internal transition to a newly inserted edge would have required such a hit. Whenever present it still has all options, since an originally absent site reached during the edits also required an insertion.

If \(L^{0.95}\) covered edges still survive, at least \(L^{0.95}/h\gg G\) independent positive savings of size through h are available. Take any interval \([b,b+h]\) of true prices inside K at x,y. It has upper end at most \(|K|\). Put
\[
                               A=m'-2+b-D.
\]
This is positive and at most \(4G\). Take savings in any order until their running total S first reaches A. Then \(A\le S\le A+h\). Apply those changes to this one marked cycle and use price \(b+S-A\) inside K. Its interior misses the entire real exterior and all selected alternatives. The result is a genuine simple cycle of length
\[
                           m'-2-S+b+S-A=D ,
\]
a contradiction. Thus surviving coverage at the stop is \(o(L)\). No assumption on the relation between h and any surviving diameter after deleting K was used.

## 4. Increasing the covered fraction

Use [the first-disappearance accounting](shared_positive_windows.md#3-transferring-a-whole-interval-to-a-shorter-cycle). At each edit partition the edge symmetric difference into genuine simple cycles. Both marker edges cancel, so every such member is a real cycle of X. Their combined length over all edits is
\[
                      L-m'+2V\le 0.61L
\]
eventually. Their count is at most V: a member without a new edge would have to be the whole earlier cycle, whereas the marker is absent.

Charge each undiscarded window at first loss to the unique member containing it. Its internal sites are bivalent in that symmetric difference, and its alternatives meet no other site there by the insertion exclusions. Counting only members of length at least \(L^{0.60}\) loses at most \(O(L^{0.91})=o(L)\) edges. Hence retained members support at least \((d-o(1))L\) covered edges, with all options available on each member separately. One genuine cycle has coverage at least \(1.5d\) and length at least \(M^{0.59}\). In particular its retained windows avoid K. Repeat from §2 on just this cycle, keeping the very same K. After a fixed number of repetitions depending on c the coverage exceeds one. All lengths through this many steps have a fixed positive lower exponent in n. This proves the cycle bound.

For a simple path use a shortest X path between its ends. Ignore every window whose support meets that return. The cost is subpower. Split the original path into sections at the return hits, in original path order. The sections of length at least \(n^{a/2}\) have total length \(m-o(m)\), and each closes with the return portion between its ends to a real simple cycle with all its retained options. In particular there is a polynomial cycle so the reserve hypothesis is available. Any fixed positive fraction on the path would give such a fraction on one of these cycles, proving the path bound.

## 5. Exact surviving prices on consecutive intervals

For disjoint simple paths and cycles each of length at least \(n^a\), let m be their total length. Given any fixed \(c>0\), there is a fixed \(\xi>0\) allowing this simultaneous conclusion. Divide them into disjoint intervals of \(L=\lfloor n^\xi\rfloor\) sites each and a final remainder, in their own orders. There is a set Z off the family of size at most \(m/\sqrt L\) such that on intervals covering at least \((1-c)m\) edges, **every** simple alternative at the two end sites has length exactly \(L-1\) if it avoids Z, avoids the family outside that interval, and uses at most \(\sqrt L\) sites off the family.

Indeed assume \(0<c<1\). Choose \(\xi<\min(a,\lambda)/2\) using §1 at required coverage \(c/3\). Process the intervals once. At any failure retain the offending path and the original one, adding its off-family sites to Z before the next test. The lists are private and have prices through \(L+\sqrt L\le n^\lambda\). On every original path or cycle the failed intervals have total length less than \(c/3\) times its length. Thus there are at most \(cm/(3(L-1))\) failures, giving the asserted size. Every other interval still passes the test since Z only grew. The remainders and missing boundary edges together cost \(o(m)\).

In particular any permitted replacement **of a subinterval** with its two flanks retained also has exactly the old price. For example, at any fixed \(\eta>0\) there is \(\epsilon>0\) such that fewer than \(\eta m\) original sites admit a nonpath chord of span through \(n^\epsilon\) on their own path or cycle. Take \(c<\eta/4\), then \(\epsilon<\xi/2\) and discard the small neighborhoods of interval boundaries. A chord at a remaining site in an eligible interval would change its length. The same argument for short ears gives the exact span at a retained pair, subject to the common Z and avoidance conditions. No lower bound on the metric of that interval in the full ambient graph follows merely by omitting those conditions.

## 6. Wider intervals with near-linear counts

For the same path or cycle version, suppose each window has maximum price through \(m n^{-\sigma}\) with fixed \(0<\sigma<a\), and excess cardinality at least its own maximum price divided by \(B=n^{o(1)}\). Then (1) still holds. Indeed its positive difference gcd is at most B by counting multiples between its extreme prices. Use \(h=\lceil B\rceil\) and take the h-reserve at the outset. If needed on a path use the short return, clearing hit windows and dropping pieces below \(m n^{-\kappa}\) for \(\kappa\) as small as below. A subpower number of hits now costs \(m n^{-\sigma+o(1)}\). Normalize each old price to a maximum only **after** dropping the initial short pieces.

Here are the details changing the exponents of §§2–4. At a hypothesized positive fraction c choose \(j\) with \((c/3)(1.5)^j>1\), and take \(0<\kappa<\sigma/(1000(j+2))\). Let \(p=n^\kappa\) temporarily. In each installation drop portions below \(M/p\). On the selected synthetic cycle of length L use
\[
                       G=\lceil L/p^4\rceil .
\]
Apply the same edit at the current order with \(\nu=\kappa/2\). The total insertion count is \(O(p^{13})\). Indeed the ratio is bounded below by a constant times \(L/p^{12+\frac12}\), and G exceeds the lower allowance since L stays above \(n^{a/2}\). Discard symmetric-difference members shorter than \(L/p^{16}\), costing \(o(L)\) total. Thus at every one of the j steps the lengths considered are at least \(m/p^{2+17j}\), exceeding \(n^{a/2}\). Losses at support hits are
\[
                       O(p^{13}m n^{-\sigma})=o(L).
\]

If intact coverage at the stop is at least \(L/p\), some common difference divisor \(d\le h\) has total menu excess \(A\ge L/(pBh)\ge L/p^2\). Reflect the menus of that class at their maxima and normalize by d. Their total true width W is between A and L. By [uneven addition](../../astra63/uneven_sumsets.md#an-uneven-sumset-test), multiplying back gives every multiple of d with endpoint losses at most
\[
                  12m n^{-\sigma} W/A \le 12m n^{-\sigma}p^2=o(G).
\]
Pay the correct residue with the h-reserve. The required saving is still between \(2G-O(1)\) and \(3G+|K|\), interior because \(W\gg G\). This gives the same genuine dyadic contradiction. The rest of the density transfer is unchanged. This calculation has no dependence of the width h on the intervening cycles or on any of the edited choices.
