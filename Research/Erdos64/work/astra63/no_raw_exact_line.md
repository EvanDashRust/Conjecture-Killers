# A stationary line with arbitrary finite physical arms

29 December 2026 UTC. This is a no-raw marked-law result. Its main additional step is the exact case, using the line itself in place of any bound on the orders of the arms or spare groups.

## Setting

Let B be a locally finite, simple, infinite 2-connected graph. All its edges are bare unit edges. At a nonempty set of marked sites, including every bivalent, put private finite decorations to one common exterior vertex z. Each decoration is a direct edge or a connected physical two-terminal graph between its base and z, with at least one incidence at each end and full degree at every internal site in that graph. A decoration meets B only at its own base. Distinct decorations are disjoint off z. The resulting graph is simple and dyadic-free, and all finite one-defect comparisons used below hold. One can impose the last assumption at all finite orders in a growing-order contradiction below the [one-defect minimum](terminal_comparison.md). In particular **two ordinary leads on one decoration are allowed**. No condition V, relative gaps, uniform size bound or finite expected arm cost is required.

Take an oriented double ray P of B with stationary law at its index zero, retaining the entire graph and all decoration data. A change along P means replacing a finite part by any simple path between its ends avoiding the two exterior tails, with a different total length.

1. The event of no change along P has probability zero. This holds without any end assumption.
2. If B has one end, the entire marked law is impossible.

The assertion is conditional on a stationary line. A unimodular vertex-rooted law without a designated stationary double ray is a different setting.

At a marked site a power price can be used, allowing one or two. Indeed take the direct edge, a two-step route through a common neighbor, or identify the two ends if nonadjacent and with disjoint neighborhoods. The merger has degree at least two, all other sites are full, and a forced dyadic opens to an actual path. Each choice is made within the specified decoration. Here and below different tests may use different choices.

## The exact case

Condition on exactness along the stationary line if it has positive probability. A proper ear between two of its sites has length exactly their index difference by substitution. There is no chord. Every component off P has exactly two contacts. It has at least two by 2-connectivity. Three in increasing order would have a tree with these three contacts as leaves and all interior sites off P. The two shorter pair distances via the middle leaf add to strictly more than the other pair distance, contrary to equality with the three line distances.

Each component U with contacts x and y is finite. Every site in U lies on a proper ear between x and y by 2-connectivity. In detail it has two disjoint approaches to distinct first hits on P by Menger. One finite path to P and one avoiding each of its other vertices suffice as a finite witness against a one-site separator, including separators at the prospective hits. Erase all continuations past first hits. The fixed ear length and local finiteness now give finiteness of U.

The closed contact spans cannot strictly interlace. In the order \(a<b<c<d\), use the ear from a to c, the reversed line segment to b and the ear from b to d, with interiors in their distinct components. This replacement gains \(2(c-b)>0\). An ear span has at least three steps, by simplicity and bare square exclusion.

### Each unused component offers a power at either end

For any contact span \([x,y]\) take its line segment and **all** off-line components whose two contacts are in the span, with their contact edges. This is a finite graph W. Every site except the two ends retains its full B star by noninterlacing. All \(x,y\) paths in W have the same length by replacement. The graph is 2-connected, since the line and one spanning ear make a cycle and the entire remainder is covered by ears with both ends on that cycle.

There are at least three bivalents of W outside its two ends. Otherwise the [fixed pair with two spare bivalents](fixed_two_spare_step.md) gives a change. Restore just those internal bivalents' decorations, supplying degree at least three at z by simplicity and leaving only x and y possibly deficient. If either end had degree at least three in W, this finite graph would contradict the one-defect comparison. Both therefore have degree two in W. In particular U has one incidence at each end.

Use the subgraph on U and these ends with those two incidences. It has at least two internal bivalents. If it is a path this follows from its length at least three. Otherwise its chain of blocks between x and y has a nonbridge block, whose two chain contacts are its only potential losses. Every vertex belongs to a proper ear, so no part lies off that chain. The same fixed-pair test gives at least three bivalents in this block apart from the contacts, since its passages can all be substituted into one ear. In either case the internal bivalents have their full B stars in the indicated subgraph and thus their own decorations.

Restore these decorations and remove y. We claim there is a power path from x to z in what remains. A common neighbor gives two. Otherwise identify x and z. They were nonadjacent in this subgraph and the merger has degree at least three. Only the former neighbor of y could now be deficient, losing at most one edge from degree at least three. A dyadic forced by the comparison opens to the required path. This power arm stays off P after its first site. By reversal the same is true from y. Only one of these uses can be made on a given U.

### Strict density at finite prices

Some line site is bivalent in every realization. If there are no ears this is immediate. Otherwise choose a span of minimum length. A site strictly inside it can meet no other ear by minimality and the noninterlacing rule, and there is such a site. Thus by stationarity the bivalent probability \(\beta\) at index zero is positive.

At bivalents take a power arm inside the site's own decoration. At each other site of P choose one incident off-line component and the power arm just proved. The only conflicts involve two ends choosing the same component. Break each such tie by a fair coin, leaving one endpoint unserved. All extra choices can use independent labels preserving stationarity. The retained arms are private outside z and meet P only at their bases. Their probability of service is at least
\[
                          \beta+(1-\beta)/2>1/2 .
\]

Keep only served positions with arm price \(p_i\le K\) for some fixed power K. In a run of n positions put both \(i+p_i\) and \(i-p_i+4K\) for each such position. These are all distinct. An equal-sign collision across two positions would give a cycle of twice the larger power, at least four. An opposite-sign collision gives \(4K\). The two images of the same position are separate. There are at most \(n+4K\) possible integers, so the service probability at this cutoff is at most \(1/2\) on letting n tend to infinity. Let K increase, using finiteness of every selected price. This contradicts strict density, proving assertion 1. No uniform integrability was used.

## The one-ended case

Now B has one end. Call c available when a double ray of B has a power path of length c to z that meets the ray only at its base. The rest of the path may use B followed by one private decoration. At least one c exists since every marked site lies on some double ray by 2-connectivity, using two disjoint paths to successively distant spheres and a subsequential limit. Allow h to be any positive change on a double ray, meaning two interchangeable finite sections with identical exterior tails. Assertion 1 ensures that some h exists almost surely.

Almost surely, simultaneously for every such h and c,
\[
                                4c\mid h.                          \tag{1}
\]
Here the two witnesses need not occur on the same ray. Indeed use the [one-ended collar](weak_apex_law.md#the-one-ended-alternatives) to install either witness separately in a finite section of P, leaving its exterior tails unchanged. For the arm witness include its entire part in B in the initial finite connected patch. The enclosing collar then connects the two escaping ray tips to the first and last P visits, missing the arm internally, while its final decoration remains off B.

For fixed \(h,c\) on a positive-probability violation, each installed witness occurs with positive frequency along the stationary line, after a countable exhaustion by finite bounds. Indeed a shift-invariant event of zero frequency for a test has zero probability of a test at any specified translate, by the pointwise ergodic theorem. Thus choose a finite combined witness with the arm followed by the change, including their whole replaced intervals and intervening segment. They can be chosen disjoint off P as well. For fixed finite size and radius bounds, a fixed finite support can meet only finitely many such witnesses by local finiteness. Fix bounds on the combined witness by countability and retain occurrences by independent priority minima among intersecting candidates, with positive frequency on a positive-probability event. Use supports including all their P visits and replaced intervals. Thus arbitrarily many successive combined witnesses can be taken with linear total length, independently usable along P. Use shorter changes for the baseline.

Thin the arm positions on the resulting path to one residue modulo h. Number them in order and denote their physical coordinates by \(F_i\). Every pair \(i<j\) supplies all prices
\[
                        F_j-F_i+2c+hu,\qquad 0\le u\le j-i,
\]
on genuine simple cycles. A full change occurs between each pair of successive retained arms. If \(4c\nmid h\), the two-part of h divides \(2c\). Infinitely many powers are then \(2c\bmod h\), with bounded successive ratios by periodicity modulo the odd part. The [integer selection argument](discrete_scales.md#integer-selection-lemma) as in [stationary repetition](two_ended_marks.md#stationary-repetition-of-witnesses) is a contradiction. Countability proves (1).

### Bounded power, then exact links

Let L be the largest available power, finite by (1) and the existence of a change. Put \(g=4L\). Every change is divisible by g. All simple passages of every finite two-terminal piece of B agree modulo g if the piece has nonempty interior with all its B incidences retained and is 2-connected upon adjoining the pole edge. Indeed a double ray through an internal edge crosses the piece between its poles. It supplies a fixed exterior for every alternative. Its existence follows by the disjoint-escape argument at the two ends of the edge. Use only the decorations of the piece's internal bivalents. Every private power arm off any such passage, including one supplied by an unused parallel alternative and avoiding its far pole, has length at most L by the same extension to a double ray.

For \(L=1\) the bivalents have actual direct edges to z, so no two are joined by a two-step path. The [clean zero-exception result](clean_strands.md#decomposition-and-clean-pieces) reduces each finite piece to a path of at most three edges. Stretches form a matching.

For \(L\ge2\) use the [armed slot theorem](armed_slots.md), with its [one-incidence qualification and the \(g=8\) check](nonbare_path.md#what-a-varying-slot-must-offer). In detail, every nonpath piece giving the pole degree comparison has at least three internal bivalents, hence enough incidences at z even with one per decoration. A spare arm is used only from an unused parallel alternative after exact equality of lengths has been proved there. That length is at least three by simplicity and bare square exclusion. The alternative has at least two internal bivalents, by the path count or the fixed-pair comparison on a nonbridge block, and therefore has the required two incidences at z. All power costs used in the slot proof are thus bounded by L as required. It follows that every finite piece has exact passage length less than \(g^2/2\). For length \(\ell\ge3\) it has a passage with m private power arms at internal sites and \(2m-\ell\ge1\).

These bounds give a uniform bound on **undecorated** finite piece order. At \(L\ge2\) use the series-parallel conclusion of the armed slot proof. Every exact parallel node has two alternatives, by the pole degree bound, each starting and ending with a single edge. Series descendants' lengths add and a nested parallel node in either alternative has strictly smaller length. Thus bounding the common length bounds the size by recursion. For \(L=1\) it was already explicit.

Apply the [one-ended infinite torso reduction](large_congruent.md#every-edge-of-an-infinite-torso). This part of that proof needs only the just-established bound on bare pieces, one-endedness and 2-connectivity. It gives an infinite 3-connected graph with private exact expansions and weights w satisfying \(g\mid2w\) on every edge. At \(L=1\) this contradicts the stretched matching. Otherwise every weight is at least \(g/2\ge4\). Expand arbitrarily many consecutive edges of a simple ray by the passages just supplied, retaining their private arms. The total \(2m-\ell\) on the concatenation is at least the number of links, whereas the same two-image bound with cutoff L gives \(2m-\ell\le4L\). This contradiction proves assertion 2.

The proof does not give tightness of arm prices, or produce a stationary line, in an arbitrary approximation. Those are separate issues. Exactness alone on a single finite two-terminal piece was not excluded.
