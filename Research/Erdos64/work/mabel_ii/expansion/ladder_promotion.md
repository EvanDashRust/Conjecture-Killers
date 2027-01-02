# Each deep departure can pay for a linear number of rungs

2 January 2027 UTC. Apply [cycle promotion](cycle_promotion.md) after a deep approach in [the common band selection](expander_ladder_ranges.md). The large starting count needed for promotion comes from **inside one approach**, not from needing a cycle with many different approaches.

## 1. Consequence on one cycle

Use the 2-connected K of circumference p, fixed-loss terminals and the actual terminal subset A on a simple cycle selected in [the original ladder comparison](width_ladder.md#1-result). The same A works for every fixed \(a,b>0\) with
\[
                         \boxed{3a+4b<1/2.}                    \tag{1}
\]
Every family of vertex-disjoint paths between members of A contains fewer than \(p^{1-b}\) paths of order at least \(p^{1/2-a}\), for sufficiently large terminal count. In particular the path exponent can approach \(1/3\) from above when the terminal count is \(p^{1-o(1)}\). This is a graph theorem at arbitrary degrees without price comparison assumptions.

Suppose otherwise. Project to the simple anchored T with maximum weights as in [the weighted selection](width_cycle.md#2-a-genuine-simple-skeleton). Each simple T cycle lifts with its entire weight, bounded by p. Use [the common band argument §§2–4](expander_ladder_ranges.md#2-common-length-and-multiplicity). Write
\[
       R=1/2-a,\quad \kappa=R-b,\quad 0\le\sigma\le b.
\]
The arguments up to this point require just \(\kappa>0\) and \(k/s\to\infty\) in the notation below. We list the data and their exponent checks.

* One maximizing score path P has score \(O(p)\), with A retained there. Each proposed long path supplying rungs contributes at most \(s=p^{\sigma+o(1)}\) disjoint ears, each of weight at least \(r=p^{R-\sigma+o(1)}\). Before the parent choices the count is \(p^{1-b+\sigma+o(1)}\). Distinct original paths are vertex-disjoint in T and meet A at distinct sites. The selected ears on a single path have disjoint tips as well as disjoint interiors.
* At one bisection depth and one parent occupancy range the m surviving parents have score through \(L\ll p/m\). Each has k reversed rungs in a ladder with its own disjoint interval. The count and score tests give
\[
        k=p^{\kappa+o(1)},\qquad m\ge p^{\kappa-o(1)},\qquad
                        L\le p^{1-\kappa+o(1)}.
\]
  Indeed for occupancy N at this depth \(mNr=p^{1+\kappa+o(1)}\), \(Nr\le p^{1+o(1)}\). The longest increasing subsequence costs at most \(1+L/r\), giving the reversed list with room up to constant factors.
* In each ladder take \(t=\lfloor k/(5s)\rfloor\) tips in its deepest quarter, on different original paths even across ladders by Hall's theorem. Here \(\kappa-\sigma>0\) by (1). Menger gives \(\Omega(mt)\) disjoint T paths between the lists of two disjoint halves of the ladders. Half lists can omit one ladder for parity.

As usual an open approach to a site of rank at least \(k/4\) runs inward by alternating whole rungs from the outside. It misses the outer rung except at one end and uses at least \(k/10\) whole original rungs. Indeed in [the construction](width_ladder.md#4-short-rank-changes-within-a-ladder) start from the destination, go to its side, then alternate outward from the preceding rank down through rank two. The price alone would not guarantee this number.

## 2. Closing the disjoint approaches

Let W be P with all selected rungs, and take \(P'\) by replacing the whole interval of each ladder by its outer rung. Read each of the Menger paths up to its first W visit outside its own ladder. Its last step is between successive W sites, with open part off W. Call a source ladder used if any such step departs at rank at least \(k/4\). Keep one step per used source.

For clarity color **all** ladders independently with two colors and retain steps starting at a first-color ladder and landing outside all ladders or at a second-color ladder. This includes steps ending on an outer rung of a destination. Some coloring keeps at least a quarter of the list. Append the open approach in its source ladder to the beginning of each retained step. This costs only that one source ladder and each new path begins at a distinct site of \(P'\). If it ends on \(P'\) we have a genuine ear. Count these on their own.

Otherwise use [the destination pairing](expander_ladder_ranges.md#5-pair-incoming-contacts-on-one-destination-ladder). At a destination ladder choose either its old interval without its outside tips or a zigzag from rank two through the last rank, missing the outer rung. Together these paths cover all the available arrival sites. On the better one pair consecutive arrivals by that path order, leaving at most one unpaired. For a sole selected arrival use an access to the first \(P'\) hit inside its destination. This supplies at least a fixed fraction as many ears as contacts. All joins lie in the destination ladder. Different sources do not meet any destination, all steps are disjoint off W, and the incoming contacts and new \(P'\) tips are different in the resulting ear list. We can keep the larger of this list and the previous one.

Let f be the resulting ear count. The ears are disjoint, including their \(P'\) tips, and each has a marked list of at least \(k/10\) whole rungs from its first contributing source. No rung is marked on two of them. On the \(2f\) tips in \(P'\) order join consecutive pairs \(1,2\), then \(3,4\), and so on. This is an actual pairing on a path. The union with the ears is a vertex-disjoint family of simple cycles: interiors are disjoint from \(P'\), the matching edges on the ordered tips expand on disjoint intervals, and each ear has an interior. **A cycle with only one ear already carries at least \(k/10\) marks.**

Assign each such marked rung one of its original tips. Their original supplying paths go to A and each accounts for at most s marks. Apply [the grouping test](cycle_promotion.md#1-statement) at \(B=10(C+2)s\), with C the original retention coefficient. Since \(k/s\to\infty\), the required starting size holds. One simple T cycle has weight at least \(fkr/160\). Thus the number of used source ladders is
\[
                 O(1+f)\ll 1+p/(kr)
                   \le p^{2a+b+\sigma+o(1)}=o(m).                \tag{2}
\]
Indeed \(3a+2b+\sigma<1/2\). This uses the newly assembled cycle exactly once. The connecting paths witnessing retention were never required to lift with it.

## 3. The remaining exponents

At most t Menger paths depart from each used source. Hence some source has \(\Omega(t)\) disjoint prefixes reaching rank below \(k/4\) before leaving. On these prefixes individual rank changes obey
\[
             10+L/r\le p^{2a+b+\sigma+o(1)}=o(k)
\]
up to rounding, by the same exponent as (2). Apply [the simultaneous two-track and one-side arguments](expander_ladder_ranges.md#6-paying-long-rank-changes-together). For the half-integer levels between \(k/3\) and \(2k/3\) the union of the intervals of the long jumps costs \(O(L/r)=o(k)\). On \(\Omega(k)\) separated levels one obtains \(\Omega(t)\) disjoint crossing steps with rank changes at most five, also disjoint in endpoints across levels. The one remaining price of original-interval sites is \(O(L)\). Here
\[
                       kt=p^{2\kappa-\sigma+o(1)}\gg L
\]
because \(3a+3b+\sigma<1/2\) by (1). Thus on \(\Omega(k)\) levels a step is available between two different rung interiors. Its two same-side substitutions have summed weight at least \(2r\). Taking a common side on at least half these levels gives one actual traversal of weight \(\gtrsim kr\gg L\) by (2)'s exponent comparison. This contradicts the score. In particular the restrictions in the earlier ladder estimates on the **number of deep departures** have not been reused here.

## 4. Return to the physical width test

Under the hypotheses of [the diameter renewal](expander_puncture_width.md#3-producing-and-renewing-the-small-diameter-support), including the small-deletion regime, we obtain
\[
                    \boxed{1+\operatorname{tw}(X)
                                  \le(1+\Delta(X))^{7/4} n^{o(1)}.}
\]
Indeed write w for the bag size, polynomial in n on any power violation, and suppose \(\Delta(X)\le w^\delta\) for fixed \(1/2<\delta<4/7\). By the expensive linkage test, produce a matching support of width \(w^{1-o(1)}\) and ambient diameter through \(w^{\lambda_0+o(1)}\), at fixed \(\lambda_0>\delta\) close enough that
\[
              \delta+\lambda_0<8/7,\qquad
                         5\delta+2\lambda_0<4 .
\]
With current \(\lambda_i\ge1/2\), set \(\rho=\delta+\lambda_i\). In a width block its circumference p is at most \(w^{\rho+o(1)}\) by the [degree and diameter test](expander_puncture_width.md#1-result). As there take fresh terminals and apply §1 with \(b>1-1/\rho\) just above the lower limit, and a just below \((1/2-4b)/3\). We have \(p^{1-b}=o(w^{1-o(1)})\) with a fixed power margin. Ignoring that many long paths from each answer preserves balanced demand. The short exponent therefore approaches
\[
                  \rho(1/3+4(1-1/\rho)/3)
                                 =5\rho/3-4/3 .
\]
Use \(\lambda_{i+1}=5\rho/3-4/3+\zeta\) with a fixed positive \(\zeta\) such that \(5\delta+2\lambda_0+3\zeta<4\). It decreases by a uniform positive amount until below one half. Rebuild a fresh support before each new step, using just a bounded number of such changes. The final [two-ended test](expander_double_renewal.md#4-return-and-consequences) gives degree \(w^{1-o(1)}\), impossible. As in the older proof a smaller postulated degree exponent can be increased into this open range.

The graph improvement (1) is separate from these further hypotheses. In particular the width inequality above does not establish polynomial width, or an unconditional bound on the order of X. [Tests](cycle_promotion_check.py) and [receipt](cycle_promotion_check.txt) include the transfer constants.
