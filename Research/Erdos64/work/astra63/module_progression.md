# One linear progression from independent two-role modules

**Status.** Written combinatorial proof. This is conditional on physical
independence and price bounds. It does not force the required modules
in a finite failure, or put a power of two in the progression.

Use [the two-difference criterion](two_differences.md) in
[the rooted block test](rooted_track_test.md). Wherever that proof uses
six differences to make two on an internal edge, it needs only two.
Its artificial end charges are permitted because the new identity is
an incidence equality. The same reduction applies in the separating
pair case with fixed flanks. A unit difference can be repeated in the
two-role certificate.

## A full progression

Suppose a fixed exterior admits independent layouts of \(m\) modules.
One layout per module must be chosen, and every simultaneous choice
gives a true simple cycle of price equal to the exterior cost plus the
selected prices. Prices in each module are integers of span at most
\(H\ge1\). Suppose module \(i\) has two ordered pairs of layouts
with price differences
\[
                         d_i,\qquad 2-d_i .
\]
These pairs may overlap. A single pair need never provide difference
two, and both roles are never used simultaneously in a module.

For every positive integer \(r\) satisfying
\[
              \sum_{j=0}^{r-1}\binom mj < \frac{2^m}{mH+1},          \tag{1}
\]
the true cycle lengths contain a progression of **step two and
\(r+1\) terms**. In particular \(r=\lceil m/4\rceil\) works whenever
\(m\ge48\) and \(m\ge16\log_2(H+1)\).

Pigeonhole the subsets \(S\subseteq[m]\) by \(\sum_{i\in S}d_i\).
Their range has width \(\sum_i|d_i|\le mH\), so some family
\(\mathcal F\) of size at least \(2^m/(mH+1)\) has the same sum \(b\).
By (1) and the shattering bound below, there is a set \(I\) of size
\(r\) such that every subset of \(I\) occurs as \(S\cap I\) for some
\(S\in\mathcal F\).

Fix the first ordered pair outside \(I\), and the **reversed** second
pair inside \(I\). The difference of the chosen pair is now
\(d_i-2{\bf1}_{i\in I}\). Use the second member of each chosen ordered
pair as baseline and denote total baseline cost including exterior
by \(B\). Switching to the first member precisely on \(S\in\mathcal F\)
gives actual cost
\[
                           B+b-2|S\cap I| .
\]
Every value from zero to \(r\) of the intersection size occurs.
This proves the assertion. Arbitrary fixed increments \(a_i\) in place
of two give all subset sums of the \(a_i\) on \(I\), with a common
translation and reversal. Every length obtained is within \(mH\) of
any reference length on the same exterior.

For the numerical choice, the binomial sum over \(j<m/4\) is at most
\(3^{m/4}(4/3)^m<2^{13m/16}\) since \(2^{19}<3^{12}\).
Also \(m\le 2^{m/8}\) for \(m\ge48\), and \(H+1\le2^{m/16}\), giving
\(mH+1\le2^{3m/16}\).

## Shattering bound

For completeness, a family of subsets shatters at least as many sets
as it has members. Induct on the ground-set size, the empty ground
set being immediate. Split the family on its last coordinate into
families \(A,B\) on the first coordinates, deleting the last element
in the second family. Every set shattered by \(A\cup B\) is shattered
by the original family. Every set shattered by \(A\cap B\), enlarged
by the last coordinate, is also shattered. These two lists are disjoint
and by induction have combined size at least
\(|A\cup B|+|A\cap B|=|A|+|B|\). A family exceeding the left side of
(1) therefore shatters a set of size at least \(r\) and hence one of
size exactly \(r\).

## Finite check

Run `python -B check_module_progression.py`. It tests all multisets of
admissible signed first differences in the specified small boxes, including
overlapping roles, and reconstructs actual selected module prices for
every progression term. These are abstract independent module tests.
