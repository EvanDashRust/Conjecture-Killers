# Polynomial cost for power offers at spacing two, with holes

31 December 2026 UTC. This strengthens the consecutive spacing test of [Vivian 597 §3](https://github.com/EvanDashRust/Conjecture-Killers/blob/5e5480a1/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-597.md) from a quasipolynomial bound to a polynomial bound. The new part is to charge the defects across all lower levels on one set of positions, retaining even the switches of phase between different runs.

## 1. Claim

On positions \(0,\ldots,n-1\) leave h arbitrary holes. At every other position i choose a power of two \(a_i\in[1,L]\), where \(L=2^s\). Require
\[
                     2(j-i)+a_i+a_j
                   \text{ is not a power for }i<j              \tag{1}
\]
at all occupied pairs. Then
\[
                        n\le h+\frac{10}{9}(L+h)10^s .          \tag{2}
\]
Thus the unbroken length is \(O(L^{1+\log_2 10})\). Even in a much longer list, after marking all prices above L as holes, their count plus the old holes must be at least \(c n/L^{\log_2 10}\) when \(n\ge4L^{1+\log_2 10}\). This is an arithmetic statement. It applies to actual arms independently closing across two steps per position only when all pair comparisons really are physical.

## 2. A displacement test

Write \(R_j=\{i:a_i\ge2^j\}\), \(r_j=|R_j|\), and \(U_j=R_j-R_{j+1}\) for \(0\le j\le s\), omitting holes. Let \(H_j^\pm\) count i in \(R_{j+1}\) with \(i\pm2^j\notin U_j\). This counts an excursion outside the interval too. Put \(H_j=\max(H_j^+,H_j^-)\) and \(F_j=\sum_{\ell<j}H_\ell\).

For \(i\in R_j\) and any power \(b\ge2^j\), if \(i\pm b\in U_\ell\) with \(\ell<j\), then \(i\pm2^\ell\notin U_\ell\), using the same sign. Indeed the two latter positions would give a cycle value \(2(b-2^\ell)+2\cdot2^\ell=2b\). For each sign the total number of distinct possible **source indices** i of such moves is at most \(F_j\). This holds even when b depends on i. It will also be applied at intermediate sites.

No two members of \(U_j\) are separated by \(2^j\), by (1). Count the predecessors at that distance of members of \(U_j\). At most \(2^j+h+F_j\) predecessors are outside \(R_j\), by the displacement test. All others lie in \(R_{j+1}\). The same argument works for successors. Hence
\[
    H_j\le 2r_{j+1}-r_j+2^j+h+F_j,\qquad
    r_j\le 2r_{j+1}+2^j+h+F_j.                               \tag{3}
\]

## 3. The two images land mostly in the preceding set

For \(j<s\) use all \(i\in R_{j+1}\), with \(b_i=a_i/2\). Take
\[
                       i+b_i,\qquad i-b_i+2L.
\]
All these images are distinct by the [two-image argument](power_columns.md#counting-with-both-ends-of-a-distance-interval). Equal signs give twice the larger original power in (1). A mixed tie gives \(4L\) in (1), since \(2L>b_i+b_{i'}\) forces the positive image to have the later source. No same-source tie is possible.

The final images outside the original interval or in a hole cost at most \(2L+h\) in total. For the positive image the sources that land on any lower level cost at most \(F_j\) by §2. For a negative image first go to \(i-b_i\). These intermediate sites are distinct. At most \(L/2+h\) of them lie outside the interval or in a hole, and at most \(F_j\) further ones land in a lower level. All remaining intermediate sites are in \(R_j\). From those sites apply the displacement test in the positive direction with distance \(2L\), paying at most \(F_j\) for final arrivals on lower levels. Consequently
\[
                   2r_{j+1}\le r_j+5L/2+2h+3F_j .
\]
Combining with (3), since \(2^j\le L/2\),
\[
        H_j\le 3(L+h)+4F_j,\qquad
        F_{j+1}\le 3(L+h)+5F_j .
\]
Starting at zero gives \(F_j\le 3(L+h)(5^j-1)/4\) through level s. Use the second inequality in (3) **also at s**, with \(r_{s+1}=0\). This yields
\[
             n-h=r_0\le\sum_{j=0}^s 2^j(2^j+h+F_j)
                 \le (L+h)\sum_{j=0}^s 10^j ,
\]
as claimed. Neither a common residue class of starts nor rounding of their true coordinates entered the proof.

## 4. Consequences for chains

In the [Pass 597 exact-slot setting](https://github.com/EvanDashRust/Conjecture-Killers/blob/5e5480a1/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-597.md), the bound R for a consecutive run of exact slots of through length two can thus be replaced by
\[
                    R'=\left\lfloor10 L\,10^s/9\right\rfloor.
\]
The number of longer exact slots in an exact chain is at most \(4L-3\) by the cited image-excess test. The bound on a whole exact chain becomes \((4L-2)(R'+1)-1=O(L^{2+\log_2 10})\), independent of the maximum passage length H. This allows polynomially growing arm caps in the exact-chain test. In the mixed chain count of that pass, with the same other hypotheses, the resulting logarithmic bound on the number of slots is \(O(H(1+\log H+\log L)^2)\). Here L and H may be very different. This last statement follows by substituting the polynomial bound into its displayed finite recurrence. It does not remove the period requirement in the varying-slot argument.

The [controls](check_polynomial_power_spacing.py) and [receipt](check_polynomial_power_spacing.txt) test all inner budgets on small instances, including missing positions and deliberate changes of the occupied parity. They do not show that (2) is sharp.
