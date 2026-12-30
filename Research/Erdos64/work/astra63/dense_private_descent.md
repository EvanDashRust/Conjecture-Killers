# Many privately descending high-price slots per isolated side

30 December 2026 UTC. This combines Vivian [Pass 566](https://github.com/EvanDashRust/Conjecture-Killers/blob/dd75076f/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-566.md), [the individual prefix scale](prefix_scale_isolation.md), [partial interval loss](marked_slot_loss.md) and [price descent](private_rigid.md). All constants from the regional and price comparisons are unevaluated. The construction below gives arbitrarily deep **fixed finite** branching in a hypothetical growing family. No infinite branch in any one finite physical graph is inferred.

## 1. A uniform bill with selective deletion

Use the third alternative of the individual prefix scale. Write \(n_i=|E_i|\), so \(n_i\to\infty\) uniformly, and use the actual sets S and Y. The gate is \(v_i\). All internal edges and all edges to the gate or to S are bare. The only possible nonbare slots in a side lead to the same occupied \(y_i\). For such a slot A let p be its true maximum and
\[
                      e(A)=\max_{[l,h]\subseteq A}(h-2l)
\]
over intervals of consecutive integers in its entire physical price menu.

Fix \(J\ge1,\delta>0\). On side i count the slots with
\[
                          p>J,\qquad e(A)<\delta p                \tag{1}
\]
by \(r_i(J,\delta)\). These are distinct bases, since the original opening is simple. For any subfamily I,
\[
            \sum_{i\in I} n_i
            \le B(J,\delta)\left(1+|S|+|Y|+|I|
                                        +\sum_{i\in I}r_i(J,\delta)\right).
                                                                    \tag{2}
\]

Indeed make one partial logical graph with every selected E, the selected gates and the actual sites S,Y. Keep the E edges and all incidences to the gate, S and its own y except the slots in (1), which are dropped entirely. Mark their E bases, the gates and S,Y. Every unmarked site retains its entire star from the 3-connected completion. It is not a marker pole. Every nonempty set of unmarked sites leaving at least three other sites thus has at least three distinct outside neighbors in the partial graph. Every kept slot is realized in full. The expansion is a subgraph of the actual physical body strictly below N, all nonanchors and unmarked anchors are full, all through menus are unchanged on their own slots, and every retained slot above J now satisfies the interval condition. Apply [marked slot loss](marked_slot_loss.md). There is a single payment for the two sets S,Y with arbitrary repetitions, as in Pass 566 §2. This is why applying the partial result to each side separately would lose the estimate.

Take \(B=B(J,\delta)\ge1\). For any \(L\ge4B\) the exceptional sides with \(n_i\ge L\) and \(r_i\le n_i/(2B)\) have total order at most \(4B(1+|S|+|Y|)\), by applying (2) to them and absorbing both variable costs. Since S and Y are sublinear, almost all sides therefore have a **positive fraction depending on the fixed test** of slots satisfying (1). This holds even if \(w_i/f_i\) is unbounded. The old-path portion inside E forces its order to grow. There is no assertion that the particular bases counted are on that portion.

In fact take the tests \(J=j,\delta=1/j\) for positive integers j. By diagonal choice there is a slowly increasing number of tests on which the conclusion holds simultaneously on the retained sides, losing only \(o(M)\) indices. Require also that \(n_i\ge 4jB(j,1/j)\) for every requested test by slowing that number further. Thus on each retained side there are uniformly diverging numbers of slots with uniformly diverging prices and uniformly vanishing **positive relative excess**. No lower bound for their fraction uniform in j is claimed.

## 2. Simultaneous private descendants

Apply [private rigid descent §1](private_rigid.md#1-menus-and-conclusion) to each of these actual slots. They have the required ordinary serial representation with unit count at most one more than the number of raw bodies. For \(L_p=\lceil\log_2(2p+2)\rceil\) this gives a genuine rigid body Q inside the slot with
\[
       p_Q,\ m_Q\ge p/L_p^b,\qquad
       \frac{e(Q)^+}{p_Q}\le C\left(\frac{e(A)^+}{p}+L_p^{-2}\right).
\]
Here \(m_Q\) is in its own opening, not a supremum over descendants. The bare version can be used as in [bare price descent](bare_count_prices.md). The comparison is strict inside the old parent body. Different selected slots on the sides are private except for possible common occupied endpoints. No copies or substitutions are used. In particular the interior volumes of all these descendants can be summed. They do not have to fit on one simple cycle.

There is a useful strengthening for branching **within** any resulting Q. Its simple rigid opening has \(n_Q\ge m_Q\) sites. Mark its two marker ends and delete every slot violating the same fixed test (1), marking both ends of every deleted slot. Writing r for their number gives
\[
                           n_Q\le B(J,\delta)(3+2r) .             \tag{3}
\]
Indeed the undiscarded edges again have full physical slots, and all unmarked stars agree with the completed skeleton. The partial comparison needs neither a bipolar exterior supplied by y nor a longest circuit comparable to the largest one in Q's derivation. In particular for \(n_Q\ge6B\), \(r\ge n_Q/(4B)\).

Combining (3) and private rigid descent gives arbitrary **fixed depth with growing branching**. Start with the simultaneously selected divergent weak slots. In their rigid descendants the minimum order tends to infinity. Use the same fixed tests and then a sufficiently slow diagonal in (3) to select uniformly many slots per descendant with minimum p tending to infinity and positive excess ratio tending to zero. Repeat for each fixed number of levels. Each child body is strictly smaller than the preceding rigid body, and at any level the open slots are private within their respective parents. Across different parents a shared old physical pole can be retained. The step needs only a large rigid opening, not a new bipartite core or a new common occupied rim. It does not force an infinite branch.

## 3. Stop all branches in a fixed price window

One can instead **fix** a test for the entire descent, to reach a finite exception class. Fix \(J\ge1\) and \(0<\delta\le a\) with a from private rigid descent. Use just these values of \(B=B(J,\delta)\) and \(r_i\). Choose a finite \(T>J\) so large that for every \(p>T\) private rigid descent applies to (1) and
\[
                         p/L_p^b\ge 8B .
\]
Take an actual slot satisfying (1). If \(p\le T\), stop. Otherwise in its selected rigid Q take **every** slot counted by (3) for the same test. There are at least \(p/(4B L_p^b)\ge2\) of them. Use each as a child. The process stops in the finite derivation. In fact the opening Q belongs to a raw body in the slot or to one of its descendants. Any next chosen opening lies strictly below Q in the tree of bodies. No hypothesis on the new price relative to the old one is needed.

Write r₀ for the number of starting slots from a disjoint bank of sides, and \(\mathcal I\) for all expanded slots of this forest. The number of stopped occurrences satisfies
\[
  \#\mathrm{stopped}
       \ \ge\ r_0+\sum_{A\in\mathcal I}\frac{p_A}{8B L_{p_A}^{\,b}} .      \tag{4}
\]
Indeed each internal node contributes its child count minus one to the excess of leaves over roots, and this is at least half its child count. The stopped slots form an antichain. Each has an ordinary raw interior and its actual price satisfies
\[
              J<p_A\le T,\qquad e(A)<\delta p_A .                \tag{5}
\]
In counting volume, the **open** interiors of all stopped slots can be counted disjointly. At a split, children of the rigid opening meet only at logical endpoints. An inherited old pole when present at a child of a raw decomposition is a pole of that child, never an interior site. This follows from the [real series and parallel decomposition](general_pole_geometry.md#physical-bodies-and-decomposition). The same holds on passing to the next opening. Each stopped slot contains at least \(p_A-1\ge \lfloor J\rfloor\) internal sites.

For a growing isolated family take all first slots counted in §1 on the retained sides. Then
\[
                 r_0\ \ge\ \frac{1}{2B}\sum_i n_i
                     \ \ge\ \frac{3}{8B(b_{\rm score}+1)}\sum_i f_i ,
\]
where \(b_{\rm score}\) is the fixed score bonus, unrelated to the exponent b. In particular the number of **private stopped slots at a fixed price window** is superlinear in M. Each has bounded physical order for fixed T by [the through-slot order bound](mixed_price_barrier.md#1-law-and-conclusion). One fixed physical type can therefore be repeated superlinearly on a subsequence. It may occur deep inside the original high y slots, with different local exterior tests and no common y of its own.

## 4. What this does and does not settle

For this test the absence of any allowable slot in (5) would exclude the entire isolated outcome. More generally, by (3) it would bound every rigid opening of a derivation below N by \(3B\). Neither T nor B has been evaluated, and (5) is a necessary exception, not a claim that the class is empty. Arbitrary growth of T with J is still allowed. The lower volume in (4) is consistent with an ambient graph of very large order. Repeated occurrences of one physical type do not by themselves give a common simple circuit.

In the same sides, [local congruence](local_congruence_gate.md) controls ordinary bare passages to each actual member of S. Pass 566 §4 also forces at most two S incidences or an S-to-S power path, possibly passing through y. Do not add two such passages at a repeated y on one circuit. A next test is to obtain a many-slot obligation on a prescribed simple route, or use the repeated **physical** stopped type to make a legal smaller comparison. The numerical [fan obstruction](no_raw_fan.md) cautions against using the menu alone.

[Integer controls](check_dense_private_descent.py) and [receipt](check_dense_private_descent.txt) exercise the side and rigid inequalities and the leaf count. They do not compute the constants or the stopped types.
