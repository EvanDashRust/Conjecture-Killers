# Linear gaps and quadratic physical prices from one unit of raw excess

29 December 2026 UTC. Written proof. This uses [the charged margin](general_pole_geometry.md#physical-bodies-and-decomposition) with its earlier computer-assisted inputs. The price part also uses [embedded loss](embedded_loss.md) and [the two-mark steps](exceptional_price_bound.md#low-advances-with-two-compatible-caps). Its constants are unevaluated. The first argument bounds a circuit at its **true minimum**, permitting the interval chosen on a raw body to start much farther up its price range.

## Statement

Use any genuine ordinary body below the [one-defect minimum N](terminal_comparison.md) and a physical derivation with maximum opened logical circumference at most \(M\ge3\), in the [usual slot convention](general_pole_geometry.md#physical-bodies-and-decomposition). For every **proper** raw occurrence with menu A suppose there are consecutive actual prices
\[
                            [l,2l+1]\subseteq A .                 \tag{V}
\]
Use an absolute \(0<\gamma\le1\) for which every raw body satisfies \(p-2d\ge 1+\gamma p\) at its true minimum d and maximum p. Then

1. The sum of the **true slot minima** on every logical circuit is \(O(M)\). So are the absolute gaps between successive prices in every raw and slot menu, including the root. Every raw minimum is \(O(M)\).
2. The sum of the **true slot maxima** on every logical circuit is \(O(M^2)\). Consequently every slot and every proper raw occurrence has maximum \(O(M^2)\). If the root itself has no interval \([a,2a+3]\), its true maximum is \(O(M^2)\) too.

These are assertions on actual descendants only. There is no hypothesis on all fresh bodies of smaller order. They replace [the former price estimate for V](v_only_prices.md) in this class. For a root passing the stronger test, the \(O(M^2)\) bound above on its slots and the \(M^2\) bound on the number of steps give \(O(M^4)\) on its maximum directly. No claim is made that the activated lower l of every V interval is \(O(M)\).

In particular no relative-gap hypothesis, and no exclusion of the equality configuration in [the direct activation test](linear_activation_two.md#one-remaining-term), is needed for these conclusions. The unbounded logical parameter M itself still needs a different argument.

## 1. A deepest violation at the true minima

Each opening is rigid. Indeed each slot has interval excess at least \(-1\) by (V) and the lead count, also for a bare edge. A circuit of two alternatives would have an actual interval starting at least at three and ending at least at twice its start minus two, forcing a dyadic. This proves the assertion also at a root not required to pass.

Put \(X=M/\gamma\), let P be the first power of two at least \(256X\) and put \(K=\lfloor P+M/2\rfloor\).

If all circuit sums of true minima in a subtree are at most K, the corresponding raw menus have largest gap at most K. Use [switching between routes](linear_activation.md#1-switching-between-activated-routes) with the **minimum of each term** in place of its activation. Two successive logical routes in the comparison differ only on two arcs of one circuit, so their minimum-price changes are at most K. On a single route connect its actual price choices to the minimum by changing raw terms individually, using the induction inside the subtree. Every such change costs at most K in absolute value. The same sum argument handles a slot. Moreover the minimum of each raw body there is at most \(K/2\), by taking two internally disjoint logical routes between its terminals and adding their minima on their common circuit. These deductions do not use (V).

Suppose there is an opening with a circuit whose sum of minima is greater than K. Take a deepest such opening and choose that circuit. Every raw term i on it therefore has gaps at most K and \(d_i\le K/2\). Denote the number of terms by k, the actual number of unit steps, including all joins, by u, and \(w=u-k\). If the circuit has j slots then \(w\le j\le M\).

Choose any actual (V) interval at each of these k terms. Set \(a_i=l_i+1\). The circuit has the interval
\[
           [S,2S-w],\qquad S=w+\sum_i a_i >K .
\]
Here \(a_i\) is also the width supplied by that term. Its lower end exceeds the threshold because the **minimum** already did. If D is the preceding power then
\[
               3\le w\le M,\qquad D<S\le D+M/2,\qquad D\ge2P .
\]
Indeed its upper end is strictly below \(2D\), and \(D\le P\) would contradict \(S>K\). In particular \(K\le D/2+M/2\).

If a subfamily T has \(\sum_{i\in T}a_i\le D/2-2M\), the other terms contribute width greater than \(D/2+M\). Keep those intervals, and add the **whole** menus of T. Successive translates overlap or abut by the gap bound, yielding all the way from the combined minimum to the combined maximum with the other terms on their intervals. The genuine cycle interval has negative excess, so
\[
         0>\sum_{i\in T}(p_i-2d_i)+(k-|T|)-u
                       \ge \gamma\sum_{i\in T}p_i-w .
\]
Thus \(\sum_{i\in T}p_i\le X\).

All terms of \(a_i\le D/2-2M\) together have summed maxima at most X. Indeed this holds individually by the same argument. At a first partial sum of maxima exceeding X the total would be at most \(2X\), and \(a_i\le p_i\), so the argument still applies. There are at most two remaining terms by the upper bound on S.

With at most one remaining term the sum at actual minima is at most
\[
                           M+X+K/2+1<K ,
\]
a contradiction. A single dominant **activation** causes no problem here.

With two such terms, fix either i. Hold all other activations and put \(L=S-l_i\). The exterior interval for i is \([L,2L-(w+1)]\). The other large term ensures \(L>D/2-2M\), and \(L\le D/2+5M/2+1\). Replace i by its true minimum. Then
\[
                      L+d_i \le D/2+5M/2+1+K/2 < D .
\]
The whole interval so obtained has to stay below D, forcing \(d_i\le D-2L+w\le5M\). Repeat for the other term as a **separate** test. The true circuit minimum is now at most \(M+X+2(5M+1)<K\), again impossible.

Therefore every circuit has sum of minima at most K. Applying the first paragraph in the full tree proves part 1. In this argument \(K\le513 M/\gamma\); the absolute margin itself is not given numerically.

## 2. Reserves charged by excess

Increase K by an absolute constant if needed in the remaining argument. All uses of route weights in choosing where to work refer to the true minima. They are positive integers and the circuit bound remains true. Any simple terminal route has weight at most \(K^2\). Take a path of weight at most K between the same ends and split it at successive visits to the route. Every intervening displacement on the route has weight at most K since it closes with the passage, or is just one route edge. Sum the displacements over at most K steps.

A passage on q slots, with no price prescribed on a particular slot, can always use (V) on the raw terms and obtain signed excess at least \(-q\). When one designated slot holds a single child to be taken separately, retain its two flanks as part of the fixed cost. The other terms with their actual units then have interval excess at least \(-q-1\). These are direct lead counts. If an exterior nonbare slot is used the interval has width at least one. The prices realizing a reserve can be very large. It is the **lower bound on excess** that will be summed.

### Moving through a single child

Consider a maximizing terminal route using exactly one raw child, in slot g. A move will still traverse that child, in one orientation, leaving its entire actual menu independently usable. We claim there is either

* a move whose external prices contain an integer interval of width at least one and excess at least \(-C_1 K\), or
* a move with two external prices \(u,u+2\) at most an absolute constant \(C_2\). In this second case all slots except g are bare.

Here and below the two exterior leads, if any, are paid in the move, and the marker is never a physical price.

If some other nonbare slot can be used together with g, choose a logical terminal route through both with weight \(O(K)\), by [shortening with two prescribed slots](quadratic_activation_prices.md#2-a-low-unit-or-two-unit-move-at-a-unary-step) now using true minima. To recall the argument, replace any unmarked section by a cheaper ear when possible. Any ear span in the current route has weight at most K by the circuit bound. In a final unmarked section of weight above \(8K\), choose a site at coordinate distance at least \(3K\) from its ends. A path of weight at most K to a terminal exists by 2-connectivity and the circuit bound. Splitting at successive hits, each displacement from a site still within K along the section of the chosen site remains in the section. Each such displacement costs at least its span, since no unmarked shortening remains. Thus no terminal can be reached. This proves the weight bound. Use the interval calculation on the \(O(K)\) slots of the selected route.

Otherwise, at most one other nonbare slot h exists. By [the three-edge criterion](zigzag_choices.md#the-branching-nodes-at-a-fixed-count) it must form a three-edge cut with g and the marker. Two such cuts would have a two-edge symmetric difference which is itself a cut. Delete g, the marker and h if present. The resulting bare subgraph has at most six damaged vertices in the true simple 3-connected skeleton. [Embedded loss](embedded_loss.md) therefore bounds the order of the whole skeleton by an absolute constant.

If h exists, take the two shores of that cut. At least one shore is nonsingleton. On each nonsingleton shore all three inward contacts are distinct, since otherwise moving one site across the cut gives a cut of at most two edges. Each has degree at least two there, and all other sites have degree at least three. A passage between the marker and g ends in that shore has a unit change by [one spare](spare_unit.md). It combines with a fixed passage in the other shore, trivial if a singleton. This gives the first option with bounded costs.

With no h, [the two-mark or common-vertex step](exceptional_price_bound.md#low-advances-with-two-compatible-caps) gives a change of one or two at bounded prices. A unit change counts as the first option. Thus the second option is needed only if g is the only nonbare slot.

There is an absolute bound on a consecutive chain consisting solely of steps of the second kind. In each of those openings the skeleton order, all external advances and a bypass connector are bounded absolutely. For the latter, the skeleton minus marker and g is connected. Take a path between the two reference tracks, otherwise missing them. Use [the two-cap placement and height test](exceptional_price_bound.md#an-explicit-height-bound). To spell out the bounded case, each step i supplies an advance \(u_i\) with increment two and a parent bypass \(a_i\) and child closing \(b_i\), all between one and an absolute T, with \(a_i+b_i-u_i\) even. For \(F_i=\sum_{j<i}u_j\) and \(i<j\), every
\[
              b_i+F_j-F_i-u_i+a_j+2k,\qquad 0\le k\le j-i-1
\]
is a simple cycle length, nesting a **single** choice at each level between the closing and bypass. One track may be trivial if the two named edges share an end. The connector only meets the two tracks at its two hits, including when a lead is an identification. These are exactly the two separate cap uses of the cited construction.

Take a power \(H\ge32T^2\). If the chain reaches the three starting positions just at or beyond \(0,H-4T,2(H-4T)\), take the first such starts. Two have equal parity of \(F_i+a_i\). At this pair the baseline in the formula is even, below H or \(2H\) respectively according to the chosen separation of thresholds, and within \(10T\) of that target. There are at least \((H-5T)/T-1\) intermediate steps. The even increments therefore reach that target, impossible. Choose K also larger than this absolute chain bound.

### Long bare sections

There is an absolute \(C_3\ge10\) such that in any bare section of \(J=\lceil C_3 K\rceil\) logical steps on a terminal route, there is a proper route ear through a nonbare slot. Both tips can be kept strictly in the window and the ears for disjoint such windows are private. This is [the bare-window argument](quadratic_activation_prices.md#3-local-unit-changes-along-bare-sections). We check its change of price convention.

Leave guards of \(2K+2\) edges at both ends. Every proper route ear has span of at most K logical steps by the circuit bound at the minima. Every off-route component touching a middle site has all its feet inside the window. If it or its incidences contain a nonbare slot there is a route ear using one, starting at that middle site. Indeed merge all other contacts into one, retaining repeated edges separately, and add a formal edge from the middle contact to that merger. Connectivity after one deletion follows from the original 2-connected opening and connectivity inside the component. A common cycle with the formal edge gives the ear on unfolding. A nonbare chord there works directly. In the absence of such an ear we have a bare graph retaining the full skeleton stars at all but the guards and at most two marker ends. Its order exceeds the [embedded loss](embedded_loss.md) bound for \(C_3\) sufficiently large. This gives the ear. Ears from different windows cannot meet away from the route, since their middle sites would then be joined by a proper ear of span greater than K.

On using such an ear we spend at most M slots, by the circuit with its original span. It offers width at least one at excess at least \(-M\) by (V). No upper price for an individual activating choice is required. The ear replaces only bare steps, leaving the already specified child passages intact.

## 3. A maximizing frontier

Use either an initial logical circuit or the terminal route of a root failing the stronger test in the statement. Choose its maximum realization of price p. In each selected child choose a maximizing terminal route in turn. Start by opening the initial route or circuit. Maintain the unexpanded raw occurrences on the selected routes, called the frontier. Let f count these, h the expanded ordinary nodes with just one selected child, and U all exposed unit edges with actual joins. The initial circuit, if used, is a separate synthetic node. At every stage
\[
                              p=U+\sum_{\rm frontier}p_i .
\]
An expanded node contributes at most \(K^2\) units by the minimum-weight route bound, and at most K at the initial circuit. Each combination of choices at the frontier is genuine. A simple cycle interval has negative excess. At a failed root the corresponding upper bound on excess is two.

Expand nonleaf occurrences before any leaves, always stopping when \(f=0\) or at the first attainment of one of
\[
                     f\ge4K,\qquad h\ge4K+4,\qquad U\ge100KJ .
\]
Thus \(U=O(K^2)\), even with overshoot. We will use the following elementary rule. A reserve interval of width at least K can absorb any number of independent frontier menus, since their joint gaps are at most K. If its excess, including all the fixed costs outside those menus, is at least \(-C_4K^2\), then the summed **maxima** of the absorbed terms are at most \((C_4K^2+2)/\gamma\). Indeed each contributes \(p_i-2d_i\ge1+\gamma p_i\) on absorption, and the excess of the resulting actual interval is at most two. This concerns the same terminals or the same circuit throughout.

### Many terms

When \(f\ge4K\) reserve K terms on their (V) intervals and absorb every other frontier term. The whole reserve contributes nonnegative excess before the fixed cost U. Repeat with another disjoint set of K terms. Every maximum is paid in one of the two bounds. This argument works even when the lower ends of the reserved intervals are themselves extremely large.

### Many unary moves

If the first test did not apply and \(h\ge4K+4\), change the moves at \(4K+4\) of those nodes by Section 2. These external choices are independent of all unexpanded children. In particular, when a new movement uses a previously unused slot, no part of that slot belongs to the old selected subtree. Reversal of a continuing child is harmless. The still fixed unit cost is at most U.

If at least one move supplies an interval of width one or greater, the sum of those intervals and all remaining two-step moves is a full interval of width at least K. Indeed the translates by two overlap or abut. The total excess, even after fixed costs, is at least \(-O(K^2)\). Absorb the entire frontier.

If only two-step moves were used and \(f\ge2\), reserve one frontier term on (V). This supplies the required consecutive pair to join the translates, and again any remaining maximum is paid. Repeat reserving a different term. If \(f=1\), the unary threshold must have been reached **before expanding any leaf**, because after the first leaf there are only leaves and h never grows. Before leaf expansion, any branching would have made the frontier permanently at least two up to that point. Thus the ordinary unary nodes form one consecutive chain. Its length at this stop is exactly \(4K+4\), so the choice of K excludes all of them being of the second kind. If the original test already stopped at \(f=0\), \(p=U\) directly.

### Many units

In the remaining case \(f<4K,\ h<4K+4,\ U\ge100KJ\). As in [the original frontier calculation](quadratic_activation_prices.md#4-reserving-before-costs-grow), the number of expanded nodes is at most \(16K\) and the sum of their selected child counts is at most \(20K\). Indeed every branching node before leaf expansion increases f by at least one, and there are fewer than \(4K\) leaves to expand once that phase begins. The initial synthetic node contributes at most K units. In a terminal node with k selected children there are at most \(2k\) units on nonbare slots and at most \(k+1\) bare sections. Thus the complete windows in all the bare sections number at least
\[
                             (U-41K)/J-36K\ge K.
\]
Use the independent ears from Section 2 in K of these windows. They supply a consecutive interval of width at least K and total excess at least \(-KM\) before paying for fixed units. They do not remove any selected raw child. Absorb all frontier terms, as before.

This proves \(p=O(K^2)\) in every case. Since every slot is on a simple circuit and every proper raw term can use its maximum in its slot, all conclusions follow. No statement about the number of possible system sizes or a numerical solution of the unrestricted conjecture follows just from this estimate.

[Finite checks](check_v_minimum_prices.py) and [receipt](check_v_minimum_prices.txt) exercise the power thresholds, interval bounds, step counts and frontier arithmetic. The qualitative graph inputs and the charged margin remain written dependencies.
