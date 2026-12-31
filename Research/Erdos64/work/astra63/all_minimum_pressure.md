# Exposing all minimizing children in the unbounded-ratio branch

31 December 2026 UTC. These are necessary conditions on actual ordinary raw bodies. They use the [fixed-fraction theorem](fixed_fraction_parity.md) only at fixed fractions, the [physical decomposition](general_pole_geometry.md#physical-bodies-and-decomposition) and the ordinary movement and clock inputs. They concern all simultaneous minimizing choices. There is no use of a nonminimal exterior at a different child.

## 1. Regime and pressure at small prices

Suppose X has true minimum d and maximum p in the ordinary class strictly below N, with
\[
 d=o(H),\qquad r=p/H\longrightarrow\infty,\qquad
          d/r\longrightarrow\infty,\qquad
 \sup_{d\le t\le H}
       \frac{|A_X\cap[1,t]\cap(\sigma+2\mathbb Z)|}{t}
                       \longrightarrow0.                       \tag{1}
\]
These are the parameters in [the compulsory proportional failures](large_proportional_failures.md#4-a-sparse-parity-in-each-retained-raw). In particular d diverges. A raw term will be called large if its maximum exceeds H. The following facts are uniform over possible choices within the given X.

* For any fixed C, any list of actual raws with maxima at most \(CH\) that can be inserted independently in X, with the **total minimum including the outside cost at most \(2d\)**, has **summed maximum \(o(d)\)**. Here independent insertion means the translated sumset of their entire menus is a subset of the true X menu.
* A large raw reached at outside cost at most d and minimum at most d has maximum divided by H tending uniformly to infinity.

For the first assertion no one term can have maximum q of order H. If \(\epsilon H\le q\le CH\), fix all other terms to their minima and use the fixed fraction \(\min(1,1/(2C))\) in the q term, adjusting parity for the shift. This contradicts (1) at H. The same proof on one term gives the second assertion.

Now every maximum in the list is \(o(H)\). If their sum is not \(o(d)\), stop at first reaching a small fixed fraction of d. Denote this summed maximum by W. Then \(W=\Omega(d)\) and \(W=o(H)\). Prescribe one parity on each selected term to give the final desired parity, keeping the omitted terms at minima. If there are many bounded terms, simply fixing each parity may give too few sums. Instead, if any term supplies at least half of W, vary just it by [linear raw parity](linear_raw_parity.md). Otherwise reserve a single term of smallest maximum for a unit pair, vary all others ordinarily and use the unit pair to choose parity. The summed excess cardinalities of these other menus are \(\Omega(W)\) by the [ordinary count](linear_terminal_unbounded.md) and the unit pair on bounded terms. The final multiplicity is at most two. We obtain \(\Omega(W)\) prices below \(2d+W=O(W)\), again violating (1).

The same argument works if the actual total minimum is O(d), without fixing its constant in advance. More generally if that total is \(D\in[d,H/4]\), the list with maxima bounded by \(CH\) has total maximum \(o(D)\), by exactly the two steps above, stopping at first reaching a small fraction of D. In all cases the total minimum is a true terminal price of X.

## 2. The actual minimum tree

Choose a minimizing traversal of X. At every raw occurrence choose its minimizing template and the minima on all its terms, expanding **every** large term and stopping the others. The exposed tree has a node for each expanded raw, with its large children only. Each node v has an actual minimum \(d_v\), maximum \(p_v\), and an outside choice of cost \(d-d_v\) extending all its prices to X. On its selected template the true joining edges, small terms, large terms and bare slots count with their actual costs. In particular
\[
                       d_v=u_v+\sum_j d_j,
          \qquad       p_v\ge u_v+\sum_j p_j                     \tag{2}
\]
where the sum includes all raw terms used and \(u_v\) counts all actual units. Neither inequality imposes a maximizing template.

All stopped terms together have summed maxima \(o(d)\) by §1: they are simultaneous, with total minimum d including all units. Each expanded raw has \(p_v/H\to\infty\) uniformly. Across any antichain their maxima sum to at most p, again by the chosen simultaneous templates. Therefore the number of leaves is \(o(r)\), and the number of branching nodes and total number of large-child incidences at branching nodes are also \(o(r)\), by the elementary tree identity. The number of **actual unit joins within nonbare slots** of the stopping and branching templates is \(o(d)\). Indeed these cost at most two per raw term there. The same conclusion for the joins in nonbare slots of unary templates other than the continuing slot holds by §1. In a continuing slot with an additional raw term the joining cost is at most three times the number of the additional terms. A continuing slot alone may still pay two real leads.

A selected **parallel** branching or leaf template contributes no further bare steps except possibly one direct edge per such node. In a unary parallel step with other small terms, those terms and all joins together cost \(o(d)\) globally. Otherwise the unary parallel step is plain, paying exactly two actual leads. The only other substantial minimum contribution can therefore be from rigid nodes.

## 3. A linear number of nonplain small moves is impossible

For each unary edge v to w let \(U_v\) be its **whole** menu of actual movements outside that selected child, and \(\Delta_v=\max U_v\). Then
\[
                 \min U_v=d_v-d_w,\quad
                 p_v\ge p_w+\Delta_v,\quad
                 \sum_{\rm unary}\Delta_v\le p.                 \tag{3}
\]
Indeed the witness through w is minimizing. All \(U_v\)'s can vary independently on one traversal. At branching nodes use the same original template for all chosen children, and at leaves use the chosen minimum. A unary movement includes its own remaining small terms; they are not varied separately again. Even movements using another template through w accept every choice below w.

By the [ordinary movement bound](ordinary_two_tracks.md#5-conclusion-and-ordinary-movement-menus) and its [arbitrary-child justification](logical_mark_pass.md#a-bounded-number-of-compatible-expensive-encounters-on-any-short-descent), a nonplain step has \(|U_v|-1\gtrsim\Delta_v\). A nonplain movement with no unit step is thin. Indeed a further raw in its own slot, a different compatible nonbare slot, or a nonsingleton cut shore would supply a unit pair. Without these the skeleton with the marker and the continuing slot omitted is bare, with at most four damaged sites. The [thin case](half_linear_prices.md#2-the-total-cost-of-small-movements) thus gives an absolute bound on \(\Delta_v\), a change by two and a bounded connector. This local statement used only compatibility through this child.

There are \(o(d)\) thin steps. Take each maximal chain of unary edges separately. On it set the reference advances at the minima except at thin steps, where one takes the lower of the two chosen prices differing by two. Put \(D'\) equal to the sum of **minimum** advances along this chain. Each advance is positive, so the sum of these references is \(O(D')\), even at the thin steps. The proof of [the clock estimate](no_raw_prices.md#the-clock-for-selected-positions) applies on this axis and gives \(o(D')\) thin steps when \(D'\to\infty\). For precision, the two cap paths in the clock use the prescribed actual tracks at the outer steps and the actual reference movements in between, with the independent choices of two on intervening thin steps. Their connector prices and the error at activated sites are bounded absolutely. The metric estimate thus uses a containing interval \(O(D')\) for the clock positions, **not** a bound on the sum of unused maxima. The maximizing convention in the cited statement is unnecessary for those positions. There are \(o(r)\) unary chains by §2 and \(\sum D'\le d\) by (2). The claimed count follows by first taking a fixed lower threshold on large chains, then increasing it.

Among the remaining nonplain unary movements with \(\Delta_v\le H/16\), discard one of largest maximum if the class is nonempty. All others have summed maximum \(o(d)\). If not, let their sum be at least \(\beta d\) on a subsequence, for a fixed small \(\beta>0\). If some remaining maximum is at least \(\beta d/4\), use a unit pair in that movement and the whole ordinary menu of the discarded largest movement. This gives linearly many prices in the larger maximum, of the desired final parity, at cost at most d plus twice that maximum. Otherwise use a sublist reaching sum \(\beta d\) for the first time. A unit pair reserved in any one term leaves ordinary variations of total maximum at least \(3\beta d/4\) for the rest. Both uses are below H, and contradict the uniform bound (1). This explains why the count is on all scales from d, rather than just at H.

There are at most \(16r\) further unary steps by (3). Consequently, besides the plain steps, all but \(o(d)\) units of the total minimum are at
\[
            O(r)\quad\text{actual rigid nodes}.                 \tag{4}
\]
These can be taken to be the branching and leaf rigid nodes, the unary rigid nodes with \(\Delta_v>H/16\), and at most one more unary rigid node. Apart from \(O(r)\) single continuing-slot leads and the \(o(d)\) other costs already paid, their contributions are logical **bare** steps of their minimizing templates.

## 4. Cheap opposed branches can be paid on incomparable pieces

At a plain step v let the alternative opposed to the minimizing choice have minimum \(t_v\) and maximum \(q_v^*\), including its leads. Thus \(t_v\ge d_v\). We claim that after omitting \(o(d)\) plain steps one has, uniformly,
\[
     \frac{q_v^*}{H}\longrightarrow\infty,\qquad
     \frac{\max\{p_B:B\text{ a raw term of the opposition}\}}{H}
                     \longrightarrow\infty .                   \tag{5}
\]
A unit alternative counts as having no raw terms.

First show that having all its terms of maximum \(O(H)\) forces the entire opposed branch to have maximum \(o(H)\). A unit branch already satisfies this. For a serial opposed list write its menu as \(u+\sum_{j=1}^k B_j\) with \(u\le k+1\) for the chain of blocks between the fork sites, or simply \(u\le k+3\) allowing the two outer leads separately. Put \(T=\sum p_j\), where \(p_j=\max B_j\) and \(a_j=\min B_j\). The [two-unit margin](bare_count_prices.md#1-statement-and-charging-convention) gives \(p_j-2a_j\ge 2+\gamma p_j\) for an absolute \(\gamma>0\). If \(T/H\to\infty\), then [uneven addition](uneven_sumsets.md#an-uneven-sumset-test) with unit changes and linear excess cardinalities gives an interval losing \(O(\max p_j)=O(H)\) at its ends. Its excess, top minus twice the bottom, is at least \(\gamma T-3-O(H)\). Close with the actual minimizing alternative of cost at most d. The resulting interval of simple cycle prices would contain a dyadic. Thus \(T=O(H)\).

The sum of the minima of the terms with \(p_j>\sqrt H\) is \(o(H)\) by [physical detour divergence](physical_detour_diverges.md), and their number is \(o(H)\). If the remaining terms have total maximum \(\Omega(H)\), apply uneven addition just to them, losing \(O(\sqrt H)\) at the endpoints. Keep the other minima and all the units, and use the same closure. The possible extra units beyond the count of small terms plus three are \(o(H)\), so the same positive-excess contradiction follows. Consequently the entire opposing minimum including all units is \(o(H)\). A single term of order H now contradicts fixed-fraction parity after fixing the rest and using the actual exterior cost at most d. Hence even the largest term is \(o(H)\). If \(T\) were still of order H, uneven addition on all terms with endpoint losses \(o(H)\) gives the same contradiction. This proves the assertion.

Fix any constant C. On each ray stop at its **first** plain step with all opposing raw maxima at most \(CH\), taking the resulting antichain just once. All these opposed menus have maximum \(o(H)\) uniformly by the preceding argument. They can be inserted independently in X, keeping the outer parts fixed at their minimizing costs. If their summed maxima were \(\Omega(d)\), choose a sublist first reaching a small fixed fraction of d. Its maximum sum W is \(\Omega(d)\) and \(o(H)\). The units among these alternatives do not occur: at a plain step the chosen branch's price is at least three, so a unit would have been strictly cheaper. Each nonunit serial alternative supplies a unit change and a linear number of prices of either parity by the ordinary raw sum argument of §1. The same argument gives \(\Omega(W)\) desired-parity sums with total at most \(d+W\), impossible. The entire antichain therefore costs \(o(d)\).

The full **minimizing subtrees** cut off by this antichain account for only \(o(d)\) since their respective costs are \(d_v\le t_v\le q_v^*\). In particular at most \(o(d)\) plain sites can be below or at the cut. This proves (5) by diagonalization in C.

## 5. Keeping the product and the minimum of the alternate children

The previous branch cut has a more precise form. Write \(r_v=p_v/H\). We can require
\[
                           d_v/r_v\longrightarrow\infty         \tag{6}
\]
at every remaining node, removing subtrees of total minimum \(o(d)\). Indeed stop at the first nodes with \(d_v\le Lr_v\), for L growing sufficiently slowly. Their outside choices are on compatible templates and they form an antichain. The cost removed is at most \(L p/H=o(d)\).

Write \(t=t_v\) at a remaining plain node and decompose its opposed branch into units and raws, with prices \(a_j=\min B_j,\ p_j=\max B_j\) as in §4. Call \(j\) big if \(p_j>H\). Outside a further collection of subtrees of total minimum \(o(d)\), there is an absolute \(c_2>0\) with
\[
                           \sum_{j\ \mathrm{big}} a_j\ge c_2 t. \tag{7}
\]
The statement is uniform even for \(t\gg d\).

Here is the argument for \(t\) bounded below by a fixed positive fraction of H. If it failed with big minimum contribution \(o(t)\), test the smaller terms against all the big minima and the actual minimizing opposite of cost \(d_v\le d=o(t)\). There are at most \(p/H=o(d)\) big terms, so the possible excess number of units over the number of small terms plus three is \(o(t)\). If the small maxima sum to \(\omega(H)\), uneven addition on them has endpoint losses \(O(H)\), giving strictly positive excess after all the stated fixed contributions. Indeed the summed small maxima are also \(\gtrsim t\), since the big minima are \(o(t)\), and one unit per small term can be absorbed by the charged margin. If instead the summed small maxima are \(O(H)\), discard the terms above \(\sqrt H\) for this test, fixing their minima. They are \(o(H)\) in number and the minima sum to \(o(H)\) by physical detour divergence. The other small terms still need to account for \(\gtrsim t\) in summed maxima. Uneven addition on just those now loses \(O(\sqrt H)\), again impossible. This excludes all contrary sequences of the indicated kind. For \(t\ge H/8\) we may therefore fix a uniform positive coefficient in (7).

For \(t<H/8\) mark the first failure of (7) along each ray, taking \(c_2\le1/10\). If the resulting antichain had total t of order at least d, select members until their total W first reached a fixed sufficiently small positive fraction of d. Then \(W\le d/8+H/8\). In X insert the selected opposed branches, setting all big terms and all other choices at minima. The total minimum D for this test is between W and \(W+d\), and D is at least d and below \(H/4\). The summed maxima of its small terms are \(o(D)\) by §1. This is impossible since they are \(\gtrsim W\) by the units and (7)'s failure. Specifically the count of big terms in this antichain is at most \(p/H=o(d)\) even after the branch changes, by simultaneous insertion. Their associated possible unit joins and the bounded extra units per selected branch cost \(o(d)\) by (6) and \(t\ge d_v\). The other units cost at most the small term count. Thus the antichain has total t of \(o(d)\), and the original minimum subtrees it removes cost at most that much. This proves (7).

## 6. The small-t case has a genuine recursive option

For the nodes retained in (6)–(7) with \(t\le H/8\), after omitting \(o(d)\) further minimum positions choose a big term Y of actual extrema \(e,q\) in the opposing branch. One can require, uniformly,
\[
 \frac{eH}{q}\ge c_3\frac{tH}{p_v}\ge c_3\frac{d_v H}{p_v}\to\infty,
 \qquad
 \sup_{e\le y\le H/8}
      \frac{|A_Y\cap[1,y]\cap(\sigma_Y+2\mathbb Z)|}{y}=o(1) ,         \tag{8}
\]
with absolute \(c_3>0\) and actual corrected parity
\[
              \sigma_Y=\sigma-\bigl(d-d_v+t-e\bigr)\pmod 2.
\]
In particular \(t=o(H)\) gives a second genuine raw sequence satisfying (1) at the new cutoff \(H/8\), using [fixed-fraction parity](fixed_fraction_parity.md) to exclude bounded \(q/H\). The dropped minimum positions below are entire first-failure subtrees. All tests use actual substitutions into X.

First discard at each such branch the big terms with \(a_j<c_2 t p_j/(4p_v)\). Their summed minimum is at most \(c_2t/4\), since \(\sum p_j\le p_v\) in this one branch. The remaining terms carry at least \(3c_2 t/4\) minimum, and each has minimum at least \(c_2 tH/(4p_v)\), tending uniformly to infinity by (6). Each is a candidate in (8). Also \(q/H\to\infty\) uniformly for these candidates, since the total cost minimizing this single branch and using the old exterior is at most \(d+H/8\), allowing the fixed-fraction contradiction whenever \(H<q=O(H)\).

Fix a small positive \(\epsilon\). If every candidate in a branch violates the second requirement of (8) at tolerance \(\epsilon\), call the branch bad. Consider the first such branches on the minimum rays. Suppose their antichain has total t at least a fixed positive multiple of d. Select branches until W, the sum of their t's, first reaches a sufficiently small fixed fraction of d. Then \(W\le d/8+H/8\). At each chosen branch the maximum candidate minimum satisfies \(a_j\le t\le H/8\). For each candidate choose an actual violating witness \(y_j\le H/8\), \(y_j\ge a_j\), with the required parity count at least \(\epsilon y_j\).

We now specify the parity choices and cutoff without summing one \(H/8\) error per branch. The needed total shift of parity from the minimizing version of a selected branch is
\[
                      \chi_v=\sigma-d+d_v-t\pmod 2 .
\]
Changing one chosen candidate to a price of its witnessing parity changes the branch by exactly \(\chi_v\).

On the selected branches line up all candidate witnesses in contiguous lists branch by branch, and take the first ones until their summed heights reach \(c_2 W/4\). This is possible by the lower bound on candidate minima. The height sum is at most \(c_2 W/4+H/8\). In each represented branch drop one of least height if needed to make the local number odd, keeping at least half the local sum. Among the represented branches drop one of least **retained** sum if needed to make their count odd, again keeping at least half. For every such dropped branch, or a branch not represented at all, use the original minimizing choice. Thus the final sum V of retained heights is at least \(c_2 W/16\).

In each represented branch the change from **its original minimizing traversal** has parity
\[
                     t-d_v+\chi_v=\sigma-d\pmod 2 .
\]
This is independent of the branch, so the odd number of represented branches supplies the required total parity. Integer addition on the fixed-parity menus of retained terms gives \(\Omega_\epsilon(V)\) distinct prices since every \(y_j\) diverges uniformly. All other terms in the changed alternatives are fixed at minima. The final cost is at most \(d+W+V\le H\), and this is \(O(V)\) in the contrary sequence. This contradicts (1).

Consequently the total t at first bad branches is \(o(d)\), as is the sum of the corresponding minimum subtree costs. Let \(\epsilon\) decrease sufficiently slowly to get (8). At \(t\ge H/8\), (7) still gives a term with the **first** inequality of (8), without a sparse price test. Its ratio \(q/e\) is then at most \(O(p_v/H)\), much smaller than \(p_v/d_v\) since \(d_v=o(H)\). There is no automatic inheritance of a prefix condition there.

## 7. Concentration of the exposed units

Let \(w(v)\) be a large child of greatest maximum on the chosen template of an expanded node v, when there is one. Set \(p_{w(v)}=0\) in the other case for the following definition:
\[
                     D_v=p_v-p_{w(v)} .
\]
In (4) the relevant sum of these D's is automatically \(O(p)\) apart from the branching sites, by (3) and the leaf antichain. If X admits a genuine simple external pole closure of cost \(o(H)\) disjoint from X off its ends, then even on the full tree
\[
                            \sum_v D_v=O(p).                     \tag{9}
\]
This extra closure is a separate hypothesis, available on many of the actual applications of (1).

Indeed at any one dyadic scale \([D,2D)\) above \(H/2\) there are only boundedly many such v on any antichain. Use all their menus independently in X, at outside price at most d and with the real external closure. Each maximum is at least D, each minimum at most d. The linear counts and unit steps give by [uneven addition](uneven_sumsets.md#an-uneven-sumset-test) an interval losing \(O(D)\) at each end of the summed price hull. When the number exceeds an absolute constant the top exceeds twice the bottom even after including all outside costs, forcing an actual dyadic. All menus used on a chosen antichain lift on one genuine template, including two terms in a single serial list. The nodes of that scale can be covered by a bounded number of chains, for instance take all maximal-depth members under the ancestor order and the paths to them. On each chain the D's sum to at most \(2D\) by telescoping, even when selecting an unpreferred child to continue the chain. Summation over scales gives (9).

Write \(l_v\) for the number of bare logical steps on the chosen immediate template of a rigid v. From (4),(9), if a linear number of the d minimum positions are contributed by rigid nodes, then on a sublist carrying \(\Omega(d)\) positions
\[
              l_v\gtrsim d/r,\qquad l_v H/D_v\to\infty .
\]
In fact \(l_vH/D_v\gtrsim d/r\) is possible. Remove nodes of the list (4) with \(l_v\) less than a sufficiently small constant times \(d/r\), and those with \(l_v< c dD_v/p\), with c sufficiently small. The two bills have the required bounds.

Otherwise, in the plain case there are \(\Omega(d)\) positions on unary chains split at the \(O(r)\) designated nodes of (4). The sum of all intervening nonplain maxima is \(o(d)\) by §3 including the remaining parallel steps. Thus on a sublist of chain segments paying \(\Omega(d)\) such positions there are at least \(c d/r\) plain steps each and intervening nonplain maximum sum little-oh of the number of plain steps there. Use the same deletion by segment size and then a slowly vanishing relative threshold. The opposition and transfer assertions refer to their genuine original positions. They do not produce a compatible binary subtree using all those witnesses.

In the [proportional-failure setting](large_proportional_failures.md#1-result) the short exterior used in (9) is available on a linear sublist of cap positions. Omit the ends of the uninterrupted runs and positions whose immediate neighbor does not give the [cheap odd option](square_root_runs.md#1-setting-and-conclusions) on this run. These losses are sublinear. At an adjacent position the two connecting steps and that option give a closing path of price \(o(h)\) for the cap. For X a selected term within the cap add the other terms at minimum and the real joins of the cap, of total price at most \(d_i=o(h)\) in the notation there. This closes X off its poles at cost \(o(H)\) for \(H=h/32\), without using an artificial marker. The entire expanded minimum route of X may be used with this same closing path.

The open problems in this reduction are a true price bound for the unavoidable large rigid movements and control of the nonselected prices on the largely plain portions. In particular the first alternative at \(t\gtrsim H\) after (8) is a ratio improvement, not a legal sparse-prefix recursion at an increased cutoff.

[Finite checks](check_minimum_pressure.py) and [receipt](check_minimum_pressure.txt) cover the odd-branch arithmetic, ordered matching partition, nested route geometry and the preferred-child charge. The comparison and limiting arguments are written proofs.

## 8. Logarithmically many large interruptions with a true closure

Under the closure hypothesis of §7 one can replace the \(O(r)\) significant rigid-node count of (4) by
\[
                              O(\log(2+r)).                      \tag{10}
\]
Indeed the same dyadic argument as in §7 applied to the antichain of leaves bounds its size by \(O(\log(2+r))\), since all their prices are between H and p. The branching count follows.

For unary nodes with \(\Delta_v>H/16\) use their independent **movement** menus in a fixed dyadic band \([D,2D)\), paying other movements and all residual prices at minima. As in §3, a true unit step is available at each such movement once H is large, since a thin step is bounded absolutely. Each has linear excess cardinality. Their minima are at most d, and the remaining fixed costs are also at most d before closure. Uneven addition and the genuine exterior bound their number at this scale by an absolute constant. No simultaneous choice of an opposition at two comparable nodes of the tree is being made here. It is precisely the movements retaining each continuing child that are paid. Summing the dyadic bands gives (10).

Consequently in §7 the lower bound in **length** of each of the retained large contributions can be strengthened to
\[
                 \ell\ \gtrsim\ d/\log(2+r)
\]
for either the rigid-template bare count or the number of plain sites on one retained chain segment. For the rigid case keep also \(\ell H/D_v\gtrsim d/r\) by the same joint deletion as in §7.

There is a related refinement of (8) if \(t\le H/8\). Among the big terms on that one opposing branch there are only \(O(\log(2+r))\) terms, since they are simultaneous, the opposing minimum is \(O(H)\), the alternate true closure at that fork costs at most d, and each such maximum is uniformly much larger than H. The same dyadic argument applies. In the bad-branch proof require violation of the second test by candidates carrying at least \(c_2t/4\) in summed minima, instead of all candidates. The proof is unchanged on stopping the aggregate of witness heights at, for example, \(c_2 W/8\). After the same first-branch deletion there is a remaining good class of summed minimum at least \(c_2t/2\). One may thus choose in (8) a term with
\[
                          e\gtrsim t/\log(2+r)
\]
as well. On a retained chain with \(\ell\) plain steps, each of its first half plain positions has \(d_v\gtrsim \ell\) by counting the remaining real leads. Hence in the cheap-opposition case the individual second raw has minimum at least a constant times \(d/\log^2(2+r)\), in addition to its product and sparse-count conclusions.
