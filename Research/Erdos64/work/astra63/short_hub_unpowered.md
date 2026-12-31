# Unpowered assigned positions in the short-pair regime, independently of volume

31 December 2026 UTC. This removes the logical-order alternative of [unpowered assignment](unpowered_assignment.md) when the original complementary maximum m is sublinear. It uses the harmonic counting idea of [dyadic shell pressure](dyadic_shell_pressure.md) but pays for both signs collectively at the small prices. The possible contacts in a group have bounded cardinality, though their physical separation need not be bounded.

## 1. A different choice of the measured path

Use the [short common-endpoint setup](short_hub_pressure.md#2-a-long-real-path-with-no-long-return), including \(m=o(M)\) for the complementary maximum on deleting the common endpoint y and pricing the marker at one. In the **real** remaining graph F choose P longest among simple paths whose ends are any two different logical neighbors of y. There is no prescribed price on the two final y slots in this maximization. A long surviving path is supplied by the old marker-free circuit. P has physical length \(\Theta(M)\) and logical length differing by \(o(M)\). Every cycle of F costs at most \(2m\).

All arguments of [short hub pressure §§2–4](short_hub_pressure.md#2-a-long-real-path-with-no-long-return) and [the unavoidable fold](unavoidable_hub_fold.md) apply to this choice. In fact for its particular ends u,v this is still a longest physical path. The progression absorption uses only that each end has a y slot and whichever end is used on the chosen side differs from the other end a of g. The same first-hit approach ensures this even when \(a\in P\).

**Conclusion.** In the assignment on this P there are \(\Omega(M)\) different failed-fold components with **no** proper P power and with an assigned position x from which there is no proper power path to y either. This is independent of the logical order.

## 2. Offer accounting before using the maximality

Otherwise repeat [unpowered assignment §3](unpowered_assignment.md#3-using-the-new-count) and [unavoidable fold §§2–5](unavoidable_hub_fold.md#2-preparing-the-assignment), with the following changes.

* Keep the individual offers to y at the assigned contacts of the failed-fold components without proper P powers even when the powers do not tend uniformly to zero relative to M. For such components use no more than four distinct assigned sites each. The original P span of the contacts of a component is at most \(2m\) by the circumference bound. Distinct sites each had one assignment. If an assigned site is lost in an installed interval, do not count it.
* In the conflict-budget cutoff take q to infinity sufficiently slowly to have **\(o(M)\)** total losses. For each fixed q all estimates there have errors \(o_q(M)\) apart from the excluded packing tail of \(O(M/q)\) stations with an absolute numerator. The latter follows from the global one-sign bound. A diagonal choice gives all of these conclusions jointly. One may first pass to subsequences and take the same successive limiting arguments at each fixed q. In particular the high-power truncation at \(o(M)\) for the replacement offers and direct and short initial offers still holds. We do not need a rate or a uniform constant for q in the bounded-conflict proof itself.

Let the resulting real path \(P'\) have t edges and orient it in either direction with integer coordinates from zero. Then \(t=\Theta(M)\), and the loss in length from P is \(o(M)\). There are \(t+o(M)\) marks \((i,p)\), giving arms to y at position i with a positive power p as price. They can be used in every **two**-offer closure, except for conflicts within groups of at most four different positions. The ordinary matched pairs of replacements count as groups of two. Repeated positions in the other offers of that proof cause no conflict, have distinct powers and have no ordinary assignment there. Different active marks can share the apex and no interior, except inside an indicated group. The span of every group is \(o(M)\), uniformly. This holds for the remaining positions of a group with old span at most \(2m\): the replacements have total length change and backward overlap \(o(M)\), and each replacement interval itself has length \(o(M)\).

The counting measure of all marks differs from ordinary length by \(o(M)\) **on every interval**, uniformly. Indeed outside the installed portions this follows from the positions lost, the \(o(M)\) total overlap, and distinctness of the old assignments. Each installation of original length S supplies \(S-o(S)\) marks, reducing the chosen list to at most S if necessary. The estimates sum over the selected intervals. Two partially met replacements can each cost only \(o(M)\) positions or marks since their own lengths are \(o(M)\). The same argument accounts for the number of boundary sites of the installed intervals.

Each used last y slot has maximum \(o(M)\) uniformly by [large-slot access](giant_slot_access.md) applied first to the original listed components and the direct assignments. The true price p, even if a long bare prefix was needed, satisfies
\[
                             p\le i+o(M).                     \tag{1}
\]
In fact take the portion of \(P'\) from its end at t to i and then the arm to its last inner neighbor of y. This is a simple path to a neighbor of y, from another neighbor of y. The roots of y slots are logical sites; on an assembled replacement an offer's origin could in principle lie inside a slot. In that event use the resulting full simple physical passage, which still projects between the actual logical endpoints. More explicitly, a path departing an internal slot site to reach y without another rail visit cannot leave the slot of the rail, since both of its poles are on the rail. Thus every such departure is at a logical site. The same fact holds in a direct or short assignment. Discard endpoints of the full rail if necessary. The final neighbor cannot coincide with the end at t since the open arm avoids \(P'\). Maximality of P proves (1).

## 3. The shells

Choose a bound \(A=o(M)\), \(A\ge10\), for the additive error in (1), the absolute mark-count errors, ten times the maximum group span plus ten, and all prices at repeated positions and on the replacement and original three-step offers. This is possible by §2. Take consecutive dyadic shells \([K,2K)\), with \(A=o(K_0)\), \(K_1=o(M)\), and \(K_1/K_0\to\infty\), ranging from \(K_0\) to \(K_1\). Denote their number by J. Drop the first and last \(4A\) coordinates of each shell (rounding outwards), at cost \(o(K)\) marks there, and work only with the retained list. In particular \(p\le K\) in that shell by (1). Call a retained mark small for \(p\le A\), large otherwise. A large mark has a unique origin and cannot have a like-sign collision within a conflict group: two different powers with the larger above A differ by more than the group span. Equal powers at different coordinates do not give like-sign collisions.

For each dyadic D from \(K_0\) through \(8K_1\) count within \([D,2D)\)
\[
             i+p\quad(p\le D/2),\qquad i-p+D\quad(p\le D/4),    \tag{2}
\]
deduplicating values as necessary. There are at most D available coordinates. A cross-sign collision would put the generating sites at distance at least \(D/4>A\), outside one conflict group, hence close a physical dyadic. A same-sign collision outside a conflict group also gives a physical dyadic. At a repeated origin all powers are distinct. Thus all large images contribute without loss; among small ones loss can occur only within one group. In particular images on different shells cannot collide in the same sign since a group has span at most \(A/10\) and the shell boundaries were trimmed.

Weight the count at D by \(1/D\). Temporarily extend the minus-sign payments to arbitrarily large D. The total removed on cutting back at \(8K_1\) is \(O(1)\), by geometric summation and the \(O(K_1)\) total marks. For the marks in a shell K the following payments hold.

* A large mark's plus image is counted in its own unique shell at D equal to K or \(2K\). Indeed \(i\ge p\), so the dyadic p is at most half that D. The contribution is at least \(1/(2K)\). The minus sign appears for every D with \(D>i-p\) and \(D\ge4p\), in particular for all \(D\ge4K\). It contributes at least \(1/(2K)\), and at least \(1/K\) when \(p\le K/2\) by taking \(D\ge2K\).
* A small mark's plus image is counted at K. All its minus images for \(D\ge2K\) are counted. For a group containing d small marks, their **different** plus and minus coordinates together number at least \(5d/4\) by [the four-offer test](unpowered_assignment.md#2-the-cost-of-four-possible-conflicts), counting the two signs separately. Here one uses just the small marks in this shell and no mixed-sign loss is possible by (2). Each different plus contributes \(1/K\), and each different unshifted minus contributes \(1/K\) on summing the indicated shifts. Repeated origins with no matching conflict are counted individually.

Write \(s_K\) for the small count, \(e_K\) for large marks with \(p\le K/2\). Since each shell has \(K+o(K)\) retained marks, total payment is at least
\[
                     J-o(J)+\sum_K(s_K/4+e_K/2)/K .
\]
The upper bound from (2) is \(J+3\). Therefore on all but \(o(J)\) shells we have \(s_K+e_K=o(K)\), and on all but \(o(J)\) shifts D the entire interval in (2) is filled to within \(o(D)\).

Choose a filled shift D with both \(D/2,D\) good shells. In its top half \([3D/2,2D)\) any plus sign needs \(D\le i<2D\) and \(p\le D/2\). Any minus sign needs \(D/2\le i<5D/4\) and \(p\le D/4\). Both together give only \(o(D)\) images because these are all small marks or counted in \(e_{D/2}\) or \(e_D\). This contradicts the fill. Thus a linear number of the failed components must have an assigned x with no power to y, proving §1.
