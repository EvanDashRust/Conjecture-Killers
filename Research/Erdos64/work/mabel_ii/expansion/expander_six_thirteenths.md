# Retaining the contribution of expensive classes

1 January 2027 UTC. This strengthens [the two-price calculation](expander_two_prices.md) in the final passage selection only. Even in a 2-connected class where an arbitrary path may be quadratically longer than its circumference, one can require a passage of linear cost carrying at least half the charge of the best circuit.

## 1. A finite prescribed passage

Let C be a finite simple 2-connected graph of positive weights with weighted circumference c. Let a second, nonnegative edge function measure a charge. For any two distinct sites x,y and any simple cycle D there is a simple x,y path of price at most \(4c\) using at least half the charge of D.

Take two vertex-disjoint paths P,Q from x,y respectively to distinct sites s,t of D, including trivial paths when possible, with open parts off D and of minimum total price. Such paths exist by 2-connectivity and Menger. For P nontrivial let W be the component of \(C-V(P)\) containing Q and \(D-s\); it exists since Q reaches D at t. The contacts of W on P include s and have coordinate span at most c, by closing at the extremes through W. Compare P with an unrestricted shortest path from x to D, of cost at most c by 2-connectivity. Between consecutive P visits a portion avoiding W can be substituted into P, and so pays at least its displacement. All other portions are covered by the one interval of W contacts. This includes a final portion from a last P visit to a different point on D, since such a portion goes to W and the P end s is also a W contact. Equivalently insert s at the end of the comparison's coordinate sequence. By the union of the resulting intervals, \(|P|\le c+\operatorname{dist}(x,D)\). In fact the distance is at most \(c/2\) by using the shorter arc on a cycle through x and a specified D vertex. Thus \(|P|,|Q|\le3c/2\). Trivial paths satisfy the same estimate. Adjoin the arc of D with the larger charge to these two paths. The result is simple and has price at most \(4c\), as claimed.

## 2. The new range

Use the notation, comparison order and finite inputs of [the two-price proof](expander_two_prices.md). Take
\[
        1/6<\rho<\theta<\gamma<1/5,\qquad
                      2\rho\le y\le(1-\rho)/2,\quad x=y-\rho .
\]
We use only
\[
      0<\lambda<\mu<\nu<\rho,\qquad \lambda+\mu>1-2y ,
\]
available by \(2\rho>1-4\rho\). The previous additional restriction \(2\lambda+\nu<2\rho\) will not be used. Keep \(\ell=\lceil t^\lambda\rceil,\ s=\lceil t^\nu\rceil\). All the arguments in [§§1–5 of that proof](expander_two_prices.md#1-parameters-and-new-request) are unchanged. For the greedy disjoint paths the count \(t^{\theta+\sigma}(B+\ell+1)=o(k)\) is still sufficient. In the following calculation a blue class consists of edges of the new skeleton carrying their fixed old projections, of auxiliary price \(w+A r\), where w is actual original light cost and r the number of good heavy occurrences. The auxiliary circumference is \(O(A\ell)\), and every blue cycle has \(2w<A(1+r)\).

For a visited nontrivial class C let \(M_C\) be the maximum number r on one of its simple cycles. Then \(M_C<\ell\) by the arming exclusion in §5 there. Its actual auxiliary circumference and diameter are \(O(A(1+M_C))\). Thus every visit on the **original** cycle before any rerouting has at most \(O(A^2(1+M_C)^2)\) logical edges by the displacement comparison. For a singleton class take \(M_C\) equal to the edge's r and its single passage unchanged. A singleton edge itself contributes one step and \(M_C<\ell\).

## 3. Weighted counting before and after rerouting

Choose the incidence groups and preliminary cut of [the second-skeleton argument](expander_two_prices.md#6-a-cycle-in-the-second-skeleton). There is again a simple cycle of length \(\Omega(k)\) on that skeleton. A light group alone has circumference \(O(A\ell)=o(k)\), so there is at least one red step. Let j be the number of red steps, possibly small at this stage. Every run of blue edges stays in one group and projects to a path in its incidence tree. This gives \(O(js)\) class visits. As before only \(O(j)\) visits in all touch an exceptional class, paying also all counted forbidden occurrences in the [tree calculation](expander_two_prices.md#charging-the-repeated-visits).

On an ordinary visited nonsingleton class use §1 with charge r, cycle maximizing \(M_C\), and endpoints those of the unique visit. This retains at least \(M_C/2\) good steps on its actual projection. Its new auxiliary price is \(O(A(1+M_C))\), hence \(O(A(1+r))\) for its retained count r. The same bound holds for a singleton class. The class is ordinary precisely where the entire prescription sees no other occupied contact inside it. At exceptional classes keep the former minimum linkage rule, paying \(O(A\ell j)\) for their combined new light cost. Therefore if \(r_*\) counts **all** good steps used on blue visits after reoptimization, the total light cost still satisfies
\[
                         O(A j s+A\ell j+A r_*)=o(B(j+r_*)).
\]

The longer original cycle, however, cannot have lost too much of its length without transferring many good steps to the new one. The exceptional visits on it account for at most \(O(j A^2\ell^2)\) old logical edges. The ordinary visits account for
\[
     O\left(A^2\sum_{\text{ordinary visits}}(1+M_C)^2\right)
                    =O(A^2 j s+A^2\ell r_*),
\]
since \((1+M_C)^2\le 1+3\ell M_C\) and their sum of \(M_C\)'s is at most \(2r_*\). This counts only visits to the selected class subgraphs. It does not assume that arbitrary maximum-charge cycles can be used together. Adding the original j red steps gives
\[
   \boxed{\displaystyle j+r_*\gtrsim
         k/(A^2\max(s,\ell^2)) .}                               \tag{1}
\]
Thus this sum tends to infinity since
\[
                2x+\max(\nu,2\lambda)<2x+2\rho=2y<1.
\]
The new heavy-chain test of [§7 there](expander_two_prices.md#7-returning-to-real-links) now uses \(2x+\max(\nu,2\lambda)\) in place of \(2x+2\lambda+\nu\) in the bin exponent inequality. The preceding bound is exactly what it requires. A cheapest one of the \(j+r_*\) actual heavy through prices can be omitted. The old and new private link incidences and the genuine label comparisons are unchanged.

## 4. Expansion

Together with the other ranges of [the weighted activation ladder](expander_two_prices.md#8-a-variable-signed-cost-still-pays-for-one-geometric-step), this permits every fixed \(\gamma>1/6\) sufficiently close to \(1/6\). In the lower range \(y<2\rho\) the earlier inequalities \(3x<1+\gamma,\ 3x<2y,\ 4x<1+y\) still hold. All the physical step counts and pruning budgets use only \(k\gtrsim t^{1+\gamma}\), \(\theta<\gamma\). Consequently, under these written finite-test inputs, for every fixed \(0<a<6/13\), every simple dyadic-free graph X of order \(2\le u\le2N\) and d sites below degree three has
\[
                            \alpha(X)\le C_a(d/u+u^{-a}).
\]
Here \(6/13=1/(2+1/6)\). The scope and full-star conclusions are as in [the five-elevenths proof](expander_five_elevenths.md#1-result-and-qualifications). The larger exponent additionally depends on the two-skeleton and weighted-activation arguments. These do not supply a numerical coefficient or an absolute upper order at the minimum.

## 5. Finite controls

Run `python -B expander_two_prices_checks.py` with NetworkX. [The script](expander_two_prices_checks.py) enumerates pair-to-cycle approaches and verifies the resulting simple passage on 1,169 prescriptions. It checks 4,879 exact rational parameter choices, 100 tree families with 451 repeated centers, and 72 grouped signed-offset runs. [Receipt](expander_two_prices_checks.txt). These tests concern the separate finite interfaces and do not amount to an end-to-end verification of the pruned graph argument or of the earlier local arming estimates.
