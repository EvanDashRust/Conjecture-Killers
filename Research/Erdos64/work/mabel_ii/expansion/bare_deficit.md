# Locating both the bare edges and the shortage of prices

2 January 2027 UTC. The logical circumference in the [absolute width estimate](../../astra63/width_absolute_half.md#1-formula) may be replaced, for the **whole count**, by one much more restricted number. A large deficit beyond the width cost forces a rigid occurrence with a simultaneous shortage of its own, many bare edges on **every** maximizing terminal route, and failure of the all-list spread lower bound. The location need not maximize the logical circumference. We also apply this result to the original disjoint accesses, retaining the fixed intermediate price band.

## 1. Local quantity and inequality

Use an actual ordinary raw or a genuine nonbare serial slot strictly below N. All prices are true lengths with the actual joins. Write \(A\) for the menu, \(p=\max A,\ f=|A|-1,\ w\) for consecutive width in increments, and
\[
                              D(A)=(p/2-f)_+ .
\]
Use [the spread R and the interval excess E](rigid_transfer.md#1-statement-and-inputs). At a rigid raw y of maximum q, let b(y) be the **minimum** number of bare logical edges among all terminal routes at its opening attaining q. Fix \(0<\eta<1\). Define
\[
 H_\eta(A)=
 \max_y\ \min\{b(y),D(A_y)\},
 \quad\text{over rigid y with}\quad
     R(y)<(1+\eta)q,\qquad E_y<\eta q/2.                         \tag{1}
\]
Include the starting raw if appropriate and use zero for an empty maximum. This is taken in the actual derivation of A, including the raw terms of a starting slot. Then
\[
                      \boxed{\quad D(A)\le
                       C_\eta(1+w+H_\eta(A)).\quad}              \tag{2}
\]
The constants use the ordinary uniform inputs below, with no new order or density premise. In particular there is no factor of the number of different scales or of the depth of the derivation. This assertion is for total cardinality. It gives no suffix estimate by subtracting counts.

Consequently if \(D(A)\ge 4C_\eta w\), there is **one** rigid y from (1) with
\[
          b(y),\ D(A_y)\ \ge\ D(A)/(2C_\eta),\quad
          q\ge D(A)/C_\eta,\quad w_y\le w.                       \tag{3}
\]
We used \(w\ge1\). A fixed positive proportional deficit with \(w=o(p)\) now forces \(q\asymp p,\ b(y)\gtrsim p\) and \(D(A_y)\gtrsim p\) simultaneously. The assertion allows a full-price child only up to \(q-b(y)\) on a maximizing route.

## 2. A bound on the discarded cost

Write \(W=1+w,\ Z=W+H_\eta(A)\) at the initial menu, kept fixed below it. Every occurrence translates inside A, since one can fix a path using it in each ancestor, including real flank costs. Use these inputs of [the absolute width proof](../../astra63/width_absolute_half.md#2-expansion-at-the-actual-width).

* Every compatible list of raw terms has summed maxima at most \(KW\) on terms of maximum at most \(4W\) and at most K larger terms.
* On any one maximizing descent, write \(\Delta\) for the difference of the parent and continuing raw maxima, equal to the maximum actual movement outside the chosen child. Nonplain steps with \(\Delta\le4W\) have summed \(\Delta\) at most \(KW\), with at most K other nonplain steps.

K is a common absolute constant, enlarged to at least two. These are [the list and descent inequalities](../../astra63/width_rank_budget.md#1-bounded-rank-along-a-descent) with a common width cap. For the first one, use the unit change and linear excess cardinalities on the simultaneous list. For the second, a child's choice remains free at every actual movement. The nonplain steps with no unit pair have bounded advance and a change of two, usable with the final raw unit change. The others have the [linear movement count](../../astra63/ordinary_two_tracks.md#5-conclusion-and-ordinary-movement-menus) and a unit change. These estimates apply even inside a wide unqualified starting raw using its own w. The same constants work below it. The first bound also follows by applying the independent list test with the larger cap W. The second follows from the clipped sum in (1) there, increasing K for the factor four.

At any current raw stop at price at most \(4W\). For a larger rigid raw y stop also in any of the following cases.

1. \(D(A_y)\le H_\eta(A)\).
2. \(E_y\ge\eta q/2\), so \(q\le2W/\eta\) since \(E_y\le w_y\).
3. \(R(y)\ge(1+\eta)q\).

Otherwise expand one maximizing route attaining b(y). By (1) it has at most \(H_\eta(A)\) bare edges. Expand every large parallel raw on one maximizing alternative. On each expanded route keep all its immediate raw terms, stopping at the small ones. For a current serial slot use its own fixed list as a formal starting node. Such a formal node is used only once per tree.

Write t for the current maximum, \(q_i\) for the maxima at the stopped large raws and a for the number of expanded parallel nodes with exactly one child on their chosen alternative. Each such node is plain and pays two leads. There is a constant \(C_0\) depending only on K such that
\[
       0\le t-\sum_i q_i-2a\le C_0 Z,\qquad
                f_{\rm current}\ge\sum_i f_i+a,\qquad \#i\le K.  \tag{4}
\]
For a small starting raw this holds directly with \(C_0\ge4\).

Here is the count for (4). Across the entire frontier the small raw terms have summed maxima at most \(KW\) and count at most \(KW\), since their prices add independently on this one maximizing tree. In the tree of nodes above \(4W\), any antichain is an independently adjustable list, so there are at most K leaves and at most K branching vertices. This includes as leaves large expanded raws having only small children or none. There are at most \(2K\) chains of unary edges, allowing a possible chain above the first branch. Keep a formal serial root separate, with at most K large children in its first list.

On each such chain all nonplain moves of advance through \(4W\) together pay at most \(KW\), including every unit on their selected routes outside the continuing child. At most K other nonplain moves per chain remain. Thus the only expanded nodes still owing any units, apart from the a plain steps already paid, are the formal root, at most \(2K\) branching and leaf nodes, and at most \(2K^2\) further unary nodes. At each such node the true unit cost is at most \(H_\eta(A)+2j+2\) for j raw children, since a nonbare slot with l terms uses at most \(l+1\) units. There are at most K large children at each and at most \(KW\) small children in total. This proves the upper bill, for example with \(C_0=100(K+1)^3\). Counting a small child a second time in an upper bill is harmless. Nonnegativity follows from actual decomposition and paid leads. For cardinality each plain node contributes a new price by the opposing unit or power as in [the parallel comparison](rigid_transfer.md#2-a-fixed-shortage-of-prices-descends-to-a-rigid-opening), and every other expanded node contributes at least the sum of its children's f. Only the retained stopped terms are counted in the sum in (4).

## 3. A finite increase to half

Use \(0<c\le1/4\) with \(f_i\ge c q_i\) at every raw, by the [uniform raw count and unit change](spread_obstruction.md#1-the-single-missing-inequality). Assume for all raw occurrences in the starting menu that
\[
                            f_i\ge\alpha q_i-C_j Z
\]
at some \(c\le\alpha\le1/2\), starting with \(C_j=0,\ \alpha=c\). Put \(\alpha'=\min(1/2,(1+\eta)\alpha)\).

For a stop of type 3 take an admissible witnessing list. Delete terms of maximum at most \(4W\), losing at most \(2KW\) from its spread test. At most K terms remain. The one-correction estimate with [the deficits on individual terms](serial_pressure.md#1-an-additive-inequality-with-one-width-charge), improved in [the all-arity proof](spread_obstruction.md#2-a-bounded-cost-even-with-unbounded-arity), gives
\[
             f_y\ge\alpha(1+\eta)q
                     -2\alpha KW-2K C_j Z-1-w .
\]
Indeed \((\alpha d_i-f_i)_+\le C_jZ\) since \(d_i\le q_i\). The bound is trivial if the retained list was empty. For a stop of type 1 or 2 use its defining alternative. Thus for **all** the large stops we have
\[
             f_i\ge\alpha' q_i-L_jZ,\qquad
               L_j=K+2K C_j+3+1/\eta .
\]
Applying (4) at every possible current raw, or the initial slot, gives
\[
    f_{\rm current}\ge\alpha't-(C_0+K L_j)Z+(1-2\alpha')a .
\]
The last term is nonnegative. In particular this proves the induction with \(C_{j+1}=C_0+K L_j\). Take
\[
         m=\left\lceil\log(1/(2c))/\log(1+\eta)\right\rceil,
                          \qquad C_\eta=C_m .
\]
This proves (2). Only the uniform movement and counting constants are left unevaluated in this recurrence. In particular the bound permits large arity and long parallel chains, and does not pay a separate constant at every node of those chains.

## 4. Consequences for accesses from the original logical circuit

Take M and a marker-free cycle C of length \(m_0\ge c_0M\) as in [the access theorem](../credit.md#1-a-sufficient-test-with-sparse-access). M is the largest such logical length in a strict derivation. Fix \(0<\zeta<1/10\), use \(\eta=\min(\gamma/8,\zeta/2)\) as in [the rigid transfer](rigid_transfer.md#1-statement-and-inputs), and fix a number \(T\ge1\), as large as desired. Retain all the prior comparison guards. We detail the two price ranges because the first does not disappear on taking a sequence of large orders.

Choose a small fixed positive \(\delta_0\) and a large fixed J as specified below. Use as fixed slots those with price at most J, an actual unit, or signed excess at least \(\delta_0 p\). Take the width credit coefficient \(A_0\ge 4C_\eta(T+1)\) and the whole count \(b=p\) in that theorem. For sufficiently large M there are more than \(\sigma_0m_0\) vertex-disjoint paths in the opening from C to endpoints of nonfixed slots. Each of these slots has one of the following two properties for fixed \(H>J,\ \epsilon_0>0\).

* **Intermediate band** \(J<p<H\). The slot contains a rigid witness y satisfying the spread and E restrictions in (1) with \(q\gtrsim_\eta p\). This first conclusion alone does not supply many bare edges at y.
* **Large prices** \(p\ge H\). The same restrictions hold at a rigid y with
\[
     b(y),\ D(A_y)\ \ge\
                2(T+1)w+\epsilon_0 p/(2C_\eta),\qquad w_y\le w.    \tag{5}
\]
In particular the witness has a fixed fractional deficit and a fixed fractional number of bare edges on every maximizing route. The fractions can depend on T and the fixed data. In (5) w refers to the whole accessed slot.

Indeed the second branch has \(p/2-|A|>A_0w+\epsilon_0 p\) by [the actual access alternatives](../credit.md#2-consequence-without-any-menu-hypothesis). Apply (3). The access fraction \(\sigma_0\) is independent of \(A_0\), though the other thresholds can depend on it.

For the intermediate branch the following serial observation suffices. Put \(P_*=\sum p_i\) over the constituent raw terms of the slot. At most k+1 actual units are added for k terms, so \(P_*\le p\le 2P_*+1\). With \(\epsilon\) as in the rigid transfer, put \(\lambda=\min(\gamma,\epsilon/2)\) and choose \(0<\tau<c\lambda/200\). If every raw term above or at \(\tau P_*\) has \(E_i\ge\epsilon p_i/2\), keep those actual intervals and use the whole sum of all smaller terms. Exactly [the serial calculation](spread_obstruction.md#4-at-the-scale-of-the-actual-physical-circumference) gives
\[
                      E(A)\ge \lambda P_*-36\tau P_*/c-4-1/\tau .
\]
Here the last step is an interval **in the slot**, requiring no closing cycle at its two terminals. Thus choosing \(\delta_0=\lambda/10\) and J sufficiently large forces a constituent with \(p_i\ge\tau P_*\) and \(E_i<\epsilon p_i/2\). Increase J before the access theorem to put all such terms above the rigid transfer threshold. That theorem gives the indicated y. The same argument works for any such nonfixed slot independent of its access.

At most two paths can nominate the same slot. Keep one for each distinct nominated slot. Their open supports are disjoint. The rigid pieces in different supports can share at most the actual common logical endpoints of the starting slots, including when an end is identified. In particular deleting those two possible endpoints from each leaves disjoint physical interiors. No assertion uses all these slots on one path or cycle. In the first band J may have been chosen arbitrarily large in advance, but the access coefficient can depend on J. This does not give a common fraction of accesses at prices tending to infinity.

### The circumference at the very same opening

Let \(L_y\) be the longest marker-free logical cycle **at y itself**. Use [the logical path bound (5)](../../astra63/width_rank_budget.md#5-even-an-unqualified-root-now-has-a-linear-logical-bound-in-mw), in the form \(b(y)\le C'(L_y+w_y+1)\). Take \(T\ge 2C'\). Then the large-price witness satisfies
\[
                  L_y\ge b(y)/(2C')\gtrsim_{\epsilon_0,\eta} p.
\]
Every proper slot of y has maximum at most q, since every slot occurs on some terminal route. In fact **all** real slots at y have maximum at most \(q-c_*p\) for a fixed \(c_*>0\) once H is sufficiently large. For a nonbare slot g use [the movement lower bound (3)](../../astra63/width_rank_budget.md#3-a-movement-lower-bound-at-every-rigid-scale-with-at-most-two-exceptions) at y. It bounds \(L_y\) by a fixed multiple of one plus the maximum outside movement and the two minima at g and its possible cut partner. Both minima are \(o(q)\) by [whole-slot pricing](../../astra63/signed_global_tradeoff.md#1-result). Hence the movement has maximum at least a fixed fraction of p. It accepts the whole g menu independently. The claim for bare slots follows directly. Raising H only shifts more prices to the first band.

In both branches take J large enough for [the whole-slot comparison](rigid_transfer.md#5-what-this-buys-at-the-minimum). At the indicated rigid occurrence the one-third incompatibility and the one-seventh bounded cover apply to all whole slots, with the fixed slack \(\zeta\). In the second branch these statements, (5), and the logical cycle and outside movement lower bounds apply **together**.

## 5. What remains

This gives a sufficient condition for a ceiling at the original maximizing opening. Rule out, off a set of low access rank as specified in the access theorem, both the nonfixed intermediate band and the large-price configurations in §4, with constants in that order. Then apply [the order conversion](../transfer.md#2-conditional-conversion-at-a-genuine-first-failure) using the one-defect minimum and the separate no-bivalent argument. Conversely the simultaneous conclusions in the second branch have not been contradicted. In particular, the lower bound on outside movement is a bound on a **maximum**. It is not the diameter of an adjustable interval in a closing cycle. The opening contributing these bare edges can be much smaller than the unrestricted order. No polynomial lower bound on expansion follows.

[Exact checks](bare_deficit_check.py) and [receipt](bare_deficit_check.txt) test the tree charge, the finite coefficient recurrence and the threshold implications. No enumeration of ordinary physical bodies through the unevaluated thresholds is claimed.
