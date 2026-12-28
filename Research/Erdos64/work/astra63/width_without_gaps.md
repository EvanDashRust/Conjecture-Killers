# A polynomial bound on weak widths without a relative gap assumption

Take a least-order ordinary body below N failing [the weak singleton condition](bounded_gap_singleton.md). Every opening in the derivation is rigid and each nonbare slot has an interval \([l,2l+1]\). Let M bound all opened logical circumferences, \(M\ge3\), and put \(L=M^2,\ P_0=32M^9\). All simple logical paths use at most L edges by [the path bound](exceptional_price_bound.md#a-low-realization-on-every-slot). Write W for the maximum of one and the widths \(l+1\) of **all** qualifying intervals of all nonbare slots in the derivation. Then
\[
                         W\le 10^8 L^4 P_0 .
\]
This uses the numerical slot estimate (4) of [directed bands](directed_bands.md), [modular bands](modular_bands.md) and [hybrid offsets](hybrid_offsets.md). No true menu gap bound is assumed.

Suppose the bound fails and put
\[
                        \tau=W/(10^5L^3)>1000LP_0 .
\]
Take an opening containing an edge e of chosen width W. For each other edge f whose true minimum satisfies \(d_f\le\tau\), take a logical circuit through e and f. Such a circuit exists by 2-connectivity. On all edges of this circuit except f use the chosen weak intervals or bare units. Together they give an exterior return of prices
\[
                      [a,2a-t],\qquad t\le M,\qquad a-t\ge W .
\]
All prices in \(A_f\), the actual menu of f, close independently with this interval. We prove
\[
                             p_f-2d_f\le M .                     \tag{1}
\]

## Descending at a fixed band

The interval closed with \(d_f\) lies strictly between powers D and \(2D\). Its width forces \(D\ge W+2\). Call a price x in \(A_f\) cheap if the closing interval stays in this same band. Then
\[
             x\le 2D-1-2a+t\le 2d_f+t-3 <3\tau .
\]
Any other price is larger, with \(a+x\ge2D+1\). The gap from any cheap price to any other is at least \(a-t+2\ge W+2\). If all prices are cheap, (1) follows.

Suppose there is a price outside the band. In an independent sum of child menus plus fixed terms whose total minimum is cheap, if some sum is outside then some **one child alone**, the others held at their minima, can leave. Indeed if each individual maximum with the others at minimum were cheap, each increase would be less than \(3\tau<W\). Moving to the simultaneous maximum one child at a time would never leave the band.

The slot f cannot be bare. Applying this observation to its block chain shows that there exists a body occurrence Y inside f, with fixed exterior flanks in f of total cost \(B\ge0\), for which
\[
  B+L(Y)\subseteq A_f,\qquad B+\min L(Y)\text{ cheap},\qquad
  B+\max L(Y)\text{ outside}.
\]
Here \(L(Y)\) is the raw through set. The flanks are from actual nesting of logical routes and series joins. Select a deepest such occurrence with any such fixed flanks, a finite choice. In particular \(B<3\tau\). At its opening any simple s,t route with cheap minimum after adding B has **all** choices cheap. Otherwise the observation on its series of child occurrences contradicts maximal depth. In particular every slot on any such route has true maximum below \(3\tau\). There also exists a route with minimum outside, since the true maximum leaves.

## Near-modular closure at Y

For a logical s,t route P in Y let \(m(P)=\sum_{i\in P}d_i\) use the actual slot minima. On each nonbare slot i select any qualifying interval \([l_i,2l_i+1]\) and put \(u_i=2l_i+1\). Use \(u_i=1\) on a bare edge. We have \(d_i\le l_i<W\) on active slots by the definition of W. Starting with the exterior interval at \(B+m(P)\), add each slot's chosen options in place of its minimum in turn, keeping the minimum as well. At each step the jump from \(d_i\) to \(l_i\) is below W and is covered by the existing width. Thus a single actual interval runs from \(a+B+m(P)\) through \(2a-t+B+\sum_{i\in P}u_i\). Its preceding power \(D_P\) is at least \(W+2\), and all such powers are multiples of the first power \(D_*\ge W+2\).

Since \(u_i\ge2d_i-1\), the upper endpoint is at least \(2a-t+B+2m(P)-L\). Consequently
\[
    0<a+B+m(P)-D_P<(t+B+L)/2<3\tau .
\]
For each i on that route, separating its upper cost gives
\[
                          u_i-2d_i<t+B+L<6\tau .
\]
These use only upper bounds on t, even if t is negative. Every slot is on some route. The pairwise tolerance modulo \(D_*\) for d-weights is at most \(3\tau\), and a reference route has cost below \(3\tau\). Thus [lumped near-modular closure](modular_bands.md#lumped-near-modular-closure) gives
\[
                  \|2d_i\|_{D_*}\le(36L+12)\tau\le50L\tau .
\]
Every slot either has \(d_i\le25L\tau\) or has \(d_i\ge W/3\).

## The hybrid contradiction

Call the second class links. Every all-light s,t route costs at most \(25L^2\tau\) at minima, hence after adding B is still cheap by the band gap. The reference route is all-light, and the route with minimum outside proves that a link exists. Use the true upper costs on all slots on any all-light s,t route and \(u_i\) elsewhere in the light graph. The former are below \(3\tau\) by deepest choice and the latter at most \(56L\tau\) by the separate upper estimate. Every nonbare light bridge has upper cost at least twice minimum. On every circuit the light upper total is at most \(56L^2\tau\). Every link supplies width at least \(W/3>100(56L^2\tau)\). The hybrid offset lemma gives a contradiction. This proves (1).

## Returning to the original opening

Use links there for all slots with chosen width above \(\tau\), including e. Every other slot has minimum at most \(\tau\). By (1) and the numerical slot estimate its entire true maximum is at most \(P_0\). Restore all these light slots **in full**. Every simple circuit meeting links projects simply, giving light total at most \(MP_0\). Each link has width above \(100MP_0\). The [whole-circuit comparison](whole_circuit_width.md) gives strict lower inequalities and the longest lifts remain in the same band by overlap. This contradicts [component offsets](component_offsets.md), including the strict single-link case, exactly as in the final step of the bounded-gap width proof. This last application uses the fully restored light graph, so no assumption connecting the original marker ends by light edges is required.
