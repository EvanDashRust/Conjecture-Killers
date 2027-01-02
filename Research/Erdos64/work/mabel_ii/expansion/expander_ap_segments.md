# A signed test with whole rail intervals still present

2 January 2027 UTC. This strengthens the local conclusion of [the common return test](expander_ap_free.md#1-statement). We keep nearly the entire rail in **unbroken** tested intervals, even when the compact protecting network would have met the original rail in a polynomial number of sites. The two cut lists here have different purposes from the final Z in that result.

## 1. Statement

Use the same hypotheses as [the common test](expander_ap_free.md#1-statement), including the physical opening F, its actual terminal comparisons and colors. In particular \(T-e\) is the logical graph, A is the union of the at most \(q n^{o(1)}\) disjoint bare rails missing the marker ends, every rail costs through \(D/8\), and \(t=n^{o(1)}\) can be 10. Fix \(0<\nu<1\). There is a set B of at most \(qD^{1-\delta}\) logical sites, for some fixed \(\delta>0\), and a cut list on each rail of at most \(n^{o(1)}\) sites.

Let I be **any** subinterval of one original rail P avoiding its cut list. In F allow every simple path between its two ends missing
\[
                    (B-P)\ \cup\ (P-I)
\]
and using at most \(D^{1-\nu}\) physical edges **outside the original rail** P. Their price set S satisfies
\[
                         t(S-S)\cap[1,g]=\varnothing .           \tag{1}
\]
Thus the old rail portion is itself available without charging its length. Encounters with sites of B on P itself are allowed. These are charged sites only for replacements at a different rail, and they do not enlarge the cut list. All true alternatives at the indicated cost between the same tips avoiding the stated sites can be tested, with no order assumption on their visits to I. They can use the other rails, subject to the same off-P exclusion. A site on a different rail that appears on a terminal flank never has to cut that other rail. An approach through one of the excluded sites is not asserted to satisfy (1).

## 2. Lift whole gaps

Take one original rail P. Its two ends have a simple connecting path J of minimum physical price \(n^{o(1)}\) in \(T-e\), using the [diameter conclusion](radial_ap_rigid.md#2-first-force-the-diameter) and replacing any use of the marker by the short genuine pole-to-pole alternative before simplifying. Put its P sites on the cut list. Put the ends of a singleton on the list without testing. For every gap of P between consecutive P visits in P order with at least one internal site, use the cycle consisting of that closed gap and the corresponding J portion. This is a genuine simple logical cycle. The J portion misses the open gap because the consecutive sites were chosen in P order. They need not be consecutive on J.

Use two disjoint approaches from the two marker ends to distinct sites of this cycle, stopping at first hits. Their total price in the ordinary opening is through \(D^{1-\eta}\) for some fixed \(\eta>0\). Indeed \(T-e\) is 2-connected. First specify two possible terminal hits by Menger and then minimize the linkage between the two sets in \(T-e\) with no pairing restriction. Use [the preceding fixed-rank bound](radial_ap_rigid.md#3-fixed-rank-after-subpower-many-deletions), and truncate. With one common site take it trivially and use a shortest remaining approach avoiding it. With both on the cycle use trivial approaches. The asserted price retains a fixed uniform margin. Lift these paths and J at true link minima.

Use each of the two cycle arcs between the hits in a separate terminal route. These routes use the approaches only at their two ends, never the marker. Both cost at most \(D/8+o(D)\). Put the two hits on the cut list if on the gap. Every remaining open portion of the gap lies **contiguously** on one fixed true terminal route, in one of its two orders. The only sites of these terminal routes off P come from J and the approaches. Add their logical sites off P and the marker ends to B.

Do this for all original rails before continuing. These additions cost at most \(q D^{1-\eta+o(1)}\) and the cut lists are subpower per rail. Each test in (1) must avoid all sites of its own P outside I and all off-P sites of its terminal route, and therefore misses the rest of its terminal route. More explicitly, between successive T visits it remains within a single slot. Using an interior of any off-P slot of that route would require reaching its two poles. They include a site in \(B-P\) or in \(P-I\), since a route using I contiguously cannot also traverse another link between two of its sites. This proves avoidance at the physical level. The terminal flanks also fix the actual color.

## 3. Simultaneous testing

Work through the initial uncut portions one at a time and let B grow. In one such portion choose an interval failing (1) with earliest possible right end, among all intervals not yet passed on that portion. Fix a witness of at most \(2t\) alternative paths and add every logical site **off P** on those paths to B. Put the right end on this rail's cut list. Continue strictly after that end in the original index order. Use the original assigned terminal route for the entire portion, including all tests within it.

Even when different witness options at one interval meet each other freely, all the selected supports from this portion are disjoint between intervals. Their P visits are confined to disjoint subintervals. An intersection at an ordinary off-P site was forbidden when the first of them was chosen. An intersection within a slot would require both poles, also ruled out. All replacements therefore work with either orientation of the fixed terminal route, one option at a time per interval. At \(k\lceil20t\log_2(2+tD)\rceil=n^{o(1)}\) selections, any combined price is through \(D/8+o(D)\), since only the off-P edges can increase total length and those added terms have the fixed power margin. In particular a choice traversing old rail edges backward still charges them within the original length. These selections would contradict [signed accumulation](radial_turn_gcd.md#2-a-signed-consequence-on-a-free-terminal-route).

At stopping, an unhit interval failing the test would have survived every preceding enlargement of B and been eligible strictly to the right of all preceding choices, by the earliest-end rule. So no such interval exists. The final size of B is through \(q D^{1-\eta+o(1)}+q D^{1-\nu+o(1)}\), within the stated bound, and the cut lists retain subpower size on each rail.

In the [maximum packing](expander_ap_gallai.md#2-long-consecutive-bare-pieces), all but \(o(m)\) sites remain in consecutive portions of length \(D^{1-o(1)}\) after **all** these cut sites. On a subinterval I one may retain any support in the physical graph off \((B-P)\cup(P-I)\) with those two tips. Every path through it with the required price qualifies. The two tips are fixed when comparing different choices and must be the two ends of I. In particular the statement places no cost bound on unused sites of that support.

[Finite checks](expander_ap_free_check.py) and [receipt](expander_ap_free_check.txt) test whole-gap coverage on the graph atlas, two orderings at switches, interval selection with growing losses, and changes that remove original protected sites.
