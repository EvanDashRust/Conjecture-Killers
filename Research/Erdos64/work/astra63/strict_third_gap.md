# Excluding the limiting one-third gap

29 December 2026 UTC. This uses [the contact threshold](gap_contact.md), [the approach to its equality case](gap_shoulder.md), [the repeated-target rank proof](gap_rank.md) and [the weighted power service theorem](narrow_power_service.md). The conclusion concerns the maximum **additive** gap normalized by the greatest length at the specified terminal pair. It does not bound gaps as a fraction of the lower of two consecutive prices.

## Result

There is an absolute \(\epsilon>0\) such that in the hypotheses of [gap isolation](gap_isolation.md), for all sufficiently late terms of every growing sequence,
\[
                     \max_i (b_i-b_{i-1})\le (1/3-\epsilon)p.       \tag{1}
\]
Here G is finite simple, 2-connected, dyadic-free of order at most the one-defect minimum N. Its number of bivalents is \(o(p)\), with \(p\to\infty\) the largest simple length at the prescribed pair. The \(b_i\) are all its actual terminal prices in increasing order, with \(b_0=0\) added.

The first positive price is \(o(p)\) by [physical detour divergence](physical_detour_diverges.md). For the other gaps write \(a<b\) for the two prices and \(g=b-a\). By the contact threshold \(g\le b/3+o(p)\). If (1) fails for every \(\epsilon\), diagonalization gives
\[
                     g/p\to1/3,\qquad b/g\to3,\qquad b=p-o(p).
\]
Use the [one-target interval](gap_shoulder.md) on a path P of length b immediately above the gap. Reflect as needed. Its scaled coordinates are \(t_*+u,\ 0<u<d\), normalized by g. Call the one actual target H, and the additional short test ear E if it is needed. Both E tips are outside the interval at positive scaled distance from any closed subinterval. The price of E is \(o(p)\).

## Separating the unwanted exterior, including E

Fix a closed subinterval \(0<u_0\le u\le u_1<d\), with \(u_1-u_0<1/2\), choosing \(u_1<1/2\) for convenience. Let I be its rounded interval on P. It has length \(n_0=(u_1-u_0)g+O(1)<g\). Put
\[
                  Y=(V(P)-V(I))\cup\operatorname{int} E ,
\]
omitting E when absent. Take the component F of \(G-Y\) containing I.

We claim the rank of arms from I to \(Y-\{H\}\) with interior off \(I\cup Y\), disjoint except at their last sites, is \(o(p)\). If it were linear, discard starts within \(\delta p\) of either end of I for some fixed small \(\delta>0\), retaining a linear family from the remaining central interval A. A sufficiently short such arm would violate the one-target conclusion. Indeed a tip on P outside I has P separation at least \(\delta p\), and any tip inside E can be continued along E to a P tip other than H. The latter has linear separation, and this continuation meets P only at its endpoint and the arm only at its start on E. Thus there is a fixed \(\tau>0\) such that every such arm costs at least \(\tau p\).

Use Sections 2 and 3 of [the rank proof](gap_rank.md#2-bounded-rank-when-the-targets-are-distinct), fixing the starts in A and the original targets. The change is that the exterior now has one further path, the open part of E. Here are the checks.

* For distinct last sites test the boundedly many components of the P tails after removing H, and test the open E as a further rail. In the two-rail count only boundedly many components off the rails meet any remaining portion of \(P\cup E\). Elsewhere every crossing is an arm as just defined. Thus the exceptional components and [two-contact test](gap_isolation.md#2-separating-physically-distant-rails) give the same constant bound.
* For the short-prefix cut use the two old P tails and the open part of E as classes of third ends. The first and last third ends in any one class can still be connected off the ladder. For an arbitrary assignment of actual Y neighbors to hanging components, H itself costs just one more possible target. Hence the matching argument on component-to-label incidences still leaves only a bounded label list.
* The power projection on failed folds still uses the \(O(p^2)\) arbitrary path bound. On a successful fold the prescribed final incidence of an arm going to the interior of E is fixed, as for any other target. Every such passage including the prefix costs at most p, since it extends via E to a proper P-ear. In the paired-interval test at an identical end inside E, that end alone connects the arms. No further E segment is needed for that cycle.

Consequently all but \(o(p)\) of the original linear family could be shortened simultaneously to prices below \(\tau p\), a contradiction. This proves the claim. Direct old P edges out of I affect at most its endpoints.

In F separate I from the sites with a neighbor in \(Y-\{H\}\), by Menger with endpoint cuts and zero-length paths allowed. The claim bounds the size of the cut Z by \(o(p)\). Keep the components of \(F-Z\) meeting \(I-Z\), restore Z and all induced edges and retain the component of I. Call this graph U. In \(U+H\), with all original H incidences to U, every unmarked site retains its original G star, taking Z and the original bivalents as marks. The terminal extremes of U between the ends of I satisfy
\[
                        d_U=n_0,\qquad b_U\le n_0+p-b .
\]
Each simple passage substitutes on P. Any strict shortening would save less than g, and the upper bound follows by maximality of p. Thus \(b_U-d_U=o(p)\). All order tests in U with H are strict because other P sites have been omitted.

## The power test on the replacement path

By [nearly fixed lengths](narrow_power_service.md), choose a simple passage R in U of length \(n=n_0+o(p)\) with power offers \(c_i\) to H at all but \(o(p)\) positions. These have distinct left images \(i-c_i\), and are disjoint off H except for the stated matching. Replace I by R on P. The new terminal path has length \(b+o(p)\), and each offer is a proper ear of that **new** path. Both R and every open offer miss E. The fixed H and E tips are unchanged.

Consequently the same one-ear substitution or the same two-ear reversal in [the approach calculation](gap_shoulder.md#statement) applies at position i of R, with saving relative to b of
\[
                      (1+u_0)g+i+o(p)-c_i.                    \tag{2}
\]
Indeed the order is unchanged since the E tips and H are outside the replacement interval. The affected coordinate within it now has distance i from its first site, the following fixed coordinates move by \(o(p)\), and the baseline also changes by \(o(p)\). This uses only the explicit affine saving formula for the direct or crossing test. Each offer is used alone. The errors are uniform, also at the two interval ends by the fixed buffers in the choice of \(u_0,u_1\).

The saving is at least g or at most zero by the gap. In the second case it is at least \(b-p=-o(p)\). Therefore each \(c_i\) satisfies
\[
               c_i\le u_0g+i+o(p)
           \quad\text{or}\quad c_i=(1+u_0)g+i+o(p).
\]
There are only boundedly many powers in the second range, and each can occur in that alternative at only \(o(p)\) possible integer positions. Discard those entries. No individual upper price bound on the arm's other choices is required.

## Counting the images

Choose the fixed interval above with \(u_0/(u_1-u_0)<10^{-5}\). We have \(n=\Theta(p)\). The remaining \(n-o(n)\) images \(i-c_i\) are distinct integers bounded below by \(-u_0g-o(n)\). Summing in their sorted order and subtracting from the sum of the i's gives
\[
                          \sum c_i\le n u_0 g+o(n^2).
\]
Discard costs above \(n/100\), keeping at least \(0.99n\) positions for all large n. Choose a power \(S\) strictly above \(2n/100\) and at most \(4n/100\).

As in [power columns](power_columns.md), put both \(i+c_i\) and \(i-c_i+S\) in the integer interval \([0,n+S]\). They differ at a single site. A collision across two compatible sites would give a dyadic cycle, at twice the larger power in the equal-sign case or at S in the opposite-sign case. In a conflict pair \(i<j\) at most one duplication is possible. Indeed the possible separations are \(|c_i-c_j|\) and \(S-c_i-c_j\), the latter strictly greater than the former. So the number of distinct integers is at least \(1.5(0.99n)>n+S+1\), impossible. This proves (1).

This is a written deduction from the stated dependencies. It does not yield an effective value of the improvement or eliminate every positive relative gap.
