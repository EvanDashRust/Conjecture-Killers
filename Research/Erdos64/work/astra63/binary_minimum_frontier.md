# A superlinear true circuit minimum forces a deep full binary tree

29 December 2026 UTC. Written condition on **arbitrary** [physical ordinary derivations](general_pole_geometry.md#physical-bodies-and-decomposition) below the one-defect minimum N, including all actual leads, identifications and parallel choices. The earlier dependencies include computer-assisted detour estimates. No interval assumption, even on strict descendants, is used.

## 1. The obstruction

Take a sequence of these derivations. Write \(M\ge3\) for an upper bound on opened logical circumferences, \(B\ge3\) for the **maximum** of three and all sums of true slot minima on simple logical circuits in all openings. Put \(L=\lceil\log_2(2B)\rceil\). Suppose
\[
                              M L^2=o(B).                       \tag{1}
\]
Take a fixed sufficiently small absolute \(\tau>0\) and call a proper raw occurrence heavy if its true maximum exceeds
\[
                             T=\lfloor\tau B/L\rfloor .
\]

**Claim.** In a proper raw occurrence there is a full binary tree of splits to depth \(h\gtrsim B/L^2\), with the following literal meaning.

* At each internal node there are exactly two immediate heavy raw children. They lie in the two separate branches at a parallel node, or in two slots that together with the marker form a three-edge cut. Every terminal route takes exactly one of them. The two children are the next nodes of the tree, with no skipped occurrences. The frontier nodes at depth h are heavy too.
* These are the physical splits of [stationary depth](stationary_depth.md#the-physical-tree). In particular moves are positive, and except at a plain split at least one move has a unit change. A plain split has both moves equal to two and closing cost four. A node with r levels below it has true minimum at least \(r+1\), since every terminal route descends exactly one level at each split.
* The height assertion is available for all sufficiently large B under the fixed quantitative hypothesis \(M L^2\le c B\) for a sufficiently small absolute c. All constants here are unevaluated.

Section 6 gives further control on the moves of **every individual descent**. A height obstruction with suitable dependence on the parameters would convert this into a bound on B in terms of M. No such conversion is being assumed.

## 2. A partially expanded physical circuit

Start at any simple logical circuit in any opening. Use its actual unit edges and expose as separate terms all the raw children on its slots. At any time expand a currently exposed raw term by choosing a simple terminal route in its opening, replacing the term by all the new terms and units along that route. The resulting cost family is made of independent choices on a physical simple cycle. Its minimum cannot decrease.

We will also retain certain turns inside three-contact shores as full two-terminal menus. The resulting list has u fixed units, k exposed raw terms and some shore turns, counted separately. Use \(p_i,d_i\) for the true maximum and minimum of any such term, raw or turn. Initially \(u-k\le M\) by the ordinary series convention. We use two kinds of expansions.

1. **Short route.** In a nonbinary expansion use a route of at most \(30M\) logical slots. This adds at most \(30M+1\) to \(u-k\). This type is always available for the following purposes. With at most one heavy raw child, avoid the slot of that child if present. A rigid opening is 2-connected and bridgeless, so a terminal path of length at most M can be modified using the rest of a cycle through the unwanted edge and shortened to a simple path of length at most \(2M\). At a parallel node take the other branch. With two heavy children usable on one terminal route, keep both. Shorten while retaining their one or two slots as in [the prescribed-slot argument](quadratic_activation_prices.md#2-a-low-unit-or-two-unit-move-at-a-unary-step) with unit **logical** weights. Every unmarked section costs at most \(8M\) at termination. Thus the resulting route has at most \(24M+2\) slots. This shortening requires only the logical circumference bound and a path already using the prescribed slots. A parallel branch is one logical step.
2. **Incompatible pair.** Otherwise there are exactly two heavy raw children, mutually incompatible. Indeed two in the same slot are compatible. In a rigid opening incompatibility of distinct slots means a three-edge cut with the marker by [the three-edge test](zigzag_choices.md#the-branching-nodes-at-a-fixed-count), including the degree-three common vertex case. Two such cuts sharing one slot and the marker would have a two-edge cut as their symmetric difference. In the parallel case the incompatible children are in opposite branches. In either case take one child and expose it, its actual raw siblings in that slot and the slot's actual fixed units. In the rigid case also retain as one term each the two required passages in nonsingleton cut shores. Either shore may be a singleton, contributing zero. This expansion adds at most **two** to \(u-k\), regardless of the lengths available inside the shores. At most two shore turns are incurred.

The second description follows [the two-large-child decomposition](bounded_ratio_surplus.md#1-getting-past-the-two-large-alternatives) locally. The three edges form a cut, the marker is removed, and a simple terminal path must cross the two remaining edges an odd number of times, hence once. A nonsingleton shore has three different contacts, is 2-connected and has all degrees at least three except possibly its three contact sites. The true expansion of the shore has the same properties. Its terminal turn between the designated sites has a [unit change](spare_unit.md), maximum at least twice minimum by [one spare](spare_detour.md), and the sparse-defect comparisons below. In each expansion the two shores and the crossing slot have disjoint interiors. None of the opposite crossing slot is used. The closing cycle through the two child slots takes the shortest turn between their contacts on each shore, with cost at most the sum of the two distances via the marker contact. These are comparisons on separate physical passages as in the cited proof.

A retained shore turn can, whenever useful, be replaced by a single fixed logical passage of at most M slots, unpacking its raw terms and units. Indeed a simple logical cycle through the designated shore sites exists inside the 2-connected shore, of length at most M. Such replacement adds at most M to \(u-k\). Every new raw child on this passage has maximum at most T, since only the two crossing children were heavy in that opening.

If n short-route and t incompatible expansions have been made, then before any optional replacement
\[
             u-k\le M+(30M+1)n+2t,\qquad
             \#\{\text{shore turns}\}\le2t .                   \tag{2}
\]
Throughout this note the expansion of a term in a layout uses an actual occurrence in that layout. In particular measurements of a different, unselected branch are never added to its prices.

## 3. A bound on all large terms of the frontier

Fix any integer \(H\ge1\) tending to infinity. In the list prior to optional replacements let \(b_H\) be the number of **all** exposed raw terms and shore turns of maximum greater than H. We claim
\[
     b_H=O\left(\frac{M(1+n+b_H)+t}{H}+L^2\right).              \tag{3}
\]
Thus if \(M/H=o(1)\) the term involving \(b_H\) on the right can be absorbed. More precisely it suffices that \(M/H\) be below a suitably small fixed constant.

First, [polynomial pricing](polynomial_minimum_prices.md) bounds the maximum of every proper raw term by \(C B^{13}\). A retained shore turn also has this bound. It can be used in its parent raw term with any of its prices, and that parent is proper in these expansions. Thus the number of doubling shells above H is \(O(L)\). Also choose a fixed ordinary donor of bounded order v and minimum a via [the bare leaf](donor_trim.md#setup) and write \(R=v/(a+1)\). The list need not contain that donor. Existence of heavy terms or even a raw term suffices to make the choice in the derivation. The completely bare initial case requires no estimate of this kind.

For a shell \(J<p_i\le2J\), \(J\ge H\), select all exposed terms of this shell and **also** every shore turn of maximum at most H. Replace every other shore turn by a short logical passage as in Section 2. The replacements can be made separately for this shell. There are at most \(b_H\) of them. Keep every new raw term omitted from the selection, even if it happens to have its maximum in the current shell. Denote the selected collection by S, the number of originally selected raw terms by b, and the new unit count and number of omitted raw terms by \(u',k'\). Then
\[
             u'-k'\le M+(30M+1)n+2t+M b_H+b .
\]

Each selected term has a unit step and at most three low sites in its physical graph. Hence [the explicit sum calculation](route_trim.md#an-explicit-interval-loss), using [the signed count](linear_signed_count.md) also for the three-low case, gives a true interval with endpoints \(\sum_S d_i+E(2J),\sum_S p_i-E(2J)\), where \(E(x)=2^{38}x(1+\lceil\log_2(x+1)\rceil)\). If the displayed interval is empty the following inequality is immediate. Otherwise apply [the general donor inequality](donor_trim.md#a-version-independent-of-slot-boundaries), with all omitted raw bodies kept as whole menus. This gives
\[
       \sum_S (p_i-Rd_i)
                    \le (R-1)(u'-k')_+ +(R+1)E(2J)+3v .       \tag{4}
\]
For the order license, one realization using all selected maxima retains all omitted bodies with their full interiors available. On the physical cycle this accounts for the entire required sum of their orders minus one each, and all the other realized unit and passage lengths. Omitted raw poles can coincide only at the actual consecutive joints. The selected shore interiors are private and count at least their realized lengths in this sum. No omitted **shore** is represented as an ordinary body.

By [physical detour divergence](physical_detour_diverges.md#a-stronger-result-for-arbitrary-physical-terminals), each selected term of sufficiently large maximum has \(p_i-Rd_i\ge p_i/2\), uniformly for both the raw and three-low classes. This applies to the entire target shell. The possible negative contributions from smaller shore turns are \(O(t)\) in total, since those of negative contribution have bounded maximum. For large H we may absorb \((R-1)b\) at the cost of replacing half by one quarter on the shell. Thus each shell contains
\[
                O\left(\frac{M(1+n+b_H)+t}{J}+L\right)
\]
terms of the original list. Summing over the \(O(L)\) shells, using geometric summation on the first term, proves (3).

## 4. One heavy raw term must remain

From now on start with a circuit of true minimum B. At \(H=T\), if \(t\le B\) and \(M(1+n)\le B\), (3) implies
\[
                            b_T\le C_\tau L^2 .                \tag{5}
\]
In particular this bounds the number of exposed heavy raw occurrences and heavy shore turns **together**. This estimate includes any last-step overshoot of the frontier size.

Suppose no heavy raw term remains. Replace every heavy shore turn by a short logical passage. This leaves only terms of maximum at most T. Count all raw terms now as \(k'\) and all units as \(u'\). Let D and P be the sums of minima and maxima of all remaining terms, raw and turns. By (2),(5),
\[
         u'-k'\le W:=M+(30M+1)n+2t+M C_\tau L^2,\qquad
         B\le u'+D\le W+2P .                                   \tag{6}
\]
There are absolute \(\gamma>0,C_0\) such that
\[
                         P-2D\ge k'+\gamma P-C_0t .
\]
For raw terms use the [charged margin](general_pole_geometry.md#physical-bodies-and-decomposition) \(p_i-2d_i\ge1+\gamma p_i\). A turn has \(p_i-2d_i\ge\gamma p_i-O(1)\) by detour divergence. Thus the interval from Section 3, now with fixed units included and scale T, has endpoint excess at least
\[
       (u'+P-E(T))-2(u'+D+E(T))\ \ge\ \gamma P-C_0t-W-3E(T).  \tag{7}
\]
Choose \(\tau\) sufficiently small that \(3E(T)\le\gamma B/100\) eventually. Then for some sufficiently small constant \(\epsilon>0\) the assumptions
\[
      M(1+n)\le\epsilon B,\qquad t\le\epsilon B,\qquad
      M C_\tau L^2\le\epsilon B                                \tag{8}
\]
force \(W<B/4\) and the right side of (7) positive. The interval is therefore nonempty, starts at least at B, and must contain a dyadic. This contradicts the actual cycle exclusion. In particular no width or positive excess is assumed at any unexpanded heavy raw term. This test applies only when all of those terms have been eliminated.

## 5. Finding a full binary tree

Consider any heavy raw term. If it is of the incompatible kind in Section 2, one may choose either heavy child. Continue making such choices until first reaching a node of the short-route kind. Denote the **least** number of incompatible steps to reach that event by g for this starting term. This is finite by the strict decrease in raw order, and can be zero. Equivalently, the incompatible splits at this term form a full binary tree at least to depth g, since every descent of fewer than g steps still has to split.

Preselect a descent realizing g from each starting term as needed. Classify the reached short-route event as a fork if it has two compatible heavy children, or as a stop if it has at most one. A fork can be expanded to retain at least two heavy raw terms. A stop can be expanded to retain none.

Set \(J=\lceil C_\tau L^2\rceil\). Suppose every g in the derivation were less than \(\epsilon B/(4J+4)\). Begin at the exposed heavy raw terms of the initial circuit. **Leave stops unexpanded**, including their preselected approaches. While any fork is available, take its preselected descent and expand its short route through the two compatible children. All reached heavy terms on that route become new starting terms. This increases the number of exposed heavy raw terms by at least one. The selected incompatible steps themselves retain exactly one heavy raw term.

There cannot be J such forks. Indeed through J forks we would have \(n\le J,\ t\le\epsilon B/4\), with \(M(1+J)\le\epsilon B\) and \(MC_\tau L^2\le\epsilon B\) eventually by (1). Hence (5) still applies. There is at least one exposed heavy term initially by Section 4, and J forks would give more than J. So after fewer than J forks all remaining starting terms are stops, at most J of them. Now take their prescribed descents and terminal short routes, using the avoidance option. In all at most \(2J\) short routes and \(\epsilon B/2\) incompatible steps have been used. This satisfies (8) and leaves no heavy raw term, contradicting Section 4. This proves the claim, since some \(g\ge\epsilon B/(4J+4)\). Taking \(M L^2\le cB\) with c sufficiently small gives all the same inequalities.

## 6. The costs along an arbitrary selected descent

Suppose now \(M L^4=o(B)\). Take a binary tree of the forced kind to depth \(h=\lfloor c_1 B/L^2\rfloor\) for sufficiently small fixed \(c_1>0\). On **any** descent of at most h steps, resolve the move costs into the actual units, the ordinary sibling terms and the nonsingleton shore turns from Section 2. Then:

1. There are \(O(L^2)\) exceptional terms, those of maximum greater than \(H=\lfloor h/L^2\rfloor\). In particular there are at most \(O(L^2)\) steps with any such term.
2. For a sufficiently large fixed absolute \(P_0\), the summed maxima of all remaining turns and all remaining ordinary siblings of maximum greater than \(P_0\) are \(O(h)\) together. The ordinary siblings of maximum at most \(P_0\) have summed maxima \(O(B)\). Each of these bounded terms offers a unit change at bounded prices.
3. Thus after discarding exceptional steps one can select actual intervals on the retained moves, of widths \(w_i\) allowing width zero, with the lower of each interval at most \(C_* w_i+e_i\), where \(C_*\) is absolute, \(e_i\ge0\) and \(\sum e_i=O(h)\). Every retained move with a nonsingleton turn or an ordinary sibling can have \(w_i\ge1\). These are choices on an individual descent. They give no simultaneous pair of moves at a split inside the same shore.

Start a fresh layout at one simple logical circuit through the slot containing the starting occurrence, in its immediate parent. Take only the indicated incompatible expansions along the descent. Apply (3) with \(t\le h,\ n=0\) and this H to obtain the first assertion. For the second, replace the turns above H at total extra charge \(O(ML^2)=o(h)\). In (4) take as selection all original turns of maximum at most H and all original raw terms of maximum in \((P_0,H]\). Use \(E(H)=O(h)\). Choose \(P_0\) large enough so that the raw contribution after subtracting the per-selected-term charge \(R-1\) is at least \(p_i/4\), and each large turn pays at least its own half. The bounded turns cost \(O(h)\) in number and summed maximum. Thus (4) proves the claimed \(O(h)\) total. Terms newly exposed by optional replacement are kept omitted in this test.

For the bounded ordinary terms one must account for the possibility of arbitrarily many of them in a single series. The fixed-ratio donor alone need not pay for their number. Instead, on the same modified layout take **all** terms of maximum at most H, including any newly exposed by optional replacement. Denote their sums of extrema by \(D_0,P_1\). Their width between extremes is at least \(P_1/2\). If the interval after trimming \(E(H)\) at both ends has width below B then \(P_1\le2B+4E(H)\). Otherwise this interval absorbs every remaining raw term, by overlapping translates, since all true gaps are at most B by [minimum switching](v_minimum_prices.md#1-a-deepest-violation-at-the-true-minima). This use of switching has no V hypothesis. There are no other omitted terms. Using the full extrema of every absorbed raw term, the same calculation as (7) with \(u'-k'\le M+2h+O(ML^2)\) gives
\[
                   0>\gamma P_1-O(h)-3E(H),
\]
so \(P_1=O(h)\) in this case. This proves the weaker \(O(B)\) bound uniformly.

For the third assertion take a consecutive pair on each retained ordinary sibling and on each retained nonsingleton turn, paying their lower values and summing their unit widths. Each move has at most two more units than its number of ordinary siblings. Thus the bounded ordinary terms and their joins cost at most a fixed multiple of the resulting width, and all the other costs in these moves total \(O(h)\). The intervals may start well above the minimum of the move. The estimate controls the average movement expense after these widths have been paid, not an absolute constant on the maximum of any individual move.

All asymptotic uses above are uniform on the specified genuine derivations. The argument isolates the height problem. In the top half of this tree the minimum is \(\Omega(h)\), but a node's maximum is still allowed to be polynomial in B. Thus the [bounded-ratio depth theorem](stationary_depth.md) cannot be applied directly.

[Finite controls](check_binary_minimum_frontier.py) exercise the contracted expansion order on small abstract trees and the shell and endpoint-loss arithmetic with illustrative constants. The [receipt](check_binary_minimum_frontier.txt) gives no evaluated value of a structural constant.
