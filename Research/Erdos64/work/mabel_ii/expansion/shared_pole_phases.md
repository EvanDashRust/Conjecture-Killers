# Small-circumference blocks by repeated-pole phases

2 January 2027 UTC. We group **all** descendants retaining the same pole above a fixed price threshold, rather than charging a new route through that pole at every branch. A paid move per phase is enough. The number of choices in a phase is paid at the *drop in the actual through maximum*, using [the contact count](radial_contact_volume.md). The argument permits general two-cuts with either pole shared arbitrarily often.

## 1. Bound on all small blocks

Use the setting of [the common volume estimate](shared_shadow_volume.md#1-statement). Write G for X or for the logical graph described below. S is nonempty and \(s=|S|\). Every simple path in \(G-S\) has length at most L, where \(L\ge3\). Set
\[
                W=\ln(2L),\qquad V=\ln(2+W),\qquad
                c=\lceil\sqrt L\,W\rceil+2.
\]
For **any** list of b distinct blocks B of \(G-S\) of circumference through c, including bridges,
\[
             \boxed{\quad \sum_B |B|
                   \ \le\ (s+b)\exp(C\sqrt L\, V) .\quad}        \tag{1}
\]
We count lengths here in G. The result requires [the aggregate contact test for a pole](radial_contact_volume.md), [the volume of incomparable rigid skeletons](shared_shadow_volume.md) and their stated inputs. We can always cap c additionally by \(L+1\).

For the logical version G is simple, with links realized by genuine private expansions at physical order through \(2N\) in a simple dyadic-free graph X. Use the strict one-defect comparison below N. Each link consists of its real through passages, at least one. Its nonempty open components each meet both poles and all internal stars are full, as are those at every anchor off S. All physical link prices are through \(H\le(2L)^A\) for a fixed A, and constants may depend on A. Taking single edges recovers the physical case.

Here are the details for using the volume estimate in this formulation. A component outside a logical cut containing S, with all private open material on links incident to that component, gives a whole physical component off the same cut. Thus the component count holds in aggregate also after adding further cuts. In [the shadow construction](shared_shadow_volume.md#2-restoring-the-full-physical-support-at-each-logical-test) perform the block, entrance, omission and tree operations in G. For every restored logical open set include also **all** open material in X of the original G links meeting that set. Distinct nonadjacent supports still have disjoint restorations, every logical contact is a genuine outside neighbor and all open stars are full. Count heavy incidences on this enlarged physical support. A projected power between labels costs at most \((L+2)H\), since it avoids S internally and projects to a simple G passage. The light-side restoration at strict order still excludes every attachment hanging at one actual joint, and yields full private expansions at the same physical cap \((L+2)H\). The logical path budget of the skeleton is unchanged. This proves the same shadow bound
\[
            \sum_T |T|\le (s+f)A_0,\qquad
            \ln A_0=O(W+\sqrt{cW})                             \tag{2}
\]
for any f incomparable rigid nodes in the indicated blocks. Omissions at a logical joint of course concern only edges incident to marked poles. The [logical contact count](radial_contact_volume.md) uses the same convention for physical projections and logical movements.

## 2. Unpriced branching overhead

Root the reduced decomposition of each nonbridge B at a real edge, called its entering edge. A node occurrence has two poles x,y of the entering edge and a genuine rooted side N including these poles but excluding the entering edge and its represented side. Besides real edges, the non-entering links of this node represent exactly its child occurrences. All lengths in this decomposition are G lengths. Let \(p(N)\) be the maximum length of a simple x,y path in the rooted side. Each price is through c by closing with a genuine outside path. Occurrences also have depth \(O(c)\) by the [leaf-to-leaf argument](shared_fan_packing.md#2-a-linear-payment-for-lost-sites-in-a-bounded-degree-graph). The price does not increase on descent, since each link lies on a common cycle with the entering edge. On leaving a polygon or rigid node it decreases strictly, since that cycle contains a third link. No two bundles are adjacent.

For f incomparable occurrences, across all the blocks, the number of children in aggregate plus the number of sites in the f skeletons is at most
\[
                           (s+b+f) A_1,\qquad
                   \ln A_1=O(W+\sqrt{cW}) .                    \tag{3}
\]
Use (2) and the polygon bound c, counting bundles at two sites. For the children delete S, the b or fewer block entrances and every site of the f skeletons. Each child has a nonempty open part by the reduced conventions in a simple graph. These parts are disjoint in one block, and attach only at the deleted poles. The block entrance cut prevents communication between different listed blocks. A child whose open part hits another block's deleted entrance can instead be charged to that entrance in its block. The total such memberships are \(O(b)\) by the block incidence forest. If deleting a skeleton site from a different block hits a child inside B, the same forest on all deleted sites and listed blocks charges at most the total deleted count plus b further hits. Every other child pays a different component in the physical component count, using the restoration just stated. A repeated parent pair on a bundle therefore requires no degree bound. For an arbitrary list of f occurrences the same estimate holds on increasing \(A_1\) by \(O(L+1)\), by grouping according to depth. If a site being deleted occurs in many skeletons, this is only an upper count of the cut.

The child count proof applies also to any antichain of occurrences whose **pole lists** have total union of size q. Delete those poles instead of parent skeletons. Their count is \(O(s+b+q)\), with the same \(O(b)\) exception for entrances. Here different occurrences within a block have disjoint open parts and cannot use another's poles internally. Across different blocks one may first put all listed block entrances aside. A pole in another listed block lying inside an open part is either already an entrance or can be charged as an extra incidence in the block–site forest on the q poles and b blocks. This costs \(O(b+q)\).

## 3. High choices within one price band

Within \(t\le p<2t\), t a power of two including one, call a child high if its price is at least t. Real edges do not count as children. A route through two high children on an entering-edge circuit would yield a through price at least \(2t\) by the disjoint interiors. Thus a polygon has at most one high child. If there are at least two high children at a node, exactly one of these descriptions applies.

* In a rigid node, there are just two and their links and the entering edge form an independent three-edge cut.
* The high links all meet one common pole x of the entering edge. This includes a bundle, where either pole is available.

Indeed two high links meeting one another or the entering edge would lie with it on a cycle unless all three meet at one site. Delete the shared site of two and use a path in the 2-connected remainder through the third edge. For independent edges apply [the three-edge test](../../astra63/three_contact_marks.md#2-the-prescribed-edge-test). A fixed pair of edges can be in at most one three-edge cut by symmetric difference. If a high link meets the entering edge, every other high link must meet it at this very pole.

Follow unique high children for free. At a split of the first kind make a single binary move. At a split of the second kind, start a phase with pole x. Descend through **all** high children retaining x, continuing on the same rule as long as at least one such child exists. Whenever one such child exists, every high child retains x by the preceding classification. A phase therefore has a well-defined antichain of terminal occurrences M with poles x and \(u_M\). These occurrences are inside the phase root N with poles x,y. Their own high children, if any, all drop x. A complete transition chooses any such terminal M. Its drop is
\[
                              \delta=p(N)-p(M)\ge0 .
\]

For a fixed collection of f incomparable phase starts in this band, with their poles specified, the number of possible terminal occurrences with drop at most D, \(1\le D\le 2c\), is at most
\[
                 (s+b+f)\exp\!\big(Cg(D)\big),\quad
     g(D)=\ln(2+D+W)+\sqrt{D\ln(2+D+W)} .                       \tag{4}
\]
Indeed inside the N side with x deleted, **every** simple path from y to \(u_M\) has length through D, including the trivial case \(u_M=y\). Such a path cannot use M internally, since M attaches just at x and \(u_M\). It appends the full maximizing path in M and remains a simple through passage at N. For different targets in N choose one witnessing M per target. Their genuine tails through the corresponding occurrences to x are disjoint except at x. Apply [the aggregate version of the contact count](radial_contact_volume.md) with these roots and endpoints. It charges S, entrances of the b blocks, the f phase pole pairs, and the indicated D. Repeated terminal occurrences at an identical target need not have disjoint approaches to it. Pay their multiplicity by the final antichain calculation in §2 using the now counted pole list. The required connectivity of the y side after removing x follows from 2-connectivity on adding the entering edge. The deleted x removes that edge too. This proves (4).

## 4. A single simple path pays for the transitions

Consider a descending ray, meaning a finite root-to-node path. At its current occurrence we have entered at one pole. The path constructed so far meets no other site of the current open part, and may already have visited the other pole. In the latter case call that other pole forbidden. The path is in B, not in an enlargement. An unpaid move can always retain this invariant. In a polygon or rigid node use the connected graph without the entering edge, also deleting the forbidden pole if present. When a pole is forbidden this just uses connectivity after removing one site from the skeleton. Stop on first reaching an end of the chosen link, trivially if already there. The path need not use that link. Lift these steps through their private expansions. At a bundle keep the current entrance. If the forbidden pole is dropped the next child has no forbidden pole.

For a binary move of the first kind, start on the entering shore of the three-edge cut. Both shores are 2-connected and have three distinct endpoints by [the three-edge shore argument](../../astra63/general_pole_geometry.md#nonplain-steps-and-the-possible-third-edge). Go to the sibling end avoiding the chosen end, cross the sibling at maximum, then go to the chosen end on the other shore avoiding the other original pole. Enter there. The price paid is at least t, and neither chosen pole was used earlier.

For a phase, inspect the first chosen high link and use one different high sibling. We pay on this first move only.

1. In a bundle, if neither pole is forbidden, choose the current entrance as x. Cross the sibling from x and enter the chosen child at the other pole, now forbidding x.
2. In a rigid node suppose we are at x. Cross the sibling to its other end and reach the non-x end of the chosen link avoiding both original poles, possible by 3-connectivity. Enter there forbidding x.
3. In a rigid node suppose we are at y and x is available. Reach the sibling's non-x end avoiding x and the non-x end of the chosen link, again by 3-connectivity. Cross the sibling to x and enter the chosen link there. There is no forbidden pole in the chosen child.
4. When x is already forbidden omit the payment and advance for free. In a bundle with a forbidden pole choose it as x.

In each paid case cross the sibling by its genuine maximizing passage, earning at least t. For the rest of the phase use unpaid moves retaining x. The only possible forbidden pole is x itself. The next high move after the terminal, if any, drops x. A new phase starting immediately at that terminal must therefore use the other pole and can be paid. If there is an intervening unique high move it drops x, and a binary first-kind move always ends fresh. Thus omission on account of a forbidden pole is needed at most once per band. This last detail rules out repeated charging at the same already visited vertex.

A ray can stop inside a phase, either at its final desired node or to take a child below the band. For counting, finish that phase arbitrarily to a terminal below the stopping node, and record the actual stopping depth. For the path construction skip the payment of this final incomplete phase and follow the actual moves for free, never following the artificial continuation. This costs at most one further omission per band. Changes to lower bands are unpaid. These rules inductively give **one** simple path, of length at most L. There is no need to close it through one of its used poles.

## 5. Cost of one ray

List the binary moves and phases as events i in chronological order, including possibly completed final phases. Denote the starting prices by \(p_i\). For a phase use its full counted drop \(\delta_i\), for a binary event put zero. We have
\[
          \sum_i p_i=O(L),\qquad \sum_i\delta_i\le c,\qquad
                         \sum_i i\delta_i=O(L).                    \tag{5}
\]
The price at a paid event is less than twice its contribution in §4. Omissions cost at most four times the sum of distinct band thresholds, which is \(O(c)=O(L)\). Drops telescope by monotonicity since even the terminal of an artificially finished phase has price at least t and the next band's child has price less than t. Thus \(\sum_{j\ge i}\delta_j\le p_i\), proving the weighted bound.

There are \(O(\sqrt L)\) events. Indeed among successive starts with price at most \(\sqrt L\) there are \(O(\sqrt L)\) nodes since two consecutive descents drop at least one in price. Use (5) for the others. Let \(D_i\) be the smallest power of two at least \(\max(1,\delta_i)\) at each phase. We still have \(\sum D_i=O(c)\), \(\sum iD_i=O(L)\) over phases, since our c is at least \(\sqrt L\). Then
\[
                         \sum_{\rm phases}g(D_i)=O(\sqrt L\,V).      \tag{6}
\]
At \(D_i>W^3\) use \(g(D_i)\ll\sqrt{D_iW}\ll D_i/W\) and sum. At \(D_i\le W^3\) use \(g(D_i)\ll V+\sqrt{D_iV}\). In summing \(\sqrt{D_i}\) the first \(j_0=\lceil\sqrt L/W\rceil\) event positions cost \(O(\sqrt{j_0c})=O(\sqrt L)\) by Cauchy. For the rest use Cauchy with weights i. The harmonic sum from \(j_0\) to \(O(\sqrt L)\) is \(O(V)\), giving \(O(\sqrt{LV})\) for those square roots. This proves (6).

## 6. Counting without paying S anew at every branch

Describe a ray by its successive bands, the number of events in each and each event type. For phases also give the pole out of two in a fixed order, and D from §5. For the last phase in each band indicate if it was finished artificially. Give the actual stopping depth at each band end. This costs \(O(W^2)\) bits besides \(O(V)\) bits per event, since there are \(O(W)\) bands, \(O(L+1)\) possible depths and \(O(W)\) possible D's. Thus there are at most \(\exp(O(\sqrt L V))\) descriptions. Retain only descriptions actually arising from rays, so all obey (6).

For a fixed description count the set of possible current occurrences, without multiplicity. Start with the block roots. At first entry into any fixed band the possible nodes form an antichain in each block, since there is only one first entry along a chain. Take unique high continuations up to the prescribed next event. This does not multiply the count or destroy incomparability. A binary transition costs a factor two and a phase costs (4), each replacing a start with an antichain below it. If the last phase in the band was finished artificially, move each of its terminals back to the recorded depth, giving at most one ancestor per terminal. At an ordinary band end along unique high continuations the recorded depth likewise specifies at most one stop, allowing the stop before a next event.

Across a change of band include all possible children of these stops subject to the prescribed new band. Use (3) with its polynomial enlargement for arbitrary lists. The possible entries again form an antichain. Track the number of possible current occurrences **plus \(s+b\)**. Then each use of (4) multiplies this quantity by at most \(\exp(O(g(D)))\), and (3) by \(\exp(O(W+\sqrt{cW}))\). S enters just once as an initial summand. Binary transitions and unique continuations cost at most a constant per event. The \(O(W)\) changes of band cost in total on the logarithmic scale
\[
                          O(W[W+\sqrt{cW}])=O(\sqrt L).
\]
Together with (6) this bounds the number of possible end nodes by \((s+b)\exp(O(\sqrt L V))\), even after summing descriptions. Apply the arbitrary-list version of (3) once more to count their skeleton sites, which cover all block vertices. Add the bridges directly. This proves (1).

The argument bounds early small blocks of a deletion procedure. Its use for arbitrary physical paths is separated in [the transfer](shared_phase_volume.md).

[Finite controls](shared_pole_phases_check.py) and [receipt](shared_pole_phases_check.txt) test the entrance rules, common-pole alternative, actual terminal drops and the weighted count.
