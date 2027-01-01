# The initial reserve at a fixed finite comparison depth

1 January 2027 UTC. This replaces the use of the asymptotic [exterior reserve](../../astra63/exterior_reserve.md) in [physical circumference](../../astra63/physical_circumference_power.md#2-reduction-to-the-nested-intervals). It addresses [the cutoff issue in Vivian 804](https://github.com/EvanDashRust/Conjecture-Killers/blob/3a5be188/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-804.md). Only the width and exterior length are needed there. No quantitative path-mass or multiplicative-margin input is used in the present finite graph deductions.

## 1. Fixed certificates and result

Fix an integer \(r\ge1\). Use the following earlier inputs.

* The local [ordinary and one-spare unit tests](../../astra63/spare_unit.md), [two-mark step](../../astra63/two_mark_step.md), [physical decomposition](../../astra63/general_pole_geometry.md#physical-bodies-and-decomposition) and [aligned tree estimate (8)](../../astra63/power_extras.md#excluding-unbounded-aligned-trees-with-bounded-insertions).
* The fixed-price finite search [in the regional rounds](../../astra63/regional_rounds.md#exact-predicate-needed-for-termination), with the written extraction and termination hypotheses there. Use only its capped version \(M(J)\) from [the rank cutoff](radial_rank_cutoff.md#3-two-finite-order-functions). For each **fixed** J this is an integer obtained by an algorithm involving no oracle for the least one-defect order N. The numerical outputs have not been computed. Below we specify exactly how the fixed cap enters. The proof works as well if the indicated logical cardinality inequalities at those caps are supplied as finite checks on the test graph.
* For the final location off a long cycle only, use the two explicit local tests of [no lines](../../astra63/no_lines.md), with the quantifiers in that theorem. No rate in its tolerance is used.

There are constants \(A_r,D_r\) formed from these fixed inputs with the following property. Let X be any finite simple 2-connected dyadic-free graph with a nonempty set Z of marks containing every site below degree three. Suppose \(|X|<N\), or directly impose the local comparison conclusions used in §§2–3 as tests on its subgraphs. If
\[
                              |X|>A_r |Z| ,
\]
there is a connected two-terminal subgraph W of order at most \(D_r\), meeting Z only possibly at its two terminals. All internal stars of W are intact in X. Its actual through menu contains an interval of width r. No extra terminal edge or edge to a common apex is part of this menu.

### Why the fixed numbers are supplied separately

The order assertion needed from \(M(J)\) is the following. In a partial logical test with the indicated true cap J, complete private slots, full nonanchor stars and unmarked anchor stars, the three-neighbor test off the marks, and the strict physical comparison, the number of logical sites is at most \(M(J)\) times the number of marks **after padding to at least three when possible**. For a finite input, it suffices to verify this on the particular marked subgraphs and openings in the proof below.

The [finite extraction of Vivian 329](https://github.com/EvanDashRust/Conjecture-Killers/blob/3a5be188/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-329.md) with \(J_*=J,\delta_*=1,\Lambda=2J\) gives \(M(J)=20s^5\) at any successful empty round, increasing it to handle the small logical orders. The original cap J can be imposed on the recovered slots because they are kept intact. The extraction is a finite implication at the actual tested graph, including its order comparison. An empty round itself has a finite verification independent of any unknown N. Termination here is the separate [regional-round implication](../../astra63/regional_rounds.md) under [marked slot loss](../../astra63/marked_slot_loss.md) and its written dependencies. For that implication a nonempty row at every increasing s would give explicit test objects with the **same** fixed true cap J, unbounded orders, vanishing mark fractions and the no-witness row through their respective physical orders. This is the regime of the marked-slot argument. No coefficient obtained by absorbing all orders through a finite N is inserted into the verification of a returned integer. This invocation does not use the physical circumference theorem being repaired. The uniform implication below may alternatively retain the finitely many values \(M(J)\) as supplied input data.

## 2. An order recurrence for a raw without a long run

An ordinary raw is a 2-connected graph with two bivalent ports, full degree elsewhere, dyadic-free and of strict comparison order. Denote its longest interval width by k. All widths concern actual through paths. The following finite recurrence avoids the general bounded-skeleton theorem's use of a proportional detour margin.

There is a bound \(B_j\) on the order of every raw with \(k\le j\). Take \(B_0=4\), since in fact no ordinary raw has zero width. In a real slot of a raw of width at most j there are at most j raw children in series. Indeed a route through that slot can use a unit pair in each child independently. Every child has width at most j by substitution on the same route. Moreover in a **rigid** opening every nonbare child has width at most \(j-1\).

Here is the last step, [the rigid increment](../../astra63/consecutive.md#ordinary-links). Let e be the marker and f the chosen slot. Another serial term in f supplies a unit. So does any other nonbare slot on a common cycle of the completed skeleton through e and f. Otherwise if e and f are adjacent at u, the opened graph minus u is bare since each of its edges is on a path between the other two ends. It is 2-connected. The degree of u in the completed skeleton is three, by bivalence at the real port. Deleting u leaves at most one further bivalent besides the two indicated ends, so the one-spare unit test applies. For disjoint e,f with no other expansion use the order-free two-mark theorem, since the remainder is physical and avoids squares and octagons. Any other incompatible nonbare edge makes a three-edge cut by [the three-edge criterion](../path_packing.md#the-prescribed-edge-fact), and there is at most one by symmetric difference. Its two shores are nonsingleton and 2-connected with at most one spare bivalent besides the two indicated ends, by the [physical shore check](../../astra63/general_pole_geometry.md#nonplain-steps-and-the-possible-third-edge). Vary one shore. Thus the rest of the route supplies two offsets one or two apart. A child's consecutive run, already containing at least two integers, extends in width by at least one. All tests on unweighted graphs in this argument are on actual subgraphs or the stated bare remainder.

For \(j\ge1\), put \(B=B_{j-1}\), \(J=jB+1\), \(H=\max(4,3M(J))\). The slot cap J includes the at most \(k'+1\) unit joins for \(k'\le j\) children. The opened rigid skeleton has order at most H by the capped test, with its ports marked and possible padding. Thus every rigid root of width at most j has order at most
\[
                            R=H+H^2(jB+2).
\]
This argument is repeated at each occurrence, always on its own expansion.

At a parallel root there are two alternatives. Each is bare or has two unit leads around a chain of full blocks. If a nonbare alternative has more than one block, all of them have width at most \(j-1\) by unit addition. If there is exactly one with width j and it is parallel, follow that child. Stop at every other nonbare alternative, removing the two outer leads to obtain a leaf insertion. Its order and maximum price are bounded by \(R+jB+2\), and it has full internal degrees and its two terminal degrees at least two. This includes a whole serial list, with all its actual joins.

The followed alternatives form exactly two copies of one rooted tree with unit edges. At each internal vertex there are either two children or one child and a direct edge between the corresponding sites. Distinct leaf insertions are private. This is the [aligned tree test](../../astra63/power_extras.md#excluding-unbounded-aligned-trees-with-bounded-insertions) with insertion cap \(R+jB+2\). The comparison at an unused child needs just its own subtree and, for the second offset, one fresh bivalent or an identification. The fresh-site test omits the two parent sites in the original graph. Consequently no enlargement beyond the current raw order is involved. That proof gives a finite height bound \(T\) in terms of the insertion cap alone. Equivalently the final numerical contradiction there applies to trees satisfying the two local power offers at every unused child, with no N in its numerical inequalities. Thus one may take
\[
                         B_j=2^{T+2}(R+jB+4).
\]
In particular the induction calls \(M(\cdot)\) only finitely often for fixed j. It invokes neither a terminal run density as a function of a variable J nor a limiting conclusion at a single unknown finite comparison order.

## 3. A bounded private interval off the marks

Set \(B=B_{r-1}\), \(J=rB+1\), \(H=\max(4,3M(J))\), and take
\[
                 D_r=H+H^2(rB+2),\qquad
                 A_r=3M(J)(1+2(rB+2)).
\]
Pad Z to at least three sites when possible. Perform [local compression](../section_packing.md#2-local-compression-after-a-packing) behind two exterior contacts. To recall the comparison, every nonempty connected unmarked set has at least two exterior neighbors, by restoring the sole contact and pruning it if a leaf. The maximal connected unmarked sets with two neighbors are disjoint and nonadjacent by boundary submodularity and union. Collect all pieces at the same pair with a possible direct edge. Only those two contacts can be marked. The [block-chain proof](../../astra63/general_pole_geometry.md#physical-bodies-and-decomposition) applies to each resulting real slot. Each nonbridge block has both contacts bivalent and all other sites full. There is at most one bridge at each join. All of this uses only subgraphs of X.

If any such raw block has order greater than B, descend to a lowest occurrence with this property. Call it W. Each immediate child has order at most B. If a slot there has at least r children, use the first r consecutive children with just the actual intervening joins as the desired subgraph. Its internal stars are private and its width is at least r by unit addition. Its order is bounded by \(rB+2\). Otherwise all slots have maximum at most J, hence \(|W|\le D_r\) by the capped logical bound or by a parallel opening. Section 2 gives width at least r in W itself. In every case the selected subgraph avoids the marked sites except possibly at its own poles.

If all blocks have order at most B, the same list of r consecutive blocks works in any compressed slot having at least r. Otherwise all the slots have the cap J. The unmarked logical sets have the required three-neighbor property by maximality, since a violation lifts by including the open interiors of the incident slots. The logical graph is 2-degenerate by restoring a supposed minimum-degree-three subgraph. Thus there are at most \(3M(J)|Z|\) logical sites, counting Z **before** padding, and at most twice that many logical edges. Each open slot has at most \(rB+2\) sites. Restoring them gives \(|X|\le A_r|Z|\), a contradiction. This proves §1.

## 4. The fixed-width start for the circumference proof

Let G have w sites, \(w<N\), and at most \(C_0 w^{1-\epsilon}\) sites of degree below three. Assume a cycle of length \(m\ge w^{1-\epsilon/2}\). Take its 2-connected block X, of order \(a\ge m\). Each vertex becoming bivalent in X but full in G has a component off X meeting X only there. It contains an original low site by the sole-contact comparison. Thus X has at most \(C_0 w^{1-\epsilon}\) bivalents. For the [no-lines test](../../astra63/no_lines.md) take tolerance \(1/(4A_r)\), and write its parameters as \(\epsilon_r,T_r,L_r\), with \(T_r\) the test order. Require
\[
 w\ge T_r,\qquad w^{1-\epsilon/2}\ge L_r,\qquad
 C_0 w^{-\epsilon/2}<\min(\epsilon_r,1/(4A_r)).
\]
These are fixed thresholds for fixed r. The two local tests through \(T_r\) hold by the strict order and [the additive comparison check](https://github.com/EvanDashRust/Conjecture-Killers/blob/3a5be188/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-806.md#1-finite-test-uniformity-used-here). Applying that theorem to this one cycle gives \(m<a/(4A_r)\). Mark its sites and all bivalents in X. Therefore §3 applies, supplying a bounded private reserve W of width r.

Use two disjoint approaches inside X from its two poles to distinct cycle sites, stopping at first visits and allowing trivial approaches. No approach enters the open W, since it would have to leave via a pole already occupied by one of the two disjoint paths. The exterior through route using the longer cycle arc has length at least \(m/2\). A direct W edge on the old cycle can only be the edge between its two poles. In that case both poles are on the cycle and its longer arc avoids this edge. Hence the new cycle uses W on one contiguous arc and every interval choice there gives a simple cycle with the same exterior. No estimate on the shortest exterior route is needed.

In the simultaneous-change application, the required volume cutoff \(U(w)\) tends to infinity as a fixed power of w. For every fixed r, choose \(w_r\) satisfying the three displayed conditions and \(U(w)\ge D_r\) beyond \(w_r\). Increase the thresholds to be strictly increasing and at least r. Then the largest \(r\le w\) with \(w_r\le w\), when nonempty, tends to infinity with w. All reserve data at that order require only the **one** corresponding finite profile. No constant in this choice uses an upper bound on the value of N. One may alternatively take successive fixed r and increase the starting order in a diagonal argument. Both give the initial width and the long exterior used in [the uniform circumference transfer](radial_uniform_power.md).
