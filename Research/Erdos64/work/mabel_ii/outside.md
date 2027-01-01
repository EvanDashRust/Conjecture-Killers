# Only the first two slots need a window estimate

1 January 2027 UTC. A complementary form of the [explicit deficit bound](deficit.md), with genuine third choices at arbitrary locations. It uses [linear adjacent pairs](../astra63/reflection_halos.md#5-consequence-for-actual-ordinary-menus) and [linear terminal counting](../astra63/linear_terminal_unbounded.md). Location matters when charging a dyadic. Here it is paid by the two main maxima.

## 1. A finite threshold

Take two genuine whole-slot menus \(A,B\) of maxima \(p,q\ge s\), and let \(t\ge16\) be an integer at most \(s/8\). In every pair of translated windows of \(t+1\) sites inside \([1,p],[1,q]\) suppose each list has an entry in its first \(\lfloor t/4\rfloor\) sites. Write
\[
 d=\max_{x,y}\big(t+1-|A\cap[x,x+t]|-|B\cap[y,y+t]|\big)_+ .
\]
One can use any upper bound on this d, or only the pairs of windows actually used for the targets below.

As an independent third section take **any nonempty collection** of nonbare ordinary slots on the same cycle, distinct from the first two, with sum of true maxima U. There is an absolute \(\beta\in(0,1/4]\) such that their sum V has at least \(\beta U\) different starts of adjacent price pairs. For one slot use the cited adjacent-pair theorem, decreasing the constant to include bounded maxima by the unit test. For several slots use one fixed adjacent pair on a term of smallest maximum and all sums on the rest. Their excess cardinalities are at least a fixed fraction of U in sum, and actual integer sumsets preserve this lower bound. The same argument applies to any set V in \([1,U]\) with this many starts whose every price allows both other lists.

Suppose
\[
    L=\lfloor\beta t/40\rfloor\ge2,\qquad
    d<(\beta/2)\min(U,L).
\]
Then for some \(v\le U\),
\[
                    [\,v+2+t,\ v+p+q-t\,]\subseteq A+B+V .     \tag{1}
\]
Partition \([1,U]\) into \(\lceil U/L\rceil\) bins of at most L sites. At least one has at least \((\beta/2)\min(U,L)\) starts. Keep those starts and **their successors**, allowing one extra site at the end. Normalize this sublist by its minimum v to C of diameter H at most \(\min(U,L)\). It has gcd one and \(k=|C|-1\ge(\beta/2)\min(U,L)>d\). In particular
\[
             H(3+\lceil2H/k\rceil)\le L(4+4/\beta)<t/2.
\]
For each target in (1) position the two windows so that \(x+y+t\) is the target minus v. The two early hits give the needed reach. Apply [the finite cut estimate](deficit.md#1-sharp-deficit-explicit-approach-length) separately at each target.

If all other edges together have fixed genuine intervals with total negative toll Q, the existence of this simple cycle requires
\[
                       p+q-U-4-3t < Q .                         \tag{2}
\]
Indeed Q bounds the deterioration of the guaranteed interval excess in (1). The best individual intervals can be used here. A union of possible outside routes can also be used for (1), but (2) then requires the additional intervals to be independently available at every chosen outside total or to have been fixed and included in V. In a marker-end path replace the right side by \(Q+B_0\) and the strict inequality by a weak one under a terminal excess bound \(B_0\).

## 2. Meaning at a star or a serial slot

Let \(t=\lfloor s/8\rfloor\) and \(s\to\infty\). If \(d=o(s)\), every genuine cycle through the two slots with total remaining negative toll at most \(s/4\) must have
\[
       \sum_{\substack{\text{other nonbare } f\\p_f\le s}} p_f
                                                   \le 2d/\beta. \tag{3}
\]
Otherwise greedily select the third section up to the first crossing of \(2d/\beta\). Its maximum satisfies \(2d/\beta<U\le s+2d/\beta\). The reach and deficit conditions hold eventually. Equation (2) is impossible. The same conclusion holds with an upper bound on \(d/s\) by a sufficiently small fixed constant. For d zero, even one such ordinary nonbare edge suffices, with the same two early-hit hypotheses.

Consequently a pair of comparable arm prices in a [short-return group](layers.md#5-where-exact-arithmetic-may-still-be-needed) cannot have even one intervening nonbare edge of maximum between \(2d/\beta\) (strict) and s, **whether or not it obeys any density test on moving windows**. Several smaller adjustments together are covered by (3). This is stronger than a test only at the top band. When an arm of a star is itself a true serial sum, the first two lists and the third set can instead be disjoint sublists inside the two arms, paying every unit join once as a fixed cost. If a change of the first sublist disables another sublist it cannot be used in this calculation.

No proportional lower bound on the third maximum enters the finite criterion. A long bare rail has no such price mass and remains a substantive exception.
