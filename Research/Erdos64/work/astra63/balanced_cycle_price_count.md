# Counting lengths on balanced simple cycles and paying for parity

Let Q be finite, simple and 2-connected, with minimum degree at least two and z bivalents. Give each directed edge a gain in a fixed finite group Gamma, with the reversed edge carrying its inverse. A cycle is balanced if the ordered product is the identity. Give its actual edges, separately, positive real prices between 1 and W. If k distinct costs occur among the balanced simple cycles, then **each balanced simple cycle has at most**

    O_(Gamma,W)((k+1)^12+z)

sites. This is a physical simple-cycle statement in Q. Equivalently, it counts identity-gain cycles without using repeated projections. For prices unbounded above but of total T with edge prices at least one, the chosen-cycle order q satisfies

    q^2 <= O_Gamma(((k+1)^12+z)(T+q)).

The same bounded-price count holds for the minimum transit costs in the [port-metric theorem](turn_metric_deficit.md), with bounded-size transits, unit links and an edge signing or gain assignment on Q. The group labels need not be derived from those prices.

### Proof

Apply the chosen-rim version of [the physical cycle count](weighted_circumference_count.md#a-chosen-cycle-unbounded-link-prices-and-genuine-bivalents) to a balanced rim. Change vertex potentials so all edges of the rim have identity gain; this preserves whether each closed path has identity gain. In any off-rim connected bridge choose a spanning tree and one incident edge to each foot, making the feet leaves. Partition its feet by their gain to a common root of this tree. For two feet in one part the chosen tree ear has identity gain, and both cycles with the two rim arcs are balanced. Thus at most |Gamma|(k^2+1) feet occur. The chord case is immediate. This uses a chosen route for the feet bound only; the substitutions below may use any ear.

In a family of disjoint one-ear nonzero-cost replacements retain distinct witnessing bridges as before. Orient each replacement in the direction it must traverse when replacing its removed interval. Retain the same sign of cost change and the same gain element g, losing at most a factor 2|Gamma|. In their cyclic order bundle the changes in groups of ord(g). Switching one entire bundle after another preserves identity gain since the other rim edges are normalized, and strictly changes the cost each time. The number of disjoint bad intervals is again O_Gamma((k+1)^3). The same argument at the additional stabbing step applies to the combined path of two crossing neutral chords. Its gain is taken as a single element. No commutativity or sign restriction on the individual chords is necessary.

The clean-sector conclusions are statements of **exact price equality for all substitutions**, including ones which individually would change the gain. They therefore give the same tripod contradiction, the two-foot conclusion and the noncrossing bound. In the intersector argument orient all ears from the first sector to the second and retain a constant-gain class before taking an ordered subsequence. Its rectangles use one forward and one reversed ear, with identity-gain rim portions, so every one of their weights is in the balanced spectrum. Repeated feet on the second sector cause no gain error. The position identity and packing estimates give the stated bounds. For a port metric the group always lives on the logical links. Only the bounded *price* correction at a coincident foot is needed. The nonconstant weighted turn from an embedded Wheatstone remains valid when the gains of the four paths vary.

A signed 3-connected bounded-degree simple graph of sufficiently large order has a balanced cycle of unbounded order. Choose two distant sites and three internally vertex-disjoint paths joining them by Menger. Two paths have the same sign and together form a simple balanced cycle of at least twice the distance. For a group of size g one can use g+1 internally disjoint paths under that stronger connectivity hypothesis. In the signed case 2-connectivity alone would permit wrapping a ring of small two-terminal pieces with all large cycles unbalanced. The estimate is on the largest balanced cycle actually present.

### Physical consequence for regions with step-two menus

Take disjoint actual connected regions, distinct external ports and unit-cost logical links, with a simple 2-connected quotient. For each pair inside a region use the following hypotheses.

* Its minimum distance d and maximum simple path length b are finite with b<=P.
* In a bipartite region the attainable lengths include two differing by two. The distances then use the bipartition parity throughout.
* In a nonbipartite region **each of the two parities** has at least one pair of attainable lengths differing by two. The min and max for the whole turn are used below, regardless of their parities.

These hold, for example, on the corresponding regions of the bounded-degree [full-degree port cover](full_degree_port_cover.md) at t>=1. They do not supply the degree, price and topology hypotheses on the leftover quotient. Assign the bipartition color to each external port of each bipartite region and assign arbitrary bits at other ports. Sign each logical link by one plus the sum of its two port bits modulo two. For a balanced circuit visiting only bipartite regions the physically shortest circuit has even length. A circuit touching a nonbipartite region has access to either parity, even if its shortest choices have odd total.

For a sufficiently long simple balanced circuit C, all **even** lengths in

    [ A(C)+O_P(1), B(C)-O_P(1) ]

are attained by actual simple cycles. Here A and B are the sums of actual minima and maxima plus all unit links. The endpoint losses can be taken to be uniform. To see this, reserve P+2 visited turns and at each choose any two paths of the same parity differing by exactly two. If there are nonbipartite visits, include one in the reserve and choose the parity of its initial pair to make the total even with minima on all unreserved turns. Other reserved choices are arbitrary at first. If all turns are bipartite the balanced condition does this automatically. The reserved intervals together contain a full even run of width at least 2P+4 at a start within O(P^2) of A. Now consider the increments b-d at the unreserved turns. Group odd increments into pairs, dropping at most one, and keep every even increment separately. Each group increment is even and at most 2P, so by successive optional addition there are no holes in the resulting even run. Its upper end is within O(P^2) of B. Each grouped addition uses different regions; all physical cycles remain simple.

It follows by the same first-power argument as in [the deficit theorem](turn_metric_deficit.md) that among all balanced circuits the maximum of max(0,2A-B) is at least

    c_P L_even^(1/12)/log(2+L_even)-1

for a dyadic-free physical host with a simple minimum-degree-three 2-connected quotient. L_even is the largest minimum cost A of a balanced logical cycle. One may allow a bounded number of bivalents with constants also depending on that bound. An empty balanced spectrum is excluded from this formulation. In a growing simple cubic 3-connected quotient L_even tends to infinity. If a prescribed physical edge lies in one region, remove the associated logical site; if it is a unit link, remove that logical edge. A 3-connected quotient stays 2-connected and at bounded degree only boundedly many new bivalents arise. An unbounded balanced circumference in the residual graph is still needed for the unbounded-deficit conclusion; in the unsigned all-turn gcd-one case ordinary circumference suffices there.

Written result, no Lean replay. The obstruction is now a positive physical cost deficit along some actual balanced circuit, even when bipartite regions prevent switching parity locally. Forcing reductions or sufficiently large savings at those deficient turns remains open.
