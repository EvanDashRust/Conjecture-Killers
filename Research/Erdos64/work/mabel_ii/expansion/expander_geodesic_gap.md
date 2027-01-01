# Quadratic light diameter from a missing signed scale

1 January 2027 UTC. This finite result uses **no** dyadic assumption or limiting price estimate. It gives a geometric alternative to the incidence-rank step of [the gap argument](gap_support.md). The input is a minimum-total-price theta between the ends of a geodesic. Neither the shortest branch nor the geodesic is presumed to be part of the other.

## 1. Result

Let T be simple and 3-connected with positive integer edge costs. Suppose every two different vertices have three internally disjoint simple paths between them of total cost at most M, distinct even at an adjacent pair. Suppose \(1\le A<B\le M\), \(B>1000 A^2\), and **no positive signed sum of at most six simple-cycle prices, each of cost at most \(2M\), lies in \([A,B]\)**. Terms may repeat. Call the edges of cost below \(A/2\) light.

Then every distance less than \(B/2\) is at most \(100 A^2\). Each light component has weighted diameter at most \(100 A^2\), weighted circumference below A and every simple path in it has at most \(100 A^3\) edges.

In a trial skeleton of [the physical proof](expander_finite.md#2-geometry-and-the-integer) with minimum prices one may use \(M=O(t\ln(2u))\). Indeed use rank three between the neighbors of nonadjacent poles with those poles removed and [short rank](../short_rank.md#1-the-rank-bound) at two losses. At adjacent poles suppress their whole link and take two such paths with that reduced expansion, then add the shortest link price. Every cycle here lifts to one actual simple cycle with at least three anchors. At a physical price cutoff covering \(2M\), six cycle prices require at most eighteen signed ordinary arc differences by [the arc identity](stable_palette.md#2-costs-for-actual-physical-cycles).

## 2. Two optimizations

Take a shortest x,y path P of price \(d<B/2\). Independently take a minimum-total-price theta between x,y with rails 1,2,3 oriented from x to y. Each doubled rail price is the sum of the two cycles using it minus the third cycle. Use coordinates on each rail measured by price from x.

List the visits of P to the theta. An interior visit belongs to a unique rail. A transition joins consecutive internal visits on **different** rails. Adding one such transition to the theta gives a subdivision of \(K_4\). Its open part misses the entire theta. Each of the six pieces has doubled price equal to the sum of the two triangles using it minus the four-cycle on their other edges. Each of these cycle prices is at most \(M+d\). Thus twice the price of every transition, and twice each of its contact coordinates, are signed sums of at most three eligible prices. Every transition costs less than \(A/2\), since its cost is below \(B/2\).

When consecutive visits are on the same rail, their section of P costs exactly its coordinate displacement. It is shortest, and if it were cheaper than the rail interval, substitute it there to decrease the theta cost. Its interior misses all rails, so disjointness is preserved. This includes the first and last sections by using the rail of the neighboring internal visit. If there are no interior visits then P itself is or can replace one theta branch at its cost, and \(2d\) is already available.

In any run of consecutive visits to one rail, their coordinates are monotone. The sum of their absolute displacements is their length on P by the preceding argument. It cannot exceed the net absolute displacement since P is shortest. Assign the initial and final portions from x and to y to their neighboring runs. Each whole run costs less than \(A/2\). Indeed its doubled cost is the difference, up to sign, of the doubled endpoint coordinates, each obtainable in three terms by the transition test or whole-rail identity, with zero allowed at x. This price is less than B and hence below A.

## 3. Clustering the transitions

On any one rail, two transition-end coordinates differ by less than \(A/2\) or more than \(B/2\), by the same six-term test. The former relation is transitive since \(B>2A\). Its classes have span below \(A/2\) and are called clusters here. The visits in each cluster lie on P in an interval of price below \(A/2\), again by shortestness.

Fix distinct rails i,j. Let m count the clusters of i reached by a transition to j. Select one such transition per cluster. Keep at least half with distinct endpoints on j too, since a P visit has at most two incident transitions. Order them by increasing i-coordinate. Their j-coordinates increase strictly. Indeed if two were inverted, change rails at the two transitions, entering each from its earlier contact and finishing on the opposite rail. The two resulting simple x,y paths are disjoint internally and miss the untouched third rail internally. This removes both coordinate gaps and adds just the two transitions, of total cost below A. The i gap alone exceeds \(B/2>A\). This contradicts optimality of the theta.

## 4. Four prices from any number of triples

Take disjoint successive triples of these ordered transitions. Write \(x_a,y_a\) for the coordinates of row a on rails i,j and \(p_a\) for its price. For \(a<b\) of one triple, switch from i to j at a, follow j to b and switch back. The change on rail i is
\[
                  G_{ab}=p_a+p_b+(y_b-y_a)-(x_b-x_a).
\]
Detours at different triples can be used simultaneously by the two strict orders. Their transition interiors miss all rails and one another. Close the changed i path against the untouched third rail. This genuine cycle costs at most \(M+d\).

On any sublist of triples compare four cycles. Take the first two rows of each selected triple in the first test, the last two rows in the second, the first and last rows in the third, and no detours in the fourth. Adding the first two prices and subtracting the last two gives
\[
                        2\sum_{\rm selected} p_{\rm middle}
\]
by cancellation of both coordinate differences. Each doubled summand is a positive integer below A. If the total reached A, the first prefix reaching A would cost less than \(2A\le B\), impossible. Hence there are fewer than A triples, giving \(m\le2(3A+2)\le10A\). This uses just four genuine cycle prices for any sublist. There is no charge per row in the number of signed terms.

Over the six ordered rail pairs there are at most \(60A\) clusters. Take on P the closed intervals between the first and last visits of each cluster. They have summed price at most \(60A\cdot A/2\). Every complementary interval including the two end intervals contains no transition end internally, so it lies within one transition or run and costs at most \(A/2\). There are at most \(60A+1\) such intervals. This proves \(d\le100 A^2\).

## 5. Light components and one long path or cycle

Every edge of price at most \(B/2\) has price below \(A/2\). If absent in a minimum theta at its ends, replace one branch by this edge and use the two remaining branches. All three cycle costs are at most \(M+B/2\), so the doubled price is tested. Along any light path the ambient distance from its starting site changes by less than \(A/2\) per step. A first value above \(100 A^2\) would be below \(B/2\), just excluded. Distances within that bound are realized on light edges alone, proving the diameter bound in the light graph.

A light cycle of cost at least A would have cost above B. Apply [the shortening lemma](expander_series.md#2-a-middle-length) inside its component at scale \(100A^2\). This gives a cycle priced in \([100A^2,1000A^2]\), impossible. Thus every light cycle costs less than A. Compare a simple light path with a shortest light path between its ends. The latter has at most \(100 A^2\) edges. Successive visits to the former skip at most A positions in its edge order, by a common edge or the cycle of the excursion. Summing proves the \(100 A^3\) bound.

Consequently, at \(A=t^x,\ B=t^y,\ 0<3x<y\), any simple T cycle of at least \(c k\) edges, \(k=u/t\), necessarily uses \(j\gtrsim k/A^3\) heavy edges when \(k\gg A^3\). Their summed price is \(\gg k\) with diverging ratio. The light parts have at most j runs in the **entire light connected components**. Keeping the heavy edges, reoptimize the runs separately by [the disjoint linkage estimate](expander_visit_cost.md#1-the-linkage-lemma). The total light cost is \(O(j A^2)=o(jB)\). Forbid the other heavy endpoints within a component except for required ends. Light components are vertex-disjoint, and all these charges together cost at most \(2j\) forbidden sites. One can first avoid \(o(k)\) exceptional vertices by fresh pruning and lift a long cycle as in [the coarse path test](gap_support.md#4-a-coarse-path-with-many-heavy-steps), here taking the *whole* long cycle with no prior color contraction. Only the reoptimized light runs may later meet the previously excluded sites.

All statements through the light-path estimate are finite combinatorial assertions. Applying the last conclusion to [the signed-distance contradiction](signed_shift_gap.md) still requires its separate price estimates in their actual order range.
