# Variable choices meeting a common site

## A crossing lemma for groups

Take the setting of [two paths](power_rails.md), with distinct X feet. Now each Y site used has its own connected off-rail support, disjoint from all other supports. Its X feet and this Y site have edges to it. All joins for this site may overlap within the support. Require

* a chosen join i of price \(p_i\) for each X foot, satisfying (1) of that note **only between different Y groups**,
* for each Y group a tree in its support with all the indicated feet (including the Y site) appended as pendant leaves, in which the distance between any two X feet is at most their X separation.

The tree need not realize the chosen joins. In particular the second property is automatic for a group from a component off a longest prescribed-end path split into two rails. Use any spanning tree and one attachment edge for each specified foot. When a rail range is restricted, prune to the relevant leaves. Use simple paths through a support only between the two required feet, with no other rail site internally.

Then the same lower bound \(M\ge10^{-18}m\) on actual lengths holds. As there, the first condition follows from dyadic exclusion for **arbitrarily different power offers**. No order or degree condition is required.

## Checks on the two orders

For any fixed tree leaf t and two different X feet i,j in its group other than t,
\[
              |d(t,i)-d(t,j)|\le d(i,j)-2\le |x_i-x_j|-2 .
\]
This uses the two last edges at the pendant feet. Thus lengths to a common Y site using tree joins are distinct in increasing x order. In particular a large single Y group suffices, as in the selection step.

Any list with strictly increasing x and weakly increasing y has at most \(4M\) records. Take one chosen join in each distinct Y group to see that the number of groups is at most M, since their single-join lengths are distinct. Within each group of r records except the last, use the tree routes from its first X site to any of the other X sites to replace that section of X. Their savings are nonnegative and strictly increasing with the other site. Together with the unchanged choice, this gives at least \(r-2\) excess choices. The respective X ranges are disjoint and in order, and all tree supports are separate. One can perform these replacements on X before using a tree join of the last group and finishing on Y. That group itself gives as many lengths as records. Addition in the integers proves the claim. This argument also bounds such a list by four times the size of **any** menu of paths between the initial ends of ranges containing the list, when both orders increase from these ends and all those choices are available.

Run the induction of [the two-path proof](power_rails.md) with the grouped statement. All inductions use the same X rail, possibly reversed, so the within-tree inequalities persist. Bounds on Y multiplicities and the selections are unchanged.

In the increasing order, there are at most M pivots. Dropping Y ties at pivots costs at most \(4M\) by the list bound. In a block the neutral exchanges again form a weakly increasing list, since an inversion compares different Y sites. Thus they cost at most \(4M\) more, leaving \((\eta m-M)/4-8M\ge\eta m/5\) nonzero choices. The track induction uses the pivot separately from a subsystem containing no join of its Y group. In \(F_3\) weak prefix maxima cost at most \(4|B|\) by the same list bound inside the system defining B. All strict comparisons to a previous maximum use distinct Y sites and have the four-choice signature unchanged. Thus \(|3B-B|\ge\eta m/5\), sufficient since \((\eta/10)^3\eta/5>10^{-18}\).

In the decreasing order all pivot triples use different groups. Inside a selected block keep the notation of [the two local path families](power_rails.md#the-order-decreasing-from-the-prescribed-y-end). For untied e the two lengths and difference \(p_f+r-2i\) stand. For a tie at the last Y site v use tree paths instead, denoting the pivot X site by u and the X site of e by w at position i. The first and second lengths are now
\[
                         d(u,w)+r-i,\qquad i+d(w,v).
\]
The first replaces the turn at v by a direct tree route, the second uses the arm to v. Their difference is strictly decreasing through tied choices by the two pendant bounds above. Thus \(|U-V|\ge |T_h|/2\). Include the tree join from u to v in V to obtain a second length if there is a tie. If there is no tie, the original comparison to f uses different Y sites. In either case \(|U-V|-1\ge |T_h|/4\). All connections between ordered blocks use separate supports. This only changes the last denominator 20 to 40, proving the claim.

## Full arms at a center

Here is a physical application which has no bound on prices or graph order per path edge. Take P a longest simple path for specified ends, K its full saving set, \(k=|K|\). Use a finite simple dyadic-free graph of order at most the [one-defect minimum](terminal_comparison.md). Take vertex-disjoint systems, each consisting of a center c outside P and at least three connected arms. Each arm meets P just in its own **distinct** foot. Different arms in a system share just c. Inside the arm every vertex other than c and its foot has degree at least three. An arm can be a single edge. Extra edges of the ambient graph are ignored.

**Claim.** The total number of feet is \(O(k-1)\). This uses the [three-edge estimate](full_third.md), with its computational dependencies, and the [unit change](unit_passage.md#two-terminal-consequence).

In an arm with a direct edge, keep just that edge. In any other arm trim a possible leaf at each end. If the new ends coincide the common site is either underfull in the original arm, or the remaining graph at that site violates the one-defect comparison after pruning a possible leaf. Indeed the only way to coincide without a direct edge is when both original ends were leaves on the same neighbor. The remaining graph is connected and retains every other internal degree. In the distinct case both ends after trimming have degree at least two. Every arm is strictly smaller than N since it omits other feet. Applying the two cited inputs and restoring at most two leads, the simple passage lengths on every nonbare arm have a unit difference and extrema satisfying \(b_i\ge2d_i+1\).

For one system form the graph on its f feet joining two whenever their arms through the center offer a power price. Its independence number is at most two. For any three feet, two bare arms suffice. Otherwise identify the three feet using just these arms. The resulting graph is simple since there is at most one direct edge, the merger and center have degree at least three, and all other degrees are retained. Its order is strictly below N. A forced dyadic uses the merger and opens between different feet by physical exclusion, necessarily through the center. This gives the asserted edge.

Retain at least \(f/4\) feet, always at least two, as follows. If some vertex has at least \(f/4\) nonneighbors other than itself, those nonneighbors form a clique. Use that clique if its size is at least two. For \(f\le 4\) one may simply use any edge. Otherwise, when every vertex has fewer than \(f/4\) nonneighbors, use the entire system. In each retained set every split into two nonempty parts admits a site in the smaller part adjacent to at least half the larger part. Thus a fixed positive fraction of the marks can be tested against **one common opposite foot** at every cut.

Use retained arms only. Systems with exactly two retained feet both bare are counted separately by (2) of [the order proof](volume_spectrum.md#two-ways-to-pay-for-marked-positions), with price two and positive saving by square exclusion. For the others, mark every retained foot. For each straddling system choose the common opposite foot and the indicated neighbors, grouping according to which rail is larger. The crossing lemma above applies within each of the two classes, with X the larger side per system and power joins at the chosen prices. The spanning trees exist after removing P since every retained arm can be restricted to the union of its foot-to-center paths. Even if an arm has other components after deleting the foot, one simple path in each arm suffices for the tree. Therefore the cut costs \(O(|Q|-1)\) marks in the [mark induction](volume_spectrum.md#an-induction-on-marked-positions), once positive savings are checked.

Write S for the extreme span in one retained system. If either extreme arm is nonbare then \(S\ge b_1+b_2\ge2(d_1+d_2)\), using \(b=2d-1\) for a bare arm. If both extremes are bare then at least one intermediate foot remains, so \(S\ge4\) by longestness applied to the two successive gaps. In both cases the extreme saving is at least \(S/2\). A nonbare retained arm supplies a unit difference on combining with any other arm. In an all-bare system with at least three feet, the three-leaf identity of [the star argument](volume_spectrum.md#two-ways-to-pay-for-marked-positions) makes the gcd at most two. Greedy disjoint spans now give normalized diameter at least the mark count divided by 16 in each subfamily. The mark induction proves the claim.

This physical statement depends on the internal degrees of the arms **separately**. Deleting a further contact, keeping only a spanning tree, or splitting an arbitrary connected exterior along an artificial center can violate that requirement. The grouped crossing estimate itself has no such degree hypothesis.
