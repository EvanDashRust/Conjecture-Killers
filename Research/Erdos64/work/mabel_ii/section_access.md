# Reaching a bounded large body cheaply, with its entire menu intact

1 January 2027 UTC. This puts [the repeated sections](repeated_sections.md) near the **true minimum**. The older [price-run theorem](../astra63/cheap_consecutive_prices.md) and [quantitative order estimate](order_activation.md) allow their changes to occur on arbitrary parts of a traversal. Here all choices of a whole ordinary descendant are available. An unbounded series of individually small bodies never counts as one large ordinary body in the search.

## 1. Result

Use an ordinary raw X of order \(v<N\) with true extrema \(d,p\), and any of its [physical derivations](../astra63/general_pole_geometry.md#physical-bodies-and-decomposition). Fix an integer \(a\ge1\). There is a constant \(D_a\) such that for sufficiently large p there is a proper raw occurrence W of order in \((a,D_a]\) and **one fixed exterior on a terminal traversal** with the following properties. W has both its ports off the ports of X, and its entire menu can be used. The highest cost including this exterior is at most
\[
             d+\min\left\{o_a(p),\
                    C_a\big(\log_2(2+v)+p\,2^{-c\sqrt{\log_2(2+p)}}\big)
                                                          \right\} . \tag{1}
\]
Here c is absolute and each error is uniform. In particular choose a larger than the bound for [the desired repetitions](repeated_sections.md#1-terminal-and-internal-versions). There are then r independently adjustable, pairwise vertex-disjoint copies of an identical ordinary body of maximum at least J on **one** such cheap traversal. There is also an internal cycle using the same copies. The prices on this traversal are available with the same first edge and last edge throughout.

For a serial slot **containing a raw term of order greater than a** the same **price bound** holds with the slot's own \(d,p,v\), by using just that raw and minimizing the others, for large enough p. A term of bounded maximum has bounded order, and can use an inclusion-minimal descendant of order greater than a. For a term with maximum tending to infinity use (1). In both cases the exterior of W includes all remaining true joins. For bounded terms W might be the chosen term, possibly including one of the chain poles. In §6 we give a version always avoiding the slot poles with a fixed additional threshold.

## 2. Live bodies and the cheap search

Use the same p throughout the search. Write
\[
       T_0=p\,2^{-c_0\sqrt{\log_2(2+p)}},\qquad
       T_1=p\,2^{-c\sqrt{\log_2(2+p)}} .
\]
Take \(c_0>0\) small enough for [marked access](marked_access.md), [the signed theorem](../astra63/signed_global_tradeoff.md#1-result) and the absolute exponent of [the bounded clock](../astra63/no_raw_prices.md#the-clock-for-selected-positions). Thus every proper raw and every whole slot has minimum \(O(T_0)\), and **every proper raw has an exterior closing path** of cost \(O(T_0)\). For the last assertion take the bypass of its parent slot together with the remaining terms of that slot at minima. At a parallel parent take the other alternative. All choices in the proper raw close with this one path. The error scale can be increased by a fixed factor. Constants denoted by C with a subscript may increase from line to line. Take \(0<c<c_0/4\).

Increase a to at least four. Every raw of order above a contains one of order in \((a,F(a)]\) by descending to a lowest such occurrence and using [the bounded-child test](repeated_sections.md#2-the-bounded-child-test). Set \(D_a=F(a)\). We will prove that for \(T_1\le B\le p/2\) a failure to reach any such W with its full menu through \(d+B\) implies
\[
                             \log_2 v\gtrsim_a B,                \tag{2}
\]
and that failure is impossible for \(B=\epsilon p\) with any fixed \(0<\epsilon\le1/2\).

Call a raw live when its maximum is at least \(b=B/100\). Color a slot green when it contains an immediate raw term of order greater than a. All nongreen slots satisfy
\[
                       E(A)\ge\delta p(A)-C_a                   \tag{3}
\]
and pass the fixed positive or bounded test by [bounded children](repeated_sections.md#2-the-bounded-child-test). Constants here depend on a. Every live node has a green slot, since otherwise its order is at most \(F(a)\). A green term which is not live gives an immediate solution inside that term, at cost less than b there, by choosing a lowest W and routing to it, always fixing everything outside W.

At a live rigid opening choose a terminal route through a green slot g, at minimum cost \(O_a(T_0)\) by [marked access](marked_access.md), adding d at the initial node if necessary. Every slot is on a terminal route. At a parallel opening choose a green alternative, at cost \(O(T_0)\). If g has no live term, use the immediate solution. Otherwise choose one live child Y there. Let U be the entire menu of added costs on using Y, independent of its own price. Put \(t=\max U\).

* If \(t\ge b\), descend to Y at minimum movement cost. Call this an exceptional step.
* If \(t<b\), any other raw of order above a encountered **on any route through Y** gives an immediate solution. Indeed all those other terms together with the movement outside them are priced within t on that route and Y can be used at minimum. Consequently, absent this solution, every sibling in g has order at most a and every other slot compatible with g is nongreen.
* There is at most one incompatible slot h by [the three-edge test](repeated_sections.md#3-a-rank-which-counts-whole-sections). Include the opposite alternative in this convention at a parallel node. In a rigid opening delete g, h if present and the marker, marking their at most six ends. By marked loss at the fixed nongreen parameters the skeleton has bounded order. Every slot other than g,h lies on a circuit avoiding both and the marker. Indeed in the completion minus the marker and g the only possible bridge is h, by 3-edge-connectivity and symmetric difference. A circuit there cannot use that bridge. On each such circuit (3) gives a bounded price sum. Thus **all slots other than g,h are bounded in maximum**.
* If h is green it is now reachable at minimum cost \(O_a(T_0)\), since the route through it uses only bounded other slots. Test h in the same way. Take any immediate solution, or prefer an exceptional descent if its movement maximum is at least b. Otherwise retain both continuations. If h is absent or nongreen just retain the descent through g.

At each remaining, ordinary step there are one or two continuations. A binary node is either parallel or split by the actual three-edge cut through its two indicated slots and the marker. A unary node need not be parallel. All movements have positive minimum and on every ray the sum of the movement maxima is at most p by actual nested substitution. In particular there are at most \(p/b\) exceptional steps. The child chosen at such a step has movement minimum \(O_a(T_0)\), adding d only at the root.

## 3. The cost through a given depth

Every ordinary movement has
\[
            t=O_a(T_0),\qquad E(U)\ge \delta' t-C'_a            \tag{4}
\]
for fixed \(\delta'>0\). In fact the part outside the continuing slot uses boundedly many bounded slots. In that slot all other terms have bounded order. Their number k is at most the slot minimum, \(O(T_0)\), and the unit bill is at most \(k+2\). The unit-pair calculation of [repeated sections §2](repeated_sections.md#2-the-bounded-child-test), allowing one more unit and the bounded shift, gives (4). Fix one possible exterior skeleton route when obtaining its interval. Bounded variations of that shift cannot increase t by more than a fixed constant.

For any initial segment of l descents, omit its first step and start with the cheap exterior of the proper child there. At the bottom use a cheapest price. Fix exceptional steps at their minima. On the other steps use the independent intervals from (4). This gives a genuine simple cycle for each tuple. Thus, restoring a possible ordinary first step by its individual bound, we have
\[
                    \sum_{\rm ordinary} t
                       =O_a\big(l+(1+p/b)T_0\big).               \tag{5}
\]
This uniform bound is why long strings of bounded raw terms cannot exhaust the budget in a few levels. The order argument alone at the immediate skeleton would not bound those strings in g.

Take \(L=\lfloor c_a B\rfloor\) with fixed \(c_a>0\) sufficiently small. Since \(pT_0=o(B^2)\), every initial segment through L steps costs at most \(d+B/4\) at the stated reference choices, even using arbitrary ordinary movements. An immediate solution there, including a further access, the current live minimum when needed, and the extra b, fits through \(d+B\). No level stops by small maximum since all chosen children are live. Under denial the indicated tree therefore continues throughout L levels. We fix minimum movements on its edges for reference. In particular its total advance on each ray is \(O_a(B)\) after dropping a possibly exceptional root.

## 4. There must be many actual forks

On any ray through L levels there are \(o_a(B)\) exceptional steps. We next bound unary nonplain steps, where plain means a parallel alternative consisting of just the continuing child with the two outer leads. The [movement theorem](../astra63/general_pole_geometry.md#nonplain-steps-and-the-possible-third-edge) gives a change of one or two at every nonplain step, including a dipole with siblings.

Suppose \(\Omega(B)\) ordinary unary nonplain steps occur. By (5), on a positive fraction of these t is bounded by a common constant K. Each of them has a bounded connector in the [two-cap construction](../astra63/general_pole_geometry.md#bounded-advance-positions-on-a-clock), except possibly at a large nongreen opposition h. We show that a positive fraction still have bounded connectors. Otherwise take the steps with such h, ignoring the initial step. Choose minimum reference movements, with cumulative values \(F_i\). For two indicated steps \(i<j\) their two independent h prices together with a nonnegative fixed cost at most \(F_j-F_i+O_a(K+1)\) give a simple cycle. Indeed the lower cap at i uses the remainder of its tracks and both flanks, while the upper cap at j uses the prefixes there. The approach paths are bounded because all other slots are bounded. The intermediate movements are taken at minimum. By (3),
\[
              \delta(p_{h_i}+p_{h_j})\le F_j-F_i+O_a(K+1).
\]
Over a coordinate range \(O_a(B)\) all but any fixed small fraction of a linear list have a neighbor at bounded distance. This bounds their h prices. Nonexistent or bare oppositions already have bounded connectors.

On the retained linear list choose instead the lower of the two movement choices at each such level, as in [the bounded clock](../astra63/no_raw_prices.md#the-clock-for-selected-positions). The connector bound still holds, by the bounded other slots and the cap construction on these new tracks. The clock uses only actual shifts and simultaneous substitutions on the chosen descent, with total movement maxima at most p. It applies on arbitrary descents as explained in [the thin-step check](../astra63/cheap_paired_runs.md#2-a-bound-on-exceptional-thin-steps). It bounds the number of these levels by \(O_K(p2^{-c_2\sqrt{\log_2(2+p)}})=o(B)\), a contradiction. Here \(c_2>0\) is absolute, since the fixed movement and connector bounds enter as an additive constant inside the logarithm estimate. This proves the unary nonplain bound.

There is a fixed bound on a consecutive run of ordinary unary **plain** levels. Their opposite caps are nongreen. At two such levels in a run,
\[
                    \delta(p_{h_i}+p_{h_j})\le 2(j-i)+2C_a
\]
by the physical two-rail closure and (3). Hence in a run of length q, at most \(1+q/100\) caps exceed a sufficiently large fixed constant. On the rest take a unit or the actual even power of a nonunit rung via the [fresh bivalent comparison](../astra63/general_pole_geometry.md#a-maximizing-descent). By [aligned service](../astra63/mixed_aligned.md#counting-lemma), \(q\le14(1+q/100)+O_a(1)\). This proves the bound, say R.

It follows that every ray has \(\Omega_a(B)\) binary steps. Choosing uniformly at each fork gives each depth-L leaf probability at most \(2^{-\Omega_a(B)}\). Incomparable leaves have private open interiors in X. This proves (2). In particular (1) with the stated quantitative expression follows on taking B a sufficiently large fixed multiple of \(\log_2(2+v)+T_1\) if this fits below \(p/2\), and by the original maximum with an enlarged constant otherwise.

## 5. A sublinear cost even at huge order

Take \(B=\epsilon p\) in the same denial. On any ray, the total t of ordinary **nonplain** steps is now \(o(p)\). To verify this, first observe that a binary nonplain move has a unit pair. In parallel this uses an actual sibling, and at a rigid binary split a nonsingleton cut shore gives the unit. A unary nonplain move lacking a unit has bounded t by [the thin-step description](../astra63/cheap_paired_runs.md#2-a-bound-on-exceptional-thin-steps). Its total cost is negligible by §4.

Discard the initial step. Divide the remaining ray into stretches of ordinary steps, splitting also to keep the total movement maxima of each stretch at most \(b/10\). There are \(O_\epsilon(1)\) stretches by (4), the maximum p on total movements and the exceptional count. If the assertion failed, one such stretch would have total nonplain maxima \(\Omega(p)\). On the steps above a large fixed t cutoff use (4), giving interval widths at least \(\delta't/2\). On bounded nonplain steps with a unit use the pair. Fix all other choices. Thus the movements in the stretch offer an interval of width \(\Omega(p)\) and upper endpoint at most \(b/10\).

The last live child has maximum at least b and at most p. Its entire true menu has gaps \(o(p)\) including its minimum from zero by [vanishing gaps](../astra63/vanishing_gaps.md). Add it by overlapping translates. The first node of the stretch is proper, so its exterior closure costs \(O(T_0)\). This gives a cycle interval extending from at most \(b/10+o(p)\) to at least b, impossible. This proves the assertion uniformly.

On the search tree use the cumulative reference cost \(F_u\) to each node u and its shifted **whole** menu \(T_u=F_u+A_u\). These are nested on every descent. Fix a fair ray with at most \(O(\log p)\) forced choices for each one of the p possible prices in the initial menu. Indeed whenever only one of two retained children carries a fixed price, preserving it costs probability one half and a lost price never returns. Apply the [simultaneous forced-choice bound](../astra63/costly_row_reflection.md#1-whole-menus-in-a-common-frame). At an actual parallel fork u, any two prices x,y persisting into the taken child with
\[
                            x+y-2F_u\text{ dyadic}
\]
charge such a choice for x. The other child cannot carry x, since that would close the two different parallel branches using y on the taken side. The shifts in the two branches need not be equal.

Take a longest stretch of ordinary steps on this ray after the first, ending at Y. Its reference advance W is \(\Theta_{a,\epsilon}(p)\), since the number of exceptional steps is bounded and all movements cost at least one. The nonplain levels have total advance \(o(p)\). On each remaining run of plain levels, at least one in each \(R+1\) consecutive levels is an actual parallel fork by §4.

Here are the reflection details. Take fixed \(m>100(R+1)\). By [linear consecutive starts](../astra63/linear_consecutive.md) in the final live Y, there is a window \([u,u+W/10]\) containing \(\Omega_{a,\epsilon,m}(p)\) starts y of integer intervals \([y,y+m]\) in \(A_Y\). Use the least power D at least \(u+W\) and one price a' of Y within \(o(p)\) of
\[
                            \max(0,D-u-2W).
\]
This lies between zero and u, since \(D\le2(u+W)\), so the choice follows from the mesh. Then \(W-o(p)\le D-u-a'\le2W+o(p)\). For every retained start, any distance q satisfying
\[
                           D-a'-y-m\le2q\le D-a'-y
\]
would allow the two shifted prices from Y to sum to D in a fork at reference distance q above Y. Only \(o(p)\) starts have a window reaching outside \([1,W]\), since distinct starts are integers and any excess at the ends is \(o(p)\). Discard also those whose q-window meets a nonplain movement interval or a stretch endpoint, including a buffer of \(2R+4\) on either side. The lost length and number of boundaries are \(o(p)\), hence this costs \(o(p)\) starts for fixed m.

Every remaining window includes a parallel fork at its actual distance, since within a plain run the reference spacing is two. At most \(m+1\) starts use any one distance. Each resulting fork is charged to **the one price** \(x=F_Y+a'\), paired with \(F_Y+D-a'-2q\) which also persists. This gives \(\Omega(p)\) forced choices instead of \(O(\log p)\), impossible. Thus the first error in (1) holds. By minimizing the highest cost over all possible W and fixed exteriors we can take both bounds on the same witness.

## 6. Actual use on an opening

At a given J,r choose a large enough to ensure the repeated-section property inside every W in (1). To stay off both ports of a serial slot it suffices that one raw term have order greater than a fixed \(A_0\). Choose \(A_0\ge D_a\) large enough that its price passes the activation threshold in §1, using [bounded order at bounded price](../astra63/mixed_price_barrier.md#1-law-and-conclusion). Then use the proper W in that term. No joins move. A slot having no such term passes a fixed positive or bounded test by [bounded children](repeated_sections.md#2-the-bounded-child-test).

Hence on a simple logical cycle, at **every** slot with a term above \(A_0\), r identical sections can be exposed simultaneously inside the slot at extra cost
\[
                  \min\{o_{J,r}(p_e),\
                       C_{J,r}(\log(2+v_e)+T_1(p_e))\}
\]
beyond its true minimum. Errors are per slot as its maximum grows. Use the exterior traversal of W in that slot and fix all other transits at minima. The chosen copies can be varied on the same simple physical cycle without any further extra cost beyond this allowance. The type may vary between slots and is drawn from one finite list. These statements follow from substitution of entire independent through paths and also hold on a single genuine terminal route.

The fixed menu size and bound in (1) do not give a positive relative interval in the large slot. In particular an \(o(p_e)\) access cost can still exceed the span of a fixed list of corrections. The proof supplies the missing third physical section at low relative cost while leaving the needed comparison with a growing deficit open.
