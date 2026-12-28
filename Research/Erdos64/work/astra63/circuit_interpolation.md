# An interval across all feasible pairings of one Eulerian support

Consider a connected nonempty even subgraph of a quotient of physical disjoint sites, with degrees two or four. The external edges are fixed, including their actual endpoints and positive physical costs, and use private interiors. At a two-valent visit use one single-turn menu. At a four-valent visit use a menu for each feasible matching of its four sockets. Menu choices are genuine, and choices at different sites have disjoint interiors. A transition system with one circuit therefore gives one physical simple cycle at every choice of its prices. At a double visit the price records the total of **two vertex-disjoint paths**. Other unvisited vertices and edges do not matter.

Count as active those visits with the following properties.

* Every feasible menu at the visit has a pair of prices at distance one or two.
* At a single visit the menu has both parities. At a double visit at least two different matchings have both parities.

Other single visits may have a fixed price, incorporated into the common cost. All double visits must be active. These hypotheses hold for the corresponding three- and four-edge shores of [extremal parity payment](extremal_parity_payment.md), using [two flexible pairings](two_flexible_pairings.md) for double visits. This argument does not require the cost-four inequality of [paid double turns](paid_double_turns.md). Every one of the three possible matchings may be used if feasible.

Write B for an integer at least one bounding the diameter of the **union** of all the menus at each active visit, in true total price, and m for the number of active visits. Let L and U be the least and greatest physical lengths over **all** single-circuit feasible transition systems and their price choices. Then the supported physical cycle lengths include
\[
                  [L+2B^2,\ U-2B^2]\cap\mathbb Z .                \tag{1}
\]
In particular \(U-2L\ge6B^2\) suffices for a dyadic. The two extrema may have different matchings throughout the support. No synchronization between independently chosen circuits in two different connected components is used.

## Switching systems

A feasible one-circuit system exists. Choose any allowed matching at each double site. If separate circuits meet at a site, switching to a different allowed matching joins them. Repeat until done.

Any two such systems can be connected by moves changing at most two sites, with every state retaining one circuit. At a site differing from the target, use its target choice if this preserves one circuit. Otherwise it splits the current circuit in two. Some other still-differing site has its two visits in different parts, since otherwise the target would preserve this division. Use its target choice as well. Either alternative there joins the two parts. The number of disagreements drops strictly.

Call a system flexible if at least one of its installed menus has both parities. When m is positive, there is at most one nonflexible system, since each double site has at most one nonflexible matching. From such a system, changing any one site to the other compatible matching gives a flexible system. Both alternatives to the installed matching are feasible. The flexible systems are still connected by moves of at most two sites. Indeed if the connecting sequence goes through the unique exceptional system, replace each neighbor at distance two from it by a one-site neighbor changing a site from those two. The inserted neighbor differs from the old neighbor on at most these two sites. Any two one-site neighbors of the exceptional system differ at most at two sites. The resulting bypass avoids the exception.

## Overlapping intervals

If \(B=1\) every menu at a site is the same adjacent pair, so the whole interval is available. For \(B\ge2\) the assertion is vacuous for \(m<2B+3\), since \(U-L\le mB<4B^2\). Put \(r=2B\) and take \(m\ge r+3\).

At each feasible menu choose one fixed step pair. In a flexible system designate one flexible visit as reserve and r other active visits as seeds. Set the reserve initially at its minimum and the seeds at the lower ends of their chosen pairs. Fix arbitrary values in all other menus. Call the physical total with these choices z.

* If any seed step equals one, all integers in \([z,z+r]\) are attained.
* If all steps equal two, the reserve can move up by an odd price at most B. The two progressions fill every integer in \([z+B-1,z+2r]\).

For a fixed flexible system these intervals together have no gaps. Changing any unassigned price shifts z by at most B. One can exchange a seed with an unassigned role while leaving z unchanged by preparing the entrant at its lower price and leaving the departing seed at its previous lower price. The two displayed intervals at a common z intersect. To change reserves, first choose seeds off both, then put both at minimum. Thus all these templates are connected by overlapping intervals.

For two flexible systems differing on at most two sites choose the same r seeds outside the changed sites and the required reserves. If an unchanged flexible visit exists use the same such reserve. Otherwise choose both reserves among the changed sites. At most three roles are unavailable. On all unchanged sites choose identical prices. The two base totals then differ by at most \(2B=r\) and the seed steps agree. Each of the two displayed intervals has width at least r, so the two systems have overlapping attained intervals. This establishes connectedness across all flexible systems.

At the global minimum move to a neighboring flexible system if necessary, paying at most B. Take all unassigned entries at their minima there. Each seed lower end costs at most \(B-1\) above its minimum. The left end of a covered interval is at most
\[
                   L+B+r(B-1)+(B-1) < L+2B^2 .
\]
At the global maximum make the analogous preliminary move, set all unassigned entries at maximum and the reserve at minimum. The sum of the actual seed maxima is within \(r(B-1)\) of the sum of the upper step endpoints. In the unit-step case use the whole seed interval through its actual upper endpoint, extending the first displayed interval if needed. Thus the right end attained is at least
\[
                         U-2B-r(B-1)=U-2B^2.
\]
This proves (1). The same bound at \(m=0\) has empty interior and is immediate. Prices exclude any physical two-cycle by the original simple expansion.

## Consequences for the averaged turn test

For each connected even support in [paid double turns](paid_double_turns.md) use all feasible matchings, retaining the chosen cheap ones as candidates. Its global \(U-2L\) dominates the value of any individual system. Hence if no dyadic occurs, every such nontrivial support has \(U-2L<6B^2\). If a single bound B works throughout that quotient, let J be the right side of the averaging bound (8) there. If J is positive, some even support contains at least \(J/(6B^2)\) distinct connected components with positive margin. They are vertex-disjoint in the quotient. If its girth is g, then \(J<6B^2 |V|/g\). In particular a pure four-pole assembly satisfying those hypotheses has girth \(<48B^2\) in a dyadic-free graph. The explicit gap obstruction is for actual circuit extrema, not solely for one compatible matching.

One can instead make the same estimate on a single support with a bound only on that support. No global assertion of bounded diameters follows from a step or from parity flexibility alone.


## Finite checks

Run [the arithmetic and transition checker](check_double_turns.py) with Python assertions enabled. The [receipt](check_double_turns.txt) covers small layer and chart calculations, circuit switches and sample sets of choices. It is separate from the written proof.
