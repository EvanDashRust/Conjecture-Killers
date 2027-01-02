# One repeated destination per minimum-cost packed ear

2 January 2027 UTC. A shorter route to the private-arm part of [the sparse marked return proof](radial_affordable_sparse.md). In the initial expansion one can mark just collars of old ears, even when the whole old support would be too large. In later augmentations one can stop on the **whole** support. Almost all surviving arms end at one repeated label per packed ear. Only the number of packed ears enters that final label count.

## 1. Two exchange tests

In a finite simple unweighted graph T take a path P, some marked edges and a forbidden vertex set \(Q_0\). A marked P ear has different P ends, no P edge, no internal P visits and at least one marked edge. Among all families of disjoint marked P ears of length at most W missing \(Q_0\), first maximize the count l, then minimize the sum of lengths. Disjointness includes both tips. Let
\[
               Q=Q_0\cup\bigcup_{i=1}^l V(E_i)
\]
for these ears. Let \(Q_b\) consist of \(Q_0\) and the first and last \(b+1\) sites of each ear, truncating on a shorter ear. Thus
\[
                         |Q_b|\le |Q_0|+2(b+1)l.               \tag{1}
\]

Every walk of length at most b starting on P and missing \(Q_b\) misses Q. Otherwise trim to the portion from the last P hit to the first Q hit, erasing loops. It arrives at an open site of an ear E at distance greater than b from each end **along E**. Keep whichever of its two portions contains a mark. Append that portion to the approach. This gives a new marked ear with unused initial P site, one old tip as its other end, and length strictly below that of E. It misses all other ears and \(Q_0\), impossible. This argument includes walks allowed to use P edges before the last P hit.

Suppose now one has actual marked arms of length at most \(W/4\), from distinct P sites outside Q to first sites in Q, otherwise missing P. They are private except possibly at their last sites. Then at most one site of each \(E_i\) is the end of at least two arms. Indeed two arms at one such site join into a marked P ear of length at most \(W/2\), since that site is off P if internal to \(E_i\). For a site equal to a tip on P use one of the two arms by itself, also a marked ear. Thus two such sites supply two disjoint marked ears replacing \(E_i\), a contradiction to maximality. The same argument excludes an arm at an old P tip together with any other repeated interior destination there.

In fact a repeated destination excludes **every other** destination on its old ear. The single replacement just described has length at most \(W/2\), hence the old ear has length at most \(W/2\) by minimality. A further arm arriving elsewhere can be extended to the old tip on its side away from the repeated destination, using zero extension at that very tip. Its total cost is at most \(3W/4\) and its sites miss the first replacement. Again one ear would be replaced by two.

At most two distinct singleton destinations can occur on one ear. A destination in each half gives two disjoint replacements by extending to the nearest respective ends at cost at most \(3W/4\), breaking ties at the midpoint in favor of distinct ends. For three in the same half, join the nearest one to the near end and join the other two arms to each other along the intervening portion of that half. The latter costs at most W. Both chosen endpoints of that intervening portion are internal sites of the old ear, and the resulting pair of replacements is disjoint. This again contradicts maximality. Thus, dropping at most \(2l\) arms, **all** remaining last sites are in \(Q_0\) or a set of at most l actual vertices, one per old ear. No assumption about their degrees is involved.

## 2. Use with the actual initial paths

Apply [the sparse theorem](radial_affordable_sparse.md#1-setup-and-conclusion) in an exposed rigid skeleton with its assumptions, except that the initial packing count through W need only satisfy
\[
                l\ln(2n)=o(m),
       \qquad W\ge C(r+R+\ln(2n)+1)\ln^2(2n)
\]
at a sufficiently large absolute coefficient on the latter scale. Here m is the reference path length, n is the ambient order, R bounds the two cheap prices on any marked link, and r is the protected interval threshold. Take \(Q_0\) of size \(o(m)\) including all marker ends and both ends of every marked link of P. Take the packing count avoiding \(Q_0\). We obtain **the same two outcomes together on \(\Omega(m)\) real starts**, with \(t=\lfloor W/4\rfloor\) in the sparse theorem, and with at most
\[
                              |Q_0|+l                            \tag{2}
\]
actual labels on the successful arms. The volume cost for the one-site tests is unchanged up to constants. There is no factor W or logarithm in (2).

Indeed take \(b=\lceil C_0\ln(2n)\rceil+10\), large enough for the initial short approach bound in [the initial growth](radial_affordable_sparse.md#2-many-separate-approaches-to-marked-links). Use \(Q_b\) in place of Q **only** to produce those initial paths and marked next steps. Its size is \(o(m)\) by (1). The flow to a first marked neighbor is unchanged; the cost in the bare embedded loss test is for the retained \(Q_b\). Its constant \(C_0\) is fixed before choosing the collars.

Every short initial approach missing \(Q_b\) misses the full Q by §1, and the same is true after the one extra edge if it too avoids \(Q_b\). If the extra edge hits \(Q_b\), it is already a successful arm to Q. Thus at the marked-link step use the full Q. The short collisions excluded there would give a marked ear missing Q of length at most \(2b+2\le W\). Also \(Q\cap P=Q_b\cap P\), so the next-site omission still costs \(o(m)\).

Apply [the single-site tests and stopping proof](radial_affordable_sparse.md#3-repairs-at-a-single-site) with this Q. Neither part uses its total size. In detail the repair witness is in the whole skeleton regardless of Q. At success the residual trace stops at its first Q input. Reaching a different P output first, meeting an earlier initial path or meeting another trace off its initial path would give a marked P ear missing Q by the cited augmentation argument. All such tests cost less than t since the original path lengths are at most b and each repair graph has at most \(t/10\) edges. Thus the first Q arrivals give simultaneous private arms except for repeated last sites, including disjointness from the direct arms. Every one has logical length at most \(t\le W/4\).

Apply the second exchange test. After at most \(2l=o(m)\) omissions only the labels in (2) are needed. The disjointness and all individual physical lifts and unit changes of [the transfer step](radial_affordable_sparse.md#5-transfer-and-a-repeated-label) are unchanged. Except at the new list of labels, the old Q is no longer needed. This is a direct alternative to [the fractional residual certificate](ear_residual_cover.md#6-interaction-with-the-bare-approach-and-first-deletion-test) in this application. We have not asserted that a small transversal of **all** short marked ears exists.

## 3. A quantitative obstruction on the logical skeleton itself

Use [the exposed occurrence and compact volume hypotheses](radial_nested_volume.md#2-all-disjoint-marked-ears) at \(D\ge n^a\), fixed \(a>0\), with physical order v of this occurrence, short-route allowance \(U=D^{1-o(1)}\), and fewer than \(k=n^{o(1)}\) nonbare links on every logical terminal route through U. Put
\[
                \chi=q^2/(2q-1),\qquad \theta=q/(2q-1).
\]
For a fixed small \(\epsilon>0\), take the exhibited terminal path of length \(m\asymp D^{1-\epsilon}\). Then one of the following holds, in exponent notation.

* \(v\ge mD^{\chi-o(1)}\).
* There are \(\Omega(m)\) private marked arms to a set of at most
\[
                      O(k)+D^{o(1)}(1+v D^{-\chi})               \tag{3}
\]
actual labels. The arms have logical lengths at most \(D^\theta\). In particular the maximum **logical** degree of T is at least
\[
                      \frac{m D^{-o(1)}}{1+v D^{-\chi}}.       \tag{4}
\]

To verify this take \(W=\lfloor D^\theta\rfloor\) and \(Q_0\) consisting of the two poles and the ends of the marked P edges. Since \(2m+(2k+1)W\le U\), the [nested-rank estimate](radial_nested_volume.md#2-all-disjoint-marked-ears) gives \(l\le D^{o(1)}(1+vD^{-\chi})\). If \(l\ln(2n)\) is not negligible against m, the first alternative already holds on that subsequence. Otherwise use §2. For a linear number of one-site losses [the common deletion charge](radial_moving_hubs.md) in the host rebuilt from this occurrence and its true shortest bypass gives \(v\ge m D^{q\theta-o(1)}\), as in the cited nested calculation. Here \(q\theta=\chi\). In the other case (2) gives (3). All the arms to one label have different final incident edges by privacy, proving (4).

For example, when \(\max\deg T\le D^\lambda\) at fixed \(\lambda<1-\epsilon\), either outcome gives \(v\ge mD^{\chi-\lambda-o(1)}\). The [physical path-width bound](expander_width_diameter.md) supplies a separate neighborhood conclusion before any reference to a logical skeleton.

[Finite checks](expander_minimum_ears_check.py) and [receipt](expander_minimum_ears_check.txt) test both exchange arguments. The sparse-flow and angular-price hypotheses remain separate inputs.
