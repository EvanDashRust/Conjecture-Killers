# A mandatory early gap at every active slot of a least failing root

Take a [least-order failure of the weak singleton test](bounded_gap_singleton.md), of order strictly below N, with its actual simple rigid opening R and marker \(e=st\) omitted. Equivalently for the endpoint choice below one can use [the irreducible V-minimum](irreducible_singleton.md) with nonadjacent roots. Retain every private slot and actual incidence. Assume all other nonbare slots have positive excess, as in that setup. Whether the terminal spectrum hits a dyadic after charging the two leads is unrestricted. For each application below, X, R, e, s, t refer to the body, restored skeleton, omitted marker and endpoints at the atom currently tested.

Let f be **any** nonbare slot of this root, or of any of its actual descendant atoms, and take any actual interval
\[
                     [a,2a+c]\subseteq A_f,\qquad c\ge1.
\]
There is an endpoint v of f of degree three in R. Put \(x\) for its opposite neighbor along f. For some other real slot g incident to v, with opposite neighbor y, let K be the physical expansion of \(R-v-e\) by every remaining real slot. If g is bare use \(b=1,c_g=-1\); otherwise use any fixed interval \([b,2b+c_g]\), \(c_g\ge1\), for it.

**Conclusion.** In the actual \(x,y\) passage set in K there are consecutive prices \(z<z'\) with
\[
 \boxed{\qquad z<2d-2-c-c_g,\qquad
           z'-z\ge(a+c)+(b+c_g)+2,\qquad d=d_K(x,y).\qquad}
\]
In particular \(z\le2d-3\) and \(z'-z\ge w_f+2\), where \(w_f=a+c\). The pair f,g closes these passages around v. The width is paid in the actual independent sum. When another incident real g is nonbare, the comparison works for **every** such g, and the charge is stronger. For any \(R_*>0\), either \(z'-z>R_* z\) or
\[
       d\ \ge\ \big((a+c+b+c_g+2)/R_*+3+c+c_g\big)/2.
\]

In particular the conclusion does not need even one nontrivial three-edge cut, let alone a double-active cut containing the marker. It works when the restored skeleton is cyclically four-edge-connected. The chamber left by a nonmarker cubic site can have **five** incidences missing, including the two roots. It is not in general an ordinary body, so an ordinary raw-gap hypothesis is not by itself a bound on these gaps.

## Choice of the omitted site

If neither f endpoint had degree three, deleting the whole open slot, including its real edges but not its endpoints, would leave the two roots of degree two and every other anchor of degree at least three. Indeed each former endpoint still has at least three logical neighbors, all other retained stars are full, and the deletion is connected by the opened 2-connected skeleton. A nonbare slot over ordinary bodies contains open material. The resulting smaller graph between the same roots has through menu contained in the original.

The same deletion is valid inside any proper descendant. It retains the entire two-terminal interface and connectivity there, so the full root retains its stars except at the two endpoints, which remain full, and all its surviving material is connected. Work in the full root for the next comparison. At a least-order failure the resulting graph is a chain of smaller ordinary blocks, with no consecutive bridges and at most one ordinary joining edge per pair of successive nonbridge blocks. This is the [full-chain comparison](general_pole_geometry.md). Each nonbridge contributes an interval of raw excess at least three by leastness. Their independent concatenation has raw excess at least three, impossible in the full root. At the V-minimum use instead the strict subgraph exclusion of the irreducibility theorem. Thus one endpoint v is cubic in R. A marker end was already cubic because it has exactly two logical directions and a missing marker.

For the rest of the proof no minimality beyond the order license on K and \(X-f\) is needed. In particular the same assertion holds at a cubic endpoint of a nonbare slot of **any** real rigid body below N with the stated intervals.

## The site charge and the early stopping test

The graph \(R-v\) is 2-connected. When v is not a marker end, dropping e keeps it connected, and restoring e to K gives a 2-connected graph for topology only. Expansion preserves 2-connectivity by the bypass test, including for identified interfaces. When v is a marker end there is no further deletion and K is itself 2-connected. Denote the minimum and maximum prices from x to each other real neighbor y in K by \(d_y,M_y\).

Use [site deficit](site_deficit.md) with x,y as turn endpoints. The charge at a nonterminal is \((3-\deg)_+\) and at either terminal it is \((2-\deg)_+\). There is one possible unit for each removed logical direction at an anchor and each omitted marker end. Each turn endpoint consumes one such unit without charge. Multiple losses at a site are counted with multiplicity. Thus if v is a marker end, the charge is at most one, giving \(M_y\ge2d_y\). Otherwise v has two other neighbors y,h, and the three available units for the turn to y are **h,s,t**. Hence
\[
                           M_y\ge2d_y-3 .
\]
This count does not cap physical degrees. Each remaining logical incidence still ensures at least one real neighbor after the omission.

Every true \(x,y\) passage closes a simple physical cycle with f and the direction g from y to v. The chosen slot sum has width \(a+c+b+c_g\) and excess \(c+c_g\). If \(M_y\ge 2d_y-2-c-c_g\), stop the turn at its first price reaching that threshold. Unless the stated gap occurs, the translates of the chosen interval along all prices up to this stop overlap or abut. The resulting cycle interval has excess at least minus two, which forces a dyadic since the minimum is at least three. This is impossible.

This argument already proves the theorem at a marker end, at any other incident nonbare direction, and for \(c\ge2\). The only possible exception has v off the marker, \(c=1\), both other directions bare, and
\[
                         M_y=2d_y-3,\qquad M_h=2d_h-3.       \tag{1}
\]
We assume neither gap occurs on these two turns and derive a contradiction.

## Deficits prevent a hidden third neighbor

There is a simple x-to-y path through h, and a simple x-to-h path through y. For the first, take the block chain of K from x to y. If h belongs to this chain, the claim follows by 2-connectivity of its nonbridge blocks, allowing h to be a chain joint.

Otherwise h is in a connected branch U off this chain, attached at one site w. Since \(K+st\) is 2-connected, U must contain at least one of s,t. Indeed after deleting w the branch cannot rejoin the surviving chain except through the restored edge. The chain has two distinct ends so has a survivor. Thus in the charge for x to y the component U contains at least **two** of the three tokens h,s,t, even if two of their positions coincide.

Restrict to the whole chain. Every branch removed from a chain site contains a spare token, by the same restored-edge argument. Retaining the chain costs at most one unit at each site with omitted branches, because an internal chain site still has degree at least two and a chain end at least one. All other sites keep their degrees. Consequently its total charge is at most two: at w one pays at most one for at least two lost tokens, and elsewhere the remaining token suffices. The chain has exactly the same x,y paths as K. The site estimate now gives \(M_y\ge2d_y-2\), contrary to (1). Reversing y,h proves the claim.

Assume \(d_y\le d_h\). Taking the x-to-y path through h gives
\[
                  2d_y-3=M_y\ge d_h+d_K(h,y)\ge2d_h-d_y .
                                                               \tag{2}
\]
In particular the two distances differ by a factor less than \(3/2\).

## The two band starts and the full exterior

The assumed lack of gaps and (1) allow adding **all** prices of each of the two turns to the interval of f plus its bare neighbor. The two resulting cycle intervals have excess exactly minus three. Any such interval avoiding dyadics starts at \(D+1\) for a power D. Thus \(a+d_y\) and \(a+d_h\) are powers. By (2) they are identical and \(d_y=d_h=d\).

Delete just f from X, retaining v and its other two bare directions. The connected graph so obtained has, for the turn from v to x, at most the two units of deficit from the original marker ends. This includes a coincidence of x with such an end. Every simple v,x path takes exactly one of the bare edges from v and then its corresponding turn in K. Therefore
\[
          d_{X-f}(v,x)=d+1,\qquad M_{X-f}(v,x)=2d-2 .
\]
This contradicts the [site estimate](site_deficit.md), which requires \(M_{X-f}(v,x)\ge2(d+1)-2=2d\). This proves the claim.

## Extra consequence for the low geometry

The same proof may choose g for each tested f without prescribing any crossing at a different site. At a marker endpoint with \(c=1\) and the opposite direction bare, the other turn in K must have true minimum at least three, since \(z\ge d,\ z<2d-2\). For \(c+c_g\ge2\) it must be at least five. More generally \(d\ge3+c+c_g\) in every successful comparison. These are internal distances after deleting v, not necessarily distances back in X.




The companion [four-cut note](four_cut_gap.md) applies also to nontrivial cuts with three real slots, requiring only one active member. Run `python -B check_direction_gaps.py` and compare [the receipt](check_direction_gaps.txt). The script tests the exceptional charge rows, the two-start power arithmetic of the exterior, and the stopped-menu bounds. It does not certify the site-deficit inputs or any existence claim about a full graph.
