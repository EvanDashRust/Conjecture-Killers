# Replacing costly real slots by shorter two-terminal comparisons

31 December 2026 UTC. This extends [marked slot loss](marked_slot_loss.md) when a useful interval is much lower than the true maximum of its slot. The comparison slots are genuine two-terminal physical graphs. An interval is not presumed to act as a single synthetic edge.

## 1. Setting and result

Use the simple marked logical graph X of [the marked theorem](marked_slot_loss.md), with n anchors and marks Z. Every nonempty subset off Z leaving at least three anchors in its complement has at least three distinct exterior neighbors. Its real expansion is simple, dyadic-free, strictly below the least one-defect order N including infinity, with full stars at all nonanchors and unmarked anchors. We use the [genuine slot conventions](general_pole_geometry.md#physical-bodies-and-decomposition). The slots have disjoint open parts. Write \(A_e\) for their actual through menus and \(p_e=\max A_e\). All prices are physical edge counts including joins.

Fix one genuine ordinary raw body B of order below N. It is a finite simple dyadic-free two-connected graph with two bivalent ports and full internal stars. Write \(d,p\) for its minimum and maximum terminal prices, v for its order, and
\[
                    a=d+1,\quad b=p+1,\qquad \theta=b/a>2.
\]
The strict inequality follows from [the charged margin](cardinality_prices.md#2-uniform-data-including-at-a-turn). As in [donor trimming](donor_trim.md#setup), a donor of absolutely bounded order is available by taking a childless raw in a nonempty finite derivation. One may instead fix any such donor in the comparison class. If no such raw body exists all slots of the stated type are bare and the result requires no donor.

Fix any finite J and \(\delta>0\). There is a fixed \(L_0=L_0(B)\) for the following test, which may be increased. Call a slot acceptable when it has at least one of these properties.

1. \(p_e\le J\).
2. Its true menu contains an integer interval \([l,u]\) with \(u-2l\ge\delta p_e\).
3. Its true menu contains an integer interval \([l,u]\), with \(l\ge L_0\), satisfying
\[
                          u\ge\theta l+b+1.                    \tag{1}
\]
There is **no comparison of l with \(p_e\)**.
4. It offers price one.

Let H be the anchors incident to slots not passing this test. Then for a finite constant depending only on \(J,\delta,B\) and the cited comparison results,
\[
                             n\le C(1+|Z|+|H|).                \tag{2}
\]
This applies in particular to a rigid opening with its two marker ends initially marked. The marker itself has no price and is never used. Thus in a growing opening with a sparse set of marks, at any fixed such parameters a positive fraction of distinct anchors must be incident to slots failing all four conditions.

## 2. The comparison

Remove the failed edges and add H to the logical marks. No unmarked star loses an incidence. Pad to three marks where needed. Orders below four can be absorbed. Each unmarked anchor sees at least three distinct logical neighbors, so it will remain full even if a slot later uses just one lead there.

For an edge with the third condition set \(r=\lceil l/a\rceil\). Use r separate copies of B in series, with one genuine unit edge between consecutive copies and one unit lead at either end. Every open site of this slot has degree at least three, including each pole of each copy. The open part has order \(rv\). The slot has no internal dyadic since each internal cycle lies inside a copy of B. Its minimum and maximum prices are
\[
                         ra+1,\qquad rb+1,
\]
both in \([l,u]\). Indeed \(rb+1\le\theta l+b+1\). Thus **every** one of its true through choices is an available price at the old edge. For price one we may of course use just a single unit edge.

For clarity, a fixed amount of trimming suffices for the new comparison menu. The raw terminal menu T of B contains \(h,h+1\) by [unit variation](spare_unit.md). In \(p-d\) copies use this pair to obtain a consecutive interval of width \(p-d\), then add all remaining copies and the fixed unit costs. The translates by successive prices overlap because every individual diameter is at most \(p-d\). Thus the losses at either end from \(ra+1,rb+1\) are at most \((p-d)^2\). In particular the interval has upper end minus twice its lower end at least
\[
                       (b-2a)r-1-3(p-d)^2 .
\]
Choose \(L_0\) large enough that \(r\ge p-d\) and this expression is at least \((b-2a)r/2\) whenever \(l\ge L_0\). This is a fixed positive fraction of the new true maximum.

There is an order check before using each such chain. If \(rv\) exceeds the old open order, **keep the original slot**. Its true through maximum is at most its open order plus one, hence at most \(rv\le v(l/a+1)\). Its given interval has excess at least \((\theta-2)l\), a fixed positive fraction of this true maximum after all. If \(rv\) is no larger, actually replace it. Thus, independently of any absolute order threshold or denial sequence, the aggregate new order never exceeds the original order. No smaller slot elsewhere or its available vertices are used to subsidize an order increase.

The auxiliary physical expansion is simple, since the logical graph is simple, with distinct slot ends and disjoint open interiors. Any crossing cycle projects to a simple logical circuit. Each traversal price chosen there belongs to the actual original slot menu. Every such lift is simultaneous, since it uses each slot at most once. Internal cycles in a slot were already checked. Thus the new graph is dyadic-free. The retained genuine slots and the comparison slots meet the hypotheses of [marked slot loss](marked_slot_loss.md) with a common fixed positive fraction and a bounded small-price allowance. This gives (2).

In particular put
\[
             \theta_*=\inf_B \frac{1+\max T_B}{1+\min T_B}
\]
over the qualifying ordinary donors. This is greater than two by the uniform charged margin. For each **fixed** \(\epsilon>0\) one may use \([l,u]\) with \(u\ge(\theta_*+\epsilon)l\) for all sufficiently large l, by choosing the donor first within \(\epsilon/2\) of the infimum. The infimum need not be attained. These statements allow intervals with \(l/p_e\to0\).

## 3. Some defective edges admitting no direct comparison

Here is an independent pressure statement, allowing arbitrary positive and negative interval excess. For each fixed J there are absolute-in-the-opening constants \(B_J,C_J\). Call a slot adverse if \(p_e>J\) and
\[
            E_e=\max_{[l,u]_{\mathbb Z}\subseteq A_e}(u-2l)<B_J .
\]
Then the number of anchors satisfies \(n\le C_J(1+|Z|+|V_{\rm adv}|)\), where \(V_{\rm adv}\) are the sites incident to an adverse slot.

Indeed remove the adverse edges and mark their endpoints. If the new mark count, after padding, is z, there are \(O(z)\) bridges in the remaining graph. Contract all bridge-free components into a forest. Every node containing no marked site has at least three incident edges by the three-neighbor condition on its represented sites. The degree sum in the forest gives the bound. Delete all those bridges and mark both ends of each. Every remaining edge lies on a circuit.

Each slot with maximum at most J has some true power price, by a direct edge, a common neighbor or identification of its terminals, using the comparison below N. At each such power the corresponding logical subgraph avoids dyadics by genuine lifting. It has at most \(2n\) edges, so the total number of such cheap slots is at most \(2n(1+\log_2 J)\). Each has \(E_e\ge-J\). The other slots have \(E_e\ge B_J\). On every logical circuit the sum of all \(E_e\) is negative, since the individual maximizing intervals add independently to actual simple cycle lengths. Take a uniform even edge subset. Every edge occurs with probability one half by toggling a circuit, and each subset is a union of edge-disjoint simple circuits. Hence the number of expensive remaining slots is at most
\[
                                2J n(1+\log_2 J)/B_J.
\]
Mark their endpoints and delete those slots too. Apply the marked theorem at the bounded maximum J to this final graph. Taking \(B_J\) larger than eight times its bound times \(J(1+\log_2 J)\) absorbs the last charge into n. This proves the assertion. Its bounded **absolute** excess test still permits a whole range of intermediate prices. It provides no claim that these slots all lack a fixed positive relative margin.

## 4. Intervals with holes, when the rest of the circuit pays

Here is one extension with **missing prices**. Use §1. The assertion concerns the order of the logical graph in a family with fixed parameters. Keep unchanged slots satisfying properties 1 or 2 of §1 and use bare edges for any indicated price-one replacement. Call these the fixed slots. For another set F of slots, to be replaced, assume
\[
       [l_e,u_e]_{\mathbb Z}\setminus A_e
          \text{ has }h_e\le\epsilon l_e\text{ sites},\qquad
          l_e\ge L_0,\qquad u_e\ge(\theta+\Delta)l_e,             \tag{3}
\]
for a fixed \(\Delta>0\). The needed \(L_0\) can be increased in terms of B and \(\Delta\). Other slots may still be deleted at the outset, marking both ends. Require that all real ordinary slots counted below have the stated private full-star geometry. In particular a fixed nonbare slot of maximum p offers at least \(1+c p\) different prices, for an absolute \(c>0\), by [linear ordinary counting](linear_terminal_unbounded.md#1-statement) with at most two low sites and the unit pair.

Use \(s=\min(1/100,\Delta/(10(\theta+1)))\). Fix \(0<\sigma\le s/4\). For each edge \(e\in F\), assign the following nonnegative weights to other edges of the surviving logical graph.

* Every \(f\in F-\{e\}\) has weight \(l_f\).
* Every fixed nonbare slot of maximum \(2\le p_f\le \sigma l_e\) has weight \(p_f\).
* Every other edge has weight zero.

Assume every path between the ends of e avoiding that edge has total such weight at least \(\sigma l_e\). An infinite distance also qualifies. This is a condition on the **other** slots usable on that circuit. It is enough, for example, if every circuit meeting F meets it at least twice and the \(l_f\) on F are within a fixed multiplicative factor, taking \(\sigma\) sufficiently small. The same assumption holds if there is a metric giving distances comparable to \(l_e\) at the Fs and zero between the ends of every fixed edge, by the triangle inequality, allowing a pseudometric.

Then (2) holds again, taking the endpoints of all initially deleted edges for H. Here \(\epsilon>0\) in (3) can be any sufficiently small constant in terms of the fixed parameters, and in particular the conclusion permits a vanishing proportion of omitted prices. It suffices that the simultaneous comparison graph defined below be of order below N. This is a real hypothesis at a specified finite order. In a contrary sequence at unbounded anchor order with each original expansion below N, \(N=\infty\), so it gives no additional restriction for the qualitative boundedness conclusion.

### The simultaneous price test

Use the chain comparison of §2 on every e of F, now with
\[
                           r_e=\left\lceil\frac{(1+s)l_e}{a}\right\rceil.
\]
Every comparison price lies in \([l_e+s l_e,u_e-s l_e]\) for large enough \(L_0\), by the choice of s. Each chain has proportional signed excess in its own comparison menu by the same arithmetic as in §2. In contrast to §2 a single such comparison price need not belong to \(A_e\).

Consider any simple circuit meeting F and any genuine comparison choices along it. Write \(L=\sum_{e\in F\cap C}l_e\), \(h=\sum_{e\in F\cap C}h_e\) on this circuit C, and let \(l_e=m\) be the largest scale. The sum of the comparison choices on F lies at least sL from either end of \([\sum l_e,\sum u_e]\). We claim the same full circuit total can be made on the original supports.

For any nonempty group I of these F slots the attainable sums from their indicated intervals miss at most \(\sum_I h_e\) integers in their nominal interval \([\sum_I l_e,\sum_I u_e]\). This follows by \(|X+Y|\ge |X|+|Y|-1\) for nonempty finite subsets of the integers and induction. If the F slots can be split into two groups whose two nominal spans are both at least h, the sum of these two groups attains **every** integer at least h from either outer end. In fact such an integer has at least \(h+1\) different representations from the two full integer intervals, and each missing integer in one group prevents only one representation.

Suppose first \(L-m\ge\sigma m/2\). In particular \(L-m\ge\sigma L/3\). We can find the required two groups when \(h>0\), taking \(\epsilon<\sigma/5\). If \(m\ge h\), take that term and the others. If \(m<h\), accumulate scales up to first reaching h, so the group has scale less than \(2h\) and the remainder at least h. In each case use \(u_f-l_f\ge l_f\). Since \(h\le sL\), this proves the claim in this case. When \(h=0\) no grouping is necessary.

In the second case \(L-m<\sigma m/2\), the eligible **fixed** slots in the remainder have total maximum at least \(\sigma m/2\), by applying the path hypothesis to the circuit with e removed. Select enough of them to have total maximum between \(\sigma m/2\) and \(3\sigma m/2\), stopping at the first crossing. Their total menu has at least \(1+c\sigma m/2>h\) different actual prices, since \(L\le2m\) and \(\epsilon<c\sigma/4\). From their chosen comparison total every change has magnitude at most \(3\sigma m/2\le sL\). Therefore all these changes can be compensated numerically within the nominal total interval for F. More than h different choices are available and at most h are blocked by the holes in that total interval. This proves the physical claim with the unselected slots fixed.

No internal cycle of a comparison chain is dyadic. Every possible crossing dyadic of the comparison graph has now been lifted, allowing changes of the individual prices but preserving the actual circuit. Thus the comparison graph is dyadic-free and [marked slot loss](marked_slot_loss.md) proves the order bound.

### What a failure localizes

Without the extra path hypothesis this proof still shows that a false dyadic created by the substitutions has a **single** dominant altered edge, and the sum of other altered scales and the available small nonbare maxima on that circuit is less than \(\sigma m\). In making that inference one uses the second case whenever the two sums together reach the threshold. A one-term gap is a real obstacle for numerical interval filling. For example take one menu \([l,\lceil(\theta+\Delta)l\rceil]\) and an exterior of two unit edges. Erase every value of the form \(D-2\) for D dyadic. A bounded number of deletions suffices and the circuit now has no dyadic total. The comparison chain with the two bare edges still gives one for large l by its positive margin. This example is only an arithmetic control. It is not a claim that the defective menu arises from any genuine ordinary slot.

## 5. No alternate-path assumption with polynomial price bounds

There is a stronger conclusion on large genuine rigid openings. Here the error tolerance is selected **after** the fully covered marked bound, independently of the order of the opening. Use [the nonisolated layer estimate](nonisolated_layer.md#3-a-consequence-for-incomplete-menus).

In the setting of §1 fix B, \(J,\delta>0,\ \Delta>0,\ q\ge1,\ 0<\kappa\le1\), and \(C_1\ge1\). There are \(L_0,\epsilon_0>0\) and a finite upper bound on n under the following hypotheses.

* There are at most \(C_1 n^{1-\kappa}\) marked anchors after deleting any initially exempted edges and marking both ends of each. Retain unchanged all other incidences.
* Each remaining slot satisfies property 1, 2 or 4 of §1, or has
\[
   L_0\le l_e\le C_1 n^q,\qquad u_e\ge(\theta+\Delta)l_e,\qquad
             |[l_e,u_e]_{\mathbb Z}\setminus A_e|
                                      \le \epsilon_0 l_e .        \tag{4}
\]
The order input is exactly the original one on the true expansion. In particular we do not need an additional comparison budget for the incomplete slots. There is no condition that two slots of type (4) occur on each relevant circuit.

Here is the proof with the threshold order explicit. First increase \(L_0\) in §2 so that an exact interval as in (4) satisfies (1); taking \(\Delta L_0\ge b+1\) suffices for the rounding. Take \(C_2\ge1\) for the conclusion (2) with exact intervals only, in the form
\[
                       n\le C_2(1+z+2r)
\]
if r additional slot edges are deleted from a graph with z current marks. Its value uses no tolerance on the holes.

Give (4) just to the slots not already covered by properties 1, 2 or 4. For the latter properties use respectively the singleton minimum, the stated actual interval and the single price one in the toll estimate. Use a nonnegative excess when available. The negative toll Q of all these slots is at most \(C_3(J)n\). Indeed for the cheap slots of maximum at most J, one true power per edge exists by the direct edge, common neighbor or endpoint identification test. At each power the corresponding logical subgraph is simple and dyadic-free by actual independent lifts, so there are at most \(2n\) such edges at that power. The price-one choices also obey this edge bound. Property 2 has no negative toll.

Use the estimate (2) of [nonisolated layers](nonisolated_layer.md#3-a-consequence-for-incomplete-menus) with \(\eta=\kappa/(2q)\), fixed \(\gamma=\min(1,\theta+\Delta-2)>0\), and with the sufficiently small tolerance there. This gives a constant \(C_4\), **uniform under all further decreases of the tolerance**, for which
\[
          \#\{e\text{ of type (4)}:l_e\ge T\}
                   \le C_4\big(n/T+n^{1-\kappa/2}\big)            \tag{5}
\]
at every \(T\ge1\). If T exceeds the largest scale the left side is zero. In applying the estimate use \(z\le C_1 n^{1-\kappa}\) and \(P\le C_1 n^q\). All other stages so far were independent of T.

Now choose a **fixed** integer \(T>8 C_2 C_4\), and decrease the tolerance to
\[
                       \epsilon_0\le 1/(2T).
\]
Delete all edges counted by (5), marking the incident anchors. Every remaining interval in (4) misses fewer than one integer and is therefore exact. The exact bound gives
\[
                 n\le C_2\left(1+C_1 n^{1-\kappa}
                                   +2C_4 n/T+2C_4 n^{1-\kappa/2}\right),
\]
which bounds n. This is why no logarithmic payment per cheap edge across all price layers is used in (5).

### Actual maximum openings

For example fix a common threshold \(\Theta>\theta_*\). Choose a donor with \(\theta<\Theta\) first and put \(\Delta=\Theta-\theta\). Consider any sequence of ordinary derivations strictly below N with maximum opened logical circumference \(M\to\infty\). Choose a rigid opening at which that maximum is attained. A dipole has bounded logical circumference. On this opening \(n\ge M\) and the two marker ends are the only initial marks. The [true minimum bound](cardinality_prices.md#1-statement) and [maximum price bound](nearly_linear_prices.md) give \(R=O(M\log^C(2M))\) on every real circuit throughout the derivation. A simple three-connected atom with one marker edge removed is two-connected, so each of its real edges lies on such a circuit. Thus \(p_e\le R=O(n^2)\), sufficient in (4). When \(u_e\ge(\theta+\Delta)l_e\) and the displayed tolerance holds with \(\epsilon_0<1\), at least one price at or above \(l_e\) is real, so \(l_e\le p_e\).

Consequently M is bounded if at its realizing opening every slot is covered by the stated fixed cheap, genuine positive-excess or direct alternatives or the near-full intervals with ratio \(\Theta\) and the indicated tolerance. An error fraction tending uniformly to zero **on the designated intervals of each opening** suffices. This is weaker than demanding size proportional to the original maximum and no missing integer anywhere. It remains a genuine hypothesis. In particular a different asymptotic condition, a vanishing error fraction only along slots whose scales go to infinity, need not say anything at the fixed intermediate scales in the proof.

For general marked graphs (5) also gives a lower bound on the excluded set. Given the fixed data and the polynomial bound on aperture scales, the failure of an order bound requires more than \(C_1 n^{1-\kappa}\) distinct marked or exempted anchor sites for every fixed \(C_1\), provided (4) holds elsewhere at its fixed tolerance. This is an anchor count, not a charge for the physical orders of omitted slots.

See [the numerical and graph checks](check_nonisolated_layer.py) and [receipt](check_nonisolated_layer.txt) for independent tests of the donor rounding and interval calculation, the isolated-hole control, incomplete-interval sums and the auxiliary forest. No actual ordinary body realizing the synthetic menus is asserted.

## 6. Any fixed positive margin measured against the true maximum

When the nominal interval has \(u_e-2l_e\ge\gamma p_e\) for fixed \(\gamma>0\), there is a version requiring **no donor or lower-scale estimate**. In particular its ratio need not exceed \(\theta_*\), and \(l_e\) can be much smaller than \(p_e\).

Use the assumptions of §5 on marks and take \(p_e\le C_1 n^q\) on the designated slots. Apart from the fixed cheap, exact-positive and direct choices there, require just
\[
       1\le l_e\le u_e\le p_e,\qquad
       u_e-2l_e\ge \gamma p_e,\qquad
       |[l_e,u_e]_{\mathbb Z}\setminus A_e|
                            \le\epsilon_0 p_e .                  \tag{6}
\]
For a sufficiently small **fixed** \(\epsilon_0>0\) the conclusion of §5 holds.

To verify this, take the marked bound first for exact intervals with common positive fraction \(\min(\delta,\gamma)\) at the given J. In the layer proof assign scale \(p_e\) instead of \(l_e\). For total scale P′ on a circuit the total missing count h is at most \(\epsilon_0 P'\). Every interval span is at least \(\gamma p_e\) and the total nominal excess is at least \(\gamma P'\). In a balanced circuit split the scales into two groups of sum at least \(h/\gamma\), by the same argument as [nonisolated layers §3](nonisolated_layer.md#3-a-consequence-for-incomplete-menus) using \(\epsilon_0\le\gamma/(4A+4)\) at the fixed ratio A. Their convolution gives a genuine interval of excess at least
\[
                              \gamma P'-3h\ge\gamma P'/2 .
\]
All forest and prefix estimates apply verbatim. We get (5) at the true scale \(p_e\). Choosing T after the ordinary marked bound and then requiring \(\epsilon_0\le1/(2T)\) gives (6) with no holes on all the retained edges. The original positive fraction remains unchanged. No auxiliary slot or graph enlargement was used.

One may also mix (6) and (4) in the same opening, including slots of (4) with \(p_e/l_e\) unbounded. First fix the exact-donor comparison constants to include the positive fraction in (6). Use the assigned scales \(p_e\) or \(l_e\) respectively. Every nominal interval has span and nominal excess at least a fixed positive fraction of its assigned scale, which is all the payment requires. A missing fraction tending uniformly to zero relative to the number of integers in the aperture is allowed as well, after truncating overly wide apertures at a bounded multiple of their lower ends **only if the resulting missing count still has the required bound**. Alternatively for apertures with \(u_e\gg l_e\) use \(u_e\) as the assigned scale and retain a central subinterval of bounded ratio greater than \(\theta\), losing only an absolute factor depending on the chosen ratio in the fraction missing. This subinterval can be chosen with lower endpoint at least \(L_0\) when \(u_e\) is sufficiently large.

## 7. Half density on moving windows suffices

There is a stronger version of §§5–6. Keep the same threshold order, mark and price bounds and either type of nominal interval, but **drop the bound on its total number of holes**. Put \(r_e=l_e\) in the donor case (4), \(r_e=p_e\) in (6), so for one fixed \(0<\gamma_0\le1\) the nominal intervals obey
\[
                          u_e-2l_e\ge\gamma_0 r_e .
\]
As before \(P=\max r_e\le C_1 n^q\). The new sufficient condition for a small fixed \(\epsilon_0>0\) is
\[
     |A_e\cap I|\ \ge\ |I|/2 \quad
     \text{for every integer subinterval }I\subseteq[l_e,u_e]
     \text{ of odd cardinality } |I|\ge\epsilon_0 r_e .          \tag{7}
\]
Here \(|I|\) counts integers. No fixed strict margin above half is needed. The order bound follows as before. The proof uses a common odd size within each price class. We specify the costs since an arbitrary half-density estimate on the entire interval would not be sufficient.

Use the same fixed ratio A as in the [layer recurrence](nonisolated_layer.md#4-the-block-count-in-a-prefix), for \(\eta=\kappa/(2q)\). Put \(\sigma=\gamma_0/10\). At scale s take a simple logical circuit balanced for \([s,As)\). Thus at least two designated edges are in this class and none have scale reaching As. For each represented class \([v,Av)\) with \(v=s,s/A,s/A^2,\ldots\), let
\[
                          h_v=1+2\lfloor \sigma v/2\rfloor .
\]
It is the largest odd integer no greater than \(1+\sigma v\), with \(h_v\ge \sigma v/2\) and \(h_v-1\le\sigma v\). In particular \(h_v\ge\epsilon_0 r_e\) for edges in this class once \(\epsilon_0\le\sigma/(2A)\). It fits in their nominal intervals. Each such menu has a true value among both the first and the last \(h_v\) positions. Its successive gaps inside that interval are at most \(h_v\), since a missing block of \(h_v\) integers is impossible.

Choose two of the top edges, 1 and 2. The actual pair sum contains every integer between
\[
              l_1+l_2+h_s-1,\qquad u_1+u_2-(h_s-1).
\]
Indeed any such target has at least \(h_s\) consecutive integer possibilities for the first variable, with the second in its prescribed interval. Restrict to exactly \(h_s\) of them. More than half the choices work for the first variable by (7) and oddness, and more than half for the second by the reflected window. At least one works for both. This step never requires two choices in a single slot.

The resulting interval has width at least \(2(\gamma_0-\sigma)s\). Every further designated menu, restricted to its own nominal interval, has successive gaps at most \(1+\sigma s\). Thus its translates of the present interval overlap or abut. The width cannot decrease. The total losses at either end after adding all designated slots are at most \(\sigma\sum r_e\), counting the first pair's one trim and at most \(h_v-1\) for each subsequent edge. Consequently the obtained full interval has signed excess at least
\[
                             (\gamma_0-3\sigma)\sum r_e.
\]
Adding the fixed choices at the other edges gives (4) of [the layer payment](nonisolated_layer.md#3-a-consequence-for-incomplete-menus), with \(\gamma_0\) in place of its \(\gamma\). Cuts, forests, even-set averaging and the recurrence give (5) here. Their constants are uniform for \(\epsilon_0\le\sigma/(2A)\).

Now choose T as in §5, then decrease \(\epsilon_0\) further to at most \(1/T\). The remaining designated edges after deleting scales at least T pass (7) even on each singleton. Their nominal intervals are exact. The fully covered marked bound therefore finishes the proof, including the genuine order check for any donor copies.

In fact only one odd window size per class, tested at every location, is needed on the scale partition starting with T. Below T use singleton windows. Above T use \(h_v\) at the class starting at \(v=T A^j\), \(j\ge0\). All the recurrence calls for \(h(T)\) use just this grid of classes, and the singleton rule suffices to absorb the unclassified smaller designated terms in a balanced circuit.

An asymptotic estimate of \( |I|/2-o(|I|)\) on eligible odd windows does not by itself give the intersection used here. For instance both menus could omit just the middle member and otherwise be complementary under reflection. The condition in (7) is an integer inequality.

[Odd-window controls](check_half_layer.py) and the [receipt](check_half_layer.txt) exercise every supported pair of small integer windows in the test range, translated menus at multiple scales, and the layer and top-price exponents. They include separate negative controls for equal halves at even cardinality and for dropping a single required point at odd cardinality.
