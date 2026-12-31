# Power ears with repeated targets and a fractional shortening

31 December 2026 UTC. This extends the [power matching](power_matching.md) calculation to arbitrary repetitions at one end, in the regime of a uniform fractional saving. It uses neither a unit step nor a longest-path hypothesis.

Let P be a simple unit path in a finite simple dyadic-free graph. Take a family of n ears on P with disjoint open interiors, no shared edge and no P edge. Designate one start per ear, distinct over the family, and let the other tips be targets, allowing repetitions but no start among them. Suppose the selected ear lengths \(p_i\) are powers (including one and two), and for fixed \(\alpha>0\)
\[
                           p_i\le(1-\alpha)\ell_i
\]
where \(\ell_i\) is the span on P. Then n is at most \(C_\alpha\) times the number of simple end-to-end lengths in this system, minus one, in the sense \(n\le C_\alpha(|A|-1)\) for that price set A.

It suffices to prove this for all starts on the left of their targets, then reflect. Work in any nonempty subsystem, using its set K of signed savings from P, including zero, and put \(q=|K|-1,\ M=\operatorname{diam}K,\ g=\gcd K,\ g_0=g/\gcd(g,2)\). There is a positive saving. At a cut the number of straddlers is \(O(q)\) by [power rails](power_rail_count.md) with the starts on the left. We prove \(n\le C'_\alpha M/g\) in this subsystem.

First a noncrossing family has size at most q. Its distinct spans are nested or disjoint. The immediate children of each span in the containment forest are disjoint **including ends**, since two spans with the same right endpoint are nested and a right endpoint is never a start. The single saving of the parent cannot occur among sums of the child choices. Otherwise the corresponding path between the parent terminals closes with the parent ear at twice its power. The doubled unit case would require another edge between those same nonconsecutive terminals. Spans ending at their parent's right tip cause no problem since the resulting route still enters that tip just once. Thus by integer addition each node costs at least one in the excess cardinality, proving the bound.

Write a chord as \((a_i,b_i)\) in increasing order. As in [power matching §2](power_matching.md#2-laminar-and-modular-reductions), a strict crossing \(a_i<a_j<b_i<b_j\) gives \(b_i\equiv a_j\pmod {g_0}\) by the reversal. A crossing triangle forces the middle chord to have congruent endpoints. The chords with noncongruent endpoints therefore have triangle-free strict crossing graph. It is a circle graph even with repeats, by replacing each tied right end by consecutive nearby tips ordered oppositely to their left ends. This creates no new strict crossing and loses none. By [the five-color theorem cited there](power_matching.md#2-laminar-and-modular-reductions) the noncongruent class has at most \(5q\) chords.

For the remaining chords form components using **both** crossings and shared tips. All endpoints in a component are congruent modulo \(g_0\). Different components have disjoint tips and cannot alternate on the circle, since a path within either connected drawing between two endpoints would separate alternating endpoints of the other. Equivalently perturb a joining path slightly off the boundary at intermediate contacts while keeping it disjoint from the other finite drawing. Thus in linear order the hulls are disjoint or nested, and an inner hull contains no tip of an outer component. There are at most q components, by choosing one chord per component.

Remove the first and last **start** in each component. This costs at most \(2q\), regardless of the target multiplicities. All remaining starts are at least \(g_0\) apart. Indeed from an interior start one first has to pass another start of its component to reach a point outside its hull, and a point of an outer component lies outside any nested inner hull. This proves the spacing also across components.

Each positive single saving is at least g, so its span is at least g. Each remaining start thus owns a rightward interval of length \(g/2\) inside its span, with disjoint interiors over all the remaining starts. The union of **all** original spans has length at most \(3M/\alpha\): greedily select disjoint closed spans in decreasing length and triple them. Their single substitutions together save at least \(\alpha\) times the selected total length. Consequently
\[
                       n\le 7q+6M/(\alpha g).
\]
Since \(q\le M/g\), this proves the divided-diameter estimate.

The [cut and residue induction](power_ear_count.md#the-two-halves) now applies after translating each local saving set to minimum zero, exactly as in [the signed-price form](short_path_changes.md#1-bounded-changes-at-distinct-positions). Cuts leave independent choices in the two disjoint halves, and the difference gcd is unchanged. This proves the result. If a path has a formal connector, first charge straddlers by the one-cut estimate on the two real portions without the connector. Within each portion separately, extend the ordinary tests over the other portion at fixed cost. No dyadic through the formal connector has been used.
