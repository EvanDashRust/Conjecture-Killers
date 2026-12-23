# A separation of scales for near-doubling ordinary poles

Use the finite simple dyadic-free ordinary 2-connected two-terminal
graphs below the [one-defect minimum](terminal_comparison.md) N,
with both terminals bivalent and all other degrees at least three.
Write d for minimum terminal length, b for maximum and
\(t=b-2d\). The [three-edge theorem](full_third.md) gives
\(t\ge3\). The following selection argument uses only these
numbers. It applies to any fixed family with the same lower bound.

Suppose there are examples with \(d\to\infty,\ t=o(d)\).
Then one of the following occurs.

1. There is such a sequence with t bounded.
2. There are examples of distances \(D\to\infty\), maxima
   \(B\to\infty\), and numbers \(\lambda>2,\ \lambda\to2\) with
   \[
                B-\lambda D=T_0,
   \]
   where \(0<T_0<3\) is arbitrary and fixed. For **every** member
   of the family with maximum \(b\le B\),
   \[
                     b-\lambda d\ge T_0.
   \]
   Moreover if these adjusted excesses are bounded on
   any sequence with \(b\to\infty\), then \(b/B,d/D\to1\).

One may also use \(T_0=3-o(1)\) with positive gaps from three.

## Proof

In the absence of case 1 the excess t tends uniformly to
infinity with b. Indeed bounded t and unbounded b imply unbounded
distance. Take a parameter \(L\to\infty\). Choose \(b_0=b_0(L)\)
such that all examples with \(b\ge b_0\) have \(t\ge 2L\).
Among such examples with maximum at most R minimize
\[
                        (t-L)/(b-T_0).
\]
The minimum is attained whenever the set is nonempty by
integrality. It can be made arbitrarily small and positive
by increasing R by hypothesis. Denote the chosen maximum by B,
the excess there by \(t_B\) and put
\[
   \eta=(t_B-T_0)/(B-T_0),\qquad \lambda=2/(1-\eta).
\]
Thus \(B-\lambda D=T_0\). Since
\(0<\eta\le2(t_B-L)/(B-T_0)\), we may choose R large
enough to ensure \(\eta b_0\le\min(1/L,(3-T_0)/2)\).
In particular \(B,D\to\infty\). Use the identity
\[
    (1-\eta)(b-\lambda d-T_0)=t-T_0-\eta(b-T_0).
\]
For \(b<b_0\) the right side is nonnegative and diverges
along every growing sequence in that range. For \(b_0\le b\le B\)
the minimality comparison gives
\[
       t-T_0-\eta(b-T_0)\ \ge\
                  (L-T_0)\left(1-\frac{b-T_0}{B-T_0}\right).
\]
This proves all assertions.

## Intended use

The use of maxima makes the order of comparison automatic
for any subblock whose longest transit can be extended to a
terminal path. In case 2, a serial routing for which every
choice in each block extends independently and each block
has bounded adjusted excess can have at most one growing
block. Two such maxima would sum to \((2+o(1))B\).

This selection gives no uniform bound in the depth of a
recursive decomposition. Nor does it justify discarding
case 1, in which a bounded number of growing pieces in series
can have very different scales.
