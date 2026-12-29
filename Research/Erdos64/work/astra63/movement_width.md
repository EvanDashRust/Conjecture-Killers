# Counting the whole width of nested physical movements

29 December 2026 UTC. This is a finite strengthening of [the selected-position estimate](no_raw_prices.md#the-clock-for-selected-positions), using [the metric estimate](GeodesicContacts.md#a-metric-estimate). No assumption on V, W, the presence of consecutive intervals, or any ratio of minimum and maximum is made. In particular a large movement may have just one small step and arbitrarily distant extreme prices.

## Data

In chain order there are finite nonempty sets of positive integer advances \(U_i\) with maxima \(\Delta_i\) and diameters \(w_i\). Suppose \(\sum_i\Delta_i\le R\). At a selected subset of steps we require

* \(\Delta_i\le T\), and \(U_i\) has a pair \(u_i,u_i+\delta_i\) with \(\delta_i\in\{1,2\}\),
* a positive integer connector price \(a_i\le P\) and \(0\le e_i\le u_i\) integral.

Take \(P,T\ge1\). For any two selected indices \(i<j\), every number in
\[
        (a_i+u_i-e_i)+\sum_{i<k<j}U_k+(a_j+e_j)                 \tag{1}
\]
must avoid powers of two at least four. In [physical maximizing chains](general_pole_geometry.md#bounded-advance-positions-on-a-clock) this is the lower cap at i and upper cap at j on the chosen reference through options. Every substitution strictly inside is made on a separate nested movement. These two endpoint roles are never both used at one step.

**Width bound.** Put \(W=\sum_{\rm selected}w_i\). For \(W>0\),
\[
       \log(2R)\ \le\ C\left(\log(2+P+T)+
                                 \log^2(2R/W)\right).           \tag{2}
\]
The constant is absolute. In particular \(W=O(R2^{-c\sqrt{\log(2R)}})\) if \(P,T\le R^\eta\) for a sufficiently small absolute \(\eta>0\). This need not bound the sum of the maxima unless widths are compared to maxima.

## A parity choice for an interval of steps

Round T up to an integer. For any list of at least \(6T\) selected steps let \(b_i=\min U_i\). The sum contains every integer of parity \(\sum u_i\bmod2\) in
\[
             \left[\sum b_i+10T^2,\quad\sum\Delta_i-10T^2\right].          \tag{3}
\]
Reserve \(6T\) of the steps. Their chosen pairs supply the sum of their u values plus every even increment from zero through at least \(6T-2\). Indeed pair up the differences of one to give twos, and use the other differences of two as they stand.

On the remaining steps start with the b values. If the parity differs from that of their u values, fix one of these steps where b and u differ in parity at its u. Of the still free steps with odd \(w_i\), fix at most one more at its minimum so that their remaining count is even. Traverse from the remaining minima to their maxima one even width or one pair of odd widths at a time. This gives a list of sums of the required parity with gaps at most \(2T\). Adding the reserve fills all gaps in that parity. At most \(6T+2\) steps were reserved or fixed, costing at most \((6T+2)T\) at either end. This proves (3).

## Repeated positions and the metric estimate

At unselected steps put \(u_i=\Delta_i\) and hold that value fixed. At selected steps give the movement reference length \(\lambda_i=(b_i+\Delta_i)/2\). At other steps give it length \(\lambda_i=u_i\). Put
\[
                  F_i=\sum_{k<i}\lambda_k,\qquad
                  H_i=\sum_{k<i} u_k.
\]
Keep for endpoints one parity class of \(H_i+a_i+e_i\), retaining at least half of W by width. **All** selected steps, including those discarded as endpoints, are still available internally.

At each retained step i put \(\lceil w_i/2\rceil\) consecutive positions starting at \(\lfloor F_i\rfloor\). Since \(\lambda_i\ge1+w_i/2\), these positions are distinct and lie in \([0,R]\), and their total count m is at least \(W/4\). They are used only to index tests. We never require multiple physical uses of a step.

Take two positions y and z in increasing order of rank difference
\[
                      v\ge A:=1000(T^2+P+1).
\]
They come from different steps \(i<j\). Let B be the sum of selected widths strictly between those steps. Then \(B\ge v-2T\), so there are at least \(6T\) interior selected steps. By (3), the sums in (1) include every even integer within \(B/2-10T^2\) of
\[
                 c_{ij}=a_i+u_i-e_i+
                             \sum_{i<k<j}\lambda_k+a_j+e_j.
\]
Indeed the chosen reference expression with u in place of every \(\lambda\) has parity
\[
              (H_j+a_j+e_j)-(H_i+a_i+e_i) \equiv 0\pmod2 .
\]
We have \(|c_{ij}-(z-y)|\le 2P+6T+2\), including the endpoints and rounding. Thus **every even integer** within \(v/8\) of \(z-y\) is genuinely available. This uses the full variation of the intervening moves only on sufficiently long sublists. At short separations rounding need not preserve any test.

Use the [metric estimate](GeodesicContacts.md#a-metric-estimate) on these positions with the other coordinate zero and the containing dyadic length strictly above R and at most \(2R\). Its hypothesis for every rank difference at least A was just verified, and (1) prohibits a hit. As \(m\ge W/4\), the result is (2), with the case \(m<2\) immediate. This also proves the stated consequence on choosing \(\eta\) so the term from \(\log(2+P+T)\) is absorbed.

The [finite controls](check_movement_width.py) and [receipt](check_movement_width.txt) check parity filling with missing internal lengths, the phase choice and the repeated position construction. The proof is written, with no new formal certification.
