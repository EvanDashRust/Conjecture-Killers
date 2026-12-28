# A uniform bound on the disagreement of prices even without a first moment

Use the single stationary logical line P of [finite line prices](finite_line_prices.md), with scores between 1 and fixed T on the finite maximum-score rim packings. Assume local 2-connectivity and the marked hypotheses there. The component has finite lower prices almost surely. Here we do not assume that those prices have finite expectation.

For \(i<j\), retain the segment of P together with all chords and all **finite** components off P with their entire foot sets in \([i,j]\), including all those foot incidences. Write \(S(i,j)\) for the sum of line lower prices. For simple paths R joining the ends in this graph take the discrepancy extrema
\[
       A(i,j)= S(i,j)-\min_R l(R),\qquad
       B(i,j)= \max_R l(R)-S(i,j) .
\]
Both are nonnegative and superadditive across adjacent intervals, since the two retained graphs intersect at their common end only. Every tested path has logical length at most \(T(j-i)\) by the score maximum and transfer to the approximating finite packing. The path may visit other sites of its own segment. Only sites of the line outside that segment must be avoided.

**Claim.** Each expected discrepancy is \(O_T(k)\) at span k, with the constant multiplied by the reciprocal probability of the invariant event on which one conditions. There are almost surely finite rates \(\alpha,\beta\ge0\) with
\[
 A(i,j)=\alpha(j-i)+o(n),\quad B(i,j)=\beta(j-i)+o(n)
   \qquad(-n\le i<j\le n)
\]
uniformly. In particular every contained path of any such interval differs in lower price from the line by \(O(n)\), even if line prices have infinite mean.

To prove the moment assertion, in the finite graphs take all forward rim intervals of k edges. Permit simple paths of at most Tk edges in the segment with all finite off-rim components whose complete set of feet on the union of rims is there, and chords in the interval. Restrict the components to fixed order at most J for now. These are bounded local tests. Distinct disjoint segments use disjoint supports. The switch calculation of [line variation](line_variation.md) applies without change even to paths meeting the removed part of their own segment. The only relevant property in its proof is that all simultaneous choices give a simple circuit. If a path agrees with part of its own segment, that part is counted once under either choice.

For each rim of M edges, color the starts of the k-edge intervals with at most \(2k+1\) colors for disjointness including tips, and take one extremal path per start. In a single color the number of intervals is at most \(M/(k+1)\), so (1) of [line variation](line_variation.md) with its path bound \(Tk\) gives total discrepancy at most \((1+5T)M\) apart from two exceptions. Summing colors and dividing by total rim order gives \(O_T(k)\). With discrepancies capped at an arbitrary finite L, the exceptional term is at most \(2L(2k+1)\) divided by the minimum rim length, which tends to zero at each fixed k,L. The bounded tests pass to the limiting marked law. One can use the lower semicontinuous version testing **only finite price values** on each of the two paths, which suffices on the indicated single-line event. Then let J,L increase by monotone convergence and divide by the conditioning probability. This proves the moment estimate. The same argument on any invariant event is available.

Apply the superadditive ergodic theorem separately. The assumptions are stationarity, superadditivity, nonnegative variables with bounded expectation per unit span and integrability at each fixed span, already verified. Uniformity follows by the good-start argument of [the weighted stationary argument](weighted_stationary_line.md). For each accuracy some fixed threshold gives starts of positive conditional frequency where all longer forward estimates hold. The largest gap between these starts in an enlarged window is sublinear, by prefix subtraction. Trap every interval from above by moving its start to the preceding good start, and from below by moving it right to the next good start, using nonnegativity and superadditivity. For short spans the lower bound zero suffices, and for the upper bound extend the trapped interval to the fixed threshold if needed.

## A consequence in the infinite-mean case

On the invariant event that the conditional mean of the lower prices on P is infinite, sums over every interval of length at least \(\epsilon n\) inside \([-n,n]\) grow faster than n, uniformly for each \(\epsilon>0\). Apply the ergodic theorem first at each fixed truncation, using prefix subtraction, then raise the truncation. Consequently:

* If two different retained components or chords supply interlaced ears with tips \(i<k<j<l\), the overlap \(j-k=o(n)\) uniformly when both supports have all their feet in \([-n,n]\). Each ear has lower price \(S(i,j)+O(n)\) or \(S(k,l)+O(n)\) by adjoining the two outside flanks inside the full window, avoiding the ear's open interior. The reversed two-ear route likewise differs from the line by \(O(n)\), but direct subtraction gives \(2S(k,j)+O(n)\).
* The feet of each one retained component lie within \(o(n)\) of at most three indices in this window. Otherwise choose four feet with three macroscopic successive gaps. Each pair has an ear of logical length at most \(2Tn\), lower price equal to its span sum up to \(O(n)\), and hence a dyadic within \(O_T(n)\) of twice the span sum by the cycle test. The three consecutive powers must all coincide since their sums on adjacent pairs are within \(O_T(n)\) of powers and each term is superlinear. Three equal powers fail on the outside pair.

Neither conclusion implies finite mean by itself. In particular interlacing at a vanishing relative span is still possible. All estimates concern actual upper and lower **offered intervals** only. No control on unchosen remote physical prices follows.

## A compensated upper rate

There is also an integrable compensated upper discrepancy. Let \(U(i,j)=\max_R u(R)\) on the same retained graphs. Then
\[
                 U(i,j)=2S(i,j)+\gamma(j-i)+o(n)
\]
uniformly, with an almost surely finite rate \(\gamma\ge-1\). Indeed \(U-2S\) is superadditive and bounded below by minus the span, using the unchanged line. Add the span for nonnegativity.

For the positive part, in each color in the finite truncation proof now choose only switches with positive \(U-2S\) and use paths realizing U. Discard the two exceptional switches from the **lower-price** variation bound on these same choices. On the remaining switches in that color sum the lower differences in absolute value to get \(O_T(M)\). Use the unchanged rim everywhere else. The upper price of this simple cycle is at least twice the original lower rim cost, minus M, plus the sum of the positive discrepancies on the retained switches. Its lower price is at most the original lower cost plus \(O_T(M)\). Avoidance forces the upper price below twice the lower, hence the sum of the retained positive discrepancies is \(O_T(M)\). The two discarded values are negligible after fixed truncation exactly as before. Apply the same moment and uniform ergodic proof.

In the infinite-mean case, on every macroscopic interval the lower-price minimizer and upper-price maximizer have overlapping offered intervals. Both lower prices equal \(S+O(n)\), whereas the upper prices are at least \(2S-O(n)\) and \(S/n\to\infty\). Their union supplies the complete interval \([S-A,U]\). Its excess is \((2\alpha+\gamma)(j-i)+o(n)\). These choices refer to the retained whole-component graph and may not be assumed in a cycle using one of the same components externally. On either strict flank of an extremal W-pair the graph automatically excludes W itself.
