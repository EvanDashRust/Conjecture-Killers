# Fixed consecutive runs at polynomially small cost

31 December 2026 UTC. A quantitative version of [cheap consecutive prices](cheap_consecutive_prices.md) conditional on a power saving in physical width. Use genuine ordinary derivations strictly below the one-defect minimum N, with M the maximum opened marker-free logical circumference, raised to three, and w the starting maximum consecutive interval width. Fix \(0<\epsilon<1/8\) and a positive integer r. Assume \(w\le M^{1-\epsilon}\). Put
\[
     \alpha=\epsilon/10^6,\qquad H=M^{1-\alpha},\qquad
                            U=\lceil M^{1-\alpha/2}\rceil .
\]

There are constants \(C=C_{\epsilon,r}\) and \(J_r\) such that **every** raw and whole ordinary slot of true maximum above \(J_r\) offers r consecutive prices with all entries at most \(C U\), uniformly for large M. In a raw these prices can be taken on one fixed pair of first and last edges. The fixed r, and hence the associated constants, need not be uniform over growing moduli.

## 1. Choosing the live continuation

By [rank transfer](rank_transfer_mesh.md) every raw and slot has minimum and mesh \(O_\epsilon(H)\). A logical template with j steps costs at most \(j+O_\epsilon(H)\) at the minimum. Call a raw live if its maximum exceeds U. Choose a fixed \(J_0\) large enough that a raw of maximum above \(J_0\) has r consecutive prices somewhere, using [linear consecutive starts](linear_consecutive.md). Fix \(J>(r+2)(J_0+2)\). Every slot of maximum above J with **no** live constituent offers r consecutive prices at total cost \(O_r(U)\): either use one raw above \(J_0\) with the others minimized, or use \(r-1\) independent unit changes among bounded terms. In the latter case the join count is at most one more than the number of terms. The estimate on the total minimum is used in both cases.

Every live raw has a slot of maximum above J eventually, by [marked slot loss](marked_slot_loss.md) or the dipole rule. At a rigid opening take a logical terminal path through some such slot, of length \(O_{\epsilon,J}(U)\) by [polynomial marked access](polynomial_marker_route.md). At a dipole one uses the branch. A selected slot having no live term already supplies the run at the claimed cost locally. Otherwise a live child can be chosen, with its movement minimum \(O_{\epsilon,J}(U)\) by holding this template. Here a movement is the full set of costs outside the chosen raw child over templates using it, omitting the child itself.


At a dipole first use any immediately successful branch above J without a live constituent. Among the remaining choices prefer a branch with a live child and at least one further raw constituent if present. Use it as one chosen continuation. Otherwise, when both branches continue by one live raw each with two unit leads, keep both. When just one does, retain it alone: its opposition has maximum at most J. These are the choices of [the cheap paired-run search](cheap_paired_runs.md#3-a-mixed-tree-with-sparse-extra-unary-steps), with a different scale.

For a live starting raw continue until an immediate successful slot occurs or the tree has been built through U levels. Each branch is allowed to use its own fixed template. A plain step here means one raw with two unit leads in a dipole. The other steps are nonplain. Only plain edges are used at binary forks, and every unary plain edge has an opposition of price at most J.

## 2. Costs and the length of the usable stretch

Choose the minimum movement at every step. On any descending path there are boundedly many nonplain moves with maximum above w and all other nonplain maxima sum to \(O(w+1)\). This is precisely [width rank §1](width_rank_budget.md#1-bounded-rank-along-a-descent), which allows nonmaximizing child choices. Its proof uses the availability of independent movements on a single descent, including the bounded changes by two on the exceptional thin steps. In particular there is no logarithmic allowance for the number of thin steps here. The boundedly many moves above w each have minimum \(O_{\epsilon,J}(U)\) by the choice in §1. Plain steps cost exactly two. Thus if any successful slot is reached within U levels its chosen run lifts at total cost \(O_{\epsilon,r}(U)\).

In the absence of success, at depth U all terminal maxima still exceed U. The price sets shifted by their cumulative reference advances \(F_i\) are nested on each ray. Choose a fair child at binary nodes, taking the sole child otherwise. As in [rank transfer §4](rank_transfer_mesh.md#4-one-small-reflection-window-suffices), there is a ray on which every integer price is retained on just one side at only \(O(\log M)\) **successful** binary choices along the ray. That is, at a charged choice that integer is in the taken child's translated menu but not in its sibling's. This follows by the \(2^{-l}\) tail for l such choices for one integer and the polynomial upper bound on the original price range.

On this ray choose a longest segment avoiding every nonplain step above w in maximum. The segment length is \(\Omega(U)\) by the constant count of these interruptions. All nonplain steps within the segment cost \(O(w+1)=o(U)\) in total, and their number is \(O(w+1)\). The latter follows from the positive maxima on nonplain steps. For the segment beginning at j and ending at k write \(W=F_k-F_j\). We have \(W=\Theta(U)\).

There is a fixed integer B such that every stretch of B consecutive **plain** moves contains a binary step. Otherwise take the opposing rungs at B successive unary plain moves. Each has an available unit or even power at least four, bounded by J, by the [bounded-cap argument](exponential_plain_pressure.md#2-counting-across-all-rays-with-a-choice-at-each-fork). Each pair avoids a dyadic after adding twice its index distance on the two real lead paths. The [aligned test](mixed_aligned.md#counting-lemma) with fixed power ceiling above J bounds the stretch. This argument uses no prices inside unchosen caps on different rays.


## 3. Reflection on bounded runs

At k write Y for the actual untranslated terminal set of the live raw and p for its maximum, at least U. By [linear consecutive starts](linear_consecutive.md) a fixed run length \(l\ge 20(B+1)\) has \(\Omega_l(p)\) distinct starts in Y. In a single interval \([a,a+W/10]\) there are therefore \(\Omega_{\epsilon,r}(U)\) such starts, by partitioning the range. We may take \(0\le a\le p\).

Take D the least power of two at least \(a+W\). The target
\[
                      b=\max(0,D-a-2W)
\]
is at most a, hence at most p. Choose one \(x\in Y\) within \(O_\epsilon(H)=o(U)\) of b by the minimum and gap bound in §1. Then
\[
                         W-o(U)\le D-a-x\le2W+o(U).
\]
For a run starting at y in the chosen interval consider
\[
                       [D-x-y-l+1,\ D-x-y].
\]
Except for \(o(U)\) starts these intervals are contained in \([0,2W]\), since the possible overshoot at the top concerns only starts within \(o(U)\) of a. Consider the increments of \(2(F_k-F_i)\) read in reverse from i=k to j. Intervals meeting a nonplain increment, including its ends, cost \(O_l(w+1)=o(U)\) starts. The other intervals contain at least B consecutive plain starting positions in these reversed coordinates, because increments are four there. Each has at least one binary position i. At most l starts use a fixed i. This provides \(\Omega_{\epsilon,r}(U)\) binary indices with
\[
                         x+y'+2(F_k-F_i)=D,
                             \qquad y'\in Y .
\]

At each such index the single integer \(F_k+x\) is available on the chosen side. If also available on the other, combining it with \(F_k+y'\) from the chosen side and translating both down by \(F_i\) would close a genuine dyadic cycle at that binary split. This contradicts the chosen ray. Hence a successful slot is reached, proving the claimed cost on every live raw.

## 4. Fixed ends and serial sums

For a live raw with a successful descent, lift its resulting choices through fixed templates up to that raw. At the first opening the two actual incident edges at each outer terminal are in different incident slots. Every used incident slot has only one actual incidence there. Thus the chosen outer pair stays fixed, even if the varied choices enter a terminal slot, as in [the fixed-edge proof](cheap_consecutive_prices.md#3-location-on-the-common-scale). A nonlive raw of maximum above a sufficiently large fixed threshold supplies a fixed-edge run directly by [linear consecutive starts with fixed edges](linear_consecutive.md#a-common-first-and-last-edge). It costs at most U.

Now choose the threshold \(J_r\) also large enough for a whole slot. Use a constituent above the raw threshold if there is one, minimizing the rest and paying the joins. The extra cost is at most the whole minimum \(O_\epsilon(H)\). Otherwise the slot has enough bounded raw terms for the required fixed number of independent unit changes. This proves the result. The statement gives no common interval location independent of r and no claim about the signs of a macroscopic interval.


[Finite controls](check_polynomial_marker_route.py) and [receipt](check_polynomial_marker_route.txt) check the depth budget on 3,878 integer parameter combinations and the bounded-unary reflection on 75 mixed stretches. They test finite computations in the two notes and do not replace the tree or graph proofs.
