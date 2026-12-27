# A sweep at successive powers

This is a finite argument. It uses only monotone travel prices on one side and a distance between indicated points on the other. The points on that other side may turn around, repeat and jump. No signed terminal-size estimate or parity condition is used.

## Interval test

Let \(X_0<X_1<\cdots<X_m\) be coordinates and let \(R_{ij}\) be a pseudometric on these indices. Let \(h\ge1\), \(C\ge1\), \(\theta>0\) and suppose
\[
 \begin{split}
       X_{i+1}-X_i &\le Ch,\\
       R_{ij}&\le C(X_j-X_i+h)\qquad(i<j).
 \end{split}                                                       \tag{1}
\]
For every \(i<j\) suppose the realizable lengths contain a full integer interval of midpoint \(m_{ij}\) and radius \(r_{ij}\) with
\[
 \left|m_{ij}-(X_j-X_i+R_{ij})\right|\le Ch,\qquad
                   r_{ij}\ge\theta R_{ij}-Ch .                     \tag{2}
\]
A singleton may be used when the radius requirement is nonpositive. Different pairs need not be available simultaneously. If no interval contains a power of two at least four, then
\[
                  R_{0m}=O_{C,\theta}\big(h\log(2+(X_m-X_0)/h)\big). \tag{3}
\]

To prove this put \(A=C+C(C+1)\), \(K=(A+2C)/\theta\), \(U=8(1+K)\). Start at i with \(S=X_m-X_i>Uh\). Take D the greatest power of two at most S. From j=i onward the quantity
\[
                             X_j-X_i+R_{ij}
\]
starts at zero, ends at least at D and increases by at most \(Ah\) per step by (1) and the triangle inequality. It need not be monotone. At the first crossing, \(j>i\) and \(D\ge4\). If \(R_{ij}\ge Kh\), then the interval radius is at least \((A+C)h\), while its midpoint differs from D by at most this much. Its endpoints are integers, so it contains D. Thus
\[
                  R_{ij}<Kh,\qquad X_j-X_i\ge D-Kh>S/4 .
\]
Move to j and repeat. The number of moves before the residual is at most \(Uh\) is \(O(1+\log(2+(X_m-X_0)/h))\). On the last residual use (1). Sum the distances by the triangle inequality. This proves (3).

## Total price of every short logical path on a circuit

Assume [the logical section hypotheses](logical_gap_sections.md#data-and-the-polynomial-input) on X with fixed true-slot data and the stated order comparisons. B bounds the maximum physical prices of lifts of **all** simple logical circuits and tends to infinity. Let \(0<\mu\le1\) be fixed. Suppose \(O(B^{1-\mu})\) sites have lost an incidence from the 3-connected host. For any simple logical path Q of at most \(O(B^{1-\mu})\) edges with a genuine outside route between its ends, its total maximum satisfies
\[
          \sum_{e\in Q}p_e\ \le B^{1-\chi(\mu)}
                   \quad\text{eventually},\qquad
       \chi(\mu)=\frac{\min(10^{-10},\mu/10)}{200\cdot10^6}.         \tag{4}
\]
The outside route must avoid the open interior and the edges of Q. It can have any price. The estimate is uniform at fixed constants.

For a single edge use [the nonbridge price test](logical_polynomial_interval.md#consequence-for-the-largest-individual-slot). Otherwise delete the interior of Q as the connected subgraph C. Let T be a shortest logical s,t path in its complement, where s,t are the two ends of Q. Such a path exists by hypothesis and closes with Q. Write \(l=|E(T)|\), \(\nu=\min(10^{-10},\mu/10)\), \(\tau=\nu/10^6\). If \(l<B^{1-\tau/100}\), the mean circuit bound gives (4). Assume the reverse.

Apply [logical empty runs](logical_gap_sections.md#logical-empty-runs-with-a-connected-exterior) to T with deletion C and \(h=l/\lfloor B^\tau\rfloor\). The order of C and its diameter are \(O(B^{1-\mu})=o(h)\). **Every** cell supplies an arm to an actual site in C, with sum of maxima \(O(B^{1-\nu})=o(h)\). Keep one per cell, discarding starts at s or t if present. Append two trivial arms from s to itself and from t to itself. Write \(x_i\) for these starts in order on T and \(y_i\) for the ends on Q. Consecutive start gaps are \(O(h)\) logical edges. Every pair gives a physical cycle by the two arms and the respective T and Q sections. At a common target the Q section has length zero. The arms meet the two paths only at the specified contacts. In particular the zero arms at the ends introduce no repeated site or duplicate edge.

Use any fixed realizations on T and the arms. Take \(X_i\) to be their **T coordinates** in actual edges from s along T. For each Q slot choose the given interval above \(J_0\) and the maximum singleton otherwise. Use \(R_{ij}\) equal to the sum of midpoints between \(y_i,y_j\) along Q. This is a pseudometric, regardless of the target order.

For \(i<j\) the logical cycle has at most \(X_j-X_i+o(h)\) steps. Its maximum physical price is at most L times its number of steps. This gives the second inequality of (1). For consecutive indices use the direct logical gap bound \(O(h)\) instead, proving the first. The cycle interval has midpoint \(X_j-X_i+R_{ij}+o(h)\) and radius at least
\[
                          (R_{ij}-J_0|E(Q)|)/3 .
\]
Indeed the large-slot upper endpoint is at least twice its lower endpoint, so the radius is at least a third of the midpoint. Hence (2) holds. Apply (3). Since T closes with Q we have \(l\le B\). With \(\delta_*=\min(1,\delta_0)\) the chosen midpoint of each slot is at least \((\delta_*/2)p_e\). Therefore
\[
              \sum_{e\in Q}p_e \le 2R_{0m}/\delta_*
                          =O(h\log(2B))=O(B^{1-\tau}\log(2B)),
\]
which proves (4).

This is a power saving on **total** price. Multiplying an individual slot bound by the number of slots would not give it. The argument makes no assertion about a path containing a bridge.

## A proportional consequence of the polynomial proof

For [the next application](logical_arbitrary_return.md) we use the following strengthened reading of [polynomial interpolation with slots](logical_polynomial_interval.md). In the same growing class and polynomial range there is a constant \(\rho_0>0\) and an integer interval \([a,c]\) in the terminal spectrum such that
\[
                         c/d\to\infty,\qquad c-2a\ge\rho_0 c.          \tag{5}
\]

To check this, fix \(0<\rho_0<\min(\rho,\delta_*)/10\), where \(\rho\) is the universal excess fraction for large W turns. If (5) fails along a sequence, on a subsequence every interval of that fraction has upper endpoint \(O(d)\). Repeat the polynomial proof. Here are the upper endpoint counts accompanying the three cases of the argument.

* When the small terminal maxima dominate Q put T equal to their sum. In these choices the interval has upper endpoint at most T and excess at least \(\rho T-o(d)\).
* When the surviving section maxima dominate Q, put T equal to the total of the chosen dominating class before exclusions. Equation (3) of that proof and the losses for the separated operations give upper endpoint at most \(T+o(d)\) and excess at least \(\delta_* T-O(Q)-o(d)\) before unused routes. This covers both the parity correction and the unit seed, whose entire exceptional prices were bounded there.
* In the remaining pool put T equal to the sum of the selected inner maxima. Again their interval has upper endpoint at most T and excess at least \(\rho T-o(d)\).

In each case \(Q=o(T)\), \(d=O(Q)\). The remaining fixed logical routes total \(o(T)\) **steps**. If the sum of the upper endpoints of their assigned slot intervals is Z, those intervals have combined excess at least \(\delta_* Z-2J_0\,o(T)\), by the large-slot assumption and the singleton rule. Thus the final upper endpoint is at most \(T+Z+o(T)\), with excess at least \(\min(\rho,\delta_*)(T+Z)-o(T)\). This supplies (5), a contradiction. In particular the estimate is uniform when applied to a growing family of portions by taking the worst ratio at each order.
