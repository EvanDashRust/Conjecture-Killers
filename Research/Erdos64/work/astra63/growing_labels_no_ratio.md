# Allowing a growing set of labels without a relative gap bound

Use the [six-rung setup](gap_free_ladders.md#data), including its realizing accesses and disjointness away from H. Write \(M=|C|\), the largest logical circumference in the derivation. This time assume
\[
                       h=|H|\le 2M^{1/2000}+2 .
\]
The number of supports with minimum logical long length tending to infinity is still \(o(M)\). In particular the [gap-free exceptional-site argument](fixed_labels_no_ratio.md) permits a **growing** exception budget. The mechanism is to charge disjoint failed assemblies at three different scales. A final cut in the rail is possible because the adjustment proof needs fewer than a full D blocks at scale D.

## The opening budget and scale

Any family of proper power openings between different labels with disjoint interiors in \(G-H\), using at least two logical steps each, costs
\(O(Z)\) with \(Z=h\log_2(2M)\).
Each physical price is polynomial in M by [the slot estimate](absolute_prices.md), also in the circuit-rooted convention of [the first reduction](fixed_labels_no_ratio.md#one-logical-cycle-and-its-return-core). The bound follows by the same fixed-power projection. A simple dyadic circuit at one label is impossible. Below, chains through different records use one access on each of two distinct supports. The two ends may be different H sites. If so a constructed dyadic pays for one opening. Count only disjoint tests at each use of this budget.

Suppose more than \(M/L^2\) supports occur at a dyadic \(D\to\infty,\ L=\log_2 D\), with \(D\le b<2D\). Give each access its label at q, its chosen lower price. For the **scale bound only**, take rail bins of logical length at most \(D/128\) without cuts at H. Use the two- and four-ear comparisons and light-pair projection with logical lengths, which use no access. For a bare adjusting route use [separated tips](weak_bins.md#large-ears-and-separated-tips) before the finite-menu bound, as in [the mixed projection rule](logical_ladders.md#two-projection-and-order-rules). Ears avoid the whole cycle internally, so these bin paths may pass through unused H sites. Fix the opening of the cycle first, then take a common left-access orientation.

There is a nested ladder of at least \(D/L^3\) rungs by [the same counting](gap_free_ladders.md#what-is-paid-on-the-original-cycle). Suppose \(D>M^{501/1000}\). At least \(D/(hL^3)\) of those rungs use one common actual label at q. It may lie on one of the rails. Split that rail at the **one** label if needed. Retain at least half the selected records with tips in the same respective pieces, using opposite orders. Close at the first and last such records using their accesses to the common label and weave an even number of the intervening retained long rungs, omitting at most one. Unused H sites may occur on the rails, but the closing label and the interiors of the two access paths do not. This is a true simple cycle of logical length \(\gtrsim D^2/(hL^3)>M\) eventually. The lower constant is independent of h. Thus
\[
                                  D\le M^{501/1000}.              \tag{1}
\]
With h zero there are no records. No factor h is lost in the later density count.

## Trimming, dispersion and the laminar forest

Return to the original offending family. Use bins by chosen lower price and cut at the opening, the exceptional edges and every H site on C. There are \(O(M/D+h+1)=O(M/D)\) bins by (1). Orient and take the common three bits and adjusting menu, but **do not thin by the actual label**.

* The four-position test discards \(O(M/\sqrt D+D(h+1)+D^{3/2}Z)=o(M/L^2)\) starts, by (1). Each disjoint successful window pays one real power opening. This leaves \(q\le8D^{3/2}\).
* Obtain the matching of at least \(M/(DL^6)\) dense ladders. The [six-rung test](gap_free_ladders.md#six-very-costly-rungs) costs at most \(O(Z)\) ladders. The disjointness is on the two rail bins and their own supports. In remaining ladders keep the indicated rungs of long physical prices at most \(201D\).
* In the [dispersion argument](logical_ladders.md#the-signed-savings-and-final-closure), if the asserted inequality fails in any ladder, its grids give a dyadic test between its extremal access tips. The calculation uses just the bits and the bound on q, with rail turns inside its own bins. Delete the whole ladder. This costs \(O(Z)\) ladders over all dispersion widths at this scale, using just one witness per deleted ladder. Both deletions are negligible relative to \(M/(DL^6)\).
* Retain the resulting laminar inclusion forest. In complete groups of \(\lceil L^5\rceil\) consecutive unary nodes, omit those whose x-span meets one of the \(O(h+1)\) breaks. Any remaining group whose x-span costs at most \(D^2/L\) produces a power by the unary weave with its enlarged reserve. This costs \(O(Z)\) more groups. The supports of complete groups are disjoint outside the labels. Each uses its x-span, its first and last representative accesses, and the y-bins and rungs of strictly intervening nodes. A later group nested within it lies entirely inside the last hull of the earlier group, to the right of its final representative and before the y-bins used. Incomparable hulls are disjoint.

The other groups have disjoint x-spans of total cost \(O(M)\). Thus nodes in complete groups cost
\[
         O(L^5(h+1+Z)+ML^6/D^2)=o(M/(DL^6)).
\]
As before we obtain at least \(M/(D L^{12})\) leaf hulls eventually, since the number of nonunary nodes and maximal runs are each at most a constant times the number of leaves, and an incomplete group costs at most \(\lceil L^5\rceil\) nodes per run.

## Many independent final closures

Set \(Q=\lfloor M^{998/1000}\rfloor\). On the pieces of C avoiding the breaks, greedily partition further into consecutive bins of chosen cost at most Q, excluding each step that would overflow. There are \(O(M/Q+h+1)=O(M/Q)\) bins, counting sites even when a step larger than Q lies at the split. The disjoint leaf hulls meeting breaks or crossing bin boundaries number \(O(M/Q+h)\), negligible. Each complete leaf hull has logical length at least D by the original single-ear comparison. Thus at most \(O(Q/D)\) such hulls lie in any one bin.

Bins with fewer than \(Q/(D L^{13})\) leaf hulls together cost \(O(M/(D L^{13}))\) leaves. Hence we have
\[
                         \Omega(M/(Q L^{12}))\gg Z               \tag{2}
\]
pairwise disjoint bins, each meeting the individual threshold \(Q/(D L^{13})\). Use alternate leaves for endpoints and adjustable blocks within each such bin. The signed midpoint transformation of [logical ladders](logical_ladders.md#the-signed-savings-and-final-closure) gives adjusted coordinates in an interval of length \(C_0 Q\) with \(C_0\) fixed. This follows from the bin length, the \(O(Q/D)\) adjustments, and the \(O(D)\) possible increase per adjustment. The candidate spacing is at least \(D/(2L^{12})\). After the parity filter there are \(\Omega(Q/(D L^{13}))\) candidates in that bin.

Apply [the dyadic difference selection](one_hub_fans.md#combining-leaf-blocks) there with the interval length \(C_0Q\). The discard count \(O((1+(\log L)^3)Q/(D L^{16}))\) and the final subdivision count \(O(Q/(D L^{28}))\) are still negligible with the exponent 13 in the candidate lower bound. We get U and r intervening blocks with
\[
  U\ge C_0Q\,2^{-(\log_2 L)^3},\qquad
  r\ge\lfloor U/(D L^{16})\rfloor,
\]
and adjusted endpoint difference within \(U/L^{40}\) of U. As (1) gives
\[
            \frac{998}{1000}
              -\left(1+\frac{79}{80}\right)\frac{501}{1000}
                    =\frac{181}{80000}>0 ,
\]
we have \(r/D^{79/80}\to\infty\), with a power of M to spare. This also verifies the subdivision requirement that the final cells still have width much greater than D. Indeed the loss \(2^{O((\log L)^3)}\) is subpolynomial in M even at the largest allowed L.

Here is why a full lower estimate of \(D^{1-o(1)}\) for r is unnecessary. The initial even grid has width at least \(r-O(1)\) and bridges every reserved toggle of size at most \(D^{79/80}\). The reserved \(\lceil r/L^{14}\rceil\) toggles, each at least \(D^{11/12}\), give width much greater than D, so all other changes of size \(O(D)\) are absorbed. The full range before the reservations is at least \(rD/L^{12}\), with total price errors
\[
                O(Dr/L^{14}+D+D^{3/2}+U/L^{40})=o(rD/L^{12}).
\]
The errors include both accesses, with no location condition apart from the chosen parity and price bound. Hence a true price U occurs in **each** bin counted in (2). The two endpoint labels either agree, giving a forbidden cycle, or give a proper opening. No label lies internally since these bins were cut at all labels. The bins are disjoint, all rung supports and accesses are private off the labels, and the test takes just one path per bin. This contradicts the opening budget in (2).

This proves the scale estimate and the claimed \(o(M)\) conclusion by dyadic summation. No fixed bound on the distribution of degrees in the label set is used.

## Consequence at the largest circumference

In [the fixed-label proof](fixed_labels_no_ratio.md), suppose instead that deleting at most \(M^{1/2000}\) vertices leaves maximum degree at most a fixed \(\Delta\) in one atom attaining M. Include the two incoming ends in H as before. Use the extended ladder count proved here in the first cut. All other label costs still vanish on scale M.

* Removing H breaks the rim into at most \(h+1=o(M)\) stretches. The failure flags for folded groups cost \(O(Z)\), and all the short-test flags together cost \(O(Z\log^2(2M))\), still \(o(M)\). The residual degree bound controls fixed neighborhoods of these flags.
* The marked-law limit at the logical cycle uses \(o(M)\) breaks in the four-position proof. At a fixed window size, \(O(Z)\) windows can pay distinct-label openings. First take the limit in M, then increase the window and its square-root bin parameter as in [the line audit](label_ceiling_review.md).
* The return-core cuts, third-link projection and terminal order arguments only see bounded degree outside H. Restoring the missing portions of C adds \(o(M)\) sites at those breaks. The retained maximum degree is still at most \(\Delta+2\). The last, independently score-maximized rim is in that bounded-degree graph.

Consequently the largest circumference is bounded under this condition, with **no fixed relative gap assumption**. This is an existence theorem under earlier written inputs. It supplies no computable threshold in the unbounded-gap case. In particular it does not show that an actual finite first failure has so few exceptional sites. The arbitrary-degree escape and the finite search through a verified cap remain open.
