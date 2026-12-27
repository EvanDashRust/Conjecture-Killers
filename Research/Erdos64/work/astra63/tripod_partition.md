# From a missing short witness to disjoint expanding parts

This is a finite partition lemma for [the cleaning test](all_scale_cleaning.md). No minimum-degree assumption on an ambient graph enters the calculation. All label counts are counts of actual distinct points. The size of a part will bound the prices of its arms, without a size hypothesis on the whole host.

## Data and conclusion

Use records on a set Z of points. Each record e has three distinct points as the leaves of a private tree of diameter at most a fixed B, with no other point in it. Different trees are disjoint off Z. Their **shadow** joins each pair of leaves by an ordinary unweighted edge, only for measuring expansion and diameter. Take at most one record on any given pair of points. The physical paths in a tree retain their true lengths.

The scale of a record is \(D_e\ge 2\), a power of two, and \(L_e=\log_2(2D_e)\). The number at one scale meeting a prescribed point is at most \(c L_e^j\), with fixed \(c,j\ge1\). Each has a private access from a source to each of its three leaves, of price at most \(c L_e^H\), avoiding all points until that leaf. This access can use its own tree. Require that an access followed by a simple path in other trees starting at that leaf is simple, and that these routes are within the networks of the cleaning test. Use the conclusion of that test at difference cap B and price cap \(L_e^K\), where \(K>H+1\) is sufficiently large in terms of j. Thus two routes from the source of e to **any one point** at a positive difference at most B under this cap cannot be formed using only records of scale at most \(D_e\).

After discarding \(O(|Z|)\) records there is a partition of the remaining records into parts with **disjoint sets of points**. In a part on n points let \(\ell(n)=\ln(Cn)\), with a fixed large C, say \(e^{10}\). The following hold for its shadow J and scales.

1. Every point has at least 400 records, and
\[
 |\partial_J S|>100+|S|/\ell(|S|)^4,\qquad
                 1\le |S|\le n/2 .
\]
2. For a fixed \(\gamma<1/2\) one has \(\max L_e=O(\ell(n)^{\gamma/(j+1)})\). In particular the maximum shadow degree is \(O(\ell(n)^\gamma)\). The part size goes uniformly to infinity along any sequence with \(\min D_e\to\infty\).

This is uniform for fixed input constants. The arbitrary exponent K in the cleaning test is important. Using that test only at bounded prices would not suffice.

## The local scale estimate

Consider any subfamily of more than N records on at most N points. Delete a record R of largest scale and choose a point of R from which all **remaining nonisolated points** are accessible in shadow diameter at most T. The initial point must itself survive. Even if some other points of R are now isolated, the [shortest-tree argument](all_scale_cleaning.md#application-to-a-dense-family-of-small-physical-trees) gives
\[
                     L_R^K < c L_R^H+B(T+1).                     \tag{1}
\]
Indeed a physical shortest tree to all remaining points, restricted to the union of the chosen root paths, uses at most \(N-1\) records. Charge each used record to the last edge into a point on one of these paths, taking the next point in that record. Each point other than the root has just one incoming tree edge. An unused record has three strictly positive tripod legs. Its three pair distances cannot all equal the absolute differences of three real root distances. Take a strict pair, traveling to the nearer leaf first and then across that unused record. This path avoids the farther leaf until the last step, since root distances strictly increase along the tree. It is simple by privacy and costs at most B more than the actual shortest price. Prepend the fixed access in R. The two routes would violate cleaning unless (1) holds. Here the shortest tree is physical. A shadow breadth-first tree could assign unsuitable prices.

## Charging a cut before making it

Repeatedly peel any point with fewer than 400 current records, paying for all its incident records. Otherwise consider the current shadow J. If the required expansion fails, take a **smallest** nonempty violating S of order \(x\le |J|/2\), and put \(Y=\partial_J S,\ y=|Y|\). Write
\[
             \phi(s)=100+s/\ell(s)^4,\qquad y\le\phi(x).
\]
Every proper nonempty subset of S has outside boundary greater than \(\phi\) of its size. All records meeting S have all their points in \(S\cup Y\). Their number is at least \(400x/3>x+y\). Also \(x>1\), since each point has 800 different neighbors by pair privacy.

Delete a largest-scale record R from the family meeting S. In the shadow of the remaining family **any two points of S have distance \(O(\ell(x)^6)\)**, allowing the use of Y. For a nonempty \(A\subset S\) put Z' equal to the other sites of S at distance at most two from A, and \(B'=S-(A\cup Z')\). Suppose \(B'\ne\varnothing\). The neighbors in Y of A and \(B'\) after the deletion are disjoint. All original incidences at S were counted, and the one deleted triangle can cost at most three boundary sites at either set. With \(a=\min(|A|,|B'|)\) and \(z=|Z'|\),
\[
\begin{split}
 2z+y+6 &\ge \phi(|A|)+\phi(|B'|),\\
 (2+\ell(x)^{-4})z
          &\ge94+\frac{4a\ln2}{\ell(x)^5}.
\end{split}
\]
Indeed for the smaller term use \(\ell(a)\le\ell(x)-\ln2\) and convexity of \(t^{-4}\), and for the other use \(\ell(x)\). While a ball measured on S has at most \(x/2\) sites, it gains a proportion \(\Omega(\ell(x)^{-5})\) in two steps. If the unreached \(B'\) is smaller than half the current ball, the gain is already at least half the ball. Grow two balls until each exceeds half of S. This proves the asserted diameter. Every remaining nonisolated point of Y has an edge into S since we retained only records meeting S.

Use (1) with any starting point of R in S. It gives
\[
             L_R=O(\ell(x)^{6/K}).
\]
Choose for instance \(K>24(j+1)+H+2\), so summing the point multiplicity over all scales in this family costs \(O(\ell(x)^{1/4})\) per point. **Only now** discard the records meeting both S and its complement. Each hits Y, and their total number is
\[
           O\big((100+x/\ell(x)^4)\ell(x)^{1/4}\big).          \tag{2}
\]
The remaining two subproblems on S and its complement share no vertex. Repeat the peeling and splitting independently.

Distribute (2) equally on the x smaller-side points. For any point, sizes on its successive charged sides at least halve. Thus the payment per point sums to a constant, by summing \(\ell(x)^{1/4}/x+\ell(x)^{-15/4}\) over dyadic size classes. The peeled points are paid once. This proves the total bill. In particular it avoids an assumption that labels of a small piece have small degree in its parent.

A nonsplit surviving part satisfies the stated expansion. Removing one triangle still leaves the diameter \(O(\ell(n)^5)\) by ordinary ball growth. Apply (1) again to the entire part, proving the remaining assertions with \(\gamma=1/4\).

For the physical use of these disjoint parts see [turns through a dense family of tripods](tripod_expander.md). There is no claim of a comparable partition for an arbitrary list of unpriced triples without the short-witness exclusion.
