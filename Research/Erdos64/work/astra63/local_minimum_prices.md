# Reflection on a short interval of positions and a local minimum-price bound

29 December 2026 UTC. Written argument. Two refinements of [half density](half_density_minima.md) and [polynomial minimum pricing](polynomial_minimum_prices.md) apply in an arbitrary physical derivation below the one-defect order N. No V or W hypothesis enters.

## 1. A finite test for arbitrary sets

At distinct integer positions \(x_i\) in an interval of n integer sites, let \(A_i\) be finite sets of positive integers, maxima \(r_i\). Assume
\[
      A_i+A_j+x_j-x_i\text{ contains no dyadic}\qquad(x_i<x_j).
\]
Suppose \(H\le r_i\le R\) and \(2|A_i|\ge r_i-F\) with \(1\le F\le H\) integral and \(H\ge 16\). With base-two logarithms the number of positions is
\[
 O\left(\log^2(2R)+\frac{n\log(2F)}F+
       F\left(\frac nH+\log(2R)\right)
                            \log^3(2+\min(n,R))\right).             \tag{1}
\]
In particular, on a **single dyadic scale** \(t\le r_i<2t\), with \(t\ge H/2\), the part after the first two terms can be taken to be
\[
             O\left(F(1+n/t)\log^3(2+\min(n,t))\right).
\]
There is no enlargement by \(t/n\) when the actual positions lie in a much smaller window than the prices. The hypotheses for the pair tests need to hold only on the given positions.

### Strict prefixes

If the maximum of \(2|A_i\cap[1,v]|-v\) over \(0\le v\le r_i\) is at least F, truncate to the **first** v attaining this maximum. The endpoint is occupied and every positive suffix there has more than half its sites occupied. Also \(v\ge F\). Apply the [strict suffix count](rail_tail.md#how-many-at-one-scale), with threshold one, to the truncated sets. Its arithmetic applies directly to this pair avoidance. Over powers of two from the dyadic floor of F through R the sum of the bounds \(O((1+n/D)\log(2D))\) is the first two terms of (1). When \(D=1\) use the trivial count n instead. These positions are counted **once across all prices**. On every remaining set the final s sites through \(r_i\) contain at least \(s/2-F\) elements for every \(1\le s\le r_i\).

### Reflections between extremes

Fix \(t\le r_i<2t\) and a position window of at most \(\min(n,\lfloor t/4\rfloor)\) sites. Write L for the number of sites of this window. For the moment take any subfamily therein, P either t or \(2t\), h a nonnegative integer, with
\[
                  r_i\ge P-h,\qquad
       \max(r_i,r_j)+|x_i-x_j|\le2P-1                        \tag{2}
\]
for every pair. Use the reflected sets \(B_i=A_i-x_i,\ C_i=2P-A_i-x_i\). For \(x_i<x_j\) the two sets \(B_i,C_j\) are disjoint. The overlap of their ambient intervals, if nonempty, is exactly
\[
                         [2P-r_j-x_j,\ r_i-x_i]
\]
by (2). It uses a suffix at each endpoint price, reversed for the latter set, so at most \(2F\) integers in it are uncovered. It contains \(P-w\) whenever \(x_i+h\le w\le x_j-h\).

Let a and b be the extreme positions in this subfamily with indices i,k. Color the integers \(w\in[a+h,b-h]\) by membership of \(P-w\) in \(B_i\). At each inner center \(x_j=r\) the two colors at \(r-d,r+d\) must differ whenever both arguments lie in the coloring interval and \(d\ge\max(1,h)\), apart from at most \(6F\) exceptional distances d. Indeed at the first argument use the overlap of \(B_i,C_j\). Membership in \(C_j\) there is precisely membership in \(B_j\) at the second argument. At that second argument \(B_j\) and \(B_i\) agree apart from the exceptions, by their overlaps with \(C_k\).

Suppose any h consecutive integer sites contain at most D centers, putting \(D=1\) when \(h=0\). Then the total number of centers in this subfamily is
\[
                          O((D+F)\log(2L)).                     \tag{3}
\]
Indeed remove the endpoints and the centers within \(2h\) of either endpoint, at cost \(O(D+1)\). Partition the rest by the nearer endpoint and by the dyadic floor z of the distance to that endpoint. Split each such distance band \([z,2z)\) into four intervals of length \(z/4\). In any one piece the entire span is at most \(z/4\) and every center is at least \(z/2\) from either end of the coloring interval. The latter follows since the endpoint distances are at least z and greater than \(2h\).

If m centers lie in this piece, all but \(O(m^2D)\) ordered triples have distinct centers at all pairwise distances at least \(\max(1,h)\). This uses the h-site count on the two sides of each center. For a remaining triple \(r,s,u\) the three distinct arguments
\[
                           r+s-u,\ s+u-r,\ u+r-s
\]
lie in the coloring interval. Their pairwise midpoints are the three centers. Their colors cannot be pairwise different, so one center has an exceptional distance, equal to the distance between the other two centers. There are \(O(m^2F)\) such triples, by choosing the center, the exceptional distance and one of the other centers. Hence \(m=O(D+F)\), proving (3).

### Grouping by the distance to the next power

Write \(c_i=2t-r_i\ge1\). All positions with \(c_i\ge L\) are handled at once by \(P=t,\ h=0\) in (2), at cost \(O(F\log(2L))\). On the remaining positions group by a dyadic C with \(C\le c_i<2C\). On **each C-site interval**, now with this one group only, we still have (2) with \(P=t,\ h=0\), since \(|x_i-x_j|\le C-1\). Thus by (3) there are \(O(F\log(2L))\) centers there.

On the **whole window** for this same group take \(P=2t,\ h=2C\). The upper inequality of (2) holds because the span is at most \(t/4\); the lower holds by the grouping. Any h-site interval has \(O(F\log(2L))\) centers from the preceding test. Now (3) bounds this whole group by \(O(F\log^2(2L))\). Summing over \(O(\log(2L))\) groups gives \(O(F\log^3(2L))\) in the whole window. This two-stage count avoids an error proportional to a large reflection margin h.

There are \(O(1+n/t)\) windows on this scale. Summing the scale estimates for dyadic \(t\ge H/2\) through R proves (1). The positioning and three-center test refine [the earlier three reflections](no_raw_prices.md#4-local-quantitative-three-reflections).

## 2. Half density with loss of order KM up to logarithms

Take K as in [polynomial minimum pricing](polynomial_minimum_prices.md), the largest sum of true slot minima on any opened logical circuit increased to at least three. Let M be the largest number of logical steps in such a circuit, increased to at least three. Thus \(3\le M\le K\). In the notation of [half density](half_density_minima.md), every charged proper raw menu X, and every nonempty numerical sum thereof, satisfies
\[
                  f(X)\ge m(X)/2-C KM\log^C(2K) .              \tag{4}
\]
The same follows for the actual prices of a slot, since its positive translation from the charged sum costs at most one. All constants are absolute.

### Starting coefficient

In [the stopped expansion](unrestricted_reserve.md#3-the-partial-expansion) use \(J=\lceil C_0 M\rceil\) in place of \(\lceil C_0 K\rceil\). The bare-window proof uses only the **logical** span bound of M on every route ear, via its circuit. The number of actual units opened at any one node requires care since one slot can contain many children. The entire route minimum is at most **KM**. Take a shortest logical path between its ends. This path has at most M steps by a logical circuit through the ends. Split at its visits to the given route. As in the original argument the displacement in true minimum weights on the given route is at most K for each portion. The sum of displacements covers the route. Thus even the final expansion spends at most KM actual units.

Keep the same thresholds for f and h, \(m_0 K\) and K, with \(m_0=\lceil4/\gamma\rceil\) using the absolute charged margin. Use \(100(m_0+1)KJ\) for the unit threshold. The other counts are unchanged, including the \(O(K)\) cost in numbers of branching, leaf and variable unary expansions and the same bare-window lower bound. Therefore in (1) of that argument each proper raw target of maximum p has
\[
             p\le C(KM+L),\qquad |A|-1\ge L ,
\]
where L counts only the expanded plain nodes through that stop. This also works for a circuit target.

For a charged numerical sum, use the individual starting bound on all terms with maximum above \(C_1 KM\) for a sufficiently large fixed \(C_1\). Each then pays a fixed positive fraction of its maximum in f. Pool all remaining terms by [the explicit endpoint loss](route_trim.md#an-explicit-interval-loss) at price bound \(\lceil C_1KM\rceil\). Each charged diameter is at least half its maximum by the margin. Hence their sum has f at least half its summed maximum minus \(O(KM\log(2K))\), also when the lower bound is negative. Combining these two sums by elementary addition gives a uniform starting coefficient \(\beta>0\) with error \(E=O(KM\log(2K))\).

### A large translation supplies many shifts

Repeat [the coefficient increase](half_density_minima.md#raising-the-coefficient) with this E, enlarged to exceed a sufficiently large constant times KJ. Use its \(c_0,\alpha,A,Q\), taking \(Q=\lceil C_2 E\log(2E)\rceil\) with \(C_2\) sufficiently large. Replace T there by \(100J/c_0\) in the **choice of Q**. The binary calculation is unchanged. At a violating body X with \(F_\alpha(X)<-4Q\), retain a selected child \(X'\) by that calculation. Write k for the number of selected raw children, U for the actual units on the maximizing route, \(a=1+U-k\le KM+1\) for the translation, and \(\Delta=m(X)-m(X')\). The empty case and a premature stop are excluded just as before. We have
\[
          F_\alpha(X)\ge F_\alpha(X')+c_0\Delta-(\alpha+c_0)a .
\]
When \(a\le c_0\Delta\) or at a plain step there is no loss. Otherwise \(U\ge a>c_0\Delta\), and still \(F_\alpha(X')<-3Q\). For \(\Delta\le T\) the two translates in [the small-step argument](half_density_minima.md#no-loss-from-a-small-step) apply verbatim.

Let \(\Delta>T\), hence \(U>100J\). We can take at least
\[
                             r\ge U/(20J)
\]
independent unit changes on the original route or on bare-window replacements, retaining \(X'\). Indeed if \(k-1\ge U/(20J)\) take one unit pair on every other raw child. Otherwise there are at most \(2k\) units on nonbare slots and \(k+1\) bare sections. There are at least \((U-2k)/J-(k+1)\ge U/(20J)\) complete windows. This case cannot be parallel, where there is no such long bare section. Use the bare-window changes, which preserve all chosen children. Each of these two arguments gives an actual translate of \(X'+[0,r]\) in X for an integer r meeting the bound.

The holes in the integer hull of \(X'\) number \(d(X')-f(X')>3Q\), by the charged margin. Each gap between successive prices has at most K missing integers, by minimum switching. Addition of \([0,r]\) therefore gains at least \(3Q\min(1,r/K)\) elements, filling each gap from its own left side. This exceeds \(\Delta\) for Q sufficiently large compared with \(KJ/c_0\). Here \(\Delta<U/c_0\le KM/c_0\) handles \(r\ge K\). Thus again there is no loss of \(F_\alpha\) in descending. The contradiction and the bounded number of coefficient increases give (4).

## 3. The maximum circuit price

With R the largest true circuit maximum on these openings, the bound is
\[
                             R\le C K^3 M\log^C(2K).             \tag{5}
\]
To see this, put \(F=\lceil C_4 KM\log^{C_4}(2K)\rceil\) large enough for the twice-cardinality deficit in (4), increasing F further to exceed \(\log^2(2R)\) if necessary. Let \(H=\lceil F\log^6(2R)\rceil\). We claim \(R=O(K^2 H)\). This suffices since then
\(\log(2R)=O(\log(2K)+\log\log(2R))\) and hence \(\log(2R)=O(\log(2K))\).

In a contrary sequence \(R/(K^2H)\to\infty\) use [the chain selection](polynomial_minimum_prices.md#1-finding-the-chain). The expansion with the improved unit budget still gives an \(\Omega(R/K)\)-long chain of plain and thin moves. Write n for its number of steps. Thin moves cost \(o(n)\) positions, and the other positions have true opposing arm menus \(A_i\) satisfying the pair test in Section 1 on integer positions of total span \(O(n)\). Their maxima are at most R. The positions with maxima at least H have the required deficit by (4). Hence **once over the entire chain** their count is
\[
 O\left(\log^2(2R)+\frac{n\log(2F)}F+
         F\left(n/H+\log(2R)\right)\log^3(2R)\right)=o(n).
\]
Indeed \(F\to\infty\) and \(n/H\to\infty\).

The [low-cap and run argument](polynomial_minimum_prices.md#3-a-low-nonbare-cap-controls-a-whole-interval-of-steps) now works with this H. A low nonbare cap is present in the first quarter since two consecutive units give a square. Its consecutive pair and K further thin moves in a short fixed fraction of the chain would absorb the whole last child, whose maximum is at least \(n/2\), at exterior cost \(H+O(\tau n)\) for small fixed \(\tau\). This contradicts the charged margin. Hence that fraction splits at fewer than K thin moves. [Aligned service](mixed_aligned.md#counting-lemma) bounds its total length by \(O(KH)\) plus a constant times the number of high positions and thin moves. Both are \(o(n)\) since \(n=\Omega(R/K)\), a contradiction.

The maximum terminal price of the root is at most \(M^2 R\), using logical unit weights for the number of slots. These results concern true prices, not an effective value of K in terms of M. Section 1 also applies to any other physically simultaneous pair tests without a maximizing chain.

[Finite controls](check_local_minimum_prices.py) and [receipt](check_local_minimum_prices.txt) check overlap geometry, localized reflection counting ingredients, shift availability and the gap-gain arithmetic. They do not certify the structural input proofs.
