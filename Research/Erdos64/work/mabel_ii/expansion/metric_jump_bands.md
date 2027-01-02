# Paying for missed rungs at one common physical scale

2 January 2027 UTC. This supplies the perturbation input of [the ordered conversion](../../astra63/corridor_conversion.md#2-long-intervals-and-their-interior-rungs) without a price cap on an entire connected region or on the maximum of the original terminal menu. We use the short crossing only as a guide. The number of switches permits taking **one** interior scale r. Even when one band has large local damage, we can charge the failures on disjoint sections over all missed bands at once.

## 1. Statement

Take A and B as in [the short crossing](metric_jump_crossing.md) with the two indicated orientations, g the original gap, X the unharmed physical host and \(T=o(g)\) the metric allowance there. Use the closure and isolation hypotheses at the chosen fixed trim. In addition assume the disjoint **failed length** estimate F at the one scale r of [the metric test](metric_damage.md#1-a-finite-height-statement), with
\[
                                F=o(g),\qquad rT=o(g).
\]
Use \(r\ge100/\mu\) as there. We claim there is one longitudinal simple passage along the trim using all but \(o(g)\) of its two rail lengths, with \(o(g)\) additional edges on real rungs. The two endpoint rails are free.

Take the crossing of cost \(O(T)\) from [§3 there](metric_jump_crossing.md#3-a-central-geodesic-in-x). Split at P visits. Any portion with both tips on one rail pays at least that coordinate difference, since shortening a span less than g on P is impossible. For a pair of rungs of prices c,d with a strict inversion in the oriented coordinates, the sum of the two absolute separations is at most \(c+d\). With disjoint interiors use the reversal on P, otherwise join the two pairs separately along their approaches to one shared site. The latter two prices sum to at most \(c+d\), and each pays its same-rail distance. This uses the sum of rail lengths below g.

## 2. Retain genuinely ordered brackets

Apply [the ordering by disjoint coordinate intervals](jump_ladder.md#2-ordering-with-a-total-error) to W. Only the order calculation is used, without either lower path. It retains actual rungs of costs \(p_i\) with coordinates \(X_i,Y_i\) nondecreasing on both rails and
\[
          k\le |E(W)|=O(T),\qquad \sum_i p_i=O(T),\qquad
          \sum_{i<k}\min(\Delta X_i,\Delta Y_i)=O(T).
\]
They reach within \(o(g)\) of both paired ends by [the corner check](metric_jump_core.md#5-a-restriction-on-any-such-instance). Thus the omitted initial and final tails on each rail have length \(o(g)\). There must be rungs because the same-rail motions alone cannot cover a positive limiting length.

For consecutive retained rungs i and \(i+1\), let
\[
         L_i=\max(\Delta X_i,\Delta Y_i),\qquad
         s_i=p_i+p_{i+1}+\min(\Delta X_i,\Delta Y_i)+r .
\]
The coordinate interval of length \(L_i\) on its own rail is the ith band, with ties broken arbitrarily. Its true opposite interval has length at most \(s_i\) and may be a singleton. We have
\[
       \sum_i L_i=|E(A)|+|E(B)|-o(g),\qquad
                               \sum_i s_i=o(g).                 \tag{1}
\]
Discard \(o(g)\) summed band length so that \(s_i=o(L_i)\) uniformly, using a ratio cutoff decreasing sufficiently slowly. There are no fictitious switches or altered coordinates in the brackets.

## 3. Interior rungs on all but negligible length

Fix \(0<\delta<1/20\). In each retained band \([l_i,l_i+L_i]\) ask for one actual rung of cost at most \(10r\) with tip in
\[
             [\,l_i+(1-3\delta)L_i,\ l_i+(1-2\delta)L_i\,].       \tag{2}
\]
We show that the bands missing this request have total length \(o(g)\).

Suppose otherwise and keep one common band rail, say A, with a positive proportion missing.

Call the two true bracket tips on A l and u, suppressing i. Form a list starting at l and ending at u with their original bracket rungs. In between, at every A site with coordinate in
\[
                         [l+20s_i,u-20s_i]
\]
admitting a rung at cost at most \(10r\), take one such rung. By the inversion test, its B position lies in the **true closed opposite interval**. Indeed its A separation from either bracket exceeds both prices combined. The list is ordered by A alone. There is a consecutive gap \([x,x']\) of length \(G_i\ge\delta L_i\) straddling (2), up to a harmless rounding of two steps. The rungs at these two bounding sites have open parts disjoint, since a meeting would give a same-rail connection cheaper than \(G_i\). Those rungs, the A segment and the B interval between their opposite tips give a genuine simple cycle of length \(G_i+O(s_i)\), even with one common B tip.
For isolation at the rail ends discard one common \(o(g)\)-length margin there as follows. There is a sequence \(e_g=o(g)\), \(e_g\ge100r\), such that no simple path of cost at most \(10r\) from an A position farther than \(e_g\) along the rail from both ends goes to a P position outside the two rails with no intervening P visit. Otherwise a subsequential limit from an interior position gives a contact outside or at the boundary of its isolated rectangle. In the specified-edge case one cannot use that edge without first reaching a P end. Keep only the part of each gap missing these margins enlarged by \(20r\). The total loss from doing this is \(o(g)\), since the A intervals have disjoint interiors.

Omit also \(100s_i\) steps at each end of the gap. At any remaining position a path of cost at most \(5r\) can only visit P on A and pays each coordinate displacement. In fact it cannot reach the exterior by the preceding separation at its last visit, and to reach B it would need a genuine rung of price at most \(5r\) from an interior site which the list would have included. Up to the first violation the same-rail rule applies at every step. All these sites are inside the bracket search range.

Tile the retained gap by consecutive complete r-windows, dropping a remainder of less than r. Each window is an X geodesic. A successful path stays off the cycle outside its own open interval, apart from its prescribed ends. Its open sites can reach each pole in fewer than r steps, so no other A site can occur, and no B site can occur. A meeting with a closing rung would join a pole cheaply to x or \(x'\).
Indeed take the witness to a pole and the closing rung portion toward its A tip. They cost at most \(r+10s_i\) in total, with every P visit on A, far below the coordinate difference \(100s_i\). This contradicts the same-rail rule, splitting at P visits after loop erasure. A meeting of open changes on two windows would likewise connect their two extreme poles strictly below \(2r\), impossible. Thus **all** successful windows can be used simultaneously on this cycle.

The failed lengths across *all* the gaps on A sum to at most \(2F\). Use two alternating colors of the complete windows in order on A. A shared site of two domains in the same color would give a walk of cost at most \(2r\) between the two extreme poles, whose separation is at least \(3r\). This includes meetings involving restored ends. The walks obtained from the two distance witnesses still meet P only on A, even across different gaps, so the same displacement argument applies. The domains themselves are in X and their test uses no added forbidden vertices.

The summed lengths of the cycles used here are \(\Omega(g)\) since the selected gaps have that much total length. On each cycle each successful window offers an integer interval with excess at least \(\mu r/2\). All fixed steps over the tests together cost \(O(\sum s_i)+o(g)+2F=o(g)\). Hence **some one cycle** has nonnegative interval excess, giving an actual dyadic there. The individual cycles can overlap. Only their inequalities were added. This contradiction proves the request.

## 4. A physical traverse

Use (2) on the remaining bands. Every chosen rung has cost at most \(10r=o(L_i)\) and ends inside the closed opposite interval by comparison to both brackets. Two different choices cannot have an open meeting. On the same band rail their tips are separated by at least \(2\delta\) times the earlier length plus \((1-3\delta)\) times the later length. At different band rails the tip inside the earlier band is separated from the later rung's opposite tip by at least \(2\delta\) times the earlier length, and on the other rail by at least \((1-3\delta)\) times the later length. These separations contradict the connecting cost of at most \(20r\). These inequalities use the genuine monotonicity of the bracket coordinates.

Keep the bands in their list order. Start on the rail of the first one, from coordinate zero. Move forward on that rail, staying there at transitions to the same rail. At a transition to a different rail, use the chosen rung of the last band before the transition. Its arrival is at or before the start of the next band on that rail, and strictly after any previous departure there since those departures were interior to earlier bands. Thus every motion is forward with no repeated tip, including when two of the originally recorded rungs shared a tip. Finish at the far end on the final rail.

This simple physical path keeps at least \(1-3\delta\) of each selected band. Its total new cost is at most \(10kr=o(g)\) by (1). One can omit the bands whose chosen rung lands exactly on a rail boundary. Their total length is \(o(g)\). In fact by isolation every limiting starting tip for these landings is itself on a boundary, so all their starting tips lie in common end margins of length \(o(g)\). Since each is \(2\delta L_i\) or more from either end of its own band and the bands on each rail have disjoint interiors, their full combined lengths are \(o(g)\) at fixed \(\delta\). After these omissions no endpoint other than the chosen start and finish is used.
Take \(\delta\downarrow0\) sufficiently slowly. Both rails of the given trim have fixed positive limiting lengths, so the asserted free-end traverse results. This proves exactly the longitudinal hypothesis of [the assembly argument](../../astra63/strip_partition.md#data-and-claim). No upper bound on the maximum path or cycle price in the host has entered the construction.
