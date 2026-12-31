# A signed interval estimate at arbitrary logical degree

31 December 2026 UTC. Written consequence of [the distant-joint argument](signed_joint_arms.md), [the simultaneous tile assembly](signed_jump_tiles.md) and the earlier [heavy expansion rules](signed_geodesic_expansion.md#4-choosing-the-heavy-expansion). No width, order-to-price or upper-degree bound is assumed beyond the ordinary comparison strictly below N. The statement is conditional on the cited written inputs, including the binary-height estimate.

## 1. Result

For a finite actual length set A write
\[
 E(A)=\max\{b-2a:[a,b]_{\mathbb Z}\subseteq A\}.
\]
There are absolute \(\gamma,\beta>0\) and \(C<\infty\) with the following property. Take an ordinary 2-connected dyadic-free body X having exactly two bivalent poles, all other sites full, and order strictly below the one-defect minimum N. Use actual terminal price set A, minimum d and maximum p. Put
\[
                S=2^{\beta\sqrt{\log_2 p}},\qquad T=\lfloor p/S^2\rfloor.
\]
Then
\[
                        E(A)\ge\gamma d-Cp/S^2.                 \tag{1}
\]
This holds with the full signed comparison, even at a raw with no known exterior. In particular any failure with \(E(A)\le\gamma d/2\) has \(d=O(p/S^2)\). This includes a failure of \([a,2a+1]\) at all starts a. Equivalently if \(d\ge p/S\) at sufficiently large p there is one interval with excess at least \(\gamma d/2\). This does not show that every body passes.

At this same p the following supplemental statements hold uniformly over the derivation.

* In a connected logical subgraph G of any rigid opening, with the marker omitted and at most six logical sites lacking any original skeleton incidence, take any two different logical terminals. Write \(A_G\) for the true physical price set, \(d_G\) for its physical minimum and m for its minimum number of logical steps. Then
\[
                      E(A_G)\ge 4m+\gamma d_G-Cp/S^2.           \tag{2}
\]
* Every individual whole slot g has true minimum \(O(p/S^2)\). At a rigid opening the shortest true bypass between its ends avoiding that slot and the marker has the same upper bound. Thus every **proper** raw occurrence in the derivation has minimum \(O(p/S^2)\). For these three assertions p is the maximum at the starting X.
* On one logical circuit C omitting its marker, write \(d(C)\) for the sum of the slot minima and \(b(C)\) for its number of bare edges. Then
\[
                     \gamma d(C)\le (1+\gamma)b(C)+O(p/S^2).   \tag{3}
\]
For an even set of logical edges a version summing a separate tolerance per nonbare slot is given in §4.

The error constants in (1)–(3) can be enlarged to cover bounded p. At a rigid opening any simple logical path has price at most \(20p\) by the two approaches and [cycle cover](unrestricted_paths.md#2-arbitrary-paths). A dipole circuit has price at most \(2p\).

## 2. Which terms are selected

Use the fixed constants and local operation of [the tile assembly](signed_jump_tiles.md#1-local-conclusion). For clarity the global procedure can start on a raw, a whole slot, a list of slots on one circuit, or a subgraph as in (2). We first take a raw. Call a raw term heavy when its through maximum exceeds T. All selected families are on genuine entire templates, with some menus or individual prices fixed inside them. Every retained price assignment gives one physical route. The selections optimize an estimate on that route rather than requiring that the original price d still be attained.

At a heavy raw use the [nonbinary and incompatible cases](signed_geodesic_expansion.md#4-choosing-the-heavy-expansion), with this change. Every local operation at a rigid opening or nonsingleton large shore is now **the unweighted operation with distant turns** of [signed jump tiles](signed_jump_tiles.md), allowing unlimited degrees and the auxiliary recursions within the same opening. Recall the precise cases.

1. With at most one immediate heavy term, delete its entire slot if present. The remaining opening still connects the two terminals. With several heavy terms in two incompatible slots, and exactly one in one of the slots but at least two in the other, delete the former. Any route then uses the slot with several, by the three-edge cut. In the other nonbinary cases no deletion is needed.
2. At a rigid nonbinary step run the local operation between the marker ends after that possible deletion. There are at most four original sites with missing stars. At a parallel nonbinary step select one permitted alternative and unpack it. The local operation on a small logical path or retained connector also unpacks **all** immediate raw terms of a chosen slot. Thus if just one heavy raw is emitted, another compatible heavy raw exists on some terminal template in the parent, even if that second term is not used in the output. Indeed an emitted term in a slot with another heavy would expose both. A sole term in a slot having no compatible heavy would have all other heavy terms in the unique incompatible slot. The singleton cases have either been deleted or form a binary split. The existence of the compatible term gives \(p_{\rm parent}>p_{\rm child}+T\) on a separate genuine comparison.
3. The binary case consists of exactly two immediate heavy raw terms in different incompatible slots. Choose a continuation as in §3, unpacking the corresponding slot and keeping the two shore turns in the rigid case. Each nonsingleton shore is 2-connected with at most three sites missing original incidences. Keep a turn of maximum at most T as a small term. It has unit difference, linear excess cardinality and signed contribution \(b-(2+\gamma)a\ge-O(1)\) for extrema a,b by [one-spare variation](spare_unit.md), [ordinary counting](linear_terminal_unbounded.md) and [the damaged margin](damaged_margin.md). For any turn of greater maximum apply the local operation at its true contacts. No further immediate heavy raw can be exposed within that shore since the original two were in the crossing slots.

In particular a large *interval* from the inner omission case is a complete interval, not a new heavy raw to be expanded. A large inner turn in the third case of [joint arms §5](signed_joint_arms.md#5-a-long-two-terminal-test-within-w) is processed within the original skeleton, using only that local operation's own separate progress proof. A raw is expanded only if its whole independent menu is still exposed. These distinctions ensure that an occurrence inside a selected price for another independent term is never counted a second time.

## 3. Total expansion loss

At every arrival at a stretch of consecutive binary steps choose a shortest descent to a nonbinary step. All nodes before that depth in the physical binary tree have two genuine alternatives. The [deterministic parallel bound](physical_width_minimum.md#5-making-the-loss-explicit-in-shape) gives length at most \(p/S^{1000}\) as in [the heavy expansion](signed_geodesic_expansion.md#2-parameters-and-the-local-partition), fixing \(\beta\) sufficiently small. The count uses whole original child menus before any further restriction. The bound's order license is local to that tree.

With \(P_0\) the maximum of the starting test, suppose first that \(P_0\le p\). Sum
\[
                p_{\rm parent}-\sum_{\rm emitted\ heavy}p_i
\]
over all processed raw nodes. The summands are nonnegative and telescope to at most \(P_0\). A leaf consumes more than T, a unary nonbinary step more than T by the separate compatible comparison in §2, and the branching count is bounded by the leaves. At a binary step the maximum of every heavy shore turn can be charged in the corresponding difference before any restrictions of its own output. Consequently the full number of nonbinary steps plus large shore calls is \(O(1+p/T)=O(S^2)\). The total binary count is \(O(p/S^{998})\). This accounting is unchanged if a root operation is first applied in one logical subgraph as in (2), with its emitted raw terms then taken as a forest. All their maxima together cost at most \(P_0\).

Take U for the total fixed cost. For the independent retained terms with extrema \(a_i,b_i\) add the contributions of [the local assertion](signed_jump_tiles.md#1-local-conclusion). Each logical call costs at most \(O(p/S^{18})\) against its credit \(4m\). Each unpacked parallel alternative and each binary step costs at most a constant besides any further calls. Indeed at most one heavy raw is continued at a binary step and the remaining small raws pay for two units each by [the margin](bare_count_prices.md#1-statement-and-charging-convention). In a nonbinary parallel step with several heavy children one also charges at most two units per emitted child. The complete number of emitted children is bounded by the number of processed occurrences. At the logical calls the charges for all emitted children have already been included. Thus
\[
          \Phi=\sum_i(b_i-(2+\gamma)a_i)-(1+\gamma)U
                     \ \ge\ -O(p/S^{16}).                      \tag{4}
\]
If the initial test was a logical subgraph with terminal distance m, retain the initial \(4m\) on the right. The same accounting applies to the expanded list of a whole nonbare slot, by first unpacking its raw terms and fixed joins and using \(O(1+p/T)\) initial heavy charges.

Each retained term is a whole interval or has maximum at most \(C_2T\), unit difference and \(|A_i|-1\ge c_2 b_i\) for fixed positive \(c_2\). Apply [uneven interpolation](uneven_sumsets.md#an-uneven-sumset-test) to the latter terms after subtracting their minima. It supplies a full interval in their independent sum losing \(O(T)\) at either end of its hull. If the guarantee is empty, their summed diameter is \(O(T)\), so use their minimum singleton with this same loss. An empty such list simply has cost zero. Add all the true full intervals directly and restore U. The actual resulting interval \([a,b]\) satisfies
\[
                    b-(2+\gamma)a\ge\Phi-O(T).
\]
Its lower endpoint is at least the starting minimum. This gives (1), the corresponding signed estimate for a whole nonbare slot, and the extra \(4m\) in (2). A logical test of maximum at most \(20p\) in (2) may use that upper bound in the same counting argument. Equivalently take \(20p\) for the initial common bound in all the formulas, changing only an absolute factor in the error. The upper bound on possible binary heights and all fixed exponents are valid with that parameter.

## 4. Closing the terms

On one genuine logical circuit first unpack its slots, holding the bare edges fixed and charging two joins per immediate raw. Its total maximum is at most \(2p\), so (4) and the interval argument give
\[
             b-2a\ge\gamma d(C)-(1+\gamma)b(C)-O(p/S^2)
\]
on its full menu of cycle lengths. No interval there can extend to twice its lower endpoint, proving (3). On a dipole circuit the alternatives can be bare on at most one side.

For one slot g, its true menu has \(E_g\ge\gamma d_g-O(p/S^2)\), using the same estimate for nonbare slots and the singleton for a bare edge. At a rigid opening omit g as well as the marker. The resulting graph stays connected. The whole terminal menu at g's ends avoiding g has the bound (2) with at most four missing stars. Every pair of its choices and one g choice closes to an actual simple cycle. Consequently the sum of the two excesses is negative, proving \(d_g+d_{\rm bypass}=O(p/S^2)\). For a dipole use the two alternatives themselves. Every proper raw occurrence lies in an immediate whole slot where its minimum is at most the whole minimum. This proves the second supplement of §1.

More generally let F be an even set of edges in one opening with the marker omitted. Partition F into simple circuits. Choose one best interval in **each slot**, and sum the negative excess inequalities of the distinct circuits. This uses no simultaneous cycle. By applying (1) with the individual maximum \(p_e\) of a nonbare slot, including the initial unpacking of its serial list, we have for \(d(F)=\sum_{e\in F}d_e\)
\[
         \gamma d(F)\le (1+\gamma)b(F)
          + C_3\sum_{\substack{e\in F\\e\ {\rm nonbare}}}
                      p_e\,2^{-2\beta\sqrt{\log_2 p_e}} .        \tag{5}
\]
For the individual use the local skeleton tests occur only in raw terms of the slot. Their maxima are bounded by its maximum, so the same constants work. At bounded maxima increase \(C_3\). One cannot sum (3) over an arbitrary list of circuits with just one shared additive error.

For example if F is the symmetric difference of two logical paths with the same ends, \(p(F)\le40p\). If \(|F|\le p^{1-\eta}\) for fixed \(0<\eta<1\), splitting (5) at \(p_e=p^{\eta/2}\) gives \(d(F)=O_\eta(p 2^{-c_\eta\sqrt{\log p}})\). Similar estimates apply to any even F with \(p(F)=O(p)\) in that size range.

The estimates do not resolve the case of a large logical distance with large positive interval excess at an unenclosed root. They do not provide the existence of a finite dyadic-free obstruction.

[Local controls](check_signed_jumps.py) with [receipt](check_signed_jumps.txt) check the private entrance splices, alternative compatible turns, jump covers, residual matching inequalities and locality. They include 40,452 shortenings with at least one companion, 3,000 interval systems and 849 shared joins. [Further controls](check_signed_geodesic.py) and [receipt](check_signed_geodesic.txt) check the heavy-slot compatibility rules and the earlier tile geometry. These are separate finite replays, not proofs of the asymptotic or order-comparison results.
