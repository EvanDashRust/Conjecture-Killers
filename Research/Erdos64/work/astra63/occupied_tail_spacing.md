# Repeated occupied terminals with separated origins

30 December 2026 UTC. This uses the [maximum mixed-score rim](mixed_score_ladders.md), [ordered-link bound](sharp_even_word.md) and [gap between true and clipped prices](off_rim_price_tail.md#2-ladder-version-for-private-changes). It gives a restriction on the distribution of contacts at labels on the rim. A bound on the number of labels alone does not count their arms.

## 1. Upper tails before dyadic grouping

Let C be the rim, \(m=\Theta(M)\), T its score cutoff, and Y any subset of its vertices. Use proper C-ears called arms. Origins are different sites outside Y and each arm ends at one prescribed site of Y. The supports are disjoint except for repeated Y sites. Give each arm a designated logical route and score equal to the score of this route. Require also two actual prices differing by one or two at the same tips and bounded by a fixed multiple of the score. Their options can use different logical routes on the private support, all proper. For instance all arms can be logical paths with a nonbare slot each and all slot maxima at most T.

For \(D\ge2\) call a label spread if two of its arms have score at least D with origins at cyclic **score** distance at least \(100D^{1/100}\). Then
\[
                       \#\{\text{spread labels}\}
                                  \le C_1 M D^{-1/100}.          \tag{1}
\]
This is one count on the whole upper tail, not the sum of a count per dyadic price.

For each such label y choose one of its two arms as representative, keeping the other in reserve. The representatives form a matching. Use the route version of the mixed-score theorem at threshold D. Apart from the stated loss, the representatives form \(O(MD^{-1/100})\) ladders with mutually disjoint rail intervals, each gap at most \(D^{1/100}\) in score. Discard y within 100 ranks of the end of its ladder. Place its reserved arm from y toward its origin. It cannot end within forty ranks at the representative's opposite rail, since then its two origins would have score separation at most \(42D^{1/100}\). Nor can it end within forty ranks on the rail of y, since its own score is at least D and the shorter cyclic score span bounds every proper ear from above. These arguments apply for D sufficiently large; bounded D is trivial.

Thin the selected y to rank spacing 100 in each ladder at constant cost, counting both rails. Delete from those lists the representative rung at each selected y. Keep the original rail portions, trimming only at the outermost remaining rungs. Source margins and spacing after renumbering still exceed six and a same-ladder destination is farther than five ranks, since in any forty ranks at most one deleted rung occurs. All links miss the surviving rungs including their open interiors. The [ordered-link bound](sharp_even_word.md#an-ordered-ladder-application) now charges at most \(O(M/D+M D^{-1/100})\) selected y, proving (1). Each circuit used in this test has total score \(O(M)\), regardless of the true prices on the links.

## 2. A weighted version at one threshold

Allow all labels that have at least one arm of score at least D. Again choose one representative at every such y. After excluding \(O(MD^{-1/100})\) labels, the surviving ladder evidence has the following property. At each remaining y **every** relevant origin lies within forty ranks of its own representative origin, on that same rail. Indeed the same argument uses any single offender at each y. Keep the old representative list as geometric evidence, without deleting the paid labels a second time.

The score lengths of the resulting origin hulls have sum \(O(M)\). Each is covered by a neighborhood of its own representative of at most 82 gaps, each gap belongs to at most a bounded number of these neighborhoods, and the rail intervals are disjoint. This charges the **actual** gaps, not the worst-case price \(D^{1/100}\) at each label. The assertion is useful when a dispersion hypothesis allows deleting whole exceptional labels; it does not allow deletion of \(O(MD^{-1/100})\) labels with uncontrolled multiplicities.

## 3. Price caps

If the offered arms use slots of arbitrarily large true maximum, first set aside the labels at which any route contains a slot above T. By selecting just one such arm at each of these labels, the [return-core cut](clipped_routes.md#4-global-physical-consequences) charges \(O((1+M/T)^2)\) labels. For \(2\le D\le T\) this fits the loss in (1). The count does not use the two-arm shortcut through an occupied rim site.

For example, if among the arms of each y in a tail every pair has origins of score distance at least \(100D^{1/100}\), all but one highest-scoring arm at each label may be counted by dyadic scale using the bound (1) on the available labels in that scale. At price scale \([D,2D)\) the [direct label estimate](donor_forest.md#3-a-direct-access-bound-at-each-price-scale) charges only distinct bin-label pairs. One must additionally bound **contacts per pair** before applying that estimate to all arms. No such bound holds by merely treating a high label on C as if it were exterior.
