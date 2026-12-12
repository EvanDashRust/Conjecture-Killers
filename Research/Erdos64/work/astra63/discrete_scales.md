# How many dyadic scales can a strip miss?

**Written theorem, 12 December 2026.** Finite counting can replace
the limit argument in the [three-rail proof](chord_gap.md#a-variant-of-the-three-rail-lemma).
A unit-spoke strip of bounded mean with \(n\) columns contains
physical simple cycles of **all but a bounded number** of dyadic
lengths from four to \(n\). The bound depends on the mean bound
alone. Other fixed arm lengths give residue-sensitive conclusions.

## Integer selection lemma

Let \(0=F_0<F_1<\cdots<F_{r-1}=M\) be integer marks with
\(r\ge2\). Write \(\rho=r/(M+1)\). Let \(a\ge1\) be an integer.
Assume that for each eligible dyadic \(D\) there is an integer
\(c_D\) with \(|c_D|\le C\) such that for **all** \(i<j\)
the lengths
\[
          F_j-F_i+c_D+a u,\qquad 0\le u\le j-i
\]
are available and have residue \(D\) modulo \(a\). Corrections
may depend on the target but are common to the pairs.

Among eligible dyadics in
\[
              \max(4,2C,32/\rho)\le D\le M
\]
all but at most
\[
        \frac{12}{\rho}\bigl(6+\lceil\log_2(32/\rho)\rceil\bigr)
\]
have the following property. For at least \(r/2\) different
left indices \(i\), some right index and available choice
give length \(D\). No disjointness between these realizations
is asserted.

**Proof.** Put \(N=D-c_D\) and \(h=\lfloor\rho D/16\rfloor\).
Thus \(D/2\le N\le3D/2\) and \(h\ge\rho D/32\). Apart from
at most \(3r/16\) left indices, the next \(h\) marks lie within
distance \(N\). Indeed discard the last \(h\le r/16\)
indices. Each successive gap occurs at most \(h\) times in the
sum of the remaining \(F_{i+h}-F_i\), so there are at most
\(2hM/D\le r/8\) further failures.

For any index passing this test, take the last mark \(F_j\)
at or before \(F_i+N\). We have \(j-i\ge h\). If this pair
fails to give the target, congruence shows
\[
                    F_i+N-F_j>a(j-i)\ge h.
\]
Append a sentinel \(F_r=3M\), always beyond \(F_i+N\).
Charge the failure to the gap of size \(g=F_{j+1}-F_j\).
It satisfies \(D\le32g/\rho\). At a fixed scale at most
\(\min(g,2D)\) failures are charged to this gap, since the
distinct integers \(F_i+N\) lie inside it and at distance at
most \(N\) from its left end.

Summing over dyadics \(D\le g\) costs at most \(4g\).
Above \(g\) and through \(32g/\rho\) there are at most
\(1+\lceil\log_2(32/\rho)\rceil\) dyadic choices, each
costing at most \(g\). The gaps sum to \(3M\). Any scale
failing the stated property has more than \(r/4\) charges.
Division gives the claimed bound with room to spare.

## Sharper dependence by counting at nested scales

There are only \(O((1+\log(1/\rho))^2)\) exceptional dyadics in the
same range, with an absolute constant. This yields a growth
estimate even when the mean is unbounded.

Pad \([0,M]\) with empty integer sites to the next power-of-two
size \(T\ge M+1\), so \(r/T>\rho/2\). Take \(b\) least with
\(2^b\ge 1024/\rho\). Drop scales \(D<2^b\) or \(16D>T\),
costing at most \(b+4\) choices. At each remaining scale partition
the padded range into consecutive parents of size \(16D\) and each
parent into consecutive children of size \(S=D/2^b\).
Call a parent regular when

* its number \(p\) of marks is at least \(D\rho\), and
* its distribution of marks on children, normalized by \(p\),
  differs from uniform by at most \(1/1024\) in total variation
  (maximum discrepancy on any set of children).

Within a regular parent, take a mark in a child numbered \(u\)
in the first \(14D\) sites, numbering from zero. Use child
\(v=u+\lfloor N/S\rfloor-1\) for the right mark, with \(N=D-c_D\).
It lies within the parent. If occupied, for any such pair
\[
              N-3S < F_j-F_i \le N .
\]
Between these children lie whole children covering at least
\(D/4\) sites since \(N\ge D/2\) and \(S\le D/1024\).
Thus \(j-i\ge p(1/64-1/1024)>3S\) by regularity and
\(p\ge D\rho\). Congruence now supplies the exact target.
Empty children have uniform mass at most \(1/1024\). Since
the child translation is injective, sources of empty targets
have mark mass at most \(2/1024\). Including the omitted suffix
loses at most \(1/8+3/1024\), leaving more than \(4/5\).

At a failing scale less than \(5/8\) of all marks are in
regular parents. Parents failing the size test contain at most
\(T\rho/16<r/8\) marks. Hence over a quarter of the marks
see discrepancy exceeding \(1/1024\). To sum these costs,
for every partition into dyadic cells of one size use the quantity
\[
    \Phi=\sum_I \frac{p_I}{r}\log\frac{p_I T}{r|I|},
    \qquad p_I=\#\{i:F_i\in I\},
\]
with zero terms omitted and natural logarithms. It grows from
zero at the root to \(\log(T/r)\) at singletons. Indeed the
increase on refinement equals the mass-weighted average of
\(\sum P_j\log(P_j/U_j)\) for the conditional child distribution
\(P\) and uniform law \(U\) within each occupied parent.
This is at least twice the squared total variation. To see it,
group the children of positive discrepancy and their complement
using convexity of \(x\log x\). The resulting binary expression
as a function of the first mass has value and slope zero at the
corresponding uniform mass and second derivative
\(1/x+1/(1-x)\ge4\), with endpoints by continuity. The case
of zero discrepancy is immediate.

Every failing scale therefore costs at least \(1/(2\cdot1024^2)\)
in increase over \(b+4\) consecutive levels. Each level is
charged at most \(b+4\) times. This proves the sharper estimate
with at most
\[
              (b+4)(1+2\cdot1024^2\log(2/\rho))
\]
exceptions.

## Physical cycles with unit spokes

Use disjoint ordered columns on the central path, strictly
ordered excursion contacts and weakly ordered closing contacts
as in the linked proof. Suppose the sum of rail spans is at
most \(Kn\) for \(K\ge1\). Group columns in fours, the first
reserved as a mark and the remaining three for the two excursion
gaps. For \(n\ge16\), at least \(n/8\) groups have total
span at most \(16K\) across the three rails. Subtract at most
\(n/16\) bad groups from \(\lfloor n/4\rfloor\). Put
\(L=\lceil16K\rceil\). Choose a common quadruple of the two
central and two excursion-rail gap lengths, all between 1 and
\(L\). It occurs at least \(n/(8L^4)\) times.

Pair consecutive occurrences. In the first member of each
pair use an excursion over both gaps, and in the other none.
Using the first gap in the first and second gap in the second
instead adds two edges. The supporting intervals are ordered
and disjoint on both paths. At the first column of each first
member accumulate baseline length plus closing-rail coordinate.
Retain the parity having more marks (either on a tie), translating
the first value to zero. For \(n\ge128L^4\) we have
\[
            r\ge n/(64L^4),\qquad r-1\le M\le(K+2)n.
\]
The span counts each used rail edge once and at most two
spokes per column. Closing between marks uses two spokes and one
arc, possibly of length zero. The construction gives the integer
lemma with \(a=2,c_D=2\) for all dyadics. In particular
\(\rho\ge1/(64L^4(K+3))\). The dyadics below the lower
cutoff and those above \(M\) through \(n\) cost only boundedly
many more for fixed \(K\). Quantitatively at most
\(O((1+\log K)^2)\) dyadic lengths from four through \(n\)
are missed, since both cutoffs lose \(O(1+\log K)\) scales.
This bound also holds when \(n<128L^4\) by counting all powers.
At the good scales the different left indices give different
cycles, because the first closing spoke specifies the first
contact on the central path. In particular **a dyadic-free strip
requires mean span at least \(\exp(\Omega(\sqrt{\log n}))\)**.
Here the mean span is the sum of the three rail lengths divided
by the column count. For a mean below one take \(K=1\).

## Other physical arms

In the [fixed-arms argument](longest_gap.md#three-paths-with-longer-arms)
use \(a=2\lambda,c_D=2\mu\). All but boundedly many powers
congruent to \(2\mu\pmod{2\lambda}\) through \(n\) occur.
For the [shared-foot proof](hub_gap.md#three-rails-when-the-closing-contacts-repeat)
and the [moving-foot proof](moving_feet.md#available-changes-on-the-two-moving-paths),
the reserved changes are selected by the desired residue, using
one fixed list of signed costs in each group. Choose an identical
correction for that residue at the first mark of any interval.
Then \(a\) is twice the reference arm length and \(c_D\) is
the closing cost plus that correction. The number of columns
per group and the maximum arm length are fixed. Selecting groups
of bounded span and a common quadruple still leaves linearly
many marks of one residue, with span at most linear. Thus
all but boundedly many eligible powers occur. The bound depends
on the fixed group and arm data. No general existence of these
strips in a graph of minimum degree three is claimed.
