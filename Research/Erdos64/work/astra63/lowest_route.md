# A lowest route violation and the price of every circuit

Fix the constants \(\gamma,\tau,A\) of [the maximizing route proof](maximizing_routes.md). At a genuine one-defect minimum above the corresponding existence threshold, take a **lowest** rigid node violating (2) of that proof for every maximizing route. This means every proper subtree there has a choice satisfying (2) at all of its nodes. This selection uses the finiteness of the actual decomposition. It makes no assumption on the arity or height of the node selected.

Write G for its opened simple skeleton. Use actual charges \(X_i=1+L_i\) for its children. The aggregate \(M_e\) at an edge is the sum of their maxima on that slot, zero at a bare edge. In particular the largest price on an edge is \(1+M_e-z_e\). For a circuit C of G put \(M(C)=\sum_{e\in C}M_e\), and similarly for z. Then there are constants \(\eta>0\) depending only on the margin, and \(K_A\) depending also on A, such that
\[
                         |C|-z(C)\ge\eta M(C)-K_A.               \tag{1}
\]
The inequality holds simultaneously at all actual circuits. It does not grant a physical return through the omitted marker.

## Independent prices on the interior

For every child with sufficiently large charged maximum m we have a charged interval with upper minus twice lower at least \(\gamma m/2\). This is the [uniform interval conclusion](maximizing_routes.md#a-uniform-proportional-choice-of-the-allowed-cost) for the proper subtrees. Fix an integer J bounding the remaining maxima. For k of these smaller children chosen on **any** set of slots, use [the integer sum calculation](unbounded_strings.md#the-cost-of-a-long-part-of-a-string) when \(k\ge J+1\). It gives an interval with excess at least the sum of the individual \(m-2\min X\) less \(3J(J+1)\). For fewer terms take fixed prices. Thus for every collection of children the sum offers an interval of excess at least
\[
                            \eta\sum m_i-K_A                      \tag{2}
\]
where one can take \(\eta=\gamma/2\), \(K_A=4(J+1)^2\), also allowing the empty sum. On a circuit all such choices are independent. The total shift is exactly \(|C|-z(C)\). If the shifted excess were nonnegative a dyadic would occur. This proves (1). With one edge e singled out, every return in \(G-e\) between its two ends has length at least \(\eta M_e-K_A-1\), measured in skeleton edges.

## Weight on a region

Let F be any subgraph of G. Sum (1) over the circuits of a uniform even edge set in F, splitting it into edge-disjoint simple cycles. The number of cycles is at most the number of edges selected. Every nonbridge occurs with probability one half. Consequently
\[
             \sum_{e\ \text{nonbridge in } F} M_e
                         \le C_A\,|E_{\rm nb}(F)|,\qquad
                     C_A=(1+K_A)/\eta.                          \tag{3}
\]
Here \(E_{\rm nb}\) denotes nonbridges. There is **no** price bound this way on a surviving bridge.

At least half of these nonbridges have \(M_e\le2C_A\), and each of those has a power price through \(2C_A+1\). Use one on a direct edge, or two at a common interior neighbor. Otherwise identify its two ends in the physical slot, which has no direct edge and no common neighbor. The new graph is simple, with minimum degree at least two and at most one bivalent. All nonterminals of the slot have their full degree. The merge saves a vertex in a subgraph of order below N. A forced dyadic must open to a passage between the two different original ends. At each chosen power these edges give a simple dyadic-free graph on \(V(F)\) by lifting on the disjoint slot interiors with that multiplier. Since \(|V(F)|<N\), this graph is 2-degenerate. In particular
\[
             |E_{\rm nb}(F)|\le
               4(1+\lfloor\log_2(2C_A+1)\rfloor)|V(F)|.
\]
In G itself every slot is on a circuit. The aggregate of the maximum **passage prices** is thus linear in the number of skeleton sites, with A fixed. No bound on the ratio of total physical order to the sum of the maxima has been used.

## A consequence on the maximizing tracks

Use the path or tracks and scale M in [the slot application](majority_ears.md#actual-slots-facing-the-chosen-route). Consider any disjoint family of supports as in that application, each defined by a simple skeleton path with all interior sites off the tracks, the entire slots along it available and all its independent prices at most M. Suppose a support uses l edges and has maximum price b. Its translated interval from (2) has excess at least
\[
                     \eta b-(1+\eta)l-K_A ,
\]
since \(b=l-z+\sum m_i\). Thus for \(l\le\eta b/[2(1+\eta)]\) and \(b\ge4(K_A+2)/\eta\) its passage menu has a record at least \(\eta b/4\) after possibly removing the price one. Indeed if the interval starts at one, dropping this point loses at most two more in excess. By [the ear bound](majority_ears.md), the number of these supports with \(b\ge D\) is
\[
                   O_\eta(M D^{-2/9}\log^{14/3}(2D))
\]
for D above those constant cutoffs.

The price cap on a selected off-track path with two tips on the **same** track follows by replacing the corresponding segment. With tips on different tracks it must be checked separately, as it was for a single compatible slot. A single long cross passage alone need not lengthen a two-track system.

These tests identify what an attempt to make the route large must accommodate. They do not supply a bound on the order of G uniform in A. In particular the existence of a lowest violating node for each fixed A and sufficiently large minimum does **not** assert that the selected nodes have growing order when A is held fixed.
