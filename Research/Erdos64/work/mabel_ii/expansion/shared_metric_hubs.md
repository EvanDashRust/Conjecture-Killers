# Large terminal gaps force many distinct high-degree vertices on every upper path

2 January 2027 UTC. This sharpens [the two-threshold construction](metric_sparse_power.md) when a test does not have many large stars. The stars are on the actual tested path. They have private approaches from short subintervals of it. A long step on a pair of rails now provides ordinary departures at **both** ends of that step, allowing one additional checkpoint in place of repeated trimming.

## 1. Finite statement

Use [the metric theorem](metric_price_power.md#1-statement) with bisection bound \(T\ge1\). Take an m-edge terminal path P in its ordinary or prescribed return test. Suppose \(1\le g\le m\) and **no** shorter path in the test drops fewer than g of its undirected edges. In the ordinary case also require \(m-s\ge g\), with s the distance between the specified ends. For instance one may use \(g=m-a\) for any two consecutive attainable prices \(a<m\), testing **any** path at the upper price. Use
\[
     k=1+\lceil m/g\rceil,\qquad r=\lceil100(T+1)\rceil,\qquad
     b=10^4r,\qquad R=10^9r,\qquad q=10^5r,\qquad Q=q+10 .
\]
For any positive integer D put
\[
                    G=10^4 D r R,\qquad W=QG .
\]
In particular \(G=O(DT^2)\), \(W=O(DT^3)\). All implied constants here are absolute.

Test the following stars on P. The center h is a P vertex, and D different donors are P positions whose closed interval has length at most G. They are pairwise separated by more than \(2r\) P edges. From each donor there is a link of cost at most r to h with span at least g, otherwise off P and using only allowed edges. The links are private off h. In a family require the following simultaneous privacy.

* All the center singletons and all the donor intervals are pairwise at P distance greater than W, including the two sets for the same star.
* The open link interiors of different stars are disjoint.

Let f be the greatest size of a family of these stars. Then for every fixed \(0<\delta\le1/2\),
\[
                  \boxed{g\ll_\delta W\big(k^{3/2+\delta}+f\big).}       \tag{1}
\]
The constants in the thresholds are deliberately loose. The degree of each center in the actual working graph is at least D. Two donors of its star give a genuine simple cycle through that center. Their two links are used only once, and the P interval between them misses the center. The other stars do not use the sites of this cycle. No result here permits passing through a center several times in a single simple path.

## 2. Mark whole old stars

Suppose to the contrary that along a sequence \(W(J+f)=o(g)\), where \(J=k^{3/2+\delta}\). In particular \(g\gg r\) with ratio tending to infinity and \(mT/g=o(g)\). These suffice for [the initial domain and coverage](metric_price_power.md#2-the-initial-domain) including the ordinary case: the projection argument there needs only \(T=o(g)\) and \(mT/g=o(g)\). We obtain its interval I of length at least g. Every site over \(50r\) inside I is within r of a tip of a link through r with both tips in I. Links of this coverage are strictly cheaper than their span, hence have span at least g.

Call the links through r short. Use the [second list, maximal selection and represented bins](metric_sparse_power.md#1-which-pairs-need-to-be-retained), just as in that argument. The second list uses the bound \(2r\), with both tips in I. The [ordered count](metric_channel_count.md) gives \(O_\delta(J)\) represented bin pairs. This combinatorial count does not need the scale condition of the later sparse bound. All bins have diameter at most \(g/50\).

Choose an inclusion-maximal family of stars with **all their tips in I**. Its size is at most f. Take the closed W-neighborhood in I of each of its center singletons and donor intervals. Their union Z has total length \(O(fW)\) and consists of \(O(f)\) intervals. Include their endpoints among the initial centers of the second-list construction. Use as the distinguished set
\[
           Z\ \cup\ \{\text{sites of I within }1000r
                                    \text{ of any center}\}.
\]
Here centers in the second set are the \(O_\delta(J+f)\) points of the ordinary [bin-pair construction](metric_price_power.md#3-centers-and-ordered-lists) with the additional endpoints. Use all second-list links of represented pairs for that construction. As there, a source outside the distinguished set can send such links avoiding that set at their two tips to at most one destination bin. For an unrepresented pair, maximality of the second-list selection gives a path to the distinguished set of cost at most \(4r\), otherwise off P, from any such source. These two conclusions use only the original centers, and remain valid after increasing the distinguished set.

Call an ordinary departure here a P ear through \(4r\) to the distinguished set. As in the sparse construction use only short links between represented bin pairs, with **both tips outside** the distinguished set, as paired records. At a site outside the set admitting a short link but no ordinary departure, all such links are paired. Furthermore their open parts miss every link of every old star. A meeting would allow the source to reach that star's center in I at cost at most \(2r\) otherwise off P, by following the link to the meeting, continuing toward the center and erasing loops. This would be an ordinary departure.

Use the same rectangle lists as in [the ordered-pair construction](metric_price_power.md#3-centers-and-ordered-lists). For the short records the paired coordinates have error at most \(2r\), measured in their respective orientations, with both recorded coordinates nondecreasing. Split at the additional centers too. The number of rectangles is \(O_\delta(J+f)\), since any center still serves at most one split. Their projection interiors remain disjoint. None can cross Z because both ends of each component of Z are centers and the tips used lie outside their neighborhoods.

## 3. Long steps yield two ordinary choices

Start from the first pair of each rectangle and repeatedly choose the first subsequent pair advancing both recorded coordinates by at least R. Use the full steps between these anchors and the final tail, as in [the projection test](metric_price_power.md#4-projection-forces-a-stellar-exit-in-a-run). A record strictly between two step endpoints in **one** recorded coordinate has at least one recorded coordinate within R of the initial anchor, by monotonicity and earliest choice. The same holds along a final tail.

Call a projection of a full step long if its length exceeds G. In **each** such projection there is an ordinary departure at distance between \(9R\) and \(G/3\) inward from either end, as two separate choices. Here a distance is measured from the recorded anchor position.

Indeed take from one of the ends the subinterval of offsets \([10R,G/4]\). At grid points spaced \(5r\) apart choose short link starts by coverage within r. They are strictly more than \(2r\) apart and farther than r from either step endpoint. All starts are outside the distinguished set. To see the neighborhood clearance, the open projection contains no center, the chosen positions have distance at least \(9R\) from its two step ends, and the projection misses Z. Assume none of these starts gives an ordinary departure. Thus the short links are paired and miss the old star interiors.

Each selected source belongs to this same rectangle in the recorded coordinates. In fact its record differs by at most \(2r\) from the actual position, still strictly inside the projection. Another projection cannot overlap there even as a singleton. Its recorded advance from the **initial** step anchor exceeds R, in both tests including the test made at the far end. Thus its target on the other projection lies in an interval of at most \(R+4r+2\) actual sites by the preceding step rule. The number of grid starts is greater than
\[
                             D(R+4r+2)
\]
by the value of G. Some single site h receives at least D of the short links.

These D links are disjoint off h. An open meeting connects two of the donors at cost at most \(2r\) otherwise off P. Their P separation is greater than \(2r\) and at most \(G=o(g)\), so direct substitution would violate the hypothesis. The new tips all miss Z. Their donor interval misses the W-neighborhoods of the old center sites and donor intervals, since its length is below W and both of its ends miss those neighborhoods. Its distance from its own h is at least \(g-G>W\). The new open supports are private from the earlier ones by §2. We have found another star, contradicting maximality. This proves the claim from either end. It is essential that the step rule needs only a bound on the **number** of possible opposite sites, even when these sites are near the farther end as seen from the tested direction.

## 4. Checkpoints and end choices

For a rectangle with fewer than \(4Q\) full steps, peel every step and the tail. In every other rectangle, retain **all** its full steps as one central pair and peel just its tail. Thus the number of central pairs is \(O_\delta(J+f)\), and the total number of peeled projections is \(O_\delta(q(J+f))\). On a run of q steps whose projections all have length at most G we still have [the ordinary departure by projection](metric_sparse_power.md#2-the-smaller-steps), at a position between the second and penultimate anchors of that run. This use of the metric needs the anchor spacing and the robust crossing available in I. No estimate on the total number of steps enters it. A projection test that reaches a tip in Z already gives an ordinary departure.

Use the same [hub intervals for joining arrivals](metric_price_power.md#5-exposed-parts-and-the-number-of-offers) as in the sparse proof. Start with Z, the \(1200r\)-neighborhoods of the centers and projected endpoints of rectangles, central pairs and peeled steps or tails, and the initial \(R+10r\) positions of each peeled projection or its whole length if shorter. Thicken by b and merge by filling gaps shorter than \(10b\). Intersect with I. Their total length is
\[
                 O_\delta\big(fW+q(J+f)R\big)=o(g).             \tag{3}
\]

These intervals contain the distinguished set and include the two ends of I in different intervals. Every central projection still gives a whole segment between two hubs, trimmed at either end by at most \(b+1200r\). Indeed no other projection endpoint or center is strictly inside, Z is entirely outside, the adjacent peeled material can extend into the projection only by the stated thickening and endpoint margins, and the original length is at least \(4QR\). On each noncentral segment keep the ordinary choices \(2b\) to \(3b\) inward from either end by [the peeled-step rule](metric_sparse_power.md#2-the-smaller-steps). Such choices can also land in the initial piece of an opposite peeled step. All these arrivals are in hubs.

For a central pair, at each corresponding end read **both** projections inward in their own directions, reversing the list at the far end. Number the anchor pairs from 0 here. Step j goes from anchor \(j-1\) to j. The following are all the cases. No displacement at an end of an actual segment created by this procedure exceeds \(2QG\). Choices at the other end are independent of this list because only the first Q steps in the current reading are involved.

### First step short on both projections

If among the first Q steps one has a long projection, take the earliest such step \(j\ge2\). Use the ordinary departure on a long side X near the start of step j, supplied by §3. All preceding advances on either side are at most G. If there is no such step, apply the projection departure in a run of q steps beginning with step four. Use its indicated projection as X.

In either case take the first anchor after step one, meaning **anchor 1 at its finish**, for the opposite side Y. If its actual Y tip has an ordinary departure to the distinguished set through \(4r\), use it. Otherwise use its actual rung as the mixed choice to X in [the two-end rule](../../astra63/paired_strip_parity.md#one-ordinary-change-can-pay-for-its-opposite). Both rung tips have inward offset at least \(R-b-1202r\) from their hubs, and the ordinary X departure is farther in than its X tip by at least \(R-4r\). The lengths of the two end portions are bounded as stated even if the first long step is very long.

### First step long on at least one projection X

On X use the ordinary departure near the start of the first step by §3. If any of the first Q steps on Y is long, use the same rule on its earliest long step for the Y end. All preceding Y advances are at most G. Both ends now have ordinary offers.

Suppose instead the first Q Y steps all have length at most G. If any X step from 2 through Q is long, select an ordinary X departure near the start of the **earliest** such step. Otherwise use the projected departure in the run of q steps beginning with step four. If that departure is on Y, we have ordinary choices at both original ends and are finished with this end. In the remaining cases we have an ordinary departure on X after anchor 1 and within \(QG+2r\) of it, with at least \(R-4r\) clearance. In measuring this distance the very long first projection on X is excluded.

Now put **one additional singleton hub** at the actual X tip of anchor 1. This splits the X segment into two. Use the following ordinary offers.

* The X end at the old hub uses its original near departure. On the other side of that new segment, going back from the singleton, use the departure near the finish of the same first X step from §3. These are disjoint end portions, since both offsets are at most \(G/3+2r\) in a step longer than G.
* From the singleton into the remaining part of X use the selected departure after anchor 1.
* From the old Y end use the **anchor 1 rung** to the singleton as an ordinary link. Its Y tip is within \(G+2r\) and at least \(R-b-1202r\) inward.

All new segments have untouched middle portions. The extra hub is far from every older one. No second departure at Y or additional copy of the singleton is assumed. The use of the singleton is what prevents charging the whole length of a long X step. The term in (3) for the total length of hubs is unchanged.

## 5. Simultaneous realization

Only the first case of §4 can use a mixed rung. Its Y tip admits no ordinary departure through \(4r\) to the distinguished set. All proposed mixed tips are more than \(10r\) apart, by their first full advances from the boundaries, the untouched middle steps and the disjoint projection interiors. Thus [the doubled-threshold conflict test](metric_sparse_power.md#3-no-two-of-these-mixed-rungs-meet) applies unchanged. In an open meeting, the Y start of one can reach each tip of the other through \(2r\). Both resulting bin pairs would have to be represented since otherwise this start would have the excluded ordinary departure. Both targets miss the distinguished set and are in different bins, contrary to the unique destination bin of §2.

Include the new ordinary offers to singletons in the [conversion and forest construction](metric_price_power.md#6-conflicts-and-real-landings). Convert any mixed rung meeting an ordinary choice to an ordinary choice for Y through \(5r\), keeping the X offer. Since the prior mixed rungs were mutually private, these conversions miss all remaining mixed choices. The forest on off-P interiors, rooted at actual arrival sites, can reassign ordinary targets within cost \(5r\). Every ordinary departure is more than \(5r\) from its own hub, including either side of a singleton. Its span back to that hub would be \(o(g)\), by its offset and (3). A self-target would therefore shorten directly. A mixed alternative names the X hub, distinct from the Y hub by the actual rung span and the offsets.

Use [the endpoint parity and physical joins](metric_price_power.md#7-one-path-and-the-old-edges-actually-lost) on this final list of names. There is a nonidentity assignment giving one spanning path of names with its two original extreme names. Ordinary changes strictly save by their offset, allowing cost \(5r\). For any remaining mixed operation both rung offsets exceed \(5r\) and the X ordinary offset exceeds the X rung offset by more than \(6r\). Thus all three nonempty changes strictly save by the same two-end calculation. At a common forest landing use the first meeting to join the two incoming paths. In particular no singleton needs a repeated internal visit. Unsuppressed hubs use at most their original length on P.

Restore the P exterior of I. The resulting path is simple, permitted and strictly shorter. There are \(O_\delta(J+f)\) original central pairs and \(O_\delta(q(J+f))\) noncentral ends from the initial trimming. There is at most one new singleton per paired end. The omitted old edge count is at most (3) plus
\[
                O_\delta\big((J+f) QG+q(J+f)b\big)=o(g).
\]
This contradicts the assumption and proves (1).

## 6. Necessary hubs in a minimum

At polynomial m and subpower original damage in the 2-connected physical minimum, or in any such host on the [metric inputs](metric_damage.md#4-application-to-damage), take \(T=m^{o(1)}\). Use the working edges and returns of [the price theorem](metric_price_power.md#1-statement), including the short bypass hypothesis for a two-contact test. If
\[
              g\ge m^\theta,\qquad 3/5<\theta\le1,
\]
then at every fixed \(0<\sigma<(5\theta-3)/2\), choose \(D=\lceil m^\sigma\rceil\). Every P at the upper price has at least
\[
                     \boxed{g\,m^{-\sigma-o(1)}}
\]
different centers each supporting D of the private short links in §1, with the stated separation and simultaneous disjointness across stars. Indeed take \(\delta>0\) small so that \(\sigma+(1-\theta)(3/2+\delta)<\theta\), making \(WJ=o(g)\). For example if \(g\ge m^{3/5+\epsilon}\), one can force at least \(m^{3/5+\epsilon/2-o(1)}\) such stars of size \(\lceil m^{\epsilon/2}\rceil\). If the maximum working degree at sites of P is subpower, the gap is at most \(m^{3/5+o(1)}\). These are necessary conditions and leave the large-degree case open.

[Finite controls](shared_metric_hubs_check.py) and [receipt](shared_metric_hubs_check.txt) check the two ends of a long step, both readings of the list and the extra singleton construction.
