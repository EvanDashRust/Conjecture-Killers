# A near-linear width calculation with small logical cycles

2 January 2027 UTC. Here is a shorter alternative to [the full two-link estimate](shared_body_width.md) when [the minimum two-path clock](shared_two_track_clock.md) is available. We use the additional choices at a **branching** step. Consequently a gap between successive intervals that fails to close multiplies the amount of earlier variation by a factor bounded away from one on a subpower scale. This proof does not use the weighted three-path slab argument, or the circuit maximum estimate depending on ordinary detour margins.

## 1. Statement and hypotheses

Take an ordinary body of order at most n and strictly below the numerical one-defect cutoff N, in the [physical convention](../../astra63/general_pole_geometry.md#physical-bodies-and-decomposition). Assume over its whole ordinary derivation:

1. Every rigid opening has logical circumference \(n^{o(1)}\) after including its formal marker.
2. At each whole nonbare slot and each proper child including at parallel decisions there is a true unit pair at cost through \(n^{o(1)}\). Any relevant minimum price fits the same bound. The root needs just the ordinary unit step with no cost bound.
3. Use the ordinary nonplain advance and opposing branch calculations and [the mixed count](../../astra63/mixed_aligned.md#counting-lemma), as in [the width argument](shared_body_width.md#1-statement).

Then for the **entire** terminal price list, with maximum m and longest interval width w, we have
\[
                         \boxed{m\le w n^{o(1)}} .               \tag{1}
\]
No degree bound is imposed here. All subpower hypotheses concern the common original n. In particular when the clock supplies the first hypothesis, even at subpower degree, the argument is a direct width calculation at any scale where the other hypotheses hold. We do not assert that any particular constant multiple of the minimum price belongs to such an interval.

## 2. Weighting the earlier variation

Suppose \(m/w\ge n^\eta\) at a fixed \(\eta>0\). Work initially at \(M=m,\ W=w\), and at any subsequent chosen body maintain \(M/W\ge (m/w)n^{-o(1)}\). Take the [maximizing width tree](shared_body_width.md#2-the-width-tree-and-low-cost-advances) with its chains c and top widths \(W_c\), so
\[
                        \sum_c W_c\le W(1+\log_2 W).
\]
Call an outgoing step on a chain plain when the node is parallel and its visited branch has only the continuing child. All other steps are nonplain.

At each nonplain step t with \(l_t\) visited children including the continuing one, put \(q_t=\max(1,l_t-1)\). There is a cost \(b_t\) of continuing and at least \(q_t\) independent changes of size one or two, with
\[
                            1\le b_t\le R q_t
\]
for one common \(R=n^{o(1)}\), taken at least ten. In fact on a branching step keep the visited route and take a cheap consecutive pair at **every** other child. The number of joins is bounded by the logical circumference plus \(l_t\) up to an absolute additive constant. At a nonplain unary step use the two advances of [the local nonplain test](../../astra63/general_pole_geometry.md#nonplain-steps-and-the-possible-third-edge), with the cost verification in [the width proof §2](shared_body_width.md#2-the-width-tree-and-low-cost-advances). Increase R to cover all bounds, including the cheap unit pair at any nonunit opposing branch.

Each change augments at least one step of interval width above that available at the continuing child, since its interval has width at least one. Thus the sum of \(q_t\) over the selected chain is at most \(W_c\) by telescoping. The **actual** maximizing cost on the corresponding nodes, outside their visited children, is at most \(R q_t\) also after increasing R. At leaves it is at most R and the number of leaves is at most W. The entire maximizing cost outside the plain steps is therefore \(W n^{o(1)}=o(M)\).

## 3. Count the uncovered gaps

At a plain step i let \(t_i\) be the sum of \(q_t\) at earlier nonplain steps on the chain, and \(B_i\) the sum of their \(b_t\) plus twice the number of intervening and earlier plain steps. If the opposite branch is nonunit the pole list at the chain top contains
\[
                   [B_i+c_i,\,B_i+c_i+t_i+1]_{\mathbb Z},
                                  \qquad 1\le c_i\le R .
\]
This is the binary sum of the earlier choices with the opposite branch's unit pair, as in [the overlapping interval calculation](shared_body_width.md#4-intervals-supplied-by-successive-plain-alternatives).

Consider consecutive such nonunit-opposite plain steps i,j among those with \(t_i\ge4R+20\). As before the intervals overlap when \(B_j-B_i\le t_i/2\). Otherwise, using the fact that no two consecutive plain steps can both have a unit opposite, we have
\[
        t_i/2 < B_j-B_i
                       \le 4+(R+2)(t_j-t_i).
\]
Indeed the number of intervening nonplain steps is at most \(t_j-t_i\), and the intervening unit-opposite positions number at most one more. Thus every failure gives
\[
                       t_j\ge t_i(1+1/(4(R+2))).
\]
Since \(t_j\le W_c\), there are \(O(R\ln(2n))\) failures per chain. Every overlapping run costs \(O(W_c)\) positions by the interval count. Including the intervening unit opposites therefore costs at most \(W n^{o(1)}\) in all these late plain steps, summing over the chains.

## 4. Closure

At least \(M/3\) early plain steps remain. At each chain they lie in at most \(4R+21\) runs. Apply [the early-run comparison](shared_body_width.md#5-an-early-run-moves-the-comparison-inside-a-much-smaller-body) exactly with these widths. In particular some run of length l has
\[
                  l/W_c\ge (M/W)n^{-o(1)}\ge n^{\eta-o(1)}.
\]
At least \(l/20\) different opposite branches have actual maxima at least \(l/128\) by the mixed count at a power between \(l/128\) and \(l/64\). Select a smallest by open order. Its child widths sum to at most \(W_c\) and their maxima sum to at least \(l/256\), since their count is at most \(W_c\) and joins charge at most one beyond this count. A true child therefore has ratio of maximum to width at least \(l/(256W_c)\). It satisfies the same running ratio and its order drops by at least a factor \(n^{\eta/2}\). The [linear count of arithmetic choices](../../astra63/linear_terminal_unbounded.md) is not needed for this selection.

At most \(\lceil3/\eta\rceil+2\) such repetitions suffice to exhaust the order. All hypotheses are uniform over these selected descendants and only finitely many subpower factors are composed. The contradiction proves (1).

This also gives an alternate dependency route in [the subpower circumference proof](shared_subpower_cycle.md#2-no-polynomial-terminal-maximum-in-an-ordinary-body). After the clock bounds every logical circumference in the derivation, use (1) inside the selected proper body of intermediate price. This is more than the square-root width required at [the opposite side](shared_subpower_cycle.md#1-a-body-and-its-true-opposite-side). Only [the bare wave and diameter inputs](shared_rigid_marks.md#2-setting-for-a-rigid-occurrence) from the marked-link calculation enter that version, together with the local two-cap test in the clock. In particular the choice of a large logical cycle through the continuing slot is unnecessary on this route.

[Checks](shared_hierarchy_check.py) and [receipt](shared_hierarchy_check.txt) test the independent sizes at branching steps and growth of the paid gap coordinate.
