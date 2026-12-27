# More than half of the price range in large series and parallel expressions

We use simple path lengths, with one ordinary edge charged to each pole. The main result here is a uniform **additive surplus** in the number of distinct lengths. The [order argument](series_area.md) then converts the surplus to a positive fraction and uses actual simultaneous choices to hit a dyadic. The [application](series_rank.md) separates the finite comparison licenses from the arithmetic.

## Finite expressions

Fix an integer \(B\ge4\). Represent a full two-port piece P with simple terminal length set L by
\[
                X=1+L,\qquad m(X)=\max X,\qquad
                       f(X)=|X|-1 .
\]
In this note m with an argument is a price, never a graph order. The following abstract rules suffice. Expressions are finite trees. Repeated terms have separate occurrences. We write a sum of sets for all independent sums.

* A primitive is a subset X of \([2,B]\) with at least two members, difference gcd one and a difference of one or two. Require \(m(X)\ge2\min X+1\).
* A series S of one or more pieces has set \(\sum X_i-z\), with one choice of an ordinary join or an identification per successive pair and z the total number of identifications. For the arithmetic it suffices to allow \(0\le z\le k-1\) for k pieces. One may group such a sum into binary operations \(X+Y-e,\ e\in\{0,1\}\).
* At a fork the two physical alternatives are each either a unit with set \(\{1\}\) or a set \(1+S\) for a nonempty series. At most one unit is allowed. Write A and D for these **uncharged** alternative sets. Each nonunit alternative contains a power of two at least four. No member of \(A+D\) is a power of two. The new piece has charged set \(X=1+(A\cup D)\). Require \(m(X)\ge2\min X+1\) also here.

The pieces allowed as children in series are primitives and forks. We use no common bound on the number of terms in series or the depth. The difference conditions propagate by inclusion of translates. All nonempty series have the same minimum-to-maximum condition, since an identification only helps it. All charged sets start at two or higher.

**Result.** For all these pieces and nonempty series put
\[
                         s(X)=2f(X)-m(X).
\]
There is a uniform lower bound on s depending only on B. In fact
\[
                         m(X)\to\infty\quad\Longrightarrow\quad
                         s(X)\to+\infty .                         \tag{1}
\]
This is a statement about any sequence satisfying the rules. In particular we do not suppose there are different and arbitrarily large actual global minima. The unbounded single series case is included.

## Series addition

Write \(d(X)=\max X-\min X\). We have \(2d(X)\ge m(X)+1\).

We use [Lev and Smeliansky, Theorem 2 and Lemma 1, page 85](https://matwbn.icm.edu.pl/ksiazki/aa/aa70/aa7016.pdf#page=1) ([1995 article](https://doi.org/10.4064/aa-70-1-85-91)). For \(d(X)\ge d(Y)\), subtract each set's minimum so both start at zero. The gcd of the translated larger-diameter set is one by the difference condition, and each set has at least two elements. With \(\delta=1\) for equal diameters and zero otherwise, the theorem gives
\[
 f(X+Y-e)\ \ge\
       \min\{\,d(X)+f(Y),\ f(X)+2f(Y)-\delta\,\}.                 \tag{2}
\]
Translations have no effect on cardinality. We also use \(f(X+Y-e)\ge f(X)+f(Y)\), by taking the two translates meeting at the last element of the first and first of the second.

When Y has bounded maximum and X is sufficiently large one has the stronger bound
\[
                          f(X+Y-e)\ge f(X)+d(Y).                  \tag{3}
\]
For completeness let \(d=d(Y)>0\), translate Y to contain 0 and d, and take \(|X|\ge d^2\). If X meets all d residue classes modulo d, adding d already obtains d new elements. Otherwise suppose there were fewer than d new elements. A class of X with at least d elements exists. Along an edge from residue i to \(i+y\) for \(y\in Y\), the drop in class size is bounded above by the number of new elements at the destination. There is a simple directed path to a missing class since the residues of Y generate the group. Summing the drops charges each destination at most once, a contradiction. The class argument includes \(d=1\) by its first case.

### Reaching density one half with bounded error

For \(\alpha\le1/2\) write \(F_\alpha=f-\alpha m\). At any fork choose an alternative of greatest maximum, which is nonunit. Let S be its series. The opposite alternative adds at least one new price, its power p. If p is a unit it is absent from the chosen alternative. Otherwise two occurrences would give the forbidden \(2p\). Therefore
\[
       f(X)\ge f(S)+1,\quad m(X)=m(S)+2,\quad
                     F_\alpha(X)\ge F_\alpha(S)+1-2\alpha .        \tag{4}
\]
Consequently \(f(X)\ge m(X)/B\) by induction, using the elementary sum bound for series. This also makes (3) uniform for bounded Y.

Suppose \(F_\beta\ge-C\) uniformly for some \(0<\beta<1/2\). Choose
\(\beta<\alpha\le1/2\) with \(\alpha<2\beta\). In a binary series operation write \(d(X)\ge d(Y)\) as in (2). If \(m(Y)\) is sufficiently large then
\[
   d(X)-\alpha m(X)\ge1/2,\qquad
   2f(Y)-\delta-\alpha m(Y)\ge (2\beta-\alpha)m(Y)-2C-1\ge1/2 .
\]
It follows from (2) that \(F_\alpha(X+Y-e)\) exceeds **at least one** of \(F_\alpha(X),F_\alpha(Y)\) by at least \(1/2\). The charge e only helps. When \(m(Y)\) stays below this threshold and the total is large use (3) to get the same gain over \(F_\alpha(X)\). Bounded totals cost just one fixed lower bound. Induct on the expression tree with (4) to obtain a uniform lower bound for \(F_\alpha\). Starting at \(1/B\), use \(\min(3\beta/2,1/2)\) at successive stages. This reaches \(1/2\) in finitely many steps, proving \(s\ge-C_B\) for some fixed \(C_B\).

Here is a useful precise consequence at the last step. In any sequence of binary sums of diverging maximum, after passing to a subsequence there is a summand of diverging maximum whose s is smaller by at least one. If both maxima diverge this follows from (2) above. If the smaller stays bounded use (3) with the unbounded one as X. One can pass to these cases since larger diameter implies larger maximum up to a factor two. The summand with the strict comparison need not be the one of larger diameter.

## A chain where every fork adds just one price

Use physical edge units. Let \(K_0\subset[1,b]\) be nonempty with b fixed. For \(i=1,\ldots,n\) suppose we have positive integer price sets \(A_i\), with \(r_i=\max A_i\), satisfying the following.

1. Each is either \(\{1\}\) or contains a power \(p_i\ge4\), with \(p_i=1\) in the unit case. No sum from \(A_i+A_j+2(j-i)\) is a power for \(i<j\).
2. We have \(r_i\le b+2i\) and
\[
             K_i=A_i\cup(K_{i-1}+2)
                   =\{p_i\}\ \dot\cup\ (K_{i-1}+2).              \tag{5}
\]
3. For one fixed \(C\ge1\), \(|A_i|\ge r_i/2-C\).

Then n is bounded in terms of b and C.

### Cuts with few crossings

Suppose n tends to infinity. On **any** interval of l consecutive indices, for \(l\ge512\), at least \(l/20\) primary prices \(p_i\) are at least \(l/64\). Indeed take S the largest power at most \(l/32\). Treat the prices at least S as missing in the [aligned estimate without B columns](mixed_aligned.md#counting-lemma). Then \(l\le14h+8S+6\) where h counts them, proving the assertion. The cycle tests there hold by condition 1.

Think of a position k as the interval \((2k-p_k,2k]\). For real x put
\[
        F_i(x)=|\{1\le k\le i:2k-p_k<x\le2k\}|.
\]
For integer \(r\ge0\), expansion of (5) gives
\[
 |K_i\cap[1,r]|
 \ \le\ b+\lfloor r/2\rfloor+1-F_i(2i-r).                       \tag{6}
\]
Indeed \(p_k+2(i-k)\) can enter this prefix only at a center \(2k\ge2i-r\). Of these centers precisely the ones counted by F overshoot the required price cutoff. The shifted initial set contributes at most b. Write \(H=b+C+1\). Taking \(r=r_i\) in (6) and using \(A_i\subseteq K_i\) gives
\[
                             F_i(2i-r_i)\le H.                   \tag{7}
\]

For fixed \(\epsilon>0\) form the set of integer positions
\[
 {\cal Z}_n(\epsilon)=\{x\in[-b,2n]:
        \text{ for some }i,\ 2i-x\ge\epsilon n,\ F_i(x)\le2H\}.
\]
The choice of i need not be common. We claim, writing distances on the real line,
\[
  \lim_{\eta\downarrow0}\limsup_{n\to\infty}
    \frac1n|\{x\in\mathbb Z:\operatorname{dist}(x,{\cal Z}_n(\epsilon))
                       \le\eta n\}|=0 .                         \tag{8}
\]
In particular \(|{\cal Z}_n(\epsilon)|=o(n)\).

Take any interval \([a,a+L]\subseteq[0,2n]\) of sufficiently large length \(L\le\epsilon n\). Centers in \([a+L/2,a+3L/4)\) come from at least \(L/9\) consecutive indices. At least \(L/180\) have prices \(\ge L/576\) by the aligned estimate. Partition the original interval into 4096 equal half-open intervals. Some one contains more than \(2H\) of those long centers for L sufficiently large. The entire preceding half-open interval is crossed by all of them since \(2L/4096<L/576\). Moreover if \(2i-x\ge\epsilon n\) for a point x there, **all** those centers have index at most i. Hence the preceding interval misses \({\cal Z}_n(\epsilon)\).

Partition \([0,2n)\) first into a fixed number of equal intervals of length at most \(\epsilon n\). Repeat the subdivision into 4096 parts on the retained intervals for any fixed number j of generations. For n sufficiently large it leaves a cover of total length at most \(2n(4095/4096)^j\) with boundedly many intervals depending only on \(\epsilon,j\). Include the bounded negative portion and the last endpoint separately. Thicken by \(\eta n\), count integers, take the limsup and then let \(\eta\) decrease and j increase. This proves (8).

### A second cut forced by reflection

There are at least \(n/20\) indices with \(r_i\ge n/64\). For these (7) puts \(2i-r_i\) in \({\cal Z}_n(1/64)\). For some fixed small \(\eta>0\), linearly many such \(r_i\)'s are at least \(\eta n\) from every power of two. Indeed if \(r_i\) is within \(\eta n\) of a power D, the integer \(2i-D\) is in the neighborhood in (8). For \(\eta<1/128\) only boundedly many D are relevant for each n since \(r_i\le b+2n\). For each D these integers are distinct. Use (8) to discard fewer than \(n/40\) indices this way.

Thus there is a dyadic R, possibly varying with n, and a common time interval of length at most \(\eta n/8\), containing linearly many indices with
\[
                         R+\eta n\le r_i\le 2R-\eta n .
\]
Take the earliest such i and any other such j. Put \(\Delta=j-i\) and
\[
                  t=r_i+r_j+2\Delta-2R+1 .
\]
For large n this is positive and at most \(\min(r_i,r_j)\). The counts of \(A_i,A_j\) in the last t positions ending at their respective maxima sum to at most t. Indeed reflect the second set of deficits within \([0,t-1]\). An intersection gives the forbidden sum \(2R\) after the shift \(2\Delta\).

By condition 3 and (6) the count for i in this tail is at least \(t/2-H\). So the count for j is at most \(t/2+H\), giving
\[
                 |A_j\cap[1,r_j-t]|\ge(r_j-t)/2-C-H .
\]
Apply (6) at j to obtain
\[
           F_j(x_j)\le 2H,\quad
           x_j=2j-r_j+t=4j-2i+r_i-2R+1 .
\]
Here \(2j-x_j=2R-r_i-2\Delta-1\ge\eta n/2\) eventually and \(x_j\ge-b\). Thus \(x_j\in{\cal Z}_n(\eta/2)\). But these are **distinct** for all the linearly many j with i fixed. This contradicts (8) and proves the chain obstruction.

## From bounded error to diverging surplus

If (1) fails, choose the least integer a for which expressions with \(s=a\) have unbounded maximum, admitting nonempty series as well. This is possible by the uniform lower bound and integrality. At all sufficiently large maxima a genuine series of two or more pieces cannot have \(s=a\). Otherwise take a sequence of such sums with diverging maximum, grouping each in two and using the last strict series comparison. The summand of diverging maximum with smaller s would contradict minimality of a by passing to a constant s subsequence. Below a all maxima are bounded together since there are just finitely many smaller values of s.

Therefore at any sufficiently large maximum with \(s=a\) we have a fork. Choose a larger-maximum alternative with underlying series S. By (4), \(s(S)\le a\) and \(m(S)=m(X)-2\). Hence \(s(S)=a\), and S must be a **single** child. There is only one new price from the opposite rung, namely its power. Descend this way until reaching a bounded maximum. The whole descent has unbounded length as the starting maximum increases, since each step costs just two.

Index the forks upwards from the last bounded child. Use the true terminal set of that child as \(K_0\) and the true terminal sets above it as \(K_i\), all without the extra charge one. Use the opposite price sets as \(A_i\). This gives (5) exactly. For \(i<j\), at the higher fork j a price from \(A_i\) plus \(2(j-i)\) is physically represented on the continuing side. Thus the cross-sum exclusion in condition 1 holds. For each nonunit \(A_i=1+S_i\) we have \(2|A_i|-r_i=s(S_i)+1\), so the uniform lower bound supplies condition 3. The chain obstruction contradicts this descent. This proves (1).
