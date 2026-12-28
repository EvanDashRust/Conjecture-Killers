# Where the price of an assembly must concentrate

Use [the four-port payment](paid_double_turns.md#averaging-actual-double-visits) with the same physical and quotient assumptions, and let the physical graph have order at most the [one-defect minimum](terminal_comparison.md). Thus the connected loopless quotient is 3-edge-connected, each edge costs one, and we allow the indicated three-port sites and cubic singleton sites. All costs below refer to actual simple paths or to the **sum** of two vertex-disjoint paths at a double visit.

At each three- or four-port site v write \(S_v\) for the sum of the margins \(B_{ij}-2d_{ij}-1\) over the three or six single turns there. Here \(B_{ij},d_{ij}\) are genuine longest and shortest prices. Write \(H_v\) for the largest single-turn width \(B_{ij}-d_{ij}\), using zero at a cubic singleton. Put
\[
 J=\sum_{v\text{ four-port}}\frac{\max(1,S_v/64)}8+
   \sum_{v\text{ three-port}}\frac{S_v}{4}
              -\frac{3n_1}4 ,
\]
with \(n_1\) the number of cubic singletons. The three-port terms can have either sign.

**Conclusion.** There is an absolute constant K under the [single-spectrum inputs](path_incidence_spectrum.md) such that there is a collection of pairwise vertex-disjoint simple quotient cycles, each with one chosen site \(v\) on it, satisfying
\[
                        J\le K\sum_{\rm chosen\ v} H_v .          \tag{1}
\]
Allow a parallel pair as a cycle. One can require a nontrivial site at each chosen position. If \(J\le0\), the empty collection works. The direct finite bound below can be used with the actual single-turn cardinalities instead of K. There is no hypothesis that all double-turn menus are dense or even that each has both parities.

## One connected even support

On a connected support with every degree two or four, let G be the following sum. For each single visit use its actual margin, equal to \(-1\) for a singleton. At each double visit use
\[
                    -S_v+\max(1,S_v/64).
\]
This is negative since every four-port site has \(S_v\ge6\). If G is positive there is at least one nonsingleton single visit. Let W be the sum of the single-visit widths, H their maximum, and F the sum of their numbers of distinct prices less one **per visit**, disregarding singletons. We will show the finite test
\[
                        G\le 48 \max(H,1216)\,W/F.             \tag{2}
\]

Install cheap double matchings on this support as in [the circuit argument](paid_double_turns.md#averaging-actual-double-visits), obtaining one circuit. At each double visit let a be its minimum simultaneous price on the installed matching.

* If \(S_v\ge64\), **fix** this minimum. Its margin, including two units of exterior charge, is \(-a-2\). The [proportional calculation](paid_double_turns.md#proportional-payment) gives \(S_v-a\ge S_v/16\). Hence \(S_v-a-2\ge S_v/64\).
* If \(S_v<64\), keep the whole matching menu. Its maximum is at least \(a+1\) by [the feasible-step theorem](every_feasible_steps.md). Thus its margin is at least \(-S_v+1\). Its maximum is at most the sum of the two individual longest prices, hence at most \(19 S_v\le1216\) by [the four-shore margin](four_shore_margin.md) since \(B_{ij}+1\le19(B_{ij}-2d_{ij}-1)\).

The chosen circuit has independent price sums and actual extrema L,U with \(U-2L\ge G\). Every nonsingleton single menu has difference gcd one. Indeed there is a step one or two by [the fixed-pair result](fixed_two_spare_step.md), and both parities by [the physical argument](extremal_parity_payment.md), using the [deficit comparison](deficit_fourpole.md). A positive term at such a visit is at most its width, so \(G\le W\).

Put \(D=\max(H,1216)\). For \(F<48D\) equation (2) already follows from \(G\le W\). Otherwise [the uneven sumset proof](uneven_sumsets.md#an-uneven-sumset-test) supplies the entire single sum interval apart from loss at most \(t=\lceil12DW/F\rceil\) per end. It has width at least \(W/2-2\ge D\) since \(W\ge F\ge48D\). Every remaining variable double menu has width at most D, so its extreme choices alone extend that interval by the whole width. Therefore every integer from \(L+t\) to \(U-t\) is a physical simple cycle length. If \(G\ge3t\), the right end is at least twice the left, giving a dyadic. Thus
\[
                    G<3t\le 36DW/F+3\le48DW/F ,
\]
which proves (2). In particular no second assumed size bound is needed for double visits.

## Paying for many supports at once

At the single visits the ratio \(W/F\) is bounded by an absolute constant. Indeed in each constituent shore use [the path-degree theorem](path_incidence_spectrum.md) with degree bound three on the path, at most four low sites total and maximum path length \(B_{ij}\). The menu has at least two prices. Thus its width is at most a constant times its excess cardinality, also at small widths. Sum these bounds. Since \(H\ge1\), (2) gives \(G\le K H\).

Take a uniform even edge set in the quotient. Each local even pattern occurs with its uniform probability by [the extension argument](paid_double_turns.md#averaging-actual-double-visits). Consequently the expected sum of G over the nonempty support components is exactly J. Take a sample giving at least J and drop all nonpositive components. In each positive component choose a site realizing H for its actual single turn. Its \(H_v\) is at least H. There is a simple quotient cycle through that site within this component, since the edges of a connected even graph all lie on cycles. Different components have disjoint vertices. This proves (1).

For an assembly of four-port pieces alone, \(S_v\ge H_v/19\). Thus the chosen sites carry at least a fraction \(1/(9728K)\) of the **total** H weight. If the quotient has girth g and order n, at most \(n/g\) sites can be chosen. In particular, growing girth is impossible when the \(H_v\) divided by their mean are uniformly integrable at a uniform quotient vertex. For an individual simple quotient cycle the same proof of (2) gives another necessary inequality. With \(w_v\) now the width of the actual turn at v,
\[
                  \sum_{v\in C} w_v\ \le\ 19 K\max_{v\in C} w_v .
\]
This last assertion uses only single turns. Both conclusions still permit concentration on exceptional large turns. Their proofs do not ensure a covering by eligible pieces in an unrestricted minimum.
