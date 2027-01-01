# Conditional circumference at unrestricted relative prices

1 January 2027 UTC. This is the main application of the three-edge method. It improves the [separate-price order bound](mixed_growth.md) to a circumference ceiling **without an upper bound on the logical order**, including at an unenclosed root. It uses [the nested linkage](nested_linkage.md), [short returns on a rail system](rail_system.md), [the one-group cut](price_passes.md) and [three independent positions on one circuit](unit_toll.md). As throughout, the result is a written implication conditional on the earlier ordinary-body inputs. It does not assert the required lower counts on every genuine menu.

## 1. Statement

Use an ordinary derivation strictly below the one-defect minimum N, allowing infinity. Let M be the maximum number of logical slots on a marker-free simple cycle anywhere in the derivation. Fix \(c>0\) and take a rigid opening X with a real cycle C of length at least \(cM\). Its completion G by the missing marker is simple and 3-connected. The marker has no price. Write \(A_e\) for the actual through menu of each real slot, \(p_e,d_e\) for its maximum and minimum, and
\[
                E_e=\max_{[a,b]\subseteq A_e}(b-2a)
\]
on integer intervals. Actual price one may be used alone where offered, with that restriction also used for the effective prices. Fix \(J\ge1,\delta>0\). Call an edge fixed if \(p_e\le J\) or \(E_e\ge\delta p_e\). The exact guarded alternatives of [relative interval slots §2](../astra63/relative_interval_slots.md#2-the-comparison) can also be included as described at the end.

**There are \(H_0,\epsilon>0\) and a finite upper bound on M under the following test.** Omit from the test any exceptional edges with both endpoints in a set of at most \(\epsilon M\) sites. Every remaining nonfixed edge, a member of F, has
\[
       p_e\ge H_0,\qquad
       |I\cap A_e|\ge |I|/2-\epsilon p_e
              \quad\text{for every integer interval } I\subseteq[1,p_e].   \tag{1}
\]
There is no bound on \(p_e/\min_{f\in F}p_f\), number of scales, star size, logical degrees or order of X. The constants depend on the fixed data and the cited ordinary estimates. Neither an exact half count nor an upper density estimate is assumed.

Equivalently, suppose to the contrary that \(M\to\infty\), exceptional sites number \(o(M)\), \(h=\min_{f\in F}p_f\to\infty\) and the losses in (1) are uniformly \(o(p_e)\). We prove a contradiction. Failure of all fixed choices supplies this denial by taking thresholds and M to infinity and tolerances to zero. Empty F is already excluded by [marked slot loss](../astra63/marked_slot_loss.md), after removing the exceptions and marking their ends. Every F price has \(d_e=o(p_e)\) and a unit change by the full-range count and genuine ordinary geometry.

## 2. Inputs with their uniformity

In the whole proof the fixed realization of a real support uses **true minima**, and physical prices inside separate tests may be selected afresh. All the subgraphs are in the same X. All references to simple cycles have the missing marker absent.

* In any connected real support L without bridges, of m logical edges and cycle rank \(g=m-|V(L)|+1\), for every \(P\ge h\),
  \[
                \sum_{e\in L\cap F,\ p_e\le P}p_e=O(m+gP).      \tag{2}
  \]
  Indeed take a uniform even subset and decompose it into simple cycles, at most g since they are edge-disjoint. On each cycle D the indicated sum is \(O(|E(D)|+P)\) by [the donor argument in price passes §4](price_passes.md#4-two-bounds-for-lower-prices). This uses the designated **subset** only, no assumption on the other edges on D. Each support edge occurs with probability one half. On C itself \(\sum d_e=O(M)\), and \(|F\cap C|=O(1+M/h)\) by [real cycle clipping](../astra63/clipped_routes.md#1-scope), without qualification on terminal paths.
* Suppose \(g=O(m/P)\), \(\sum_{e\in L}d_e=O(m)\). Take a private list of paths with distinct starts on L, ending at different sites of L or at z external labels, allowing coincident destinations but separate start and destination roles. Interiors avoid L and all labels, there are no L edges, and paths intersect only at common destinations. All path edges are fixed or in F of price at most P. Each path uses F. For path i write \(s_i\) for the largest dyadic floor of a designated price on it. If its logical length is \(o(s_i)\) uniformly then
  \[
                        \#\text{paths}\le 2z+o(m).              \tag{3}
  \]
  For \(z=o(m)\) this is [rail systems §5](rail_system.md#5-logical-application). For clarity on the additional z terms, put \(b_i=\sum_{e\text{ on path }i}p_e\ge s_i\). For positive arm excess at least \(\tau b_i\) with \(\tau\to0\) slowly and \(\tau h\to\infty\), at most one singleton per external label is lost in the even-set charge on that positive list alone. All others cost \(O(m/(\tau h))=o(m)\). On the remaining paths [the single-arm reduction](arms.md#2-two-reductions-on-the-price-of-one-path) selects a whole F menu of price comparable to \(b_i\), translated by a total of \(o(b_i)\) fixed minima. The [physical proof](rail_system.md#2-choosing-active-circuits) sets aside one mate per external label. After that step all actual external labels either have anchors on the unused portions or are paid by the common-cycle or junction tests. No other use of \(z=o(m)\) occurs. This gives (3).
* On the special support C with no cap, a list as in (3) of \(k=\Omega(M)\) with \(z\le k/100\) cannot have lengths uniformly \(o(s_i)\) either. If a sublist of at least \(k/2\) has \(s_i=O(M)\), apply (3) there with \(P=O(M)\) large enough, since \(g=1\). Otherwise one can pass to such a sublist with \(s_i/M\to\infty\) uniformly. Use [price passes §3](price_passes.md#3-prices-above-the-logical-scale) directly on C, paying one sole arrival per external label. After that loss the projection and changes there are independent of the number of labels. For the last assertion one may, at each one-bin label, pair the farthest starts instead of first setting one mate aside, or simply pay one further mate per label as in [common-window §5](common_window.md#5-all-private-returns-are-sparse). Either way \(2z+o(M)\) bounds the sublist. Thus the conclusion on C needs no control on the original path prices at the root.

Here is a further input for **normalizing the cycle rank**. In the conditions of [price passes §§2, 4–5](price_passes.md#2-keeping-only-a-part-with-no-specified-edge), let U be a domain of available edges with \(o(m)\) marked or missing reference sites and \(o(m)\) marks in total, full stars elsewhere. Suppose all available designations have price at most P, \(P\to\infty\), \(g=O(m/P)\), and L is 2-connected and has total minimum length \(O(m)\). Then one may reduce the upper cap to \(P/2\), keeping L or enlarging it to \(L'\), of length \(m'\ge m\), with an available domain having \(o(m')\) marks and missing sites. For an absolute-in-the-data \(K_1\) the new rank satisfies
\[
               g'\ \le\ g+K_1 m'/P,\qquad
               g'\frac{P/2}{m'}\le\frac12\,g\frac Pm+\frac{K_1}{2}.         \tag{4}
\]
Only edges from the current U are added to L. Indeed the added ears each cost at least \(\lfloor\eta P/2\rfloor\) for a **fixed** \(\eta>0\) in [the one-group proof](price_passes.md#5-enlarge-the-support-and-make-the-cut), and each increases rank by one. Take \(K_1=4/\eta\). The choice of \(\eta\) uses only the fixed data, the absolute donor comparison and a band ratio of two. The possibly larger implicit constants in the *incoming* bounds on g and on the total minimum length affect only the number of bins in that proof, not \(\eta\). Old edges outside U have their actual minimum as accounting length there. This is why the local price test remains uniform.

## 3. A largest admissible support

Choose a constant \(K_2>K_1+2\) and a sufficiently large fixed \(K_3\) covering the minimum bill on C and greater than \(2J(1+1/\delta)+2\) (decrease \(\delta\) to at most one). Let \(C_0\ge1\) be the marked bound for the fixed test, and take \(0<\sigma<10^{-7}/(1+C_0)\). These constants do not change later. In each denial choose a system **maximizing m** as follows.

* L is a 2-connected subgraph of X containing C, \(m=|E(L)|\), with \(\sum_L d_e\le K_3 m\).
* U is a subgraph of X with no exceptional edge, with a marked set Z of size at most \(\sigma m\) including all available marker ends. Every site off Z has its full G star. At most \(\sigma m\) vertices of L are absent from U. No inclusion of L in U is required.
* There is a cap \(P\ge h\) on F in U, with \(gP/m\le K_2\). Alternatively allow the single initial system \(L=C\), U equal to X minus the exceptional edges and Z the exceptional ends and marker ends, without a cap.

Such a maximum exists since m is a finite integer and the initial system is allowed for large members of the sequence. In particular \(m\ge cM\). Use one of the two types along a subsequence. In the capped type, \(g=o(m)\). The same holds on C. In either type the edges in \(L\cap U\cap F\) number \(o(m)\) by (2) or clipping. Add both endpoints to Z for this test only, writing \(Z_0\) for the enlarged set. Let \(B=V(L)\cap(V(U)-Z_0)\). Then
\[
        |Z_0|\le \sigma m+o(m),\qquad |B|\ge (1-2\sigma)m-o(m).
\]

Give F in U consecutive increasing levels according to their occupied dyadic bands, with numerical scales \(s=2^{\lfloor\log_2 p_e\rfloor}\). Apply [the nested linkage lemma](nested_linkage.md) to U with marks \(Z_0\) and base B. The linkage rank r there satisfies
\[
                         r\ge \alpha m,\qquad
                     \alpha=1/(4(1+C_0)).                      \tag{5}
\]
Indeed take a minimum separator to all available endpoints of F including the inward endpoints of F edges to \(Z_0\). Retain the components meeting the surviving B sites after deleting the marks and separator, with all their incidences to the deleted sites. The unmarked stars are full. No F edge is needed. Thus \(|B|-r\le C_0(1+|Z_0|+r)\) by marked slot loss. The three-neighbor property here and in all further such tests follows from the original G.

Use the fixed-\(\xi\) lemma with \(\xi=10^{-5}\). After orientation it gives \(k=\Omega(m)\) private paths of the following kinds.

* Disjoint B paths, with no external label.
* At least \(r/8\) arms to at most \(|Z_0|+\xi r\) labels, where \(z\), the number outside L, is less than \(k/100\) by (5).

The \(Z_0\) sites on L can occur only as final labels. All other available L sites are in B, so the interiors miss L. No L edge occurs, since any such path would be that single F edge and both ends would have been marked. For each path i there is a scale \(s_i\ge h/2\) and an available region \(U(s_i)\subseteq U\) **containing the whole path**, with no F price at least \(2s_i\). A true designated edge on that path has price at least \(s_i\). The regions are nested as \(s_i\) increases. Each has at most \(|Z_0|+r=O(m)\) marks and full original stars elsewhere.

## 4. Growing by a factor tending to infinity

On at least \(k/2\) of these paths, after subselection, the logical length is at least \(\kappa s_i\) for some fixed \(\kappa>0\). Otherwise a list of size at least \(k/2\) has relative lengths tending uniformly to zero. Use (3), or its initial version on C. The label allowance in (5) is small enough even after halving twice. For the initial version the two sublist estimates above require just \(k/4>2z\) when starting with k. Thus no new order dependence is introduced.

In the arm case put aside one path of **smallest scale** at every off-L label, before selecting a band. This costs at most z. Keep the long paths still available. Some band of scale s contains \(d\ge m/\sqrt{s}\) of them, since the sum of \(1/\sqrt{s}\) over dyadic scales above \(h/2\) is \(o(1)\). Choose all d from this band. Adjoin to L these paths, together with one set-aside mate at each used off-L label. By nesting all the new edges belong to \(U(s)\), including the mates. At an external label adjoin the mate and first arrival as one ear, and then any further arrivals as ears ending there. All new interiors are fresh when used in this order. Ordinary returns at a site on L need no mate. We get a 2-connected support \(L_1\) with
\[
        m_1\ge m+\kappa ds\ge m(1+\kappa\sqrt{s}),\qquad
        g_1\le g+2d,\qquad
        g_1(2s)/m_1=O_\kappa(1).                                \tag{6}
\]
For the last assertion \(s\le P\) in the capped case, so \(g\le K_2 m/s\), and \(g=1\le d\) initially. No choice of \(\kappa\) as a function of itself is required.

Keep \(U(s)\) as the new domain. Its \(O(m)\) marks are \(o(m_1)\). Every new site is present. Even omission of the **entire old** L costs only \(O(m)=o(m_1)\) sites. This is the point of allowing the growth step a cut of size comparable to the old support. Merely summing such cuts over an unknown number of price groups would be invalid.

## 5. Restoring the same constants

Start with cap \(P_1=2s\) and use (4) a fixed number of times sufficient to make the normalized rank at most \(K_2\), since its starting bound in (6) is fixed on the chosen subsequence. If the locally available F ever becomes empty, marked slot loss contradicts the \(\Theta(m_i)\) available support sites and \(o(m_i)\) marks outright. Otherwise the cap is at least h throughout. All these normalizations are made on real supports containing C. In particular each logical edge once charged was present in the original opening.

Here is the minimum-price audit both for \(L_1\) and after the normalizations. At growth and in any one of these fixed many passes, let \(m_i\) be the resulting edge count. The edges **added at that step** belong to a region whose cap P has \(g_iP=O_\kappa(m_i)\), by (6) or (4). By (2) their F maxima total \(O_\kappa(m_i)\), hence their F minima total \(o(m_i)\). This is uniform at each fixed pass. The original L has total minimum \(K_3m=o(m_1)\), and even if all these old edges are charged again at that fixed cost the total is \(o(m_i)\). Add the preceding step bills using the nondecrease of \(m_i\) and the fixed number of steps. The remaining new edges are fixed. Choose positive intervals on those of price above J and minima on all others. Summing the negative cycle excess inequality over decompositions of a uniform even subset gives
\[
                          \sum_{L_i} d_e
                           \le J(1+1/\delta)m_i+o(m_i).
\]
Indeed the fixed expensive edges pay at least \(\delta d_e\), and every edge occurs with probability one half. This verifies the needed \(O(m_i)\) hypotheses for (4) along the way and **the original** \(K_3\) at the end. No price bound is inferred at a shared joint traversed twice.

At the final pass all marked and missing counts are \(o(m_i)\), the price cap and normalized rank obey §3 and the fixed minimum bound has been restored. This is another admissible system with strictly more than m edges. It contradicts maximality. In particular we have made just one enlargement and finitely many normalizations in the denial sequence. There is no appeal to uniform little-oh estimates along a growing number of applications. This proves §1.

## 6. What the result replaces

At a realizing opening of an unbounded M, necessarily rigid, use \(c=1\). For the [moving-window comparison](../astra63/relative_interval_slots.md#7-half-density-on-moving-windows-suffices) under the **full-range** hypotheses (1), exact integer half is unnecessary. The low threshold and fixed comparison still come first. It suffices to impose the odd-window version with loss \(\epsilon' p_e\) at lengths above \(\epsilon' p_e\), for sufficiently small fixed \(\epsilon'\), by dropping at most one site or using trivial loss on shorter intervals. The conclusion bounds M, not the total number of sites in every partial marked graph.

One can include a fixed alternative with an exact [guarded donor interval](../astra63/relative_interval_slots.md#2-the-comparison) \([l,u]\) as there. In marked loss perform the actual guarded replacements, checking the open order at each slot. In the rest of the proof keep L at **original minima**, and keep every donor exterior, original clipping and high-translation test on the original system. In the whole-arm calculation for (3) only, allow the indicated exact interval alone on these extra fixed edges. Its restricted maximum u has positive signed margin at least \((1-2/\theta)u\), where \(\theta>2\) is the fixed donor ratio. The interval has a unit and linear excess cardinality, and the signed lower estimate needed in [arms §2](arms.md#2-two-reductions-on-the-price-of-one-path) follows immediately from that margin. Thus that calculation, with the sum of these restricted maxima in b, still selects an actual F edge. The costs fixed on other edges are actual choices. In the cycle inequality for the minimum bill one only needs the original \(d_e\le l\). Decrease the common positive coefficient and choose the constants of §3 accordingly. No comparison menu needs to be installed on a rail.

The unrestricted conclusion remains conditional. In particular the full-range approximation on an arbitrary slot is not established by the theorem. The [one shared scale](common_window.md) also admits shifted nominal intervals with a positive excess margin. Extending that nominal formulation to arbitrarily many relative scales would require additional work. There is no numerical first-failure bound and no transfer here outside the separate logical-to-physical comparisons.
