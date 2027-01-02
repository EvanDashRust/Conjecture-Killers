# Beating the three-halves support threshold with a retained physical path

2 January 2027 UTC. Take K, h, C and the new terminals A from [the long-return bound](width_ladder.md#1-result), writing p for circumference. We retain both the prescribed simple cycle through A and the entire maximizing path of that proof after one physical lift. The lift has at most \(5p/2\) edges. It need not be disjoint from the cycle. We use it separately as an actual path, denoted P here. Nothing in the support construction uses low counts, order minimality, or dyadic exclusion.

## 1. Size and survival

Assume for a fixed \(0\le\eta<1/40\) and constant B that
\[
                      h\ge p^{1-\eta}/B.
\]
Take fixed \(a,b>0\) with \(13a+20b<1/2,\ b>\eta\). Write \(L=\lceil\log_2(2h)\rceil,\ t=|A|\asymp_C h\). There is a connected induced subgraph U of K containing P and the chosen cycle, such that
\[
      |U|\ll_C p+hL^3p^{1/2-a},
      \qquad 1+\operatorname{tw}(U)\gtrsim_C h/L^3 .            \tag{1}
\]
For every deletion D in U of size at most \(c_C h/L^3\), some component of \(U-D\) contains at least
\[
               t-O_C\big(L^3(|D|+p^{1-b})\big)                  \tag{2}
\]
members of A. Thus if \(0\le\eta<1/53\) we may take \(b>\eta,\ a>\eta/2\), as \(13\eta/2+20\eta<1/2\). For some fixed \(\xi>0\),
\[
                          \boxed{|U|\le h^{3/2-\xi}.}            \tag{3}
\]
One can use any positive \(\xi<(a-\eta/2)/(1-\eta)\). In this range \(p\ll_B h^{1/(1-\eta)}\) fits as well. The additive error \(L^3p^{1-b}\) in (2) is smaller than h by a fixed power. We need no quantitative estimate on the order of the rest of K.

Run [the terminal mixing calculation](width_support.md#1-a-small-induced-support-for-the-new-terminals) at A in K, including the **whole** of each selected matching of actual paths, and obtain its final doubly stochastic matrix approaching uniformity. Build U using only the selected paths of order below \(p^{1/2-a}\) together with P and the cycle. This is connected since each retained path has its two ends on P. The size in (1) follows from \(O_C(L^3)\) steps.

The walk calculation still uses the original matchings. In any one step fewer than \(p^{1-b}\) paths were dropped, by [the long-return theorem](width_ladder.md). Each carries total mass one in the two directions together. The total mass ever using such an omitted step, **or** hitting D in the retained part, is at most \(O_C(L^3(p^{1-b}+|D|))\). If every component of \(U-D\) retained at most half the terminal count, at least \(t/3\) mass would have to be in this list, counting the deleted origins as well. Indeed each surviving origin sends mass at least \(1/2-1/t\) outside its own component. This is impossible for a small enough \(c_C\). Each terminal outside the resulting majority sends at least \(1/3\) to that majority, proving (2). A bag centroid with terminal weights proves the width lower bound. This argument does not infer an improved sum estimate on all path lengths. A rarely used very long path can be omitted at its **probability** cost.

## 2. A lower exponent and the same test for real degree loss

More generally fix
\[
          \kappa>1+\frac{1/2-a}{1-\eta},\qquad \kappa<2.
\]
Then \(|U|\le h^\kappa\) for large h and the lower argument of [the width descent](width_support.md#2-an-exponent-below-one-half-with-damage-still-open) applies. It produces an induced 2-connected X inside U of order \(u\gtrsim_C h/L^3\) with
\[
         \boxed{\displaystyle
          \alpha(X)\gtrsim_C \frac{h}{uL^4}\ge c u^{-\lambda}
                  \qquad (1-1/\kappa<\lambda<1/2).}             \tag{4}
\]
The lower exponent can approach
\[
                         \frac{1/2-a}{3/2-\eta-a}.
\]
In particular when \(p=h^{1+o(1)}\) take \(\eta,b\) arbitrarily small and a just below \(1/26\), reaching every fixed exponent strictly **above \(6/19\)** and below \(1/2\). The previous threshold was \(1/3\). The gain is \(1/57\) at the level of these limiting exponents. Throughout \(0\le\eta<1/53\), suitable a gives a lower exponent strictly below one third.

Now suppose K is dyadic-free with order at most \(2N\) under strict one-defect comparison and [the sub-half inputs](expander_half.md#1-result). Then X has \(\Omega(h/L^4)\) internal sites below degree three. Moreover for every fixed \(\rho>0\), every induced extension J of U in K to at most \(h^\kappa\) vertices has at least \(h^{1-\rho}\) vertex-disjoint paths from A to distinct J-low sites. On the stronger [terminal-width inputs](expander_width_carrier.md) the same lower bound is \(\Omega(h/L^3)\). The [cut proof](width_support.md#3-an-inequality-on-actual-disjoint-approaches) uses (2) at sufficiently small constant times \(h/L^3\), so the extra \(o(h)\) term does not change the centroid or any order comparison. The proof using [only the sub-half tests](width_support.md#4-using-the-sub-half-inputs-alone) carries over with this same \(\kappa\). We make no inference of small damage in X.

## 3. Keeping whole passages through later suppressions

In (3) fix \(r=\lceil h^{1/2-\xi/2}\rceil\), decreasing \(\xi\) if needed. Hence the maximum number of disjoint paths of order at least r **in U** is at most \(h^{1-\xi/2}\). This particular bound on all paths uses (3), not a claim about free ends in K. It is enough for [the repeated short-flow cleaning](expander_gate_slabs.md#4-a-cleaned-graph) in U. The explicit loss there and the cuts to remove private long paths cost \(O(h^{1-\xi/2})\) total over nested operations.

Let J be a connected induced working subgraph of U containing all but \(o(h)\) of A, with a set Q of \(o(h/L^3)\) sites in U such that every component of \(U-Q\) meeting \(J-Q\) lies inside J. This includes taking the majority after Q is deleted. It also includes [cumulative terminal pruning](expander_terminal_trials.md#1-input-and-working-domains). For that case use as Q the whole explicit list **plus the exterior of all implicit losses**. Indeed if their combined terminal mass is m and the explicit count is d, the proof there gives \(m\le 2B'(d+h^{1-\zeta})\) and exterior size at most \(d+m/(16B')\), where \(B'=O(L^3)\) and \(\zeta>0\). This Q may include sites still in J. We use it only to split P for the count. Use the two-round skeleton relative to A in J as in [the majority construction](expander_terminal_majority.md#2-geometry-with-terminal-weights). For that geometry, (2) bounds losses at two further sites and through the stated combined budgets. For example every part separated from the majority by two additional sites has \(o(h)\) terminals. The usual union and submodularity argument therefore applies. At any later permitted deletion including Q, the new majority of U meets J in terminals and so lies in J. Its sites must be in one component also when only the part of that deletion inside J is made there. A small additional set that cuts a group off the majority need only pay its genuine boundary vertices.

**Path claim.** All but \(o(h)\) members of A lie on whole passages of P between successive anchors of J, counting their endpoints. Indeed P lies in U. It splits into at most \(|Q|+1\) surviving intervals, each wholly inside or wholly outside J. The latter together with the cut sites account for only \(o(h)\) terminals. In each interval in J keep the portion from its first to its last anchor when it has at least two. Consecutive anchors there are joined by actual complete transits of skeleton links. Each link is used at most once by simplicity. This needs no assumption on the number of other visits to the cycle.

An interval with no anchor lies in a single open group with at most two anchor contacts. A discarded portion before a first or after a last anchor also lies, apart from that endpoint, in one such group. For an interval with a single anchor count that site too. Delete the at most \(5(|Q|+1)\) indicated anchors and contacts, in addition to Q. Each discarded portion is either deleted or confined to a group that has \(o(h)\) terminals and cannot contain the new majority. Formula (2) for this one combined list bounds the **total** number of discarded terminals by \(o(h)\). We never multiply a per-group \(o(h)\) estimate by the number of groups.

This retained path is used to [bound a possible common divisor](width_residue.md) in the surrounding graph. The controls of [the nested argument](width_ladder_check.txt) include the numerical exponent and mixing loss budgets.
