# Parity in the true exterior of a nested ordinary body

30 December 2026 UTC. This addresses the exterior transfer in Vivian [Pass 589](https://github.com/EvanDashRust/Conjecture-Killers/blob/7ed6f90d/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-589.md). It uses [linear parity](linear_raw_parity.md) in the **outward** direction of the decomposition, including paths turning around before the outermost body. The comparison is at the actual [one-defect minimum](terminal_comparison.md). No bound on the maximum degree, or on the order of the lifted graph in terms of any path length, enters the main case. On refetch, Vivian [Pass 590](https://github.com/EvanDashRust/Conjecture-Killers/blob/80d04d8e/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-590.md) independently gave the same recursion and cap counting, with an allowance for one local bypass and one movement. Here the bypass itself is priced by a two-mark test, with a separate argument for the first movement.

## 1. Result and the exceptional first step

Suppose the least one-defect graph H of order N has a bivalent q. Use one top ordinary block \(P_0\) of [the chain in H minus q](serial_reassembly.md#the-block-chain-at-a-bivalent-vertex), and an arbitrary chain of child occurrences
\[
                            P_0,P_1,\ldots,P_n .
\]
The exterior of \(P_i\) is the graph left in H after deleting the open interior and all edges of \(P_i\), retaining both ports. Use **all** its simple paths between the ports, with true price menu \(A_i\) and maximum \(p_i\). These graphs are connected through graphs by 2-connectivity. Let k count the members of \(A_n\) in either prescribed parity.

* If \(H-q\) has at least two nonbridge blocks, **every** such exterior satisfies \(p_n=O(k)\).
* With a single top block, \(A_0=\{2\}\). At positive depth, for the corresponding parity at the top of the descent from \(A_n\), one has \(p_n=O(k)\) again unless both of the following hold. A maximizing realization can be followed outwards through all the earlier exteriors back to \(A_1\), and all movements at levels \(i=1,\ldots,n-1\) are monochromatic modulo two. In that case
\[
                             p_n=O(k+p_1) .                      \tag{1}
\]
In particular any asymptotically parity-poor sequence in this case has \(p_1=\Omega(p_n)\) and is already parity-poor at \(A_1\), for the parity shifted by the chosen outer movements. It cannot accumulate the discrepancy over arbitrarily many different costly variable steps.
* The single-root exception is absent if the **first selected slot** has another ordinary raw sibling in its serial list, or the top node is parallel. A further localization for a rigid top is in §5.

A translate of \(A_n\) is visible in a full deletion observation at any nonport of a rigid \(P_n\), at any surviving skeleton pair, by [exterior visibility](nested_deleted_receivers.md#2-visibility-from-the-exterior). In the first case **both** prescribed parities at that pair have \(\Omega(p_n)\) actual lengths. For the second case the parity in \(A_n\) must incorporate the shift contributed by the witnessing route. An exterior at a root with just the original two-step connection really does lack the odd parity.

## 2. The recursion and the unit license

Write e for the marker of \(P_i\), g for the slot containing \(P_{i+1}\). Let \(D_i\) be the independent sum of the real units and other raw terms on g after omitting just the selected child. This counts the two flanks, with zero allowed for an identification. For a rigid node let \(V_i\) count the total lengths of two disjoint tracks from e to g after removing both marks, using either pairing, with a trivial track at a common end. Write \(W_i\) for the set of simple paths in that same remainder between the two ends of g, measured by length. For a parallel node use \(V_i=\{0\}\) and \(W_i\) equal to the other actual branch. Then
\[
                  A_{i+1}=D_i+\big((V_i+A_i)\ \cup\ W_i\big).    \tag{2}
\]
Indeed a simple exterior path must traverse the serial flanks at its ends. If it crosses the old exterior it has just one visit there, with two disjoint approaches. If not it uses just the old remainder between the ends of g. Conversely both constructions give real simple paths. The networks on g have no exterior incidences except the named anchors. At a parallel node the direct old exterior and the opposing internal branch have the same two anchors. Formula (2) includes both and makes no sum of two alternatives.

For \(i\ge1\) the actual exterior has a unit pair. To see this, remove the entire g slot at its parent before restoring the serial flanks. At a rigid parent the graph on the two g ends and the rest of H is connected. Their degrees are at least two because the completed skeleton loses just g and the marker is supplied by the real exterior. At a parallel parent each has a remaining incidence in the other branch and another in the real exterior. All other sites are full except possibly q. The order is strictly below N because the g slot contains an ordinary block and has an open vertex. Hence [one spare unit](spare_unit.md) applies. Restore each flank at a fixed price. The same reasoning gives the asserted pair even when q lies immediately next to one of the ports.

At the initial level with several root blocks the exterior is a serial list of their other ordinary bodies with real joins and the two edges through q. Its maximum is linear in either parity count. Use [the chain argument](linear_raw_parity.md#6-closing-the-count). The units are at most the number of retained blocks plus two, and at least one ordinary block occurs. Thus there is a unit pair too.

Put \(U_i=D_i+V_i\). These are exactly the ordinary movement menus, regardless of whether this child was maximizing for the **internal** root problem. Every nonplain step satisfies
\[
                         \max U_i\le C(|U_i|-1)                  \tag{3}
\]
by [ordinary movements](ordinary_two_tracks.md#5-conclusion-and-ordinary-movement-menus). The proof there requires the given child and full crossing alternatives. It applies even when this child lies off every internally maximizing path. The combination of the fixed two-mark variation and the upper count holds for that same U. A plain step here is parallel with a single raw child on g and two exterior leads, so \(D_i=U_i=\{2\}\).

## 3. Paying for a maximum that avoids the older exterior

Suppose \(A_i\) has a unit pair and \(p_{i+1}=\max D_i+\max W_i\). Write b for the number of lengths of **any** one parity in \(A_{i+1}\). By (2), \(|U_i|\le2b\), correcting parity by one fixed pair in \(A_i\). Thus \(\max U_i=O(b)\), including the plain case since \(b\ge1\). This pays for \(D_i\) and bounds \(t=\max V_i\). We show \(\max W_i=O(b)\).

* At a parallel node the opposing branch has both linear parity counts by [ordinary parity](linear_raw_parity.md), or is a unit, which suffices.
* At a rigid node suppose some other nonbare slot h is incompatible with g on a terminal path. Then e,g,h form a three-edge cut. Every path in \(W_i\) uses h and the two g-to-h shore turns. The latter are either trivial or actual through choices on 2-connected expanded shores with at most three low sites, by [the three-edge analysis](general_pole_geometry.md#nonplain-steps-and-the-possible-third-edge). Varying h with everything else fixed gives \(\max A_h=O(b)\) for its actual slot menu \(A_h\), by linear parity. Conversely its unit pair pays for the entire ordinary number of choices in either shore, at most \(2b\). The [linear ordinary count](linear_terminal_unbounded.md) pays for each shore maximum.
* Otherwise for disjoint marks the physical remainder after removing e,g has circumference at most \(7t\) by [the open-cycle bound](two_track_circumference.md#physical-consequence). With a common mark end u the sole remaining slot there is bare by compatibility, so u is a leaf. The 2-connected expanded skeleton minus u has maximum t between the two other mark ends and circumference at most \(2t\). In either case the actual remainder has at most four low vertices and is connected. By [linear omission](linear_omission.md#1-statement) the menu \(W_i\) has an interval of excess \(c\max W_i-O(1+t)\) or better. Since this interval translates into \(A_{i+1}\) and hence has width at most \(2b\), this suffices.

Thus the asserted bound at a turn is independent of \(p_i\). In particular it does not assume that a path attaining the maximum of the newer exterior actually uses the older one.

## 4. Accounting on the full descent

Read from n toward 0 as long as the first alternative in (2) attains the maximum. Stop when it does not, and in the one-block case stop in any event at index 1. Call the stopping index s. The steps retained in this reading have indices \(i=n-1,\ldots,s\), and \(p_{i+1}=p_i+\max U_i\) on them. The base \(A_s\) has a unit pair. Unless the single-block reading stops at 1, \(p_s=O(k)\) by §2 or §3, with the tested parity obtained by fixing the later movements. At s equal to 1 in that exceptional case simply retain \(p_1\). If any retained \(U_i\) has both parities, then \(p_1=O(k)\) too. Its ordinary count is \(O(k)\) using one choice of each parity and fixing every other movement. The exterior at 1 is below N and has at most three possible low sites, including both ports, so the ordinary estimate applies.

Since a translate of the sum of all retained advances with \(A_s\) is available by (2), the one unit pair in \(A_s\) gives
\[
                   1+\sum_{i=s}^{n-1} (|U_i|-1)\le 2k .
\]
All nonplain steps together cost \(O(k)\) in maxima by (3). If \(p_n/(k+p_s)\) were unbounded, take a sequence with \(k+p_s=o(p_n)\). There are then \(p_n/2-o(p_n)\) plain steps, in \(O(k+1)\) uninterrupted runs.

We give the reversed coordinates explicitly. At a retained plain step i put
\[
                  x_i=2+\sum_{j=i+1}^{n-1}\max U_j .
\]
Its opposing menu is \(W_i\), with the two leads already in the coordinate. We have \(x_i+W_i\subseteq A_n\). The leading two units are paid **before** the fork in this reading. The continuing branch there has menu \(A_i\) of maximum \(p_n-x_i\), at least \(\max W_i\). For two such steps with \(i>j\) the genuine cycle prices include
\[
                         W_i+W_j+x_j-x_i .
\]
Indeed the \(W_j\) option reaches \(A_i\) after paying the two leads next to j and all intervening advances. This closes against \(W_i\) at its actual poles. The exterior \(A_i\) and \(W_i\) have no shared interior. At a parallel opening the other arm is a direct edge or the same two-lead through chain as in the forward argument.

Use [the saturation and reflection proof](linear_raw_parity.md#4-the-surviving-plain-positions-force-saturation-in-the-other-parity). Here are the checks. Direct opposing edges cannot be successive, by the square above. The chosen even powers at nonunit sites give distinct positive images \(x_i+Q_i\). Thus all but \(O(k+1)\) plain steps have an even power with \(x_i\) opposite the prescribed parity, by the same run count. There are at most \(x_i/2\) earlier plain steps in this reading. Later retained images supply all but \(o(p_n)\) even lengths through \(p_n-x_i\) in \(A_i\). A cap of maximum at least \(\eta p_n\) for fixed \(\eta>0\) would have \(\Omega_\eta(p_n)\) even options of comparable size, since at most k are odd. Reflect each in the next strictly larger dyadic, giving too many forbidden even lengths in \(A_i\). Hence the chosen powers on this set are uniformly \(o(p_n)\). With S a power just above twice their maximum, the two images \(x_i+Q_i,x_i-Q_i+S\) are distinct of a single parity in \([1,p_n+S]\), impossible by the count. This proves (1) and the nonexceptional conclusion.

## 5. All remaining nonbare slots have one common high end

Consider the single-root case with s equal to 1. Write b for the count at the transported parity in \(A_1\), so \(1\le b\le k\). First remove the whole chosen slot g of \(P_0\), leaving a real through graph X between its ends. Its maximum is \(p_1-\max D_0\), where \(D_0\) is the serial flank menu from (2). Its order is below N and only its ends and q can be low. As in §2 it has a unit pair. If \(D_0\) contains another raw term it too has a unit pair, and each of these two pairs bounds the **whole ordinary count** of the other factor by \(2b\). By ordinary linear counting and the bound on the number of actual joins, \(p_1=O(b)\). If the parent is parallel with a single child on the selected branch, the other branch is bare or has both parity counts linear in its own maximum. The remaining option via q costs two, so again \(p_1=O(b)\).

This leaves a rigid R, a single raw child on g and at most two units in \(D_0\). Work in X. In R replace the original marker e by the actual two-step path through q and open at g. The deletion of edge g from R preserves 2-connectivity. Expansion and subdivision preserve it as well, so X is 2-connected. Call the remaining ordinary nonbare slots active. Every such slot f lies on a terminal passage by 2-connectivity and has
\[
                              \max A_f=O(b)
\]
by [ordinary parity](linear_raw_parity.md) after fixing that passage elsewhere. Use the parity appropriate after adding the fixed flanks. By minimality at least one end v of g has degree two in X, hence degree three in R. Write u for the other end.

**If f is disjoint from g**, all terminal passages of X through f have maximum \(O(b)\). The unit pair on f bounds the ordinary number of linkage totals between g and f by \(2b\), and [the disjoint two-mark estimate with one spare](spare_parity_descent.md#3-two-disjoint-marks-with-a-damaged-remainder) pays their maximum. Here the one spare is exactly q in the subdivided old e. If some other active h is incompatible, then every terminal route uses exactly one of f,h. For either choice the shore passage menus at the three-edge cut have their ordinary cardinalities bounded by \(2b\) using its unit pair, and their maxima are linear in those counts by ordinary counting with at most four low sites. Thus even the routes avoiding f are covered. Otherwise all active slots are compatible and the physical circumference after removing f is \(O(b)\) by [two-track circumference](two_track_circumference.md#physical-consequence). Treat the subdivided edge as weight two in the logical part of that argument. The remainder is connected and has at most five low sites. Linear omission bounds the maximum among routes avoiding f as well.

**If f is incident with v**, a terminal route through it uses one true slot and a path in the expansion minus v between u and its other end. This last graph is 2-connected, with at most four low sites from the three neighbors of v and the spare (omit the entire two-step slot if incident). Correct by the unit pair on f, then use ordinary counting. The maximum on these routes is \(O(b)\). If the other available incidence at v is active apply the same proof to it. Otherwise, after deleting f the remaining segment at v is a leaf edge or a two-edge pendant path. The 2-connected part has circumference \(O(b)\) by the preceding estimate on paths after deleting v and by two disjoint approaches to any cycle. The connected remainder again has bounded damage, so linear omission pays the routes avoiding f.

Consequently the only possible failure along \(b=o(p_1)\) is that **all** active slots, including g when restored, are at u. Put \(n_R=|V(R)|\) and let a count those other than g. Every simple terminal route in X therefore has at most one active passage, at the end u. We have
\[
                p_1\le n_R+O(b),\qquad n_R=O(1+a).
\]
For the latter remove g, e and all other active slots in R. Mark their ends. The remaining bare graph is a physical subgraph with all unmarked stars as in R, so [embedded loss](embedded_loss.md) applies. In particular \(a=\Omega(n_R)\) and u has linear logical degree on a denying sequence. This uses the **logical** order, with no estimate on physical volume in a single slot.

## 6. A common prefix constraint

In the remaining star case let Y be R minus u with the old e subdivided by q. At large order u has degree greater than three so it is not an end of e. No other genuine expansions remain in Y. Let L consist of the other ends x of the active slots \(ux\) different from g. Write B for the union of all actual v-to-x length sets in Y over \(x\in L\). Then
\[
                                 |B|=O(b).
\]
Indeed any such length i can be followed by the entire menu on \(xu\). Applying the [Pass 589 interval argument](https://github.com/EvanDashRust/Conjecture-Killers/blob/80d04d8e/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-589.md) with **enlarged** intervals \([i,i+\max A_{xu}]\) pays their whole union. Each enlarged interval has a positive proportion of genuine prescribed-parity prices. Greedy disjoint intervals in decreasing order of length charge their threefold enlargements. Thus it is the union of all prefix lengths that is small, even though these prefixes alone need not be terminal prices in X. Every simple path starting at v sees at most \(O(b)\) sites of L by looking at its prefixes. The density of L is nevertheless bounded below in Y.

The [finite checks](check_exterior_parity.py) and [receipt](check_exterior_parity.txt) test the terminal projection, turn and linkage prices, and the common prefix condition on small synthetic expansions. They do not assume the examples are minima or establish the analytic estimates. Neither a numerical threshold nor a formal verification is supplied. The single high port still needs a separate argument.
