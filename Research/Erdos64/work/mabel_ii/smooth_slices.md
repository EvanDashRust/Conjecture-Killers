# Accounting for the two signs with smooth weights

1 January 2027 UTC. This further reduces the iterated logarithm in [remote trimming §5](remote_trimming.md#5-from-a-single-row-to-prices). The first-order cost of moving the two images of the **same origin** mostly cancels. It suffices to charge their displacement times the distance between the two frames, divided by the square of the row length.

## 1. Result and scales

For \(D=L+w+1\) in the local width formulation, or \(D=L+E^+\) in the local signed formulation, a genuine raw or whole nonbare serial slot has
\[
          p=O\left(D\ell(D)\ell_2(D)^{3/2}\right).
\]
Here \(\ell(x)=\log_2(2x)\) and \(\ell_2(x)=\log_2(2+\ell(x))\). On logical circuits this gives
\[
          \boxed{\quad R=O(K\ell(K)\ell_2(K)^{3/2}).\quad}             \tag{1}
\]
The overall hypotheses, including the strict order comparison, are as in [the previous step](remote_trimming.md). This does not give \(R=O(K)\).

Use the row of [the interior count §2](../astra63/interior_holes.md#2-local-losses) with the local width parameter. Absorb absolute constants such as the suffix loss in D. The reduction gives \(n=\Theta(p)\) with cost \(O(D)\) at the interruptions. It suffices to consider \(n/D\to\infty\). In the parity reference frame the row of n plain origins lies in \([0,X]\), \(X=2n+O(D)\). Every interval in that range contains half its length in origins up to \(O(D)\). For upper cutoff H use
\[
              J=\log_2(2+n/D),\qquad H=\lfloor n/\sqrt J\rfloor .
\]
Unserve every cap of maximum above H. Call their number b. At a dyadic cap scale q from D through \(O(n)\), the number of origins before the omission is \(O((1+n/q)D\log(2+q/D))\) by [remote trimming](remote_trimming.md#1-the-local-bound), partitioning into q-site windows. Hence
\[
      b=O((n/H) D J),\qquad
      \sum_{i\ \text{served}} b_i = O(nD J^2),                         \tag{2}
\]
where \(b_i\) are the caps' true maxima. The second bound sums q times the count in each scale and charges the terms below D directly. In particular \(b=O(DJ^{3/2})=o(H)\), and \(D=o(H)\).

The largest constant-parity block has span \(O(H+D+b)=O(H)\) by [the aligned estimate](../astra63/interior_holes.md#2-local-losses) applied after inserting the skipped positions. Choose a dyadic S greater than ten times the sum of H, the largest such span and one, with \(S=O(H)=o(n)\). On the served origins use the exact image tests of [plain parity images §2](../astra63/plain_parity_images.md#2-nearly-full-images). The primary images
\[
     x_i-1,\ x_i+1\quad(i\in U),\qquad
     x_i+P_i,\ x_i-P_i+S\quad(i\in V)
\]
are distinct. Here U denotes units and V nonunits with an even power \(P_i\le b_i\). Every \(x_i-1+S\) for U and every \(x_i-Q_i-1+S\) for V with \(Q_i+1\le b_i\) an available odd price one above a power miss the entire primary set. The unit extras are mutually distinct. The odd extras have multiplicity at most \(O(\log(2H))\). These assertions only use the genuine pair cycles, with the independently available correction at an intervening forced odd step when needed.

## 2. The weighted bound

Use nonnegative test functions f on the real line supported inside \([n/4,7n/4]\), bounded by one with first derivative bounded by \(C/n\) and Lipschitz constant of the first derivative at most \(C/n^2\), C fixed. Write \(Z(f)\) for the sum of \(f(t)\) over all integers t missing from the primary set. We claim
\[
              Z(f)\le\sum_{i\in U}(f(x_i+S)-f(x_i))
                              +O(DJ^{3/2}).                         \tag{3}
\]

Indeed
\[
 \sum_{i\in U\cup V}(f(x_i)+f(x_i+S))
                     =\sum_{t\in\mathbb Z}f(t)+O(D+b)
\]
by the interval discrepancy above and summation by parts. Both supports are interior and both sums of absolute consecutive differences are bounded. At a unit the true contribution differs from this one by \(f(x_i)-f(x_i+S)+O(1/n)\). At a nonunit write \(a=P_i\). The difference is
\[
 f(x_i+a)-f(x_i)+f(x_i+S-a)-f(x_i+S)
        =\int_0^a(f'(x_i+t)-f'(x_i+S-t))\,dt .
\]
Its absolute value is at most \(C a S/n^2\), since \(a\le H<S\). Sum by (2) to get \(O(DJ^{3/2})\). Distinctness of the images now gives (3). No distribution assumption on large caps inside a position window has been used.

## 3. Two tests and the conclusion

Take \(f_1=1\) throughout \([n/2,3n/2]\) with support and estimates as above. For example use ramps \(3u^2-2u^3\) rescaled on the two remaining quarter-length intervals. The unit extras give \(Z(f_1)\ge\sum_U f_1(x_i+S)-O(1)\). Combining with (3) yields
\[
                       \sum_U f_1(x_i)=O(DJ^{3/2}).
\]
Now take \(f_2\) with support in \([5n/8,11n/8]\) and with value one on \([3n/4,5n/4]\), using the same ramps. When \(f_2(x+S)>0\) we have \(f_1(x)=1\) eventually. Thus \(Z(f_2)=O(DJ^{3/2})\) by (3).

In \([7n/8,9n/8]\) the number of nonunit served origins is \(\Omega(n)\) by discrepancy, the bound on b and the unit test. Every odd extra there lands in the plateau of \(f_2\) since \(S+H+1=o(n)\). Hence
\[
                    n=O(DJ^{3/2}\log(2H)).
\]
Inverting as in [remote trimming §5](remote_trimming.md#5-from-a-single-row-to-prices) gives \(n=O(D\ell(D)\ell_2(D)^{3/2})\). Apply the same full-branch and signed-clipping passages there for (1) and the local signed version.

The shortfall left in this estimate has two sources. Small image displacements still pay their total first moment, discounted by \(S/n\). Large omitted origins pay their number in full. An assumption that the odd extras are injective would remove the final logarithm, but their multiplicity can grow in the [arithmetic examples](../astra63/checksum_alignment.md).

[Finite calculations](check_trimming.py) and [receipt](check_trimming.txt) include the two images evaluated with integer numerators for the cubic profiles, all cuts of small suffix lists, the two-stage range tests, the nested survival calculation of [moving loss](moving_loss.md#2-a-row-of-nested-prices) and artificial maximizing trees. The calculations check these finite parts only.
