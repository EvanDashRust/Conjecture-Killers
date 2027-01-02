# Growing a common interval through prices above the initial overlap scale

2 January 2027 UTC. We improve the [independent-region test](shared_anchor_regions.md). One initial interval of polynomial width suffices to cross the entire price ranges of all but **boundedly many** further independent regions. The further regions need no bound on the number or matching of their exterior incidences. The bounded exception count comes from superlinear growth of the available width whenever a price range needs to be truncated.

## 1. Finite sequential test

Take the disjoint chain or cycle of [the finite lifting rule](shared_anchor_regions.md#1-finite-lifting-and-overlap), with the same actual connectors in the sets \(B_j\), prices in \([b_j^-,b_j^+]\), variations \(v_j=b_j^+-b_j^-\) and totals \(B^\pm\). At each of a reserved collection of regions use an interval of prices between **fixed** actual labels. Write \(\Lambda_0\) for the sum of its lower prices and \(W_0\) for the sum of its widths. More generally an additional independent interval on a disjoint prescribed piece with fixed labels can contribute here. Single prices are allowed.

The remaining regions, called the variable regions, are processed in any order. At each i use a nonempty finite proper price menu \(A_i\) between its two indicated sets. For every price fix a realizing passage with its actual labels. Labels may depend on price. Write \(g_i\) for the largest difference between consecutive prices, zero at a singleton. Let
\[
        d_i=\min A_i,\qquad e_i=\max A_i,\qquad
           \Delta_i=v_{\text{preceding connector}}+
                      v_{\text{following connector}} .
\]
In the following recurrence h numbers the changes of variable region, and i is the index processed at step h. Require
\[
 \boxed{\quad
      g_i+\Delta_i\le W_{h-1}+1,\qquad
      W_h=W_{h-1}+\max(0,e_i-d_i-\Delta_i).
             \quad}                                             \tag{1}
\]

Then the attainable prices form an integer interval \([l,u]\) satisfying
\[
                l\le B^++\Lambda_0+\sum_i d_i,\qquad
                u\ge B^-+\Lambda_0+W_0+\sum_i e_i .              \tag{2}
\]

To prove this, after every step keep the assertion that for *any* fixed choices in the unprocessed regions, the total attainable prices form an interval of width at least \(W_h\). This holds initially since only the reserved intervals vary and their labels do not. At the next region i, fix its price p temporarily. The other choices give an interval \(I_p\) of width at least \(W_{h-1}\). At a consecutive price \(p'\) one can keep exactly the same other passages, changing only the two adjacent connector choices, by their stated dependence on just their own two incident labels. Thus the two interval minima differ by at most \(g_i+\Delta_i\) using the minimizers separately in the two directions. By (1) the integer intervals overlap or are consecutive. Their union over all p is an interval.

From the maximum realizing \(I_{d_i}\), changing only i to its largest price and the associated connectors raises the total by at least \(e_i-d_i-\Delta_i\). One can also keep \(I_{d_i}\) unchanged. This proves the claimed width inductively. The all-low and all-high choices give (2). Every realization uses the original disjoint physical regions and a single simple connector at each intervening set. In particular there is no requirement that choices from two different passages through one variable region coexist.

## 2. An opening either pays its entire maximum or raises the exponent

Use the ambient metric of [the cut power bound](shared_power_cut.md#2-proper-passages-with-chosen-endpoint-colors) at \(T=n^{o(1)}\), n the order of X. At each variable region \(U_i\) let all its true exterior labels be in the two adjacent connector sets, with at least one on each side, and assume all labels are in one component of \(X-U_i\). Require \(U_i\) connected and induced. Denote its maximum proper crossing price between the two sides by \(M_i\).

Let \(a,b>0\) be fixed. Assume
\[
              W_0\ge n^b,\qquad M_i\ge n^a,\qquad
                               v_j\le n^{o(1)}
\]
uniformly. No bound on the fixed part of the connector prices is used. Choose any fixed \(0<\lambda<1/4\). At step h use the target
\[
                     H_i=\min(M_i,W_{h-1}^{1+\lambda}),
\]
and as \(A_i\) take **all** crossing prices at most \(H_i\).

The first price satisfies \(d_i\le C^5T^3=n^{o(1)}\), by [the zero-to-first estimate](shared_power_cut.md#2-proper-passages-with-chosen-endpoint-colors). All targets are at least \(n^{\min(a,b)}\) by (1) inductively. The [single target estimate](shared_power_cut.md#4-the-graph-on-actual-labels) therefore gives
\[
 \begin{split}
     &H_i-2C H_i^{4/5} T^{3/5}\le e_i\le H_i,\\
     &g_i\le C H_i^{4/5}T^{3/5}
          \le W_{h-1}^{(1+\lambda)4/5}n^{o(1)}=o(W_{h-1}).
 \end{split}
\]
Thus the nonempty menu is available and (1) holds at each step. In particular \(W_h-W_{h-1}\ge(1-o(1))H_i\), uniformly in h. We have the interval (2) and
\[
                      \sum_i e_i\ge (1-o(1))\sum_i H_i .         \tag{3}
\]

Whenever \(H_i<M_i\), we obtain \(W_h\ge W_{h-1}^{1+\lambda/2}\) for sufficiently large n. The previous estimate is in price units and all retained widths are at most n by simplicity, even for cycles. Hence there are at most
\[
                  J=\min\{j\ge1:b(1+\lambda/2)^j>1\}
\]
such steps. The estimate is uniform over the whole ordering. In particular, for p variable regions on a dyadic-free cycle, (2) gives
\[
     2B^+-B^-+\Lambda_0+2\sum_i d_i
             > W_0+\sum_i e_i,\qquad
                          \sum_i d_i\le p\, n^{o(1)} .          \tag{4}
\]

One may dispense with truncation entirely for an order satisfying
\[
        M_i^{4/5} T^{3/5}
                  =o\left(W_0+\sum_{j\ {\rm before}\ i} M_j\right)
                                                                    \tag{5}
\]
uniformly. Indeed take \(A_i\) through \(M_i\) itself and use \(W_{h-1}\ge W_0+(1-o(1))\sum_{j\ {\rm before}\ i}M_j\) inductively. This is a sufficient condition, with no claim about the actual individual gaps if (5) fails.

## 3. Getting the first interval from only a subset of the regions

Consider q regions in total in the chain or cycle, all with the same crossing hypotheses as §2. Assume \(M_i\ge n^a\) at each. Use the polynomial-scale [activation on a selected cut](shared_anchor_cut.md#5-connected-choices-on-the-label-set) and its physical hypotheses. Require only that at least \(n^a\) indices be eligible, meaning that their matching numbers \(\nu_i\) of true crossing edges satisfy \(\nu_i=o(M_i)\) uniformly on this sublist. The other regions may have arbitrary matching numbers. Continue to require \(v_j\le n^{o(1)}\).

Set \(b=a/3\), take J from §2 with this b, and put
\[
        \Sigma_*=\text{sum of the }q-J\text{ smallest of the }M_i .
\]
For large n, \(q>J\). Then the physical interval satisfies
\[
           \boxed{\quad l\le B^++o(\Sigma_*),\qquad
                           u\ge B^-+(1-o(1))\Sigma_* .\quad}    \tag{6}
\]
In particular a cycle forces \(2B^+-B^-\ge(1-o(1))\Sigma_*\), and a terminal chain with \(B^+=o(\Sigma_*)\) has \(u/l\to\infty\) on the actual requested pair.

To prove (6), reserve \(r=\lfloor n^{a/2}\rfloor\) of the eligible regions of smallest maximum. The sum of their maxima is at most
\[
                        \frac{r}{n^a-r-J}\,\Sigma_*=o(\Sigma_*)
\]
by comparing to the other eligible indices left among the \(q-J\) smallest. Take one unit change in each reserved region through \(M_i\), possible by activation with the two sides as colors. Their individual endpoints are now fixed. Thus \(W_0=r\ge n^b\) eventually, and \(\Lambda_0=o(\Sigma_*)\). Process all the remaining regions by §2. At most J maxima need be truncated, so their total upper prices even after ignoring the truncated ones are at least \(\Sigma_*\) less the sum of the reserved maxima. The total of the variable minima is \(o(\Sigma_*)\), since \(\Sigma_*\ge(q-J)n^a\). This proves (6) by (2).

At comparable crossing maxima this tests their sum **without the earlier cap at a constant times q**. In fact one may use the full sum whenever the largest maximum is little-oh of that sum. With a single much larger region, the procedure still gives its actual contribution through the target of §2. A first interval of growing width in only one region, or an independent exterior interval, can instead supply the starting assumption in §2 directly. No assertion is made that many arms sharing one unavoidable internal vertex can provide the disjoint chain or cycle in this calculation.

[Finite checks](shared_power_regions_check.py) and [receipt](shared_power_regions_check.txt) test the recurrence under arbitrary local connector variations and the growth on lists with strongly unequal maxima.
