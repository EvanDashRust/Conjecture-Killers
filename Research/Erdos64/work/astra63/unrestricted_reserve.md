# A quadratic price bound or linear cardinality in an arbitrary derivation

29 December 2026 UTC. Written argument using the [ordinary unit step](unit_passage.md), [maximizing steps](general_pole_geometry.md), [embedded loss](embedded_loss.md) and the [minimum-price calculation](v_minimum_prices.md). We keep the original one-defect order comparison throughout. No W or V test is imposed on the descendants.

## 1. Statement

Work in a physical ordinary derivation below N, with the [usual series and parallel conventions](general_pole_geometry.md#physical-bodies-and-decomposition). Write
\[
        K=\max\{3,\ \max_C\sum_{e\in C}d_e\}
\]
using the **true slot minima** on all logical circuits in the openings, including the two-branch circuit at a parallel node. In particular K is not the largest logical circumference. It can be bounded separately by [the signed-deficit calculation](signed_gap_descent.md). Write \(0<\gamma\le1\) for the absolute charged margin, so \(p_Y-2d_Y\ge1+\gamma p_Y\) on every raw body.

Consider any of these price menus A, with maximum p.

1. A simple logical circuit, one of its slots, or any nonempty sublist of the raw terms in that circuit, omitting the units if desired. The actual slot and circuit prices count all their units and identifications.
2. The raw menu of any proper occurrence in the derivation. It is one of the terms allowed in item 1 in its own parent.
3. The root's own terminal menu when it fails to contain an integer interval \([l,2l+3]\).

On the maximizing route tree or forest for A, retaining all selected raw children in each used slot, call a node **plain** when its opening is parallel and its selected branch has just one raw child. Let L be the number of these nodes. For an absolute constant C,
\[
               p\le C(K^2+L),\qquad |A|-1\ge L .              \tag{1}
\]
One can count only the plain nodes in the partial expansion specified below. In particular when the maximizing expansion contains no plain moves, the true price is \(O(K^2)\). Without any restriction on parallel nodes, \(|A|=\Omega(p)\) whenever \(p/K^2\to\infty\). The constants are not evaluated. This assertion of cardinality does not promise an interval of comparable length.

For all of these targets the initial list includes at most K raw terms and at most K fixed units. For item 3 start with the root as a single term. Every interval \([l,u]\) of choices on A satisfies
\[
                                 u-2l\le K+2.                  \tag{2}
\]
For item 1 add all missing terms at their minima with the omitted units. Their total cost is at most K and every sum is an actual simple cycle length. Item 2 follows at once, and item 3 gives even the bound two.

## 2. What the maximizing choices buy

All raw and slot menus in the derivation have consecutive absolute gaps at most K. This is [switching between routes](linear_activation.md#1-switching-between-activated-routes) using true minima as baselines, exactly as in [minimum pricing](v_minimum_prices.md#1-a-deepest-violation-at-the-true-minima). It needs no intervals. Also a logical terminal route has minimum-weight sum at most \(K^2\). Indeed a shortest path in these weights costs at most K by a cycle through the terminals. Split it at its visits to the given route. Each coordinate displacement on the latter costs at most K, since an excursion closes with that span, or the two paths share a step. The sum of displacements bounds the route weight, and the shortest path has at most K steps. This covers a parallel node as well.

At a node v let k be its count of selected raw children and \(u_v\) its actual units on the selected maximizing route. Then
\[
                      p_v=u_v+\sum_{i=1}^k p_i,
                             \qquad u_v\le K^2 .
\]
Here \(p_i\) on the right are the raw maxima. Consider any other physical through option in the same node that still permits all those selected children, with their full independent choices. **Its entire price outside those children is at most \(u_v\).** Otherwise putting the selected children at maxima improves the original choice. In particular, when forming a reserve by such changes we do not need a separate bound on where a newly visited body's unit change occurs.

There are three kinds of unary node (\(k=1\)).

* A plain node contributes exactly two units. It supplies a cardinality gain of at least one. As in [the maximizing-step facts](no_raw_prices.md#1-actual-menus-and-maximizing-steps), the opposite branch is a unit or offers a power through its two leads, by a smaller comparison closing its interior with one new bivalent. The unit cannot occur via the chosen child. The power cannot occur there either, since two copies of this price on the two branches give a forbidden cycle. Thus the parent has at least one more price than this child.
* At a rigid unary node, say with continuing slot g, suppose some other nonbare slot is present. If any other nonbare slot can be traversed with g, use a route doing so and vary such a slot by one, possible by the unit step on one of its raw bodies. Otherwise the only other nonbare slot is the third member of a three-edge cut with g and the marker. There is at least one nonsingleton shore with its three distinct contacts. The same [one-spare unit comparison](spare_unit.md) as in [the unary argument](v_minimum_prices.md#moving-through-a-single-child) supplies an outside unit change with g retained. None of these unit changes needs (V). Call these nodes variable.
* A rigid unary node with every other slot bare is called thin. Both its order and the length of any **consecutive** chain of thin nodes are bounded absolutely. On deleting g and the marker, [embedded loss](embedded_loss.md) applies with at most four marked sites. Use [the two-mark step](exceptional_price_bound.md#low-advances-with-two-compatible-caps) and [the finite clock](exceptional_price_bound.md#an-explicit-height-bound) there with the absolute order bound. For clarity, the skeleton after deleting g and the marker is connected. All the needed reference advances, a connector between the tracks and the two cap prices are bounded, including any of the at most two joins of the continuing slot. A one- or two-unit change suffices for the clock on this chain. This argument handles thin nodes even if some of them also have a unit change.

Substituting variable choices at different unary nodes is simultaneous with independent traversals of all unexpanded children. The new parts of such a route use only slots not selected in its old maximizing route. Reversal of a child is immaterial.

At an arbitrary node the quantity \(|A_v|-1\), using its full menu, is at least the sum of the corresponding child quantities by elementary addition. Together with the plain gain this proves the second inequality of (1), even on a forest and with any initial units.

### Long bare sections

Use \(J=\lceil C_0K\rceil\) with a sufficiently large absolute \(C_0\ge10\). In a bare section of J edges of a selected route in a rigid node there is an ear with both tips in the section, using an unselected nonbare slot. The [bare-window proof](quadratic_activation_prices.md#3-local-unit-changes-along-bare-sections) works in **minimum** weights: the span of every route ear costs at most K in that metric. If no nonbare ear is available from the middle after guards of \(2K+2\) edges, the bare window and all pieces incident with the middle retain their full stars except at the two guards and marker ends. Indeed in a component off the route every edge, including its contact edges, can be put on an ear starting at any one prescribed contact, by merging the other contacts for the connectivity test. This contradicts embedded loss as there. Ears in separate windows have disjoint interiors and disjoint spans, since a meeting would give an ear between their middle points at span greater than K.

The chosen nonbare ear has a consecutive pair of actual prices, by the unconditional unit change on one of its raw constituents. Its **larger price costs no more than the replaced bare span**, by the maximizing choice. Thus all such changes at separate windows may be used together, without increasing the outside bill U defined next.

## 3. The partial expansion

Start with the indicated list, opening only maximizing routes. Keep f unexpanded terms on the frontier, h expanded variable unary nodes, and W the total units of expanded nodes **other than plain or thin nodes**, counting also any initial unit cost. Let U be the total including plain and thin units. Write \(p_i,d_i\) for extrema at frontier terms. At every stage
\[
                               p=U+\sum_{i=1}^f p_i.
\]
Use \(m=\lceil4/\gamma\rceil\) and \(C_1=100(m+1)\). Expand nonleaf frontier nodes while possible, then expand leaves, stopping at the first of
\[
                 f=0,\qquad f\ge mK,\qquad h\ge K,\qquad
                                       W\ge C_1 KJ.
\]
Here a leaf means that the chosen maximizing route uses no child. The stage is finite by the physical order decrease. We always have \(W\le C_1 KJ+K^2\).

Let L count only the plain nodes expanded up to this stop. There are \(O_\gamma(K)\) branching and leaf expansions, since before expanding leaves the frontier size never decreases and every branching increases it. The total number of children of expanded branching nodes, excluding a possible last overshooting expansion, is at most \(2mK\) by the same count. Consequently there are \(O_\gamma(K+L)\) maximal thin chains. Each starts at an original root or just below a variable, a branching or a plain node. A final overshoot creates no new **expanded** thin chain. The bounds in Section 2 therefore give
\[
                             U=O(K^2+L).                       \tag{3}
\]

There is nothing more to prove if f vanishes. In each other case we form an interval on A.

**Large frontier.** Take K terms with smallest maxima and use one unit pair on each. With \(S=\sum p_i\) and \(S_0\) the sum on those K terms,
\[
                             S_0\le S/m\le\gamma S/4.
\]
Their reserve has width K and lower endpoint at most \(S_0\). Absorb the other frontier menus in full by the gap bound. The excess on the resulting interval is at least
\[
          \gamma(S-S_0)-U-S_0\ \ge\ \gamma S/2-U .
\]
Equation (2) proves \(S=O(K^2+L)\). In particular no bound on the lower prices of the K reserves was used.

**Many variable unary moves.** At K of them use their external unit pairs. The lower endpoint of the resulting width-K reserve, counting the other units as fixed, is at most U by the maximizing comparison. The entire frontier adds in full, so \(\gamma S-U\le K+2\) as required.

**Many units outside plain and thin nodes.** Now \(f<mK,\ h<K,\ W\ge C_1KJ\). The additional upper bound on f rules out any overshooting branch. The number of nodes counted in W is at most \((2m+1)K\). Their total selected child count is at most \((2m+1)K\). At any such node with k children there are at most \(2k\) units in nonbare slots, and at most \(k+1\) bare sections. At a parallel node there is no section of length more than one. Initial units cost at most K. Thus the number of complete J-windows in rigid nodes is at least
\[
             (W-(4m+3)K)/J-(4m+2)K\ge K .
\]
Use a unit pair on each of K such windows. The marked children were all preserved, so the unit bill for this reserve is again at most U. The same absorption gives the required bound.

This proves (1) with no dependence on the rest of the derivation. The plain count is for a **chosen actual maximizing forest** stopped as above.

## 4. Initial density for numerical sums

There are absolute constants \(\beta>0,\ C'>0\) such that every nonempty unshifted sum X of charged proper menus, \(1+A\) for a proper raw occurrence A, satisfies
\[
                          |X|-1\ge\beta\max X-C'K^3.
\]
Repeated terms are allowed in this integer-set assertion. If the number of terms is below \(mK\), sum the individual bounds \(|A|-1\ge p/C-K^2\), absorbing the charges of one into the error. Otherwise use the K smallest maxima for a width-K reserve as before. All remaining terms can be added from minimum to maximum, contributing width at least half their summed charged maxima by the margin. Thus the total width is at least \((1-1/m)\max X/2\). This does not require any physical combination across different occurrences. One may include a root failing item 3's interval test, if present.

[Finite controls](check_unrestricted_reserve.py) and [receipt](check_unrestricted_reserve.txt) check the stopping and arithmetic estimates separately from the graph comparisons.
