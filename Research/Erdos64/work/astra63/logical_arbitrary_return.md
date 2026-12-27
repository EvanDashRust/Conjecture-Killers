# A power saving for an arbitrary genuine return with true slots

This result uses [the occupied cells](logical_gap_sections.md), [the successive-power test](dyadic_sweep.md) and the stated written dependencies of [the polynomial theorem](logical_polynomial_interval.md). It supplies a distance input to the physical gap problem. In particular it removes any requirement that the **length of the given return** be comparable with the distance under study.

## Result

Use [the logical section data](logical_gap_sections.md#data-and-the-polynomial-input) with fixed true-slot parameters. Let B bound the maxima of all lifts of simple logical circuits in X, and tend to infinity. In a connected logical subgraph G keep complete slots and take two distinct logical terminals s,t with a simple outside s,t path in X, meeting G only at s,t and using no edge of G. Suppose X and G each have at most \(O(B^{1-\delta})\) logical sites with any loss of incidence from the same 3-connected host, for fixed \(0<\delta\le1\). There exists \(\xi>0\) depending only on \(\delta\) such that eventually
\[
                  d=\operatorname{dist}^{\rm logical}_G(s,t)
                                      < B^{1-\xi}.                    \tag{1}
\]
In fact a logical shortest route across G admits only total maximum price at most \(B^{1-\chi(\min(\xi,\delta))}\) eventually, by applying [the short-path bound](dyadic_sweep.md#total-price-of-every-short-logical-path-on-a-circuit) in X. This conclusion does not bound the maximum over all other routes by that same smaller threshold.

## The two spines

Assume a contrary sequence. Choose
\[
 \begin{gathered}
  \nu_1=\min(10^{-10},\delta/10),\quad \alpha=\nu_1/10^6,\qquad
  \lambda_*=\alpha/10000,\quad r=B^{1-\lambda_*},\quad
         p=B^{1-\alpha/2},\\
  \delta_2=\alpha/2,\qquad \nu_2=\delta_2/10,\qquad
  \beta=\min(\nu_2/10^6,\chi(\lambda_*)/10),\qquad \xi=\beta/100 .
 \end{gathered}
\]
Here \(\chi\) is given in (4) of the short-path proof. Only the separation of scales is important.

Apply [the arbitrary-return preparation](logical_gap_sections.md#logical-displacement-for-an-arbitrary-outside-return). First use a logical geodesic P of length d in G, with cells at exponent \(\alpha\). Keep the chain K with \(O(p)\) marks, replacing cells exceeding the physical threshold p with their straight spines. It has at most \(O(p)\) contacts to the exterior and stays inside G. In retained cells choose the forest toward P by shortest paths **in maximum slot prices** within the cell. Its path to P from any retained site costs at most p physically, since that site occurs on a terminal passage of price at most p. The number of logical steps is also at most p. Replaced cells and straight links have zero forest depth. Thus the displacement proof still applies. In particular every whole-cell portion of K of logical span \(n\ge B^{1-2\beta}\) has no genuine outside return with \(O(n)\) logical steps.

The second side is a shortest logical path T outside K between the first and last internal sites of the given return. The cases of zero or one internal site already violate the whole-cell condition. Its length l is eventually greater than d and at most B. Use occupied cells with
\[
                            h=l/\lfloor B^\beta\rfloor .
\]
For this application reduce **both** cut exponents \(\tau=a\) on the T side to \(\beta\). All inequalities of the preparation still hold. Indeed \(\nu_2\ge10^6\beta\), the gap width uses \(B^{1-1000\beta}\), the second mark bill is \(O(B^{1-900\beta})\), and the empty run comparison uses damage exponent \(400\beta\). The first-side test has \(p=O(n^{1-\alpha/4})\) and \(B\le n^{1+\min(10^{-8},\alpha/400)}\) at \(n\ge B^{1-2\beta}\). We have
\[
       p=o(r),\qquad r=o(h),\qquad h\ge B^{1-\beta-\xi},\qquad
                    2(\beta+\xi)<\chi(\lambda_*).
\]

Retain one shortened arm from each cell except the first and last. Drop those two cell arms entirely and use the original edges from the ends of T to s,t instead. The resulting T starts \(x_0,\ldots,x_m\) are strictly ordered with gaps \(O(h)\) logical steps. The targets \(y_i\) in K, with \(y_0=s,y_m=t\), need not be ordered. Write \(w_i\) for the logical P coordinate of the tree root of \(y_i\).

For **every** pair the two arms with the T section and the K tree path make a simple circuit, including at repeated targets. When its logical T span is v, [the displacement estimate](logical_gap_sections.md#logical-displacement-for-an-arbitrary-outside-return) gives \(|w_i-w_j|=o(v+h)\). The mean circuit bound therefore gives a total maximum price \(O_L(v+h)\) for this circuit. This includes the end edges. Fix actual maximum passages on T and the arms. Let \(X_i\) count physical edges to \(x_i\) along T. In particular
\[
                        X_{i+1}-X_i=O_L(h).                            \tag{2}
\]
The arm prices are \(O_L(h)\) by the neighboring pair tests. A tree path with common root is allowed to have a shared initial part from that root, in which case take only the unique simple path between the two targets.

## Assigning additive prices to K

Partition K in series into portions of logical spine lengths between r and \(3r\), without cutting any cell internally. Accumulate whole cells and the intervening links up to r, absorbing the possible last shorter piece. This works since the cells have length \(O(B^{1-\alpha})=o(r)\) and \(d/r\to\infty\). Adjacent portions meet precisely at their joining site. If necessary cut a straight link, keeping the logical vertices and slots on both sides.

Each portion has \(O(p)\) damaged sites and logical terminal distance n equal to its spine length. For \(r\le n\le3r\) we have
\[
                   p=O(n^{1-\alpha/4}),\qquad B\le n^{1+\alpha/400}.
\]
The second inequality uses \(\lambda_*=\alpha/10000\). Physical maxima for the portions sum to at most B by the outside return. Use the following choices fixed separately for each portion.

* On a portion with maximum at most h, choose an actual interval \([a,c]\) with \(c-2a\ge\rho_0 c\) and \(c\ge n\) using [(5) of the sweep proof](dyadic_sweep.md#a-proportional-consequence-of-the-polynomial-proof). Uniformity follows by taking a worst failing portion on any contrary subsequence.
* There are at most B/h other portions. Use a singleton price of the straight P portion. Even its entire maximum price is at most \(B^{1-\chi(\lambda_*)}\) by (4) of that proof, since the two tails of P and the original return give an internally disjoint alternative. The **sum** of these exceptional maxima is at most
  \[
                (B/h)B^{1-\chi(\lambda_*)}=o(h).                      \tag{3}
  \]
  Also their total logical span is \(O(Br/h)=o(h)\).

Assign each portion its chosen midpoint as weight. Assign each tag i the sum \(W_i\) of weights preceding the portion containing its root. At a joining site use the exact prefix, in particular \(W_0=0\) and \(W_m\) is the full sum. Take
\[
                    R_{ij}=|W_j-W_i|,\qquad R_{0m}\ge d/2.
\]
The nonexceptional midpoints are at least half their logical lengths. Each exceptional midpoint is at least its logical length. The order of the \(W_i\) along T is immaterial.

## Producing one interval at each pair

Use the K tree path between the targets, substituting the assigned intervals on all whole portions strictly between their two root portions. Exclude the portions meeting the roots at the ends if necessary. At most a bounded number of endpoint portions is lost relative to the sum defining \(R_{ij}\), each of weight at most h eventually. The unchanged partial spine pieces each cost \(O(h)\) physically, since they lie within one such portion on the straight route. This bound is on **actual** prices by the through maximum or (3). For contacts in the same cell use the tree path there, of cost at most \(2p\) plus at most a single straight cell price. The same holds at a common root, using only the arm-to-arm tree segment. The forest never uses another cell before reaching the spine. At a portion boundary the two adjoining portions can both be excluded. These observations prove simplicity and independence even for repeated positions.

The fixed T prices, arm prices, unchanged K parts and the assigned choices together give a physical cycle interval with midpoint
\[
                        X_j-X_i+R_{ij}+O(h)
\]
and radius at least \(R_{ij}/3-O(h)\). This uses the radius-to-midpoint ratio on the nonexceptional portions and the aggregate estimate (3). A trivial choice causes no parity difficulty.

We must also check (1) of [the sweep](dyadic_sweep.md#interval-test). The price already bounded on a **straight** circuit would not bound the cost of substituted detours in K. Instead use the excess. Let Z be the sum of the upper endpoints of the selected whole nonexceptional intervals. They supply excess at least \(\rho_0 Z\). All other prices on this same circuit are fixed for this test. They total at most \(X_j-X_i+O(h)\), including (3), the two partial ends and the two arms. If \(\rho_0 Z\) exceeded this, a dyadic would lie in the resulting interval of physical cycle lengths. Therefore
\[
                       R_{ij}\le Z+O(h)=O(X_j-X_i+h).
\]
The test applies with (2) and fixed constants independent of B. It gives
\[
              d/2\le R_{0m}=O(h\log(2B))
                     =O(B^{1-\beta}\log(2B)).
\]
Here \(X_m\le B\) by closing with the actual end edges and P. This contradicts \(d\ge B^{1-\xi}\), proving (1).

This argument requires the stated damage bounds for X and G and a real outside route. It does not establish a numerical threshold eliminating finite witnesses. It obtains a bound on ordinary **minimum** price via a short logical route. A bound on gaps between successive higher prices is a separate step.

## Review boundary

The [polynomial review](logical_polynomial_audit.md) covers the earlier input. A separate audit of the sweep checked first crossings, the two endpoint tags, the whole-portion midpoint error, the aggregate exceptional bill and proportionality of the chosen intervals. The two outer T cells are dropped before retaining the original end edges. The short-path and arbitrary-return arguments use only the logical part of [the geometry](logical_gap_sections.md), before the application to a physical gap.

Run `python -B check_dyadic_sweep.py` with assertions. The [control](check_dyadic_sweep.py) tests a finite grid of exponent choices, 90 nonmonotone or monotone scans with signed midpoint errors, and 10,120 interval substitutions on pairs of blocks including repeated and reversed contacts. The [receipt](check_dyadic_sweep.txt) counts misses of the **chosen** targets separately. Such a miss is not a claim of global dyadic avoidance. No stationary argument is certified by this script.
