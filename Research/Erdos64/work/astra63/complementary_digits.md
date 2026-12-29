# The double logarithm can survive all serial price tests

29 December 2026 UTC. Integer control for [amplification](logarithmic_amplification.md), [bounded contact multiplicity](bounded_signed_prices.md) and [raw donor trimming](optimal_raw_trim.md). These are abstract sets only. They are **not** established passage menus and do not give a graph counterexample.

There are families of r different positive integer sets \(A_1,\ldots,A_r\) with maxima bounded by H for arbitrarily large powers of two r, with the following properties.

* \(r=\Theta(\log\log H)\). All diameters are comparable to H. The minima are \(8r-2\) and every set contains a unit pair.
* Each set has cardinality at least \(H\exp(-O(\sqrt{\log H\log\log H}))\). Even \(A_i+A_i\) contains a whole interval of length at least \(H/2\).
* Even across an infinite sequence of these families, every nonempty finite multiset of k menus, **also allowing a fixed donor menu**, has a dyadic sum after **any** shift by a number of units from 0 through \(k+1\).
* The ordinary sum using each \(A_i\) once, with \(2r+1\) added units, avoids all dyadics. In the [charged notation](optimal_raw_trim.md#deficit-of-a-whole-circuit) this is \(w=r+1\), consistent with the numerical constraint \(2\le w\le j\) at \(j=r+1\).
* Even before adding these units the ordinary sum has no integer interval \([l,u]\) with \(u\ge2l\). Its longest interval loses \(\Omega(H\log\log H)\) total length at the two ends of the sum hull.

The initial \(\log\log H\) cost in integer aggregation therefore cannot in general be removed by improving the signed-cardinality input to linear, even together with a single-menu bound stronger than the general [almost-linear estimate](length_growth.md) and all the indicated smaller-shift tests.

## Complementary digits

For powers of two \(r\ge2\) put
\[
  a=8r,\quad n=2^r,\quad B=2^{2r+4},\quad D=B^{n+1},
             \quad M=B^{n^2+n+1},\quad H=M+3D.
\]
Index the base-B digit positions \(1,\ldots,n\) by all length-r binary words in any fixed order. Position zero is unrestricted. The \(n^2\) higher positions above n are unrestricted too.

For each i and \(b\in\{0,1\}\), let \(S_{i,b}\) consist of the integers in \([0,M)\) whose digits in all positions indexed by words with i-th bit b are zero. Define
\[
           A_i=[a-2,2a-5]\ \cup\
                  \big(3D+(S_{i,0}\cup S_{i,1})\big).
\]
Each branch alone has \(M/B^{n/2}\) members, and the highest digit is free. This gives the stated size and diameter bounds. Any integer in \([0,M)\) is a sum of one member of each of the two branches by assigning complementary digits, without carrying. Thus \(2A_i\) contains \([6D,6D+M-1]\).

## One selection from each menu

Take the selected branch bit \(b_i\) in each term, arbitrary on a low choice from \([a-2,2a-5]\). At the position indexed by the word \((b_1,\ldots,b_r)\) all r digits are zero. Neither the shift by \(3D\) nor a low price affects any of the n tested positions. The incoming carry is at most \(r-1\), so at least one of these digits in the sum is less than r. In particular the residue with digit r throughout positions \(1,\ldots,n\) and zero in position zero cannot occur modulo D. Every interval in the mixed sum is shorter than D. Even the density among D residues is at most \(rn/B\), tending to zero.

The low interval is \([ra-2r,2ra-5r]\) and every other sum is at least \(3D\). Both parts miss the factor-two interval condition. Since the sum has diameter \(\Omega(rH)\) and \(\log\log H=\Theta(r)\), the endpoint loss follows. The same digit argument on a single menu, taking both a zero and a one in its indexing bit, leaves a hole in every D consecutive integers in its high part. Its low part has excess minus one.

Add \(u=2r+1\). The low part moves strictly between the consecutive powers \(ra,2ra\). All powers in the high range are multiples of D. To hit any of them the unshifted sum would need residue \(-u\bmod D\). All n tested digits would equal \(B-1\), since \(0<u<B\), impossible.

## Smaller shifts and arbitrary repeated terms

Allow the fixed additional menu \(F=[5,64]\). Take k copies of A menus with any multiplicities and h donors, \(k+h>0\). Add any shift \(0\le u\le k+h+1\).

If no A menu repeats, \(k\le r\). The low intervals with donors give every integer in
\[
           [k(a-2)+5h+u,\ k(2a-5)+64h+u].
\]
The excess of the upper over twice the lower is at least \(53h-2k-1\). If nonnegative this suffices. Otherwise \(k\ge1\) and \(5h+u\le6h+k+1\le2k\): for \(k=1\) use \(h=0\), and for \(k\ge2\) use \(53h<2k+1\). So the interval contains \([ka,(2k-1)a]\), since \(a\ge5k\). This contains a dyadic, taking a times the least power of two at least k.

If a menu repeats, form all possible disjoint equal pairs. Their number t is positive and \(k=2t+j\) with \(0\le j\le r\) remaining singles. Use the high interval for each pair and low intervals for the singles, along with the donors. The excess after u is at least
\[
             t(M-1-6D)-j+54h-u
                  \ \ge\ t(M-3-6D)-2r+53h-1>0.
\]
This proves the assertion for every finite multiset and every licensed numerical shift.

The donor can have any fixed interval \([c,d]\) with \(c\ge4,\ d>2c+1\) if the tested large shift can be another \(O(r)\) value. Choose a fixed integer \(L\ge2+3(c+1)/(d-2c-1)\), a power of two a in \([(2L+1)r,2(2L+1)r)\), and use low intervals \([a-L,2a-2L-1]\). Test \(Lr+1\) in place of \(2r+1\). At a smaller licensed shift the only change needed in the singles argument is that \((d-2c-1)h<2k+1\) implies \(ch+u\le Lk\). The other inequalities follow in the same way for large r.

## A single library containing unboundedly many bad tests

For the original donor \([5,64]\) take an infinite sequence of levels indexed by powers of two \(r\ge16\). Require
\[
                   r>100\sum_{r'<r} r'H_{r'}
\]
at each new level, where the sum is over preceding levels only. All the smaller-shift comparisons hold even for arbitrary finite multisets drawn from this one library.

Form all possible disjoint equal pairs, with \(t_i\) pairs at level i, and let S be the number of singles over all levels. Let h be the donor count. We have \(u\le S+2\sum t_i+h+1\). Apply the high intervals to the pairs, low ones to singles and include the donors. Unless this already gives nonnegative excess, we have
\[
        \sum_i (M_i-6D_i-3)t_i+53h < 2S+1.                      \tag{1}
\]
In particular \(S>0\). Take r to be the latest level represented by singles and k the number of its singles. Then \(S\le k+r/100\le1.01r\). Keep the k latest singles at their low intervals. For all remaining terms take either all lower choices or all upper choices, using their full menus on earlier singles and the selected intervals on pairs and donors. Call these two sums \(W_-,W_+\) before the shift, and let m count these remaining individual terms. We have
\[
 W_-\ge5m,\qquad W_+\ge10W_-,\qquad W_++u<a=8r.
\]
Indeed the remaining singles cost at most \(r/100\) at maxima. For pairs, the upper price per pair is at most \(1.1(M_i-6D_i-3)\) and the lower price is \(6D_i\), below one tenth its upper. For donors use \(64<1.3\cdot53\). Thus (1) gives \(W_+\le r/100+1.3(2S+1)\), and \(u\le S+(2S+1)/10+1\) since every coefficient on the left of (1) pays at least ten times its original term count.

If k is not a power of two, the interval from the k latest singles, translated by \(W_-+u\), still contains the next dyadic above \(ka\): that dyadic is between \((k+1)a\) and \((2k-1)a\). For k a power, take the same lower choice if \(W_-+u\le2k\), hitting \(ka\). Otherwise \(u\le k+m+1\) and integrality give \(W_-+m\ge k\). So \(W_+\ge10W_-\ge(50/6)k\). The upper choice then hits \(2ka\). This uses just one attainable translation at a time. No filling between \(W_-\) and \(W_+\) is presumed.

No fixed menu or donor here is claimed physically realizable. All power comparisons above are integer tests. Additional geometric inequalities may prevent these digit correlations.

The [integer controls](check_complementary_digits.py), [recorded separately](check_complementary_digits.txt), include an exhaustive reduced-radix projection, all binary branch choices up to 12 roles, low-shift and equal-pair comparisons, and the two endpoint choices at separated levels. These are checks of selected arithmetic steps, not a graph search.
