# Keep every rung at the chosen scale

2 January 2027 UTC. We can take all N rungs of each parent in [the marked approach proof](ladder_promotion.md). The two inward orders need not agree. A large discrepancy between ranks pays for itself on the two unused portions of the rails. The retained multiplicity then improves the count of paths crossing each tested level.

## 1. Statement and scales

Use the statement and choice of A in [that proof §1](ladder_promotion.md#1-consequence-on-one-cycle), improving the range to
\[
                           a,b>0,\qquad 3a+3b<1/2.               \tag{1}
\]
Equivalently, with \(R=1/2-a\), every disjoint family of paths between the selected terminals contains fewer than \(p^{1-b}\) paths of order at least \(p^R\) at every fixed \(R>1/3+b,\ R<1/2\), for sufficiently large terminal count. No arithmetic assumptions enter this statement.

Take the [common band](expander_ladder_ranges.md#2-common-length-and-multiplicity) with \(\kappa=R-b>1/3,\ s=p^{\sigma+o(1)}\) at \(0\le\sigma\le b\), \(r=p^{R-\sigma+o(1)}\). Use m disjoint parents with \(N\) selected rungs apiece at price at least r, trimming within the common dyadic band and keeping track of their original paths. They obey
\[
      mN=p^{1-b+\sigma+o(1)},\qquad
      m\ge p^{\kappa-o(1)},\qquad
      L=C'p/m,\qquad
      Nr/L=p^{\kappa+o(1)} .
\]
Here L bounds the score of every parent. Use P for the original maximizing path. Distinct rungs have disjoint tips and interiors, with interiors entirely off P. These are the same selected data as before taking any decreasing list in the parent. Put
\[
                B_0=L/r\ge 1,\qquad
                 B_0\le p^{1-\kappa-R+\sigma+o(1)}
                            \le p^{1-2\kappa+o(1)}.              \tag{2}
\]
In particular \(N\ge p^{\kappa-o(1)}\), \(B_0 p^{o(1)}=o(N)\) and \(N/B_0^2\) grows by a fixed power since \(3\kappa>1\). The following estimates use \(F=p^{o(1)}\ge1\) for the loss factor of [the two-order traversal](../../astra63/almost_linear_rungs.md#1-statement), taken uniformly for all the sublists, increasing it by an absolute factor for lists of size at most two.

## 2. Two inward ranks

Within a parent, list the contacts on each side in **inward** order, denoting them \(x_1,\ldots,x_N\) and \(y_1,\ldots,y_N\). Thus P visits the x list in forward order and the y list in reverse. The rungs go from \(x_i\) to \(y_{\pi(i)}\) for an arbitrary permutation. Call the closed parent subinterval from \(x_1\) to \(y_1\) together with the rungs the ladder. We have
\[
                           |i-\pi(i)|\le B_0 F+1.               \tag{3}
\]

In fact for \(j=\pi(i)>i\), walk inward to \(x_i\) and take that rung. Of the \(j-1\) earlier y contacts at least \(j-i\) have x partners strictly after i. Use the two-order traversal between \(y_j\) and \(y_1\), with these rungs and the x portion strictly after \(x_i\) as donor. The approach and traversal are disjoint off their joining tip. This is a single path between the outside ends of the parent at price at least \(r(j-i)/F\) when \(j-i\ge2\), hence through L by the score property. Reverse sides for \(i>j\). We have not asked the prescribed-end traversal to run between ends on different rails.

Give rank i to each tip with index i on either rail, and on that rail to the sites after it up to the next tip. Give the middle interval between the two innermost tips rank N. To an internal site of a rung give the x index of its rung. Put \(d=\lceil 10+ B_0 F\rceil\). A rung site can be approached along either side, with a change in the indexing by at most d. When the site is a tip use its own side so as not to reach the opposite tip.

## 3. Bounded rank change on a step

Write W for P and the rungs. Any step in the graph between two sites of the same ladder with no W site internally changes rank by at most \(100d\). Indeed suppose the two ranks are \(i<j\), \(j-i>100d\). Approach the shallower site along its side from outside and finish this approach on its own rung if needed. Take the step. From the deeper site reach its side at the corresponding tip if internal to a rung. At an intervening ordinary site start outward on that side. At a middle site choose a nearest inward end position of a side and leave the middle there. The first approach uses side coordinates only through \(i+d+1\). The deeper landing permits an outward start with index at least \(j-d-1\), reached without any smaller side index.

If the two sides are different, use the two-order traversal outward on the landing side, with donor on the other side strictly deeper than the first approach. Use rungs with x indices in \([i+4d,j-4d]\). Both their tips are strictly within the available portions by (3). Thus the path between the two outside ends can use at least \((j-i-9d)/F\) rungs from this interval. The same construction works when the two sides are equal with one change. On that side stop the outward traversal at the tip of the rung of x index \(i+4d\), crossing that rung and leaving on the opposite side to its outside end. For the two-order traversal before this crossing use x indices in \([i+8d,j-4d]\) and, on the donor side, **only** the portion strictly deeper than the designated crossing tip. We still have at least \((j-i-13d)/F\) whole rungs on one path.

To check the joins, the initial approach on a rung touches only its approach-side tip. The departure from an internal rung site touches only its chosen departure-side tip. Their rungs are outside both chosen index ranges. The portion on the donor rail misses the initial approach and in the second construction misses the final exit also. Any step endpoints on the same side are separated in the required order by the rank gap. The step itself meets W only at the two indicated sites. Thus extension along the unused outer portions to the parent ends is simple. In either case \(L\ge r(j-i-13d)/F\), impossible. This establishes the estimate without a global order on the rungs.

## 4. Arbitrary order also works for the open approaches

In each ladder replace the interval from \(x_1\) to \(y_1\) by its first x rung, then the y segment from \(y_{\pi(1)}\) to \(y_1\). This defines a common simple \(P'\). The retained y segment reaches depth at most \(1+d\). To a site at rank at least \(N/4\) there is a route from \(P'\) missing \(P'\) otherwise and using at least \(N/(20F)\) whole rungs. Indeed approach on its own side, beginning at \(x_1\) or \(y_{\pi(1)}\), using the two-order traversal with rungs of x indices between \(N/16\) and \(N/8\) and donor on the opposite side strictly inside \(P'\)'s replaced region and off \(P'\). The rank check (3) and \(d=o(N)\) give both available rails. Finish on the site's own rung when needed. This route has no other P visits outside its source ladder.

Use the deep-tip selection with
\[
                          t=\lfloor N/(5s)\rfloor
\]
tips in the last quarter of the x order per ladder, with disjoint original paths assigned by Hall as before. Among the \(\Omega(mt)\) disjoint Menger routes between two halves, read the first W step to outside the starting ladder. Keep one such departure per source with a departure rank at least \(N/4\), when possible.

Color the ladders and append the open approaches exactly as in [the promotion construction](ladder_promotion.md#2-closing-the-disjoint-approaches), including the separate list of arrivals already on \(P'\). For the remaining destinations we give the pairing detail for the two unrelated orders. In a destination ladder take the larger of the following two arrival groups.

* Sites on the original interval off \(P'\) are on a single remaining open subinterval. Pair consecutive ones there.
* Sites strictly inside rungs other than the first x rung can be paired on a comb. On each such rung pair consecutive arrivals starting farthest from its x tip. If its count is odd the nearest arrival remains and the part from it to the x tip is free. Pair these residual arrivals in increasing x order using their free portions and the intervening x-rail segments. These segments are disjoint from \(P'\) and from all previously paired portions.

In each case at most one arrival is left over. With a sole arrival in the chosen group simply take a shortest path in the ladder from it to \(P'\), stopping on first hit. Other destinations are disjoint and use no site of this ladder. This gives disjoint \(P'\)-ears on a constant fraction of the departure count, including the alternative of already arriving on \(P'\).

Each ear includes at least \(N/(20F)\) selected whole rungs. This exceeds \(10^{20}\cdot10(C+2)s\) at large p since \(\kappa>\sigma\). Apply [cycle promotion](cycle_promotion.md) after pairing their tips on \(P'\). The number of departing source ladders under consideration is
\[
                     \ll pF/(Nr)=m p^{-\kappa+o(1)}=o(m).       \tag{4}
\]
The representative on each whole rung is its x tip. Even though the two-order traversals can use some rungs in either direction, the multiplicity on one original path is at most s.

## 5. The level bill uses all N

By (4) some source has \(\Omega(t)\) disjoint prefixes reaching shallow rank. In that ladder take \(\Omega(N/d)\) half-integer levels in \([N/3,2N/3]\) at spacing at least \(300d\). For each prefix use its first downward step crossing each level. The steps have disjoint ends and open parts since all their ends lie within \(100d\) of their level and the prefixes are disjoint. On the two original sides together with the middle there are \(O(L)\) sites. This is negligible, now because
\[
          \frac{Nt}{dL}\ \gtrsim\
             \frac{Nr}{L}\,\frac{N}{s L}\,p^{-o(1)}
                       =p^{\kappa-b-o(1)}\longrightarrow\infty .
\]
Thus on \(\Omega(N/d)\) levels some such step joins two different rung interiors. The two sides give legitimate replacement options, joining their two tips on that side via this step and the corresponding rung portions, as in [the two-price comparison](expander_ladder_ranges.md#7-a-simultaneous-single-side-replacement). The weights sum to at least \(2r\), even when the order of the two tips reverses. At least one side works at weight r on half these levels. On **both** rails the two tips on each tested level lie within \(101d\) of that level in their own inward order. All chosen substitutions therefore have disjoint spans, each with unchanged continuation on its side. Their interiors are disjoint from one another and from the remainder of the interval. The resulting through path has weight at least a constant times \(Nr/d\), contradicting the score cap L because \(N/B_0^2\) grows by a fixed power in (2). This proves (1).

## 6. Width and lower comparison

Use the [degree and diameter hypotheses](expander_puncture_width.md#1-result), including the regime of short remaining distances. Then
\[
                 \boxed{1+\operatorname{tw}(X)
                            \le (1+\Delta(X))^{5/3} n^{o(1)} .}
\]
Use the proof of [the previous renewal](ladder_promotion.md#4-return-to-the-physical-width-test) at \(1/2<\delta<3/5\) and \(\lambda_0>\delta\) close enough that \(\delta+\lambda_0<6/5\), \(4\delta+\lambda_0<3\). In a step with \(\rho=\delta+\lambda_i>1\), take b strictly above \(1-1/\rho\) and below \(1/6\), and a just below \(1/6-b\). Then \(\rho(1/2-a)\) can approach \(4\rho/3-1\) from above. Set
\[
               \lambda_{i+1}=4(\delta+\lambda_i)/3-1+\zeta
\]
for fixed positive \(\zeta\) with \(4\delta+\lambda_0+3\zeta<3\). The drop at each step is at least \((3-4\delta-\lambda_0)/3-\zeta>0\). Hence the same final short matching contradiction applies.

At [the lower comparison](timed_square.md#2-the-opposing-lower-extraction) the coefficient 2 can therefore be replaced by \(5/3\) in this regime. In particular at \(d_X=\limsup\ln(1+\Delta(X))/\ln n\), the sufficient nested inequality becomes \((5/3)d_X<\sigma_0\mu(1-\mu)\) with scale cutoff \(n^{\sigma_0}\), and the upper root becomes \((1+\sqrt{1-20d_X/(3\sigma_0)})/2\). At the entire host use \(\sigma_0=1\). These implications still require the separate absence of a polynomial-length connected puncture. They give no absolute vertex bound.

[Finite checks](ladder_all_ranks_check.py) and [receipt](ladder_all_ranks_check.txt) test the two orders and rank margins.
