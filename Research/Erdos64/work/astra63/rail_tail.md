# Two rails with unrestricted power prices and dense upper tails

This is an exact finite test on independent physical returns. The main application is [parallel splitting with whole strings at the leaves](parallel_trees.md). It handles prices of arbitrarily different sizes. No pole or graph minimality is assumed here.

## A pair obstruction

Work on unit rails indexed \(1,\ldots,n\), with two different sites at each index. A rung is a set of available paths between the two sites at its index. They meet the rails just at their tips. Supports for different rungs have disjoint interiors. Write \(E_i\) for the **halves** of all even prices used at index i. One may select any subset of the available prices. We assume no dyadic cycle, so
\[
      a+b+|i-j|\ \text{is not a power of two}
        \quad(i\ne j,\ a\in E_i,\ b\in E_j).                         \tag{1}
\]
Indeed the simple cycle would have twice that length. Edges along the two rails and the two chosen passages are all that is used. All results through (4) apply to any abstract sets of positive integers satisfying (1).

For a nonempty \(E_i\) put \(r_i=\max E_i\). Use a fixed positive integer K. Call an index eligible if for **each** integer \(K\le t\le r_i\),
\[
           |E_i\cap[r_i-t+1,r_i]|>t/2 .                            \tag{2}
\]
No cost below the lower end of this interval is counted. No other rung need use the same price set.

For two eligible indices at distance \(\Delta\), no power D can satisfy
\[
               K\le r_i+r_j+\Delta-D+1\le\min(r_i,r_j).           \tag{3}
\]
In fact with t equal to the middle quantity, deficits from the two maxima each fill more than half of \(0,\ldots,t-1\). Reflect the second set of deficits about \((t-1)/2\). There is an intersection, realizing total deficit \(t-1\) and hence the forbidden sum D. The \(+1\) is important for the endpoints.

## How many at one scale

For any dyadic \(R\ge2\), each interval of R consecutive indices contains at most
\[
                    20K\log_2(2R)                                 \tag{4}
\]
eligible positions with \(R\le r_i<2R\).

Put \(c_i=2R-r_i\) on these positions. For two of them at distance \(\Delta\ge K\),
\[
                \min(c_i,c_j)\le\Delta,\qquad
                    \Delta<c_i+c_j+K .
\]
If the first failed, (3) would apply at \(D=2R\) since \(r_i,r_j\ge R\) and \(\max(r_i,r_j)+\Delta<2R\). If the second failed, (3) would apply at \(D=4R\) since \(\max(r_i,r_j)+\Delta<3R\). The second inequality holds also for closer pairs.

The intervals of radii \(c_i+K\) about the indices meet pairwise, so all contain one common point x. We can take x inside the original interval of indices, by clipping to it. On either side of x, take the indices in order of increasing distance. There are at most \(4K+1\) at distance below \(4K\). From the others take the first, then the first at least K further, and repeat. Each such choice pays for at most K indices. At successive chosen distances \(d<d'\), both corresponding c's are at least \(d-K\ge d/2\). Thus \(d'\ge3d/2\). The number of choices is at most \(1+2\log_2 R\) by \(d'\le R\) and \((3/2)^2>2\). This proves (4) with room to spare.

## All scales

Let \(M\ge2\) bound the maxima of the eligible indices. For a dyadic \(S=2^s\ge4\), (4) bounds the number with \(r_i\ge S\) by
\[
                 20K\left((a+2)^2+
                           \frac{2n(s+2)}{S}\right),
                       \qquad a=\lfloor\log_2 M\rfloor .           \tag{5}
\]
Use at most \(1+n/R\) intervals at each scale and \(\sum_{j\ge s}(j+1)2^{-j}=2(s+2)/2^s\).

Suppose now every position is either a unit rung or eligible with a price \(2p_i\), where \(p_i\in E_i\) is a power of two at least two. Apply the [aligned count with units and even powers](mixed_aligned.md#counting-lemma) with cutoff \(2S\), ignoring the eligible positions at or above S. Their number h is bounded by (5). All other nonunit rungs have physical power price strictly below \(2S\), and actual cycles between rungs, also between two unit rungs, are still excluded. Hence \(n\le14h+16S+6\). Choose S large enough that \(560K(s+2)/S\le1/2\). Then
\[
                     n\le560K(a+2)^2+32S+12 .                     \tag{6}
\]
This rules out arbitrarily long ladders for any fixed K with \(M\le C(n+1)\), or even for \(\log M=o(\sqrt n)\). For the linear case an effective bound with a given integer C follows by testing \(2^j\le n<2^{j+1}\). Replace \(a+2\) by \(j+4+\lceil\log_2 C\rceil\) on the right and stop when this right side is less than \(2^j\). This persists by doubling the left side, since \((x+1)^2<2x^2\) for \(x\ge3\).

The [logarithmic version](rail_logarithmic.md) improves this to \(O_K(1+\log M)\) and gives a physical countermodel with extra bivalents to a bound independent of M. The distinction matters on an arbitrary ladder. For a complete parallel tree the linear comparison to depth follows from actual string intervals and needs only (6).

A [bounded replay](check_rail_tail.py) with [receipt](check_rail_tail.txt) tests (3) and the scale inequalities by direct pair sums and tests the [fork argument](parallel_trees.md#paying-for-the-unit-rungs) on synthetic words. It makes no claim of full-pole realizability. Run under Python 3.10 or later with assertions active.

The count leaves a quantitative route for more general returns. If (2) is missing on some rungs, one can always add their number to h before applying the aligned estimate. The obstruction is then a positive proportion of rungs with deficient upper tails or without the required power price when n grows and \(\log M=o(\sqrt n)\).
