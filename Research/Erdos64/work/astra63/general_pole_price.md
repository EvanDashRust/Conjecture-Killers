# Surplus and height without a degree bound

Use [the physical decomposition with bounded skeletons](general_pole_geometry.md). Fix B throughout. Write m for the maximum charged price, \(f=|X|-1\) and \(s=2f-m\). We prove the following.

* On any sequence of bodies from this class, or sums of their charged sets, \(m\to\infty\) implies \(s\to+\infty\).
* For the tree of any maximizing terminal route through a body of maximum M tending to infinity, the maximum number of steps on a descending chain is \(o(M)\).

Integer sums here can represent a series with the identification count subtracted. This translation only improves the surplus. The argument uses the [addition inequalities](series_density.md#series-addition), the standing multiplicative margin and [three reflections](atom_rail.md). It gives [a finite bound without a term for high vertices](general_pole_bound.md). It does not require a two-track linkage of even total on every layer.

## Approaching half density

The count
\[
                          f\ge m/[2(B+1)]                         \tag{1}
\]
follows by the maximizing tree calculation in [the cubic proof](atom_density.md#routes-and-layers). Indeed each unary step gains at least one by the nonplain step or the plain power, each leaf contributes at least one and at a branching vertex the counts f of the selected children add as a lower bound. There are fewer branching vertices than leaves and the total price is at most \(B+1\) times the node count by (3) of the physical decomposition. The estimate persists on sums.

Write \(F_\alpha=f-\alpha m\). Suppose \(F_\beta\) is uniformly bounded below on the bodies and their nonempty sums. Take
\[
                    \beta<\alpha\le 1/2,\qquad \alpha<2\beta .
\]
There are fixed \(c>0,C\ge1\) such that at a body P either
\[
      F_\alpha(P)\ge c\,m(P)-C,\qquad\text{or}\qquad
      F_\alpha(P)\ge F_\alpha(P_i)+c\Delta-C                      \tag{2}
\]
for a selected child \(P_i\) with \(\Delta=m(P)-m(P_i)\). The same comparison holds on sums, with a single summand in the second case. The endpoint \(\alpha=1/2\) **is included in (2)**.

Apply [the series comparison using Lev and Smeliansky](series_density.md#series-addition) to a binary sum with larger-diameter set Y and other set Z. After subtracting \(\alpha m\), the two lower bounds whose minimum is taken are at least
\[
     F_\alpha(Z)+\gamma m(Y)/2,\qquad
     F_\alpha(Y)+(2\beta-\alpha)m(Z)-C_0
\]
by the multiplicative margin (2) of the physical proof, with \(C_0\) fixed. At large \(m(Z)\) either bound pays a fixed positive multiple of the discarded maximum. At bounded \(m(Z)\) and large \(m(Y)\), use the full diameter gain on adding Z to Y, by (1) and the same addition proof. It pays \(\gamma m(Z)/2\). Descend a binary grouping until reaching a single term or a bounded total. Summing the discarded maxima proves (2) for sums. The unshifted comparisons apply before subtracting the identifications. At a body use the chosen route with all its selected children. Its external constant \(1+\ell-z\) is at most \(B+1\) and may be negative. Thus it costs at most \((c+\alpha)(B+1)\) in this comparison. An empty child list gives bounded maximum. This proves (2).

For \(\alpha<1/2\) the [negative descent](atom_density.md#there-cannot-be-a-long-descent-of-negative-values) now gives a uniform lower bound on \(F_\alpha\). Here are the changed hypotheses. Choose \(T>2(C+1)/c\). When \(\Delta>T\) the gain is at least one. At a plain step it is at least \(1-2\alpha>0\). At a nonplain step with \(\Delta\le T\) and incompatible nonbare h, the [extra diameter gain](atom_density.md#a-stronger-gain-at-small-increments) applies to the child's price set when its \(F_\alpha\) is sufficiently negative. The child then has many holes by (2) of the physical proof and many elements by (1). Formula (4) of the physical proof gives gain at least \((1/2-\alpha)\Delta>0\). These tests are uniform at fixed T.

If values tend to minus infinity, start at a body of such value, using (2) on sums first if needed. Descend by (2) until a fixed negative threshold is crossed. Use a threshold low enough to exclude the direct case and ensure the next value still licenses the extra diameter gain, since it increases by at most C on descent. The number n of steps diverges and the sum of advances is \(O(n)\) by (2). A positive fraction must be the remaining nonplain bounded-advance steps with bounded caps. This is impossible by [the clock proof](atom_density.md#there-cannot-be-a-long-descent-of-negative-values), with references at the lower step and the caps in [the general identity](general_pole_geometry.md#bounded-advance-positions-on-a-clock). The references have positive integer advances and the caps have \(a+b-u\) even, exactly as required for equal phase \(F_i+a_i\bmod2\). Thus \(F_\alpha\) is bounded below on bodies and hence on sums. Iterating from (1) proves this for every \(\alpha<1/2\). Consequently
\[
                    s\ge-o(M)\quad\text{uniformly when }m\le M,    \tag{3}
\]
as \(M\to\infty\). We can now use (2) with \(\alpha=1/2\), increasing C and adjusting c so that (2) holds with s in place of \(F_\alpha\).

## Sparse nonplain steps on any maximizing chain

In any chain in a maximizing tree with root maximum M, \(\sum\Delta\le M\). The following are uniform as \(M\to\infty\).
\[
 \begin{split}
    &\#\text{nonplain steps}=o(M),\\
    &\text{all but }o(M)\text{ plain rungs have maximum }o(M).
 \end{split}                                                       \tag{4}
\]
To verify this apply the argument of [the contrary chain](atom_clock.md#the-contrary-chain) **through its equation (2)**. We give the scope checks. If a relevant count were linear the chain length would be comparable to M. At bounded advances use the general cap identity. For an incompatible slot h its actual prices are \(1-z_h+\sum X_j\). They have maximum at most M by availability on a parent route. The sum of the charged maxima is at most \(2M\), since \(z_h\le k+1\) for k children and each charged maximum is at least two. Thus (3), including on sums, gives cardinality at least half the actual maximum minus \(o(M)\). Translation by a bounded approach cost preserves this estimate. Bounded cap cases use a fixed joining price. The reflection proof on the integral positions, splitting ties, bounds the number of cap maxima at least \(\epsilon M\) by \(o(M)\) for every fixed \(\epsilon>0\).

In particular this works for the whole menus of the plain rungs. For nonplain steps of bounded advance choose the lower options of the small differences. Except at \(o(M)\) positions the end caps can be taken of cost uniformly \(o(M)\), letting the tolerance tend slowly to zero. A linear number of these positions is impossible by the same dyadic subdivision with one phase, using the available intermediate steps and the \(o(M)\) cap error. The number of steps above a fixed T is at most \(M/T\). Let T grow. This proves (4). Neither the even-advance argument nor the zero-infimum calculation of the cubic proof has been used.

## What near equality would require in both parities

Consider bodies with maximum \(M\to\infty\) and \(s=o(M)\), allowing either sign. We show that their price sets X have **unboundedly many runs** in each of two tests. In the first test count maximal strings of consecutive integers in X. In the second count maximal strings in steps of two, in both residue classes combined. Under either convention the count tends to infinity.

Fix \(0<\epsilon<1/10\). Follow the comparisons (2) at s until reaching maximum at most \(\epsilon M\), stopping also if the direct case applies. At every plain step there is no loss of s, since f gains at least one for two units of maximum. At each nonplain step the loss in comparing the parent to the child is at most C. Even for this stopped chain (4) holds, so at every stage
\[
                  -o(M)\le s_{\rm current}
                     \le s_{\rm root}+C\,o(M)=o(M).
\]
Here the lower bound is (3). Thus the direct case cannot stop the chain at a maximum above \(\epsilon M\). Summing (2) over nonplain steps and using the stronger zero-loss comparison on plain steps gives
\[
                 c\sum_{\rm nonplain}\Delta
                        \le s_{\rm root}-s_{\rm last}+C\,o(M)
                        =o(M).
\]
The traversed clock from zero to at least \((1-\epsilon)M\) therefore advances by two at plain positions with only \(o(M)\) total cost at the others. Its total is at most M.

No two consecutive plain positions can have direct unit rungs, since they would close a physical square across their two leads. By (4), off \(o(M)\) positions every nonunit plain rung gives **both** an odd and an even price of size \(o(M)\). In particular every fixed subinterval of \((0,1-\epsilon)\), after multiplication by M, contains linearly many offsets \(M-m_i\) to such positions i, where \(m_i\) is the parent maximum. Indeed delete the nonplain advances of total \(o(M)\), the exceptional plain positions, and at most one extra position per run for the no-consecutive-units count.

For a rung price p at i, one attainable charged price at the root is
\[
                              M-m_i+1+p .
\]
Keep the maximizing route down to this parent, use the rung there, and change nothing outside that occurrence. This holds even if some of the intermediate interfaces use identifications. Consequently every fixed positive-length interval strictly inside \((0,1-\epsilon)\), rescaled by M, contains prices of **both** parities for all sufficiently large members. Use an interval strictly inside the test interval to allow the \(o(M)\) shift.

If the count of runs in either test were bounded, within the rescaled interval \([M/10,\,4M/5]\) all but \(o(M)\) integers would occur. Indeed in the step-two test every gap inside either parity has length \(o(M)\) by the preceding assertion, including the two end gaps. There are boundedly many gaps. A bounded number of ordinary runs implies the same bound up to a factor two for parity runs. But \(|X|=M/2+o(M)\), a contradiction. This proves the run assertion.

## Exact surplus

For every fixed integer a, consider bodies of sufficiently large maximum with \(s\le a\). The direct case in (2) is impossible. The selected child must have \(s_i\le s\). To see this and the tie case, assume a contrary sequence with \(s_i\ge s\). Then (2) bounds \(\Delta\), both maxima diverge and \(s_i\le a+C\). By (3) both surpluses are sublinear. If the step is nonplain, U contains a pair at difference \(h=1\) or 2. Two translates of the child's charged set increase its cardinality by exactly its number of runs of step h, counting the residue classes separately for \(h=2\). This follows by counting the last point of each run. The increase tends to infinity by the run assertion applied to the **child**, whereas \(s_i\ge s\) would imply \(2(f-f_i)\le\Delta=O(1)\). Thus only a plain step can tie and no larger child surplus is possible.

First use this implication at \(a=0\). Any sufficiently large body of nonpositive surplus descends with no increase in s to bounded maximum. Hence s is bounded below on all bodies, and on sums by (2). If s fails to tend to infinity, choose the least integer a attained at unbounded maxima on bodies. At all sufficiently large of these, the chosen step must be plain with equality of s. Indeed smaller surplus values have bounded maxima together, and (2) now bounds \(\Delta\) whenever \(s\le a\). Repeat until reaching bounded maximum. The number of such steps is unbounded because each costs exactly two.

This is precisely [the chain where each fork adds one price](series_density.md#a-chain-where-every-fork-adds-just-one-price). Read the chain from the bounded end. Each actual terminal set is the union of the preceding set shifted by two and the opposite branch prices, adding just one price, the power, by equality of s. Opposite nonunit prices have the form \(1-z+Y\) for Y a sum of child charges, so twice their cardinality minus the maximum is \(s(Y)+1+z\), uniformly bounded below. All cross-rung exclusions use the true two unit advances. The chain obstruction is a contradiction. Thus
\[
              m\to\infty\quad\Longrightarrow\quad s\to+\infty .    \tag{5}
\]
For nonempty sums this follows from (2) at s since the retained term either has diverging maximum or the discarded maximum diverges and all term surpluses are bounded below.

## Eliminating long chains even with parity changes

Use any chain of a maximizing tree with root maximum M. Keep all plain positions with their actual opposite rung prices. Take actual maximum advances also at the nonplain positions, so the clock positions \(F_i\) are distinct integers in \([0,M]\). For any two plain positions \(i<j\), formula (5) of the physical note excludes powers in
\[
                              A_i+A_j+F_j-F_i .
\]
Here \(A_i\) is the set of **actual** prices on the opposing branch. The positions need not have a common parity.

At each nonunit rung of diverging maximum r its surplus \(2|A_i|-r\) diverges by (5) above, since it equals \(s(Y)+1+z\) with Y as in the preceding paragraph. For such menus choose the **first** position u maximizing \(2|A_i\cap[1,u]|-u\) over \(0\le u\le r\). This may be used whenever the maximum is positive. Then u is an occupied price, at least the value of that maximum. The prices truncated at u fill **strictly more than half** in every integer suffix ending at u, by comparison with the earlier prefix. In particular u grows uniformly with r.

Apply the [one-scale and summed rail counts](rail_tail.md#how-many-at-one-scale) with \(K=1\), at the actual integer clock positions and to these truncated sets. Equations (1)–(5) there are arithmetic statements. We use them without halving the prices. The sums tested here cannot be one or two since the rungs are nonunit. Empty clock positions are allowed in this part of the count. For a fixed large dyadic S the number with \(u\ge S\) is
\[
                   O(\log^2(2M)+ M\log(2S)/S).
\]
At all remaining plain positions the maximum price is bounded in terms of S and B, allowing unit rungs. Within each consecutive plain run the clock advances by exactly two. Apply [the aligned estimate](mixed_aligned.md#counting-lemma) there with the bounded power prices, counting the removed positions as holes. Summed over the runs this costs at most fourteen times the removed count plus a constant depending on S,B per run. There are only \(o(M)\) runs by (4). Divide by M, pass to the limit and increase S. There can be only \(o(M)\) plain positions. Together with (4) this proves the asserted height bound.

All parity changes across the nonplain positions have been left at their physical prices. In particular no change from an odd through price to an even one is required.
