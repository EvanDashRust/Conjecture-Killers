# A power-smaller cut for overlapping light tripods

2 January 2027 UTC. We give an extension of [the one-cut calculation](radial_ap_chords.md#4-consequence-for-one-cut-and-for-direct-chords-everywhere). The two outside branches can intersect freely between records. We pay by putting aside a power-smaller set of **actual sites**, chosen before the remaining witnesses. The set may include donor sites. In particular when the donor is another portion of an original rail these are real excluded tips on that portion. The theorem does not treat them as points outside that rail.

## 1. Statement

Use the [narrow rigid test and arbitrary path protection](radial_ap_path.md#1-arbitrary-simple-path) with margin \(\eta>0\). Take a simple logical path P represented physically in F at price through \(D/8\), and a set of disjoint donor paths off P of total order at most D with number through \(D^{1-\eta'}\) at some fixed \(\eta'>0\). Take \(0<\nu<1/2\) fixed. Put
\[
         0<\epsilon<\min(\eta,\eta',\nu)/1000,\qquad
              r=\lfloor D^\epsilon\rfloor,\quad
              t=\lceil D^{1-\nu}\rceil .
\]
There exists a set Z off P of size \(O(D^{1-10\epsilon})\) with the following property.

At different logical starts x on P, take simple tripods with the two other tips on the donors and all other sites off P and the donors. The two donor tips of one tripod are different. Require all these paths including the donor tips to miss Z. The first legs to their centers have price at most \(g/2\), with no shared sites except possibly equal centers, and no strict first-leg site on either other leg of any tripod. The two other legs together cost at most t. Apart from the stated conditions the supports may intersect. Then
\[
   \boxed{\quad
      \#\{\text{different centers}\}=O(D^{1-\epsilon/3}).
         \quad}                                                 \tag{1}
\]
Consequently, except at \(O(D^{1-\epsilon/5})\) starts, the first legs end at a list of at most \(D^{1-\epsilon/8}\) centers, namely those receiving more than \(D^{\epsilon/8}\) first legs in the chosen system. If the first legs have length one or two these latter approaches are actual powers. No change of terminal label is needed.

The B cut used for one projected path and the subsequent Z additions will all be included in the displayed bound on Z. Discarding first legs not satisfying the stated privacy is a separate task.

## 2. A fixed list of terminal routes

Keep the compact support of the ends of P and the marker as in [the path lift](radial_ap_path.md#2-lifting-a-fixed-part-of-the-path), with any extra interior P site between the marker ends as specified there. Choose all ten covering cycles in the resulting torso. When a cycle does not use the marker, choose the two disjoint approaches from the marker ends to it once, and use **both** resulting sides, in separate true terminal routes. At a cycle using the marker simply open there. Lift every route, using the prescribed P portions. This gives at most twenty fixed routes and covers every P edge, since its projected representative was covered. Every route costs at most \(D/8+O(D^{1-\eta})\) and can be used for the whole true price test at its own fixed color.

Put the whole support off P in Z, including any marker sites off P. This costs \(O(D^{1-\eta})\). Split all donors there, discarding the hits themselves. At all later steps whenever Z is enlarged split the donors at those hits as well. Also split into portions of at most t sites, allowing a final partial portion. The number at any one time is
\[
                       O(D^{1-\eta'}+D/t+1+|Z|).              \tag{2}
\]
These steps concern **whole** donors, not just their earlier listed tips.

## 3. Choosing the other discarded sites

Process each of the fixed terminal routes separately, accumulating Z throughout. Divide the true route minus its terminal ends into disjoint intervals of \(\lfloor D^{1-\epsilon/2}\rfloor\) sites with one possible shorter remainder. Within a tested interval, take bins through r consecutive sites. Use only tripod systems with distinct centers and with their chosen x on this interval and P. The off-P portions and tips of every such tripod avoid the entire terminal route. In particular the original blocking of the non-P support ensures that a meeting with an outer portion of the reference cannot masquerade as a disjoint exit.

Extend each tripod's two long legs, if needed, to different endpoints of their donor portions. In a common portion take the opposite directions from the two distinct tips. With different portions take either available endpoint of each. A singleton can be used at its own site. Thus we have at most twice (2) passive terminals, and the continued price per pair is at most \(3t\). If a passive site is met before the proposed endpoint, stop there. When two tips in a common portion include one or both of its endpoints, the opposite-direction rule already meets no prior such site. The extensions may intersect those of other records, which is allowed.

Use [the overlap test](radial_ap_overlap.md#1-input-and-estimate) with \(L=\lceil D^{1-\nu/2}\rceil\). On one interval of order M and b bins its volume is at most \(O_g((N+1)t+D)\), by the original N tripod paths, the donor list and the interval. At large order \(3t\le L\). Its price cap is at most
\[
                 2M+O_g(Lr^5\ln^{12}(2n))
                             =O_g(D^{1-\epsilon/2}).
\]
We process an interval as follows. If there exists **any** eligible system forcing failure of the count in that test, select one, retain the four or fewer counter-witness options for the interval, and put all their off-P sites besides those already in Z into Z. We no longer require the bound at this interval. Otherwise every system on this interval passes the count. In particular we need not ever choose a system of disjoint long legs.

All selected counter-witnesses on one true terminal route are compatible. Their old portions are disjoint and every used off-P site outside that route has been forbidden in all later choices. If some old interval itself used sites outside P, those are part of the fixed initial blocking. There is no new contact on P outside the old portion: the donors avoid it and every intervening open leg avoids it. Thus [the signed accumulation](radial_turn_gcd.md#2-a-signed-consequence-on-a-free-terminal-route) bounds the number of charged intervals on this route by \(kF(2,D)=n^{o(1)}\), since that many changes together cost \(o(D)\). We do not combine changes made on different terminal routes. The off-P additions per charge have size \(O_g(Lr^5\ln^{12}(2n))\), apart from the initial support already paid. Over all twenty routes this gives
\[
                    |Z|=O(D^{1-\eta})+D^{1-\nu/2+5\epsilon+o(1)}
                                      =O(D^{1-10\epsilon}).
\]

## 4. Summing the uncharged intervals

Given any final system choose one start per different center. Assign each to one terminal route covering its incident P edge. A bounded number can be at the two original poles themselves. Apart from \(D^{1-\epsilon/2+o(1)}\) starts in the charged intervals, all assigned sublists satisfy the overlap estimate at the time those intervals were considered. Enlarging Z only reduces the eligible lists. Take (2) with the final size bound when estimating their earlier costs.

In all there are \(O(D^{\epsilon/2})\) intervals and \(O(D/r+D^{\epsilon/2})\) bins. The passive cost summed over the intervals is \(O(D^{1-9\epsilon})\). The displayed volume contributions in §3 sum after multiplication by \(\ln(2n)/L\) to at most
\[
                    O_g\left((D t+D^{1+\epsilon/2})
                                       \ln(2n)/L\right)
                              =o(D^{1-\epsilon}).
\]
Thus the total is \(O(D^{1-\epsilon/3})\), proving (1). The threshold on repeated centers follows by multiplication and the original start count.

A single division of a bare path into two sides permits this argument in both directions, by taking one side at a time as P and the opposite side as a donor. With \(O(D^{\epsilon/20})\) such divisions, union all Z sets (also allowing the designated tips of the original path in the union). The total number of exceptional low-multiplicity starts in systems avoiding that union is still \(O(D^{1-\epsilon/10})\). This does not exclude a contact using one of the paid sites. Such a contact must be reassigned or charged in its own actual role.
