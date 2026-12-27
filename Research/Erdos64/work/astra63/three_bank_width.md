# A width test for assemblies of three-port pieces

This is a finite consequence of the [whole-turn margin](three_bank_margin.md). A long simple cycle on the sites need not itself work, even with no triangle pieces. We instead delete a matching, control the remaining highly connected parts and then bound the distance across every deleted link. We obtain a width bound with no order-minimum assumption.

## Statement

Start with a finite simple 2-connected logical graph Q, of degrees two and three. Replace each site by a separate physical piece K with three distinct bivalent ports and every other degree three. Adding one apex to those ports must give a simple 3-connected graph. Each incident logical edge uses a different port, and the physical join is a single edge. At a logical bivalent one port remains unused. The assembly may be a subgraph of a larger host.

On a turn through K between two incident edges, write
\[
  a=d+1,\qquad V=B+1,\qquad \gamma=V-2a,
\]
using the actual shortest and longest simple port paths and one outgoing seam. Let P be an integer at least the largest piece order, \(L=200P\), and \(R=3\cdot 2^L\).

**Theorem.** Suppose Q is cubic and at most one piece is a triangle. Either the physical assembly contains a simple dyadic cycle or Q has a tree decomposition with bags of size at most \(R^2\). The physical assembly then has bags of size at most \(P R^2\). This includes arbitrarily many neighboring seven-site pieces with any placement of their deficient turns.

More generally allow bivalent logical sites and use the following test. Give every turn a score +1 except for at most one marked pair at each trivalent site, which has score −1. At a site carrying a marked pair require the physical piece to be nonbipartite. Require that on every simple logical cycle the sum of its actual \(\gamma\)'s is at least the sum of its scores minus two. Then the same conclusion holds.

A local sufficient test uses numbers \(x(v,e)\) on the ends of the logical links, summing to zero across each link, and \(\epsilon_v\ge0\) of total at most two. Require
\[
  \operatorname{score}_v(i,j)\le\gamma_v(i,j)+x(v,i)+x(v,j)+\epsilon_v
\]
at each possible turn. The link terms cancel on a cycle. In the cubic version use all zero transfers and mark the unique exceptional turn of each seven-site piece of mask 439472. It is nonbipartite. One triangle can take \(\epsilon=2\). For a further triangle one can transfer two units to its end of a seam from a neighbor with \(\gamma\ge3\) on both turns using that seam. Mark the pair avoiding the paid seam at the triangle. Different donors suffice for different triangles, including adjacent triangles. The same direct test accommodates unused ports when the remaining turn is favorable.

### Consequence for a qualifying core

In particular, for the above assembly, let a nonempty induced subgraph J of order n satisfy
\[
 \beta(V(J))\le f(n),\qquad
 \beta(S)>f(|S|)\quad(\varnothing\ne S\subsetneq V(J)),
 \quad f(t)=\frac{t}{100\log_2(2t)},\qquad
 \beta(S)=3|S|-2|E(J[S])|.
\]
Then under dyadic avoidance,
\[
           n\le\frac{600 P R^2}{\log_2(4/3)}\log_2^2(2n).                 \tag{1}
\]
This holds for an actual induced core in a covered host, or if the assembly itself is the core under the stated bivalent-site condition. It makes no assertion that a general core has the assumed partition. The bound depends on P. It cannot exclude one small host by itself.

Indeed tree decompositions restrict to induced subgraphs. With bag size at most \(w=P R^2\), some bag separates J into groups each of size at most \(n/2\) after deleting the bag. Assign each vertex to a containing bag and take a weighted centroid of the bag tree. Each surviving vertex occurs only in one branch, and no edge joins distinct branches. When \(w<n/4\), collect groups until reaching \(n/4\) to obtain a partition A,Z with both sizes between \(n/4\) and \(3n/4\), putting the bag in Z. At most \(3w\) edges cross. Thus
\[
 f(|A|)+f(|Z|)<\beta(A)+\beta(Z)\le f(n)+6w .
\]
The excess over \(f(n)\) on the left is at least \(n\log_2(4/3)/(100\log_2^2(2n))\) by bounding the two denominators. If \(w\ge n/4\) the stated bound is immediate.

## When a cycle is long enough

Assume no physical dyadic. In particular each piece meets the short-cycle exclusions of the margin theorem. A simple cycle through k logical sites allows all independent selections of physical turn prices, since each piece is used once. Write A and U for the sums of the minimum and maximum whole prices. A cycle is parity eligible if it has a choice of even total.

**Claim.** Every parity-eligible logical cycle of nonnegative score has fewer than L sites.

If there are at least P turns with \(\gamma<1\), the classification in the margin theorem gives a full integer interval of width at least one at each. These intervals together give width at least P, so every further menu extends the interval by its full width using only the two endpoints. We obtain \([A,U]\). The score condition gives \(U\ge2A-2\). The first dyadic at least A is no greater than this, since \(A\ge6\).

Otherwise the exceptional turns number fewer than P, have maximum at most seven and each contributes −1 to \(U-2A\). The others have \(\gamma\ge V/41\). Hence
\[
                            U-2A\ge U/41-2P.
\]
Each turn has two prices differing by one or two by the [fixed-pair lemma](fixed_two_spare_step.md). A nonbipartite piece gives either parity on the requested pair by two disjoint approaches to an odd cycle. In a bipartite piece all ports are in the same part by counting degrees modulo three, so that all whole prices are odd. Consequently any even logical cycle or any cycle visiting a nonbipartite piece is eligible.

Suppose \(k\ge L\). If there is a nonbipartite piece, hold one out to correct parity. Reserve the P smallest maximum prices among the remaining sites. At each reserved turn choose a pair differing by one or two. Take all other minima, adjusting the held site so the lower total is even. Without a held site this parity holds by eligibility. If a unit change occurs, the reserved choices give a consecutive interval of width at least P. Otherwise they give an even run of width \(2P\). Extend by the optional increments to the maxima on all other sites except the held one. In the even case pair the odd increments and discard at most one. In both cases there are no gaps in the required parity. All even totals in \([A+u,U-v]\) occur, where
\[
                  u+v\le PU/(k-1)+2P.
\]
This charges the maximum prices at the reserved sites and at most two other sites. Since \(U\ge3k\),
\[
                  2P/(k-1)+6P/U\le 2/199+2/200<1/41.
\]
Thus the upper endpoint is at least twice the lower. This proves the claim by physical closure. The construction uses the same elementary reserve principle as in [bounded four-port assemblies](bounded_four_assembly.md).

## A matching deletion

The rest of the argument is about unweighted logical cycles with the specified scores. Call an incidence risky when its edge belongs to the marked pair at its site. In the current logical graph remove an edge whenever both endpoints are still trivalent, both incidences are risky and the deletion leaves a connected bridgeless graph. Continue until impossible, obtaining F.

The removed edges form a matching. At every bivalent of F the remaining turn scores +1. F is 2-connected because it is connected, bridgeless and subcubic. Every edge of F with two risky incidences at still trivalent endpoints belongs to an edge cut of size two in F. Otherwise its deletion preserves bridgelessness and connectedness. In particular, along any route two consecutive negative turns require a link of such a cut.

### A positive passage through every side of a two-edge cut

Suppose Y is a nonempty proper set in F of edge boundary two. Both sides are connected by bridgelessness. We count the score at each visited site, including the first and last, using the two actual cut edges as incoming and outgoing. There is a simple passage through Y of score **at least one**.

Induct on the size of Y. A singleton is bivalent and works. A bridge inside Y must separate the two attachments. Split at that bridge to get two smaller two-edge sides and concatenate their positive passages. Otherwise Y is bridgeless and 2-connected, and its two attachment sites x,y are distinct and trivalent in F. The graph on Y has the two attachment sites bivalent.

Take all maximal nonempty two-edge sides within Y avoiding x and y, counting the two-edge boundary inside Y. They are disjoint by submodularity and are nonadjacent, since joining two adjacent ones would give boundary at most two and still avoid the roots. Each has two different neighbors in its complement in Y by 2-connectivity, since both roots lie outside. Replace each side with its two incident edges by a single virtual edge. These are proper smaller two-edge sides in F and both endpoints of every virtual edge retain the actual incidence it represents. A virtual edge carries a fixed passage of score at least one by induction.

Add a marked edge xy standing for a route in the exterior of Y. This gives a cubic loopless multigraph T. All bivalents other than x and y had to disappear as singletons or in a larger replaced side. A cut after compression lifts without increase by putting each removed part with one of its neighbors. Thus before adding xy the compressed graph is bridgeless. There is no two-edge cut with x,y together, since the side missing x,y would lift to a larger side not accounted for in the choice of maximal ones. More explicitly, any remaining site away from x,y on that side would have belonged to some maximal such side and would not still be present. Consequently T is 3-edge-connected.

Each ordinary direct edge of T other than xy is safe from two consecutive negative turns. Otherwise it was in a two-edge cut of F. The physical F paths representing T edges, including the exterior xy, are internally disjoint off T. The induced partition of the T vertices from that cut, separating the ends of the direct edge, would have at most two crossing edges, impossible.

If T has more than two sites it is simple and 3-vertex-connected. Indeed parallel edges would leave a cut of size at most two, and the usual cubic separator proof applies. At x and y prescribe one remaining direction apiece that gives score +1 together with the outside incidence. Connect their other ends in \(T-\{x,y\}\), possibly by a trivial path. On the resulting x,y route in T without the marker, record vertex scores and include a separate positive entry for each traversed virtual edge. It starts and ends with +1 and has no two consecutive negative entries. Its sum is at least one and expansion gives the required simple passage.

In the two-site case the two options besides the marker are parallel. At least one is virtual by simplicity of F. If a common favorable option at the two sites exists, take it. Otherwise on either option one endpoint is favorable and the other unfavorable. Take a virtual option for the extra positive entry. This finishes the induction.

## Every removed edge stays local

Let xy have been removed. In F, x and y are now bivalent. Compress maximal two-edge sides of F avoiding x and y exactly as above, using the proved positive passages. Add xy as marked edge. Again the resulting cubic multigraph T is 3-edge-connected. In \(T-xy\) all cuts of two edges separate x and y. A direct edge permitting two negative turns must lie on one of those cuts, by projecting a cut of F on the internally disjoint representations of \(T-xy\).

Order these cuts, including those at x and y, by inclusion on the x-side. They are nested. Otherwise the two differences of crossing x-sides have combined boundary at most four, and each would give a two-edge side avoiding x and y. Between consecutive cuts the layer has two entering and two exiting links. An edge skipping the layer would put it behind at most two edges. The layer is connected and the entering tips are different, as are the exiting tips, by 3-edge-connectivity of T. This includes the terminal layers next to the singletons x and y. For a two-site T there are no intermediate layers.

Cross every intermediate layer once. From a prescribed entering link choose a continuation at its tip u of score +1. Either this leaves immediately on an exiting link or it enters the layer. In the latter case the component of the layer minus u reached by this edge can reach an exiting link. Otherwise it has at most the other entering edge and two edges to u. To avoid a cut of size two it must use all three. But then u has no exiting edge and no neighbor elsewhere in the layer, leaving no place for the two exits, a contradiction. Thus we may continue simply to an exit without revisiting u.

All direct edges within this layer are safe, since the cuts just listed are all the two-edge cuts and each direct edge inside a layer stays on one side of every such cut. Count a positive entry for each virtual edge on the chosen route. The sequence in the layer begins at +1 and has no two consecutive negative entries, so its total is nonnegative. Virtual joining links supply further nonnegative contributions.

At x choose the first retained direction to give +1 with xy. At y even a score of −1 is affordable. This constructs a simple cycle through xy after expanding the private paths and restoring just this one removed edge. It has nonnegative score. It is parity eligible since x has a marked pair and hence is nonbipartite physically. By the earlier claim its length is less than L. In particular
\[
                           d_F(x,y)<L .                         \tag{2}
\]

## Width of what remains

We describe the decomposition to make explicit which physical paths are used for compressed edges. A graph all of whose sites in F are bivalent is a single cycle, with bags of size three. Otherwise suppress all bivalent chains in F. This produces a loopless bridgeless cubic multigraph. A loop would leave only one edge out of its base and the suppressed cycle. Split along any two-edge cut, capping each side by an edge joining its two attachment sites. Each side contains at least two sites, and the attachment sites on each side are distinct. Otherwise moving the repeated attachment across gives a bridge. The two resulting graphs are cubic and bridgeless, since each cap replaces a connected complementary side. Continue until every remaining torso is cubic and 3-edge-connected.

At each stage, the torso edges are either actual F edges or are represented by disjoint two-edge sides of F with their two incident edges. This holds initially for suppressed chains. At a split the discarded set of torso vertices, together with the old virtual interiors meeting that set, is connected. It has just the two outward contacts at the retained sites, including the possibility that a split edge was itself virtual. Other virtual edges on the retained side are unchanged. This proves the assertion by induction.

In a final torso, no direct edge permits negative turns at both ends, by the same cut projection as above. Give each virtual edge a positive passage in its private side. Every simple torso cycle thus expands to a simple cycle in F of nonnegative score. Here a two-edge cycle on distinct parallel links is allowed in a torso and expands to a genuine simple cycle of F. Its length in logical sites is at least the torso length. Sign each torso edge by the parity of its length in F. If the sign sum is zero, the F cycle is even and parity eligible. Each such balanced cycle has length less than L. In a simple final torso take two vertices and three internally disjoint paths joining them. Two paths have equal sign sum. Together they form a balanced cycle of length at least twice the distance of the two sites. Thus the diameter is less than L. The cubic ball bound gives at most \(R=3\cdot2^L\) sites, also sufficient for triple-edge torsos.

Use one bag per final torso. Reversing a split, connect bags containing the two respective cap edges by a new intermediate bag containing all four cut endpoints. Reversing suppression, restore a chain using bags of size at most three along it, carrying one endpoint throughout and attaching to a bag containing the original two ends. The connectedness of each vertex's bags and coverage of every edge follow at each operation. This gives F bags of size at most R.

Now enlarge every bag by the F-balls of radius L around its sites, of size at most R each. Equation (2) gives coverage of every restored edge. The bags now containing a particular vertex v form the union of the old bag sets for the sites in its ball. That union is connected because the ball is connected and consecutive sites have intersecting bag sets. This proves the stated bound for Q. Replacing each logical site in each bag by its physical piece gives the physical bound and hence (1).

## Finite descent and limitations

There are also two exact small reductions at a cubic one-defect minimum containing these pieces as genuine three-edge shores. For the seven-site graph with all port distances two, use a hexagon with a chord joining positions 0 and 2, and attach at positions 1,3,5. The remaining bivalent is the only loss. For the fifteen-site graph join two copies of mask 439472 by one edge between their ports opposite the distance-three pairs. Take the two distance-three ports of the first copy and one such port of the second. Put the same-side pair on an old pair at distance three, leaving the old distance-five pair across the bridge. Every new cross price is at least five and at most thirteen, and every same-side price lies in the old range. Each replacement is smaller, dyadic-free internally, and every crossing cycle uses just two of its three attachments. This gives a physical lift at the **same** price. Neither the triangle nor the distance-three seven-site turn is removed by this argument.

An individual quotient circuit need not lift to a dyadic. On a prism with two 9-cycles put a copy of mask 439472 at each site, using the distance-three pair around each ring. A ring has all physical prices from 36 through 63 and no dyadic. The same example works at each ring length \(2^j+1\) with \(j\ge3\), since \(4(2^j+1)>2^{j+2}\) and \(7(2^j+1)<2^{j+3}\). A different square of the prism uses a seam between the rings at each of its four sites and lifts to 16. Thus a single prescribed quotient circuit is not enough.

The width argument on its own allows a long tree of bounded torsos. The [separate loss proof](three_bank_loss.md) controls this tree under nonbipartiteness of all pieces, with charges for the triangles and the open boundary. The existence of a compatible spanning partition or of the incidence transfers is not automatic for a least graph. This is a written deduction with the finite inputs in the margin theorem and no new Lean verification.

Run `python -B check_three_bank_width.py` with assertions enabled. The [receipt](check_three_bank_width.txt) checks all preferred-incidence assignments on four small cubic graphs, including a graph with a two-edge cut, enumerating simple paths for the positive side assertion and the restored-edge cycles. It checks the two same-price reductions and the actual prism lift edge by edge. The large-order deductions use the graph proof above.
