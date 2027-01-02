# Fixed-width renewal at the receiver's own price, independently of order

2 January 2027 UTC. This addresses the **subpower** price alternative of [Vivian 996 §5](https://github.com/EvanDashRust/Conjecture-Killers/blob/890005e2/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-996.md). The earlier [cheap consecutive result](../../astra63/cheap_consecutive_prices.md) and [linear start count](../../astra63/linear_consecutive.md) announce even stronger results on their respective dependencies. Here we give a separate proof of the top-confinement exclusion with a short list of local inputs. It works in the physical price coordinates of the one root. In particular we need no diameter theorem, no subpower price versus order comparison, no global logical scale, no mesh estimate and no asymptotic detour ratio. We use the binary choice idea of [cheap paired runs §4](../../astra63/cheap_paired_runs.md#4-entropy-on-the-actual-minimum-coordinates) with a stop chosen so **one dyadic** suffices for all terminal choices at that stop.

## 1. What the local inputs give

Use a true ordinary 2-connected simple dyadic-free body X of strict order below the numerical one-defect cutoff N, with two bivalent terminals and every other degree at least three. Its **unshifted** price set is A and \(p=\max A\). For every fixed positive integer W, for constants \(\delta_W>0,P_W\) independent of N and the order of X, we have at \(p\ge P_W\)
\[
             \boxed{[l,l+W]_{\mathbb Z}\subseteq A
                                 \quad\text{for some } l\le(1-\delta_W)p.} \tag{1}
\]
Use exactly the following inputs at fixed parameters, including the comparison conditions in their proofs.

* [Ordinary physical decomposition](../../astra63/general_pole_geometry.md#physical-bodies-and-decomposition) with its genuine slots, joins and independent movement menus. The local geometry at arbitrary degree, the [unit change](../../astra63/spare_unit.md), [one or two at disjoint marks](../../astra63/two_mark_step.md), and the three-edge criterion are used. No multiplicative margin in an opening is required.
* [Ordinary length count](../../astra63/linear_terminal_unbounded.md#1-statement) and [ordinary two-track count](../../astra63/ordinary_two_tracks.md#1-statement), with their absolute constants on strict actual pieces. We recall the needed instances below. [Mixed unit and even columns](../../astra63/mixed_aligned.md#counting-lemma) is a finite test.
* The [bounded private lemma](finite_private.md#1-local-lemma) at each **fixed** number of units, and [the bounded-slot marked test](radial_rank_cutoff.md#3-two-finite-order-functions) with a **fixed** maximum cap. In particular, with at most the two marker ends damaged a rigid atom using only slots of maximum at most J has bounded order depending only on J. The three-neighbor condition is in the original simple 3-connected skeleton with just the marker opened. A parallel decision has only two alternatives. This use of fixed slots includes the indicated finite and limiting inputs. It is not an assertion that a finite search was evaluated.

Here and below take constants from the stated local implications, never by bounding p by N. For any fixed j, a raw of sufficiently large maximum contains a price interval of width j. Apply the private lemma on the raw itself, with its two poles marked. Any simple through path visiting an open vertex of the output traverses between both contacts and permits all the changes with the same exterior. Such a path exists by 2-connectivity. This proves just the unlocated interval assertion. We apply it first at W and later at a different, larger fixed integer. The first threshold has no dependence on the second.

## 2. Movements paid by width

At a parallel or rigid node use the actual menu V of costs **outside** a distinguished nonbare slot g on routes going through g. In the parallel case \(V=\{0\}\). At a rigid node the two marked links are the incoming marker and g. The total of two disjoint tracks between their ends in either pairing gives V, with a trivial path at a common site. All prices of g extend by every such cost. We have with an absolute C
\[
                   \max V\le C(1+\operatorname{diam} V).          \tag{2}
\]
If every other nonbare slot is individually compatible, this follows directly from [the two-track theorem](../../astra63/ordinary_two_tracks.md#1-statement), since a set of different integers has cardinality at most its diameter plus one. This calculation maximizes the **outside total**, irrespective of the maximizing route of the parent.

Otherwise the incompatible slot is unique. It completes a three-edge cut with the two marks, including a possible singleton shore at their common end of degree three. A circuit using both marks must omit the third edge. The two tracks are then independent turns inside the shores, one trivial if a singleton. In a nonsingleton shore at most three sites lose incidences and the two passage ends are distinct. Apply the one-path count there. The maxima add and their diameters add, giving (2). These are the [physical instances in the movement proof](../../astra63/ordinary_two_tracks.md#5-conclusion-and-ordinary-movement-menus). In particular the marker itself never contributed a price.

For a chosen raw child inside g, include all actual flanks in g in the movement U, so that every child price extends by every choice in U. The joins cost at most two plus the number of other raw terms. Each such term has a unit change, and maximum bounded by an absolute multiple of its diameter by the one-path count. The movement is plain when the decision is parallel and the selected alternative has just this one child. Then \(U=\{2\}\). Otherwise a change of one or two exists by [the nonplain comparison](../../astra63/general_pole_geometry.md#nonplain-steps-and-the-possible-third-edge). Thus
\[
                \text{nonplain}\quad\Longrightarrow\quad
                       \max U\le C_1\operatorname{diam} U        \tag{3}
\]
with absolute \(C_1\). These arguments apply to the selection of **any** child, without assuming it carries the price of its parent. Along a descent the sum of all the movements and any last terminal choice is genuinely available, so their diameters also add.

## 3. A tree stopped by actual extension cost

Suppose (1) fails along a sequence \(p\to\infty\) with all width-W starts greater than \(p-L\), where \(L=o(p)\). Choose a fixed integer \(J_0\ge2\) so that any raw of maximum above it has an interval of width W. Call those raws rich. Take the root and descend only to rich children. At a visited occurrence Y let f be the sum of the **minimum** movements on its branch, let \(p_Y\) be its maximum and let \(U_j\) denote the movements already used. The root is rich. With any width-W start in Y held at that one value, take the earlier flanks at minima and at maxima. We obtain
\[
               p-L<f+p_Y\le p,\qquad
                 \sum_j \operatorname{diam}U_j\le L .             \tag{4}
\]
In particular (3) bounds all nonplain movement maxima **together** by \(C_1 L\) on this history. In applying (4) at a new rich child its entering step is already included.

Before \(f\ge3p/4\) a slot consisting only of nonrich children has at most \(W-1\) children. Indeed if there are t terms with \(t\ge W\), use one unit pair at each of W of them and minimize the others. There is a width-W start at most \(W J_0\) above that slot's minimum, including all joins in the minimum itself. Every V choice extends this start, with earlier cost f. Its minimum extension exceeds \(p-L\), so the diameters of V and of the slot are each at most \(L+WJ_0\): one may maximize both while keeping f. Thus \(t\le L+WJ_0\) by the ordinary units. The slot maximum is at most \(t(J_0+1)+1\), and \(\max V=O(1+L+WJ_0)\) by (2). Consequently even their sum with f is at most \(3p/4+o(p)\), a contradiction. This applies also to a parallel alternative. Hence all such slots have maximum at most the **fixed**
\[
                             J=W(J_0+1)+1 .
\]
If there were no rich child at all, the atom bound of §1 would give bounded \(p_Y\), impossible by (4). Thus the following rule always continues.

* If some rich child enters on a nonplain movement, keep one such child.
* Otherwise the node is parallel. Keep every alternative with a rich child, descending to its sole raw. If both are kept call this a fork. If just one, the opposite menu has maximum through J.

Stop on first reaching \(f\ge3p/4\). The tree is finite by strict physical descent. The preceding proof rules out termination at any other node, and the policy is fixed before any random choice. By (3)–(4), at a stopped Y
\[
                 3p/4\le f\le 3p/4+2+C_1L,\qquad
                            p_Y=p/4+o(p).                       \tag{5}
\]
Throughout, constants in the error terms are uniform over the tree. Neither the number of nodes nor any physical order is a coefficient here.

## 4. One ray with few forced decisions

At each fork independently choose one of the two branches with equal probabilities. At any visited node Z use the translated terminal set \(T_Z=f_Z+A_Z\) with \(f_Z\) the above accumulated minimum. These sets are nested down every ray. Fix an integer \(x\in[1,p]\). At any fork whose parent is Z, call the choice forced for x if exactly one child contains x in its translated set. A ray reaching its stop Y with \(x\in T_Y\) and passing at least t such choices has probability at most \(2^{-t}\). This follows by conditioning at the successive forced forks, since each must choose the unique child, regardless of how the nonforced decisions were reached. Thus some ray simultaneously has fewer than \(t=\lceil 2\log_2(2p)\rceil\) forced choices for every \(x\in T_Y\).

Fix this ray. For \(a,b\in A_Y\) and an earlier fork Z, if
\[
                    a+b+2(f-f_Z)=Q\quad\text{is dyadic},       \tag{6}
\]
then the fork is forced for \(x=f+a\). Indeed \(f+b\) is already retained down the chosen child. If \(f+a\) were also retained in the other child, the two true traversals in the two alternatives of Z would have respective lengths \(f+b-f_Z\) and \(f+a-f_Z\), giving that simple Q-cycle. They have disjoint open parts. The comparison does not place the two options inside Y simultaneously. This is the only probability argument used here.

## 5. A single power in the reflected prices

On this ray there are \(o(p)\) nonplain steps with summed minimum cost \(o(p)\), by (3)–(4). In the coordinate interval \([0,f]\) of distances backwards from Y, the run of positions from plain steps has step two, broken by these nonplain portions. Each earlier node Z sits at distance \(f-f_Z\).

Choose a fixed dyadic \(S>J\), at least eight, and integer \(B>14S+100\). Every consecutive B plain positions without a nonplain interruption contain a fork. Otherwise all their opposite alternatives have maximum through J. A nonunit opposite has two actual unit leads, and its two poles have one incidence each. Identifying them inside the alternative gives an even power of at least four by strict comparison. A common neighbor prior to identification is impossible by the one-joint test or the degree of that neighbor. The opposing alternatives at two different plain steps together with the two real tracks of leads give the pricing in [the mixed aligned lemma](../../astra63/mixed_aligned.md#counting-lemma). The bound without type B columns there, with zero uncovered positions, would give \(B\le8S+6\). The required alternatives are exactly the ones omitted on the ray.

Now fix \(R=10B+20\), after the choices of the earlier fixed thresholds. The unlocated interval assertion at Y gives every integer \([a_0,a_0+R]\) at large p, since (5) makes \(p_Y\) unbounded. Independently \(|A_Y|\ge c p\) for some fixed \(c>0\) by the ordinary length count, since only the two ports are deficient. Choose **one** dyadic Q between \(0.6p\) and \(1.2p\). For every \(b\in A_Y\) the entire real interval
\[
             I_b=[(Q-b-a_0-R)/2,\,(Q-b-a_0)/2]
                             \ \subset\ [0.03p,0.61p]           \tag{7}
\]
lies inside \([0,f]\) at large p, by (5). Each of its integer positions h gives a real price \(a=Q-b-2h\) in that fixed list of \(R+1\) prices.

Discard b if \(I_b\) meets any closed nonplain distance portion. A portion of length u excludes at most \(2u+R+2\) possible integers b, by (7). Thus this removes only \(o(p)\) choices. Each remaining \(I_b\) contains B consecutive plain positions and hence a fork Z. With \(h=f-f_Z\) this gives (6). At least \(cp/2\) different b remain. For some **one** a in the fixed interval this forces at least \(cp/(2(R+1))\) different forks for the same \(x=f+a\), since for fixed Q and a each fork can account for only one b. This contradicts §4. It proves (1).

## 6. A fresh bank for all diverging maxima

For an ordinary two-contact serial slot with true minimum d and maximum p, with \(d=o(p)\), the conclusion (1) holds with a possibly smaller positive \(\delta'_W\). If a nonbridge term has maximum above \(p/(4W)\), use (1) and minimize all other terms. Its start in the sum lies at most \(p-\delta_W p/(4W)\) because the other choices cost at most their maxima. If no such term occurs, at least W terms must occur for large p since all extra joins have cost at most d. Thus W unit changes among them give a start through \(d+p/4\). There is no assumption on the ratio of true order to p.

Take the [physical pairing of Vivian 991](https://github.com/EvanDashRust/Conjecture-Killers/blob/890005e2/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-991.md) with its real connector c and disjoint branches i,j. Orient by \(P_i\ge P_j\to\infty\). Assume \(d_j=o(P_j)\) and \(2d_i+c=o(P_i)\), with true maxima and minima. For **each fixed** \(W_0\) choose a bank \([l_j,l_j+W_0]\) in j by the serial conclusion. The no-renewal inequality of Pass 991 would give
\[
              (1-\delta'_{W_0})P_j\ge l_j>
                                    P_i-2d_i-c+W_0 ,
\]
impossible at large \(P_i\). Thus a forbidden window reopens, of width \(W_0+2\) in the comparison's boundary convention. The statement holds uniformly when both maxima are subpower in N. A slowly growing width can also be requested by diagonal selection, with no specified rate. This does not provide a new full-star owner or rule out the possibility that all higher prices lie on a low hull.

[Controls](bank_all_prices_check.py) and [receipt](bank_all_prices_check.txt) cover movement widths, simultaneous exclusions, the forced-direction count and the window inequalities. The quantitative dependence of the local marked bound and the two-track estimates remains external to those checks. This is a separate proof of the renewal step with local constants and no evaluation of a numerical threshold.
