# A power beyond square-root interval width at the full terminal price

2 January 2027 UTC. We use [the two-link geometry](shared_rigid_marks.md). In a long chain of ordinary bodies the maximum of a continuing child can nearly exhaust the parent price. Merely counting the varying decisions would allow a quadratic loss in the available interval width. Large rigid steps pay a growing width increment. The remaining long parallel runs either contribute overlapping intervals from the **earlier** decisions, or produce smaller true bodies without decreasing the maximum-to-width ratio by any fixed power.

## 1. Statement

Let N be the numerical one-defect comparison cutoff. Use any finite simple 2-connected dyadic-free G of order at most n and **strictly below N**, with two specified bivalent ports, all other degrees at least three. Let m be the maximum length of a simple path between the two ports, d their distance, and w the greatest width of an interval of consecutive integers among the prices of **all** these paths. Width counts steps, so an interval of width one has two elements. Take a fixed \(a>0\) and \(m\ge n^a\).

Use the rank, cheap unit, block, embedded loss, physical cycle and path-cover inputs of [the rigid test](shared_rigid_marks.md#2-setting-for-a-rigid-occurrence), including the local three-path [ladder slab](expander_ladder_slab.md#1-a-local-graph-lemma). Also use the [physical body decomposition, nonplain advance and opposing branch](../../astra63/general_pole_geometry.md#physical-bodies-and-decomposition), [ordinary unit step](../../astra63/spare_unit.md), and [mixed aligned count](../../astra63/mixed_aligned.md#counting-lemma). Only the local portions of the decomposition argument are needed. We do not use a bound on skeleton orders, its price margin, or an evaluated finite threshold.

There exists \(\delta=\delta(a)>0\) such that for all sufficiently large n,
\[
         \boxed{\qquad
             \max\{\Delta(G),\,d,\,w/\sqrt m\}\ \ge\ n^\delta .
                \qquad}                                         \tag{1}
\]
In particular at subpower maximum degree and subpower distance the actual menu contains an interval of width at least \(m^{1/2+\delta}\), decreasing \(\delta\) if needed. This is at the full terminal maximum. It need not be an interval near any particular fraction of m. A statement at a prescribed cap far below the maximum does not follow.

We argue by contradiction. A failure would give a sequence with
\[
                \Delta(G),d=n^{o(1)},\qquad
                      w\le\sqrt m\,n^{o(1)} .                    \tag{2}
\]
Indeed one may take successively smaller fixed exponents in a denial of (1). All small powers below are fixed before passing to large n. Each tested body is a genuine subgraph of the initial G. Polynomial scales and subpower losses refer to this same original n.

## 2. The width tree and low-cost advances

Fix an ordinary body under test, initially G. Denote its maximum by M and width by W. During the argument assume
\[
     M\le m,\quad W\le w,\quad
                M/W\ge (m/w)n^{-o(1)} .
                                                                    \tag{3}
\]
Thus \(M\ge n^{a/2-o(1)}\), \(W\le \sqrt M\,n^{o(1)}\). Its minimum is subpower by the initial assumption or the true exterior at a proper descendant. We will keep (3) through a bounded number of passages to smaller bodies.

Take a maximizing ordinary path and its tree of visited bodies in the physical decomposition. At node t write \(M_t,W_t\) for its maximum and largest interval width. Each child is a visited nonbridge body in a series slot of the traversal. Its whole price list is available with fixed exterior, with the choices in the different visited children jointly available. Thus
\[
                 W_t\ge1,\qquad
                 W_t\ge\sum_{u\text{ child of }t}W_u.             \tag{4}
\]
The first inequality uses the ordinary unit step at a pair of bivalent ports. There are at most W leaves and at most W branching nodes in this tree.

At each nonleaf choose a child of largest width and call this continuation heavy. All other child edges are light. The heavy links give disjoint chains of nodes, including singletons. Write \(W_c\) for the top width of chain c. A light step decreases width by at least a factor two by (4). At each fixed number of light steps the chain tops are incomparable, so
\[
             \sum_c W_c \le W(1+\log_2 W).
                                                                    \tag{5}
\]
In particular the sum of \(W_t-W_{u(t)}\) over heavy steps, with \(u(t)\) the selected child, is at most the same bound. For a leaf one may add its own width by telescoping.

A step is plain if t is parallel and the chosen branch has exactly one child. Its price advance is exactly two. At **every other** heavy step one can choose two advances
\[
                       b_t,\ b_t+d_t,\qquad
                      b_t\ge1,\quad d_t\in\{1,2\},
\]
independent of the selected passage in the heavy child. For a branch with other children on the chosen route use a unit pair on one such child. For a rigid unary node this is [the nonplain step](../../astra63/general_pole_geometry.md#nonplain-steps-and-the-possible-third-edge). In particular, a third edge incompatible with the marker and continuing slot has been accounted for in that result. When a nonbare compatible slot exists one may choose a route through it and the continuing slot and use a cheap unit pair there. With no compatible slot all the other slots used in the cited two-step proof are bare. These uses of the decomposition involve real paths between fixed child poles. A traversal may reverse a child. Neither orientation restricts the prices available there.

Here is the quantitative cost bound. For a rigid nonleaf t let \(p_t\) be the greatest number of links of a simple logical cycle through the marker and the slot containing the selected heavy child. At a rigid leaf take the full logical circumference. Write \(l_t\) for its number of visited children in the maximizing traversal. For parallel t put \(p_t=1\). For a common \(R=n^{o(1)}\),
\[
                           b_t \le R(p_t+l_t+1).                  \tag{6}
\]
Indeed at a branching step use the maximizing logical route, setting the other bodies to minima apart from the one cheap unit pair. The number of physical joins on a slot with k children is at most \(k+1\). In the compatible unary change a different slot with many bodies can be used, but that entire slot has a cheap unit pair and a cheap minimum by [the ordinary short test](radial_affordable_rigid.md#2-two-cheap-prices-on-every-genuine-ordinary-piece). The continuing slot still has just its original two leads at most. In the bare cases just count the skeleton edges. These checks use the same bounds as [the capped unary calculation](radial_affordable_rigid.md#3-counting-visits-on-a-route-below-the-cap), without its cap. At one nonplain step the two translates of a continuing interval fit together with no hole since its width is at least one. Thus
\[
                  W_t-W_{u(t)}\ge1
\]
at every nonplain heavy step. There are \(O(W\ln(2n))\) nonplain steps. The sum of \(l_t\) over these nodes and the leaves has the same bound, by suppressing the plain steps or by the elementary branching count.

## 3. All nonplain steps together cost less than M by a fixed power

Take
\[
                          \xi=a/20,\qquad \mu=\xi/20.
\]
For each rigid t we have \(p_t\le W_t n^{o(1)}\) by [the unconditional marker width count](shared_rigid_marks.md#3-marks-within-short-distance), meaning unconditional on the selection of f. The same bound holds for a leaf. If \(p_t\ge n^\xi\), then
\[
                   W_t-W_{u(t)}\ge n^\mu,                        \tag{7}
\]
taking zero for the right child's width at a leaf. Indeed if the child width is below \(W_t/2\) this already follows from the bound on \(p_t\). Otherwise the whole continuing slot has width at least \(W_t/2\) by (4) applied just there. Use [the two-link increment](shared_rigid_marks.md#5-width-increase-along-a-large-rigid-step) on a logical cycle attaining \(p_t\). Its increment above the slot's width is also an increment above the child's.

The cost of a nonplain node outside its visited children, now measured along the **maximizing** path, is at most \(p_t+l_t+1\), counting the bare edges and all ordinary joins. Use the same convention at leaves. Let S be the sum of the smaller chosen advances \(b_t\) over nonplain steps, and let E be the sum of these actual maximizing costs outside visited children over nonplain nodes and leaves. The latter counts no length internal to a child. By (5)–(7),
\[
  E+S\ \le\
     \big(n^\xi W+W^2 n^{-\mu}\big)n^{o(1)}
       \ \le\ M n^{-\mu/2}.                                     \tag{8}
\]
In fact there are at most \(W(1+\log_2 W)n^{-\mu}\) large nodes, each of price parameter \(p_t\le W n^{o(1)}\). All others cost through \(n^\xi\) per logical route, with the remaining terms paid by (6). The second inequality uses (3). It is relevant here that \(p_t\) at a nonleaf measures only cycles keeping the heavy slot. The full circumference may be attained elsewhere.

In particular there are \((1-o(1))M/2\) plain steps on the whole selected tree, since
\[
                         M=2\,\#\{\text{plain steps}\}+E .
\]

## 4. Intervals supplied by successive plain alternatives

Follow one chain c. At each nonplain step use the two advances of §2. At a plain step use its exact two while continuing. The ordinary through choices at **all earlier steps** are simultaneously available if we terminate at some later plain step by choosing its opposite branch. This follows from nesting of the continuing two-contact pieces. Even a change of the earlier logical skeleton path leaves the whole child available at its poles.

For a plain step i put
\[
         t_i=\#\{\text{earlier nonplain steps on this chain}\},
 \qquad B_i=2\,\#\{\text{earlier plain steps}\}
                     +\sum_{\substack{t<i\\\text{nonplain}}} b_t .
\]
All these quantities start anew at the chain top. Write \(S_c\) for the sum of the \(b_t\) in this chain. The opposite branch at i is either a unit edge or has two consecutive terminal prices \(d_i',d_i'+1\le R\). To avoid any reliance on a maximizing bypass, take the cheap unit pair of the whole nonunit alternative, increasing the same subpower R as needed. If the alternative is nonunit then the menu **at the chain top** includes
\[
                    [B_i+d_i',\,B_i+d_i'+1+t_i]_{\mathbb Z}.
                                                                    \tag{9}
\]
Indeed the one unit at termination followed by binary changes of size at most two gives every increment through the sum of the changes. The intervals at different i are alternatives in this one list, not choices made simultaneously. Two consecutive plain steps cannot both have unit opposites, by the square between the two corresponding columns of their actual leads.

Call a plain step late when \(t_i\ge 4R+20\). List the late **nonunit-opposite** steps in chain order. At consecutive members i and j of this list keep them together whenever
\[
                             B_j-B_i\le t_i/2 .
\]
The two intervals (9) then overlap. Indeed their left ends differ in absolute value by at most \(t_i/2+R\), and both widths are at least \(t_i+1\). A consecutive run kept together has \(O(W_c+1)\) members, by the strictly increasing \(B_i\), the spread at most R in the offsets and \(W_c\ge4R\) whenever the list is nonempty.

Each failing gap costs at least \(t_i/10\) in the nonplain advances **strictly inside that gap**. To check this, let their sum be B'. There are at most \(B'\) such steps. Between the two nonunit-opposite plain steps every intervening plain step has a unit opposite since it too is late. Thus at most \(B'+1\) of them occur, by the prohibition on consecutive ones. It follows that
\[
                         t_i/2 < B_j-B_i \le 4+3B' .
\]
As \(t_i\ge 4R+20\), this yields the charge. The charged sets are disjoint and each contains at least one nonplain step. The values \(t_i\) at successive failures are strictly increasing positive integers. Hence the number of failures is \(O(\sqrt{S_c})\). This square root comes from the accumulated earlier choices even when most earlier steps have little variation.

The late unit-opposite steps cost at most the number of late nonunit-opposite steps plus the total number of nonplain steps and chains, again by the prohibition on consecutive unit opposites. Consequently the total number of late plain steps is
\[
             O\!\left(\sum_c W_c(1+\sqrt{S_c})\right)
                    \ll W\ln(2n)(1+\sqrt S)=o(M)                \tag{10}
\]
by (3), (5) and (8). This estimate uses the complete menu at each chain top. At a smaller cap, even the least costs in (9) might be unaffordable.

## 5. An early run moves the comparison inside a much smaller body

The early plain steps on any one chain form at most \(4R+21\) runs of consecutive plain steps, allowing a last partial run. Their total count on the tree is at least \(M/3\) for large n by (8)–(10). The sum of the top widths charged once per early run is at most \((4R+21)\sum_c W_c\). Thus some early run of length l on chain c has
\[
                  \frac{l}{W_c}\ \ge\ \frac{M}{W} n^{-o(1)}
                        \ \ge\ \frac m w n^{-o(1)} .             \tag{11}
\]
In particular \(l\ge n^{a/2-o(1)}\).

Use [the opposing-branch argument](radial_affordable_rigid.md#4-a-plain-run-produces-many-separate-children) just on these l steps. They have two disjoint paths of unit leads and private opposite branches between corresponding poles, with distinct positions in order. Every nonunit opposite has at least one even power price including its leads, by the strict comparison in [the physical descent](../../astra63/general_pole_geometry.md#a-maximizing-descent). For a power of two in \([l/128,l/64)\), service by the unit choices and all smaller even powers would leave at least \(l/20\) unserved positions by [the mixed count without type B](../../astra63/mixed_aligned.md#counting-lemma). For clarity the estimate there is \(l\le14u+8S_0+6\) at offset \(S_0<l/64\), where u counts unserved positions. All cycle comparisons in that test use just two of the opposing passages and the intervening portions of both paths. Thus at least \(l/20\) different opposing branches have through maximum at least \(l/128\).

Choose among these a branch of smallest **open order**. If the current body has order v its open order is at most \(20v/l\). These interiors are disjoint by the physical two-port construction. The selected alternative is nonunit, with two leads, and its inner ordinary chain has at least one nonbridge body. Let \(M'_i,W'_i\) count the maxima and interval widths of the bodies on it. We have
\[
                \sum_i W'_i\le W_c,\qquad
                \sum_i M'_i\ge l/128-O(1+\#\{i\}) .
\]
The first inequality uses the fixed earlier choices to the chain top and simultaneous use of the child intervals on the chosen alternative. The second uses the bound on unit joins. Since every \(W'_i\ge1\) and \(l/W_c\) diverges polynomially by (11), the right side of the latter estimate is at least \(l/256\) for all sufficiently large n. Consequently one true child body has
\[
          M'/W'\ \ge\ l/(256W_c)\ \ge\ (m/w)n^{-o(1)}.          \tag{12}
\]
Both its maxima and widths extend with a fixed translation to the original body. Thus \(M'\le m,\ W'\le w\), verifying (3) anew. Its order includes its poles, both inside that opposing branch, so is at most \(20v/l\). All degrees are still bounded by the original maximum degree. In particular we have used no density or width estimate at a reduced cap in the smaller graph.

The number of repetitions needed is fixed. For example take \(\lceil 4/a\rceil+2\) steps. At each one, (11)–(12) preserve the ratio to within a subpower factor of the **initial** ratio by finite multiplication. The order decreases by a factor at least \(n^{a/3}\) eventually. All new bodies consequently still have polynomial order until the comparison becomes impossible. The rank and geometric estimates are on the same original G or its true occurrences and use no thresholds uniform over an unbounded depth. The positive order cannot drop below one, a contradiction. This proves (1).

## 6. Scope

An ordinary body used at a proper two-contact slot has the required short port distance from the original short generator rank by the parity argument. The square-root gain in (1) then forces polynomial degree or a wider interval at its **own unrestricted** maximum. The conclusion does not directly give a lower bound for intervals on each of two true colors when the final port was formed by identifying last labels. That application must preserve the color of the translated menu, as well as the price cap.

[Finite checks](shared_body_width_check.py) and [receipt](shared_body_width_check.txt) test the step intervals, chain budget, paid gaps and ratio selection. They do not constitute formal verification of the graph inputs.
