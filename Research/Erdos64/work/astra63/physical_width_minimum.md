# Large physical minima force linear binary depth at the width scale

31 December 2026 UTC. We apply [the logical distance theorem](width_distance_power.md) with a different threshold in the [physical price construction](shadow_prices.md). The remaining loss in the unconditional estimate below occurs at full trees of incompatible alternatives.

## 1. Statements

Use any ordinary raw body Y in a derivation strictly below N. It may be an unqualified root. Let M be the maximum marker-free logical circumference throughout that derivation, raised to three, w the longest consecutive interval width of its real terminal prices and a their minimum. Use [physical binary trees](deterministic_parallel.md#1-data) with the stated turns, siblings, closure and independence requirements. Height h requires that **every** node above level h split.

Suppose \(a\to\infty\) and \(w=O(a)\). For every fixed \(0<\epsilon<1/2\), if \(M\le a^{3/2-\epsilon}\), some proper raw occurrence has such a tree of height \(\Omega(a)\). Every node in the top half of the chosen tree has minimum \(\Omega(a)\).

Consequently there is an absolute \(b>0\) such that eventually
\[
                         a\le M 2^{-b\sqrt{\log_2 M}}.           \tag{1}
\]
Here one need not assume \(M\le a^{3/2-\epsilon}\). The threshold may depend on the bound for \(w/a\). In particular the ratio \(a/M\) in this case is smaller than every fixed inverse power of \(\log M\). If full binary height is known to be at most \(M^\alpha\), we instead have \(a\le M^{\max(2/3,\alpha)+o(1)}\). We have not assumed a failed signed interval test. The case \(w/a\to\infty\) is separate.

## 2. Working at a common scale

Take \(X\to\infty,\ w=O(X),\ M\le X^{3/2-\epsilon}\) and suppose the maximum available full binary height at proper raw occurrences is \(o(X)\). We prove \(a=o(X)\).

At any rigid opening, test a connected subgraph with \(o(X)\) logical sites losing star incidences, with inherited slots, and two specified terminals whose **entire menu** lifts up to translation to Y. This includes the original marker terminals, also after any edge deletions retaining a terminal route and the damage bound. It includes each of the specified turns of a selected incompatible split, by fixing its other choices. The logical distance of every such test is \(o(X)\). Otherwise its distance d is at least a fixed fraction of X. Its width is at most w, slot maxima are polynomial in M by [circuit pricing](nearly_linear_prices.md) and its longest logical path is \(O(M+w+1)\) by [width rank §5](width_rank_budget.md#5-even-an-unqualified-root-now-has-a-linear-logical-bound-in-mw). This contradicts [the distance theorem](width_distance_power.md). No estimate is claimed for other terminal pairs without a lift.

The [independent list estimate](width_rank_budget.md#1-bounded-rank-along-a-descent) bounds by a constant the number of independent raw terms or nonsingleton turns above w in maximum, and by \(O(w)\) the summed maxima of all the other terms, whenever the sum translates into the original menu. Use the [unit and uniform count](cardinality_prices.md#2-uniform-data-including-at-a-turn) for those terms. This also applies to whole nonbare slots on one terminal route by [slot counting](rigid_width_exit.md#2-a-bounded-number-of-real-splits). We have \(w\ge1\) by the raw unit theorem.

## 3. Signed control on a whole slot

Take any slot e occurring on a terminal route of a rigid opening, or a parallel alternative at Y. For its true minimum \(d_e\) and maximum interval excess \(E_e=\max_{[l,u]}(u-2l)\), we have
\[
                              E_e\ge c d_e-o(X)                 \tag{2}
\]
for a fixed \(c>0\). A bare edge costs an additive constant. Start the [two-list procedure](shadow_prices.md#3-actual-and-counting-routes) on e, with a raw live if its maximum is above w. All its initial raw constituents are proper occurrences. Both lists of independent terms lift with translations, separately.

* At a live occurrence with at most one live child, avoid its slot if present and take a shortest logical route. This is possible by 3-edge-connectivity, or by taking the other parallel branch. This is a stop.
* With exactly two live children in distinct incompatible slots take the binary step of [the incompatible expansion](binary_minimum_frontier.md#2-a-partially-expanded-physical-circuit) on both lists. In the chosen alternative retain the other terms of its slot, all its units and the whole actual turn of each necessary nonsingleton shore. Each branch exposes just its one live child.
* Otherwise at a parallel occurrence take a branch with at least two live children. At a rigid occurrence if there are exactly two distinct live slots and they are incompatible, one has at least two live children. Delete the other, forcing the indicated slot by the three-edge cut. Take a shortest logical route in the remaining graph, or a shortest route with no further deletion in all other rigid cases. If it uses no live child, this too is a stop. All shortest choices have \(o(X)\) steps by §2, since at most four sites are damaged.

At a nonbinary continuation with at least two live children keep the actual route on the counting list as well. With just one g on the actual route use a route through g and one more live child for counting only. One exists because every slot has at most one distinct incompatible slot by [the three-edge test](general_pole_geometry.md#nonplain-steps-and-the-possible-third-edge), and the exceptional pair was handled above. Terms in the same slot are compatible. Keep all extra live children of the counting route frozen. Both lists still permit all further substitutions on common continuing children. There is no charge here for the cost or number of units on the counting route.

Every successive binary segment has a choice reaching a stop or continuation in \(o(X)\) steps, uniformly. Otherwise it gives a prohibited full binary tree, with exactly the movement and closing data of the height test. Choose such a segment at each required position and postpone it in its entirety if ending in a stop. Each performed continuation increases the number of live terms on the counting list by at least one. By §2 that count stays bounded, including after the last continuation. Thus we perform only a bounded number of continuations, with a bounded number of postponed segments.

Discard the auxiliary list and execute the stops. In the actual list there are now no live raw terms, and \(o(X)\) retained turns. The units in excess of the raw count are at most \(o(X)\), since each binary step costs at most two excess units and each actual nonbinary route costs at most its logical length in excess units, including all the serial leads. The starting slot cost at most one excess unit. By §2 only boundedly many turns have maximum above w. Replace each of those by a shortest logical route in its own shore. Each such replacement costs \(o(X)\) steps by §2 at at most three damaged sites. Its raw terms are all below or at the cap, since at the binary decision giving the turn both live children were in the two crossing slots.

Thus if u counts final units, j raw terms, l turns and W the summed maxima of those terms, then
\[
                    u\le j+o(X),\quad l=o(X),\quad W=O(w)=O(X).
\]
Apply [the signed sum calculation](shadow_prices.md#5-paying-the-final-actual-route) at these parameters. Explicitly, fix \(\eta>0\). For every sufficiently large raw term of individual minimum m and maximum p, its singleton minimum gives excess at least \(1+c+c m-\eta p\) by [physical detour](physical_detour_diverges.md). On the bounded terms together, uneven addition and the charged raw margin give total excess at least \(\sum(1+c+c m)-O_\eta(1)\), with c small absolute. Each turn gives at least \(c m-\eta p-O_\eta(1)\) by the three-site detour theorem. Translate by u and use independence to obtain
\[
            E_e\ge c(u+\sum m)+(1+c)(j-u)-\eta W-O_\eta(1+l).
\]
The actual choice \(u+\sum m\) is at least \(d_e\). First take limits at fixed \(\eta\), then let it decrease to zero. This proves (2) uniformly.

## 4. Avoiding all compulsory minima at the root

At a parallel opening use (2) on the two alternatives. The sum of their two best intervals consists of actual cycle lengths, so the excesses sum to a negative number. Both minima are \(o(X)\).

At a rigid opening take any two logical terminal paths P,Q with \(o(X)\) edges each. On their edge symmetric difference S we have \(\sum_{e\in S} E_e\le0\) by partition into simple cycles, lifting one cycle at a time. Only boundedly many nonbare slots have maximum above w by §2 on each path. For these apply (2). For all others use
\[
                     E_e\ge c_1 d_e-\eta p_e-C_\eta
\]
with an absolute \(c_1>0\) from [short-route agreement](short_route_agreement.md#1-the-cost-of-a-circuit-union), at fixed \(\eta>0\). Include bare units by increasing the additive constant. These maxima sum to \(O(w)+o(X)=O(X)\) by §2 and the path lengths. Thus \(\sum_{e\in S}d_e=o(X)\) after letting \(\eta\) decrease to zero.

Take P to be a shortest logical terminal path at the root. Take any two edge-disjoint terminal paths \(R_1,R_2\), which exist in the marker-free opening. In turn delete \(E(P)-E(R_i)\) and take a new shortest logical terminal path \(Q_i\). Connectivity is witnessed by \(R_i\). The losses are \(o(X)\) sites since P itself has \(o(X)\) edges by §2. Hence both \(Q_i\) have \(o(X)\) edges by §2 as well. Every edge of P is absent from one of the two new paths, so \(\sum_{e\in P}d_e=o(X)\). This gives \(a=o(X)\) as claimed.

Choosing \(X=a\) proves the linear binary depth assertion by contradiction and subselection. All prices above a node in a full tree include at least one unit per remaining level on every branch. This gives the asserted lower bound on minima in its first half.

## 5. Making the loss explicit in shape

Every proper raw maximum is at most \(P=C M\log^C(2M)\) for an absolute C by [circuit pricing](nearly_linear_prices.md) in the parent slot. Also \(M\to\infty\) when \(a\to\infty\). Each slot minimum is bounded at bounded M by [linear minimum pricing](cardinality_prices.md), and at bounded M the root has a bounded logical route (in a rigid opening the marker-free graph is 2-connected, so both ports lie on a common cycle).

For clarity the [finite height test §2](deterministic_parallel.md#2-finite-conditions-and-the-order-reserve) gives an absolute \(b_0>0\) for which a full tree has height less than \(P2^{-b_0\sqrt{\log_2 P}}\) for large P. Here P may be used as an upper bound throughout that test. A fixed bounded donor is available by [the donor setup](donor_trim.md#setup). Suppose the contrary, using base-two logs. In the notation of that test
\[
 q\le b_0\sqrt{\log P}+O(1),\qquad
 \log g\le (b_0^2/4+o(1))\log P
\]
by [the plain palette estimate](plain_palette.md). Therefore its scale index \(d_*=\lfloor\log(h/(2g))\rfloor\) is at least \((1-b_0^2/4-o(1))\log P\), and \(\log G=\log P-d_*\le(b_0^2/4+o(1))\log P\). For sufficiently small fixed \(b_0\), all the elementary height conditions follow, including \(2^{\lceil d_*/4\rceil}\ge32mg\) and \(2\log(100G)\le d_*-\lfloor d_*/2\rfloor\). The ratio \(A/r\) there is \(O(b_0)+o(1)\) with absolute constant. Taking \(b_0\) small enough for its fixed donor coefficient proves exclusion by the same test. The donor order reserve is supplied by the opposite subtree as in that proof.

If (1) fails infinitely often at \(b=b_0/3\), we have \(M\le a^{5/4}\) eventually there. The first part gives height \(\Omega(a)\), contradicting the last estimate as \(\log P=\log M+O(\log\log M)\). This proves (1).

The power loss for a general physical minimum is still weaker than at a single rigid opening. An inverse bound for the minimum alone does not control the location of an interval or the largest internal gap in the terminal menu. These are written implications of the cited results, with no formal certificate.
