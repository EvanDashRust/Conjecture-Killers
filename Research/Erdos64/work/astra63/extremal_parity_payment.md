# A simultaneous price bound with the actual exterior allowed to change

Use the finite physical hypotheses of [two flexible pairings](two_flexible_pairings.md). Work in a dyadic-free graph of order at most the one-defect minimum. Fix an edge e and an actual simple cycle C through e. At a genuine defect q take e to be one incident edge, so the eligible cycles are exactly those through q. Write \(P,Q\) for the least and greatest lengths of all cycles through e. The argument works for any fixed exterior features unchanged by all the substitutions below.

Let m vertex-disjoint shores be visited by C, each avoiding e internally, none containing all of C. Use three- and four-edge shores with distinct ports, 2-connected subcubic interior, bivalent ports and cubic elsewhere, and the port-free cut condition of [every feasible steps](every_feasible_steps.md) at a four-pole. At a single passage both parities are possible. Indeed the shore cannot be bipartite by [capacity rainbow](capacity_rainbow.md). Two disjoint links from the visited ports to an odd cycle and either arc give both parities. At double visits use [two flexible pairings](two_flexible_pairings.md). No upper bound is needed on the order, span or maximum of any shore menu.

Suppose C is shortest or longest through e, and let c be its price distance to the nearest opposite-parity cycle through e. Such a cycle exists if \(m>0\). Then
\[
                         \boxed{mc\le 2(Q-P).}                     \tag{1}
\]
More precisely for a shortest C one can change the m visits simultaneously, keeping a single cycle and gaining at least \(c/2\) at **each** visit. For a longest C the changes save at least \(c/2\) each. The new visits need not all have opposite parity. The same statement holds if C is within d of one extreme, with d strictly less than that extreme's distance h to the nearest opposite parity. Use \(c=h-d\) in the per-visit bound and \(Q-P-d\) in place of \(Q-P\) in (1). Indeed C still has the parity of that extreme. Say the desirable direction is increasing from the lower end or decreasing from the upper end, and measure every change in this signed direction.

## The switch choices

With the original exterior, any single substitution giving opposite parity has gain at least c. This includes every opposite choice at the **same** matching. Keep one such choice for all single passages and all double passages whose actual matching already has both parities. They preserve the matching so can be installed together with any of the changes below.

At each remaining visit i the original matching \(M_i\) has fixed parity. Both other matchings have both parities by the two-flexible theorem. Write \(U_i\) for the other matching compatible with the original exterior, and \(V_i\) for the one equal to the original exterior pairing at that shore. Changing just to \(V_i\) would split the cycle. A change to \(U_i\) of opposite parity has gain at least c.

Call i bad if **every** choice on \(V_i\) gains strictly less than \(c/2\). No two bad visits interlace on C. Indeed for two interlaced visits i,j, suppress the four passages to their four occurrences in cyclic order i,j,i,j. Switching both to their respective original exterior pairings gives one circuit. One can first switch i to split C into two circuits, each with one j occurrence. Both alternative j matchings then join those two circuits. In particular \(V_j\) works. Since \(V_i,V_j\) each permit both parities, choose the two prices with opposite net parity to the original two visits. Their sum gains strictly less than c. The resulting cycle contains the same e and contradicts the opposite-parity bound. This argument uses a *joint* switch of two actual original exterior pairings.

Change all the bad visits first, each to its \(U_i\) option with gain at least c. These changes indeed preserve one circuit. A single compatible change keeps the two arcs of the old exterior connected in one circuit, with one arc possibly reversed. Every other unprocessed bad visit has both its occurrences on one of those arcs. Its own exterior pairing remains the same, since the subarc between its occurrences avoiding i is unchanged. Pairwise noninterlacement of the remaining bad visits is preserved by the reversal. Induction proves simultaneous availability.

Finally process the remaining rigid visits in any order. The circuit at that stage still uses the old matching at each unprocessed site, so its current exterior is either \(U_i\) or \(V_i\). If \(U_i\) is compatible now, use the reserved gain c. Otherwise \(V_i\) is compatible, and since i is not bad it offers some gain at least \(c/2\). Continue. All supports are private and every fixed edge between shores stays in place exactly once. This proves (1).

The factor two is unnecessary for visits with an opposite price on the initial matching, and for the bad ones. If p visits are of these kinds together, one has \((m+p)c\le2(Q-P)\).

## At an even-saturated serial failure

Use [the exact pinning](even_band_pinning.md), retaining its order, port and saturation assumptions. In particular \(2\alpha+\beta\ge\Delta+6\). At one fixed extreme the nearest opposite parity has distance at least \((\Delta+6)/3\). Thus **every** cycle at the selected extreme meets at most
\[
                     \frac{6(Q-P)}{\Delta+6}<\frac{6}{\gamma}
\]
disjoint eligible shores, where the second bound uses the multiplicative charged margin stated there. The near-extreme version applies all the way to half that distance with at most twice this bound. Equivalently, if some shortest and some longest cycles each visit enough disjoint shores, a dyadic is forced. More sharply with respective positive counts \(m_-,m_+\), one must have
\[
                  \Delta+6 \ \le\
                   (Q-P)\left(\frac{4}{m_-}+\frac{2}{m_+}\right).
\]
One of the two terms can be dropped when its extreme is even. There is no requirement that the two cycles or their chosen shores coincide.

This is a direct bounded-count result for arbitrary visit prices, including a single large root block. It leaves two separate tasks. The whole even part of T may have gaps. Even when that part is saturated, the mere presence of many low-cut shores in the graph does not force many such visits on an extremal cycle through e.
