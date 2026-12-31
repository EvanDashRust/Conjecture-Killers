# Interpolation with no individual gcd condition

31 December 2026 UTC. This is an arithmetic strengthening of [uneven addition](uneven_sumsets.md) for a **progression**, allowing different common divisors and no unit in any of the summands. It gives a uniform test even when the number of bins is a very large fixed constant selected *after* the desired width loss.

## 1. Finite statement

Let \(A_1,\ldots,A_m\) be finite nonempty integer sets with diameters at most an integer \(H\ge1\). Put
\[
                        K=\sum_i(|A_i|-1).
\]
If \(K\ge10^9 H\), then \(\sum A_i\) contains an arithmetic progression of width at least \(K/2\) and step at most
\[
                         (m H/K)^2.                             \tag{1}
\]
Width means the difference of the extreme integers. If a fixed exterior choice independently supplies a consecutive interval of width at least the step minus one, the combined menu has consecutive width at least \(K/2\).

Translate each summand to minimum zero and ignore singletons. Among nonempty sublists maximize
\[
                             \sqrt{g}\,K'
\]
where g is the common gcd of all integers in the sublist and \(K'\) its sum of excess cardinalities. Then \(\sqrt g K'\ge K\), while \(K'\le mH/g\), proving (1) for this g. Hold other sets at zero. Divide every selected set by g. Write \(H'=\lfloor H/g\rfloor\ge1\), W for the sum of normalized widths and \(k_i=|A_i|-1\) for each selected excess (unchanged). We have
\[
       W\ge K'\ge 10^9 H',\qquad
       \sum_{i:\,A_i/g\subset q\mathbb Z} k_i\le K'/\sqrt q
                                              \quad(q\ge2).      \tag{2}
\]
The second inequality follows by retaining just that sublist in the optimization.

## 2. Two simultaneous reserves

Independently assign each selected set to reserve 1 or 2 with probability \(1/32\) each, or leave it unassigned otherwise. With positive probability each reserve has total normalized width at most \(W/8\) and satisfies both conditions below.

1. Its total excess is at least \(K'/64\).
2. For every \(2\le q\le 16384\) its excess on sets not confined to multiples of q after division is at least \(K'/256\).

In fact the width failures together cost probability at most \(1/2\) by Markov. Each of the \(2\cdot16384\) remaining tests sums independent indicators weighted by \(k_i\le H'\). Its variance is at most \(H'K'/32\). For the second test its mean is at least \(K'/128\) by (2), and for the first the mean is \(K'/32\). Thus failure costs probability at most \(2048 H'/K'\) per test by Chebyshev, and these costs total less than \(1/2\). For every larger q, at most \(K'/128\) of even the whole list can be confined to multiples by (2), so the second condition holds for all \(q\ge2\).

In either reserve the sum covers every residue modulo every \(1\le b\le H'\). To see this, for each divisor \(q>1\) of b and each normalized set occupying \(r_i\ge2\) residues modulo q, we have \(k_i\le r_i(H'/q+1)\le4(r_i-1)H'/q\). Thus \(\sum_i(r_i-1)\ge q-1\) by the second condition and (2). Apply [the Kneser residue test](uneven_sumsets.md#an-uneven-sumset-test).

Put one reserve on each side. Assign the remaining lists one at a time to the side of smaller total width. The final widths differ by at most \(H'\), since each reserve starts at most \(W/8\) and all weights are at most \(H'\). When adding a set of width b to the sum on its side, each of the b residue maxima translated up by b gives a new integer. This uses only zero and b in the added set, with full residues preserved by the zero. Thus each side has at most its initial reserve width in holes. The two sides together have at most \(\lfloor W/4\rfloor\) holes, and each width exceeds that many. Every integer from \(\lfloor W/4\rfloor\) through \(W-\lfloor W/4\rfloor\) has more representations in the two integer hulls than there are holes. At least one representation survives. Restore g and the translations. The resulting width is at least \(gW/2\ge K/2\), as required.

## 3. Use on terminal paths

Let P have length n. Suppose its terminal menu has no progressions of fixed bounded step and width \(\Omega(n)\), along any subsequence. For example, assume every combination on P accepts the same independent exterior consecutive interval of diverging width, and the full menu has longest consecutive width \(o(n)\).

For any fixed integer k, take at most \(C k\) disjoint intervals with independent substitutions of diameters at most \(H=\lceil n/k\rceil\), where C is fixed. For large n their sum of excess cardinalities is at most \(10^9 H\), with a coefficient **independent of k**. Otherwise (1) would give a bounded step and linear width for fixed k. This conclusion does not require uniformity of the threshold in n over k. Only independent choices can be grouped, and the exterior assumption in the example is needed solely for changing a progression into an interval.
