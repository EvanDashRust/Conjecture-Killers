# Movement costs at a specified maximum scale

29 December 2026 UTC. Written quantitative refinement of [the repeated-position argument](movement_width.md). Below, B is a bound on the number of logical steps on a maximizing terminal route in each proper opening in a genuine [ordinary derivation](general_pole_geometry.md) below N. It can be chosen as \(O(M\log^2(2M))\) by [the open traversal estimate](unrestricted_paths.md) and [polynomial physical pricing](polynomial_logical_prices.md). It need not bound the order of any atom.

## 1. Local data

Use a maximizing step **in a proper occurrence**, retaining one selected child in slot g. Its full advance menu U has maximum \(\Delta\) and diameter b. For a nonplain step there are absolute constants \(c>0,\ \alpha=1/40\) with
\[
                   b\ge c\Delta,\qquad |U|\ge c\Delta^\alpha,
                   \qquad \gcd(U-U)\in\{1,2\}.                 \tag{1}
\]
The first inequality follows from the [two-track width theorem](polynomial_logical_prices.md#the-two-track-local-theorem) and (3),(4) of [narrow pricing](narrow_prices.md#2-consequences-on-a-maximizing-chain). There is a pair at distance one or two by [the step comparison](general_pole_geometry.md#nonplain-steps-and-the-possible-third-edge).

Here are the cardinality details. A raw sibling or nonsingleton shore term of maximum p has at least \(c_0 p^{1/5}\) prices, using [signed growth](linear_signed_count.md) with at most three low vertices and bounding the size of its signed set by the fourth power of cardinality. At bounded p each such term has a unit pair. On independent sums, cardinality minus one is superadditive and fractional powers are subadditive.

The external portions inside g are raw siblings and at most two more unit joins than siblings. At a parallel step these give all the advance. In a rigid step with an incompatible nonbare slot add at most two one-spare turns. This proves the second estimate in (1) in both cases, absorbing bounded maxima. Otherwise in a rigid step add the independent track menu V of [the local problem](narrow_prices.md#1-the-local-parameter). At disjoint marks its maximum t and cardinality k satisfy \(t=O(k^{34}\log^7(2t))\) by [the exact contact argument](exact_contact_images.md#5-maximum-linkage-application), so \(k\gtrsim t^{1/35}\) eventually. At adjacent marks it is one turn with at most one spare, as in [the width proof](polynomial_logical_prices.md#the-two-track-local-theorem). This proves (1).

## 2. The prices of connecting paths

For **any reference movement** use [the two caps](general_pole_geometry.md#bounded-advance-positions-on-a-clock). They arise on the two logical tracks from the e ends to g, with their chosen actual traversals, paying the two flanks of g on the inner side. The connector price, excluding the two portions on the tracks, can be taken to satisfy the following bounds.

* With a nonbare incompatible slot h the whole h menu can be used, translated by a nonnegative number at most \(2\Delta\). Indeed in each nonsingleton shore the h contact lies on a simple path from the e contact to the g contact, by 2-connectivity of the expanded shore. Choose a portion to the first hit of the designated track. Its cost is at most the shore turn maximum, itself at most \(\Delta\). The approach avoids the other track. A singleton needs no approach.
* Otherwise a connector of price at most \(16\Delta\) exists. This includes the unit opposite branch at a dipole.

For the last assertion in the adjacent rigid case, the common endpoint has one remaining bare incidence. Beyond that edge the logical graph is 2-connected and every circuit has price at most \(2\Delta\) by two disjoint approaches from the remaining terminals. Connect across the incidence and stop on first hitting the other track.

In the disjoint rigid case every circuit in \(G=R-\{e,g\}\) has price at most \(7\Delta\) by [the open circumference lemma](two_track_circumference.md) with full slot maxima, since the greatest track total is at most \(\Delta\). Every bridge is incompatible and therefore bare. There are at most two nonbridge blocks and one bridge. Indeed for each cutvertex x, \(R-x\) is 2-connected and removing e and g can disconnect it only into two parts, each containing one surviving end of each mark. Thus every cutvertex of G separates both prescribed pairs and is not a port. The block tree is a path whose internal blocks between consecutive cutvertices have no marked ends in their interiors. Each such block is just a bridge, since its two joints cannot separate a nonempty interior from the rest of R. Consecutive bridges there would give an internal degree-two vertex in R, and neither end block is a bridge by minimum degree in G. This proves the block count. Within any one nonbridge block two sites can be connected for price at most \(7\Delta\) along a common circuit. Thus a connection between the two tracks costs at most \(14\Delta+1\), trimming at its last and first hits. Its true slot paths are disjoint from the tracks internally. The required cap constructions follow.

## 3. Adjusting a group of comparable advances

On a maximizing chain select a group of nonplain steps of one dyadic floor \(d\le\Delta_i<2d\), with common difference gcd \(g=1\) or 2. Take the reference movement at each selected step at its maximum. Intervening steps outside this group will be fixed. For any list from the group, the sum of its menus contains every integer in the parity of the summed maxima between
\[
             \sum \min U_i+E,\qquad \sum\Delta_i-E,
                  \qquad E=C_3 d^{\,2-\alpha}.                  \tag{2}
\]
There is no requirement when the interval is empty.

For large d subtract minima and divide by g. Each normalized set lies in \([0,2d]\), has at least \(n=\lfloor c d^\alpha\rfloor>3\) elements and has difference gcd one. By [Lev, Corollary 1](https://arxiv.org/pdf/0806.4580#page=4), the sum of \(\lceil C_4 d^{1-\alpha}\rceil\) of these sets, with \(C_4\) sufficiently large, contains a block of width at least \(2d\). Indeed that number exceeds \(2\lceil(2d-1)/(n-2)\rceil\) and its product with \(n-1\) exceeds \(2d+1\). Add both extrema of each remaining set. Thus at each end the loss is at most the summed diameter of the reserved sets, bounded in original units by \(C_3 d^{2-\alpha}\). Fewer sets satisfy (2) vacuously. For bounded d the same conclusion follows by reserving boundedly many copies of any one normalized type occurring most often, or increasing the constant when the list is short. A fixed finite type with gcd one and minimum zero covers every residue of its maximum in a bounded number of sums, then further zero and maximum choices give the needed block, including when the maximum is one. Undo normalization to get (2).

There is a better payment for \(d>8B\). At any such step use just the original maximizing logical route, varying the independent raw siblings inside all its slots. Its advance subset \(U_i'\) still has maximum \(\Delta_i\) and diameter at least \(\Delta_i/8\) by [the sibling calculation](rounded_advances.md#3-checkpoints-on-a-larger-advance-scale). Indeed the unit cost is at most \(B+1\) plus the number of these siblings. Each has a unit step. Use their sum over the whole list in [explicit endpoint loss](route_trim.md#an-explicit-interval-loss) with price cutoff \(2d\). This proves (2) on \(U_i'\) with
\[
                                 E=C_5 d\log(2d).               \tag{3}
\]
Use the minima and widths of these subsets too. The reference at the maximum remains valid.

## 4. An advance bound

Consider a maximizing chain with \(\sum\Delta_i\le m\). Select nonplain steps with \(\Delta_i\le T\) offering connectors of cost at most P on their maximizing references. For any fixed \(\eta>0\), if
\[
                    P+T\log(2T)+B^{2-\alpha}
                                     \le m^{1-\eta},            \tag{4}
\]
then for some \(c_\eta>0\),
\[
                   \sum_{\rm selected}\Delta_i
                                  =O_\eta(m2^{-c_\eta\sqrt{\log m}}).       \tag{5}
\]
If only steps with \(\Delta_i\le C_6 B\) are tested for a fixed \(C_6\), (4) can instead use \(P+T^{2-\alpha}\). All connector prices used here exclude the track segments of the cap.

Divide the selected steps as in Section 3. It suffices to prove (5) for one such group since the logarithmic number of groups can be absorbed by decreasing the constant in the exponent. At this group use (2), or (3) when \(d>8B\). Write \(U_i^*\) for the corresponding set (full or restricted) and \(w_i^*\) for its diameter. At other steps freeze the maximum. In [the repeated-position proof](movement_width.md#repeated-positions-and-the-metric-estimate) use the actual maxima for \(u_i\), and the midpoints of the \(U_i^*\) for the \(\lambda_i\) on the group. The parity class used for endpoint selection is again that of \(H_i+a_i+e_i\), now with H the cumulative maximum. Keep at least half of the summed \(w_i^*\) by this choice. Put \(\lceil w_i^*/2\rceil\) positions at each retained index as there.

For a pair at rank difference v, the intervening widths in this group sum to \(b'\ge v-2T\). All prices in the desired even phase within \(b'/2-E\) of the midpoint with the two actual caps are realized, by (2) or (3). The difference of this center from the position separation is at most \(2P+6T+2\). Consequently \(v\ge A=C_7(P+T+E+1)\) suffices for the metric test with radius \(v/8\). Endpoint occurrences with many positions are still used at most once. By (4), \(A=O(m^{1-\eta})\), also for the alternative small-step hypothesis.

We use the line **before absorption** in [the metric argument](GeodesicContacts.md#a-metric-estimate). If N there is the first power above m, n the number of positions, \(r=\log(2N/n)\) and \(l=\log N\), then
\[
                        l\le\log(2A)+O(r(r+\log(2l))).          \tag{6}
\]
The coefficient one on the first term matters. In particular \(r\gtrsim_\eta\sqrt{\log m}\) here for \(n\ge2\), with smaller counts immediate. Since each \(w_i^*\gtrsim\Delta_i\), n is at least an absolute multiple of the total advance on this group. This proves (5).

The argument also gives a more flexible rule. To save an arbitrary fixed power of \(\log(2m)\) it suffices in (6) that
\[
                        \log(m/A)\gg(\log\log(4m))^2
\]
with a sufficiently large fixed constant chosen after the desired saving. For this use one must still check the correct E for the actual menus in each scale group. An assumed diameter alone would not imply (2).

See [finite checks](check_scale_movement.py) and [receipt](check_scale_movement.txt) for normalized selections, arithmetic losses and error comparisons. These do not certify the structural inputs.
