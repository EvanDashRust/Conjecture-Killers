# A sparse cut removing every return with a nonbare step at a narrow opening

30 December 2026 UTC. Written argument using [clipping at a narrow opening](rigid_width_exit.md#2-a-bounded-number-of-real-splits), [two-rail projection](two_rail_tails.md), [the ordered link cut](mixed_rim_localization.md#2-a-cut-for-cost-ladders-without-bounded-degree), [gains in a ladder](batch_gains.md), [donor trimming](donor_trim.md) and [signed-to-ordinary amplification](logarithmic_amplification.md). In the difficult case the available change may be just one unit anywhere on a long return. No growth estimate for ordinary through prices after an apex deletion is assumed.

## 1. Statement

Let B be an ordinary body below the one-defect minimum N with true terminal maximum b tending to infinity and a rigid logical opening G. Its marker is unavailable. Fix \(0<\kappa<1/10\). Assume

* the longest **consecutive integer interval** of terminal prices has width \(w\le b^{1-\kappa}\), and
* there is a set Z of at most a fixed number of slots, such that on **any simple logical path** the sum of the true maxima \(p_e\) of its nonbare slots off Z is at most \(b^{1-\kappa}\).

These are both conclusions at [the width exit](rigid_width_exit.md#1-statement), decreasing the exponent there if necessary. Give each slot off Z score \(p_e\), including a bare unit, and each slot in Z score one. Choose a simple logical circuit C of maximum score. There is a fixed \(\tau>0\), depending only on \(\kappa\), such that

> Every matching of proper C-ears with a nonbare slot on each has size \(O(b^{1-\tau})\).

Matching includes all tips. Arbitrary logical lengths and true price ratios are allowed. Equivalently up to changing the exponent, after cutting \(O(b^{1-\tau})\) sites the return core of the surviving C sites is **entirely bare**. In this last statement the rim edges can be retained when not hit.

Prove this by contradiction with matchings of size \(b^{1-o(1)}\). Such a sequence exists if there is no fixed power saving. All constants and all fixed powers in what follows are independent of the sequence. The score of C is at most \(2b\), since a maximum-price lift is a cycle in the physical body, and two disjoint approaches from the true poles allow use of its longer arc. Every proper C-ear has score at most both rim spans. Discard ears touching the ends of Z or the two marker sites at bounded cost. Use
\[
     \beta=\kappa/100,\qquad \delta=\beta/100,\qquad
     \xi=\delta/1000,\qquad H=b^{1-\beta}.
\]
Integral bin sizes can be rounded down.

## 2. One terminal path and small sections

Take two disjoint logical approaches from the marker ends to different C sites, stopping at first hits. G is 2-connected. These may be made to miss all but two of the given ears. Indeed stop each at its first hit on C or on one of the ears. Extend inside that ear if needed. Different ears work independently. When both stops are in the same closed ear, extend to opposite ends in their order along the ear. This includes a stop already at a tip. All prefixes were disjoint, with no earlier visit to any ear or C.

Drop the hit ears and any further ears using an approach end. Either arc between the two approaches is now available as part of a simple terminal route, including any disjoint replacements on that arc using the retained ears. Omit the two unused approach ends from the arcs for binning so all bins are vertex-disjoint. Split both remaining arcs at edges of Z and into consecutive vertex bins of score diameter at most H. Greedily skip each edge that would overflow. There are \(O(1+b/H)\) bins since the skipped edge and previous bin together pay H. Keep each bin itself realized on C at true maxima.

Between two different bins there are only \(O(b^{1-\kappa/12})\) ears. For detail, put \(J=\lceil b^{\kappa/2}\rceil\). Use one class for prices at most J and then doubling classes of upper bound R starting with \(2J\). Price here means the full true maximum. For the first class put \(R=J\). At most \(O(1+b/R)\) whole class ears are used on any one simple logical path formed by disjoint substitutions into one bin via the other. For the first class this follows from the nonbare bill \(b^{1-\kappa}\). For later classes use that bill and the two bin lengths together with the \(O(b)\) bound on any simple logical path. The latter bound follows from [the ten-cycle cover](path_price_cut.md#other-paths) on restoring the marker, since an opened cycle through it has logical length at most b and a cycle avoiding it has length at most 2b. This bounds the bare part too.

Thus [the two-interval cut and projection](two_rail_tails.md#2-cut-at-every-scale-before-projecting) apply at R. Cut both bins at \(O(1+b/R)\) sites to leave at most one ear per pair of resulting pieces. Split further at price R, costing the same order. Each remaining connection has an actual unit change at cost at most R, with private tips and interiors. The [adjustable projection](adjustable_projection.md) gives \(O((1+b/R)R^{7/9}\log^{14/3}(2R))\) ears. Summing over the classes through \(4b\) proves the stated bound. There are only \(O(b^{2\beta})\) bin pairs.

After these losses, and going to the more numerous arc, \(b^{1-o(1)}\) ears have both tips in the **same** bin.

### A general obstruction to adding the local menus

We may use disjoint subintervals of these bins, or the bins themselves. On each such section I take any family \(K_I\) of end-to-end prices giving a simple terminal path for **every** combination, with the other parts fixed. Assume its diameter is \(O(H)\) and, whenever used, it contains a unit step. Then it is impossible to have
\[
                  \sum_I (|2K_I|-1)\ge b^{1-\beta/2}.             \tag{1}
\]
Here \(2K_I=K_I+K_I\) is only a numerical count.

Indeed restrict to one doubling range \(q\le |2K_I|-1<2q\) paying at least a logarithmic fraction. In batches of \(r=\lceil 3\log_2\log_2(8b)\rceil\) distinct sections build the actual sums A. Each has size at least \((q+1)^{1-2^{-r}}\), by iterating
\[
                        |X+K|^2\ge |X|\,|K+K|
\]
from [Plünnecke's inequality](logarithmic_amplification.md#the-integer-argument). Thus \(|A|-1\ge c q\) for a fixed \(c>0\). Each A has difference gcd one and diameter \(O(rH)\). Losing the last incomplete batch is negligible since \(q=O(H)\). The excess cardinalities of the batches sum to at least \(b^{1-\beta/2-o(1)}\), much larger than \(rH\). By [uneven interpolation](uneven_sumsets.md#an-uneven-sumset-test) these menus together give a full interval of width at least half their summed diameter, contradicting \(w\le b^{1-\kappa}\). Each section contributed just once. The same obstruction applies to the smaller sum of ordinary excess cardinalities.

If \(b^{1-o(1)}\) of the surviving ears have price below \(2b^\delta\), use these in their respective bins. Within a bin, at each ear choose one price differing from its span, possible by its unit change. [Short changes](short_path_changes.md#1-bounded-changes-at-distinct-positions) yields at least a fixed multiple of the number of ears divided by \(2b^\delta\) in excess cardinality. Permit all choices, thus including a unit step. To check the diameter, a passage using just these ears and the bin can use at most \(b^{1-\kappa}\) ears, since each uses a nonbare slot. Even at full price the passage costs at most \(H+2b^{1-\kappa+\delta}=O(H)\). These independent menus contradict (1).

## 3. Ordered lists in one price range

Take a doubling class of \(b^{1-o(1)}\) ears at designated prices in \([D,2D)\), \(b^\delta\le D\le H\). On the first pass the designated price is the maximum of each ear. Permit later passes with the following data.

* Each record has two fixed tips in one bin. It offers a proper ear realizing the designated price, with the maximum taken in all its slots. Another proper ear at those same tips provides a unit change at prices at most \(2D\). The two projections may agree or differ. They miss Z and its ends, and all their open parts avoid C.
* These supports are disjoint **between** records including their tips. They need not be disjoint from the original approaches.

For later passes choose approaches anew in §2, stopping on entire record supports. At two hits on one support, disjoint continuation to the two tips within it follows from vertex Menger. Every vertex of this union lies on a path between the tips, so a single deleted vertex cannot separate both surviving hits from both tips, allowing trivial continuations. Discard hit records. Drop the at most two bins containing new approach ends at cost \(O(H+1)\) records and keep one of the new arcs at constant loss. No change in prices or independence is needed on the surviving bins.

Within each bin subdivide greedily at score diameter \(D/128\), giving \(O(b/D)\) small bins altogether. No record uses just one small bin by maximality. Apply [the one-scale argument](mixed_score_ladders.md#2-the-one-scale-input) directly on the small bins. Their physical lengths at the chosen realization are their scores. The pairs with at most three records cost \(O(b D^{-2/9}\log^{14/3}(2D))\) by adjustable projection, using the supplied unit choices on one representative per pair. The other pairs are noncrossing, hence number \(O(b/D)\). On each pair the rungs are in reverse order around C. After discarding the first and last contacts on either side of each pair the two hulls of the list are disjoint from all the other hulls. This uses only designated scores at least D and the four-ear comparison in the cited argument. Use the whole hulls as rails, with no further subdivision. Lists with fewer than forty entries cost \(O(b/D)\).

### Charging large counts of local prices

For any selection of lists, price a section by either following its original rail or using one chosen record once instead of the intervening arc. Include all choices of the designated route's true slots and also its unit options. To aggregate counts from different lists split the small bins of each original bin in half recursively by number, down to singletons. Assign each small-bin pair to the first node separating it. There are \(O(\log b)\) depths and within a depth all the nodes have disjoint sections on C. We may take just the section from the first to last site in each node. Its menu \(K_I\) uses one record at a time among all its assigned lists, or no change. These menus are simultaneous across nodes, have diameters \(O(H)\) and have a unit step whenever used.

At each node any given integer in \(2K_I\) can receive a charge from only \(O(1)\) of its assigned lists if the charge uses two one-record passages from one list. Indeed charged values lie within \(5D\) of twice the original section length minus twice the separation of the two small bins, using their first positions. As the first bins increase, the second bins decrease weakly, including ties on either side. Thus all first positions on each side in this test are within \(O(D)\) of each other. Greedy subdivision gives \(O(1)\) consecutive first positions in that range, since any two neighboring first positions in one original bin differ by more than \(D/128\). This is the overlap check in [the high-multiplicity argument](batch_gains.md#3-high-multiplicity-pays-directly).

In particular, if a list has one designated route using fewer than \(D/2\) logical steps, it pays \(\Omega(D)\) values here. Its nonbare slots contribute at least \(D/2\) to its price. Their ordinary excess cardinalities add and are at least a positive constant times that contribution by [linear counting on slots](rigid_width_exit.md#2-a-bounded-number-of-real-splits). Even using only that record twice in the numerical sum suffices. Each list has at most D records by tip distinctness, so the total records of all such lists is at most \(O(b^{1-\beta/2}\log b)\) by (1). Discard them.

## 4. Finding the exterior contacts without cutting the rails into tiny pieces

Every surviving designated rung has at least \(D/2\) logical steps. Use the [rung isolation cut](mixed_rim_localization.md#2-a-cut-for-cost-ladders-without-bounded-degree) on the lists just obtained, still at **rail diameter \(D/128\)**. The result is \(O(b/D)\) sites S and \(O(b/D)\) discarded records. Include both marker ends and the ends of Z in S. We detail why the stated cost holds and why the larger rails are allowed.

* Two different rungs of one list cannot be joined internally off C. Using the connecting path and tails toward each of the two rails in turn would give a sum of two same-rail scores at least \(2D\), impossible. Only the designated paths are used for this claim.
* A single circuit uses at most \(2b/D\) whole designated rungs. [Spaced links](sharp_even_word.md#an-ordered-ladder-application) therefore bound the number of disjoint links from different rung positions to C outside their own lists by \(O(b/D)\), under the incidence rule of [the isolation proof](long_ear_windows.md#a-cut-of-actual-vertices). Each may touch its own and at most two other rungs, all in different lists. Thin sources to fixed spacing, delete the touched source rungs, and activate lists randomly to avoid the other touches as there.
* The same proof separates one internal mark per designated rung off C, then covers the incidence matching to C outside the two rails. It charges only the link bound and the number of lists. Thus the surviving designated interiors lie in **different** components E off \(C\cup S\), with all their surviving rim contacts on their two rails. The stated bounded extra cuts may be made after this operation. Discard records whose designated or unit witnesses meet S. This costs \(O(b/D)\), since supports are private.

Write \(T_E\) for the actual contacts on \(C-S\). The two contact hulls of each E are ordered consistently with its designated tips. To check this, any prescribed opposite pair has a proper passage of score at least \(D-2D/128\). Change one tip at a time by reaching the current path through E at a first interior hit. The discarded tail has score at most \(D/128\), since it gives a same-rail ear with the new entrance if the tip changed. Oppositely ordered contact pairs would thus improve C. Consequently the hulls on each side of one list have disjoint interiors, allowing common endpoints. At a single site at most three meet since the designated tips are distinct. Keep a constant fraction with pairwise disjoint closed hulls, using the bounded conflict degree.

Discard \(O(b/\sqrt D)\) further records so that **each individual contact hull** has score at most \(h=\lfloor\sqrt D/20\rfloor\). The total hull score is at most \(2b\), so this does not enlarge S. Every remaining E sees S. Otherwise from the middle vertex of its designated rung take a three-fan to C in the 3-connected completion. Two ends lie on the same rail and the corresponding simple path Q through that middle vertex has score at most h. On that rail the designated tip of the rung belongs to the same hull. From an end of Q take its first rung hit, at most h rung steps from this designated tip by the same-rail bound, allowing the tip itself. In rung order between successive intersections with Q there are at most h steps, by substituting that rung portion on Q. With at most \(h+1\) intersection sites this puts the middle within \(h+h^2\) of the designated end, impossible for at least \(D/2\) steps. This is [the middle test](mixed_rim_localization.md#3-long-rungs-at-bounded-logical-degree) applied after the individual trimming.

Let \(u_E\) be the maximum price of **any** proper passage through E between different \(T_E\) sites. The actual slot maxima on such a route equal its score, since its ends and interior avoid S. It follows that \(D\le u_E\le2b\). Each component and all its incidences into \(T_E\) are private to that record. Moreover an old unit witness from a different surviving record cannot enter E. Otherwise its interior, connected off \(C\cup S\), lies in E and its two tips would be among \(T_E\), contrary to the disjoint hulls. A direct chord has no opportunity for such a visit.

If at least half of the remaining records have \(u_E>D b^\xi\), use those E and change each maximizing opposite passage to the original two tips. It retains price at least \(u_E-2h\). All these choices are private even together with the old unit witnesses by the preceding observation. Keep a most numerous doubling class and return to §3. Tips have not moved and the new lower bound D has increased by a factor at least \(b^{\xi/2}\). A pass loses at worst a logarithmic factor and additive terms with a fixed power saving. There can be at most \(3/\xi\) passes since \(D\le H\). Thus we reach \(b^{1-o(1)}\) records satisfying
\[
                              u_E\le D b^\xi.                  \tag{2}
\]

## 5. Real options to a sparse set of labels

Expand each E with all its incidences to S and \(T_E\). Fold its S ends to one fresh vertex, separately at each E. All but \(O((b/D)\log b)\) succeed, meaning they remain simple and dyadic-free. Indeed a duplicate opens at length two and a new dyadic opens at two distinct original labels of S. The interiors of the openings, including possible \(T_E\) sites, are private. At each common price the projection onto S is simple, dyadic-free and 2-degenerate by the strict comparison. There are \(O(\log b)\) prices, since all physical paths in B have length \(O(b^2)\) by [the path bound](first_bad_slot.md#an-effective-order-bound-and-direct-recognition-of-a-witness). At bounded ambient order the comparison uses only actual smaller orders. Here the growing sequence already implies \(N=\infty\).

From the designated first-rail tip of each surviving record there is an actual arm to S, internally off both rails and S, whose path choices have the following form.

* A fixed physical prefix of length at most \(2u_E\).
* Then either one unit or a connected pole with two bivalent ends and full internal degrees, and at most two further leads. Its prices are used as a whole in the **fold**, and the actual terminal in S can depend on the price.

Indeed delete the apex for taking the return core on \(T_E\). The expanded interior is connected off these feet, since deleting one end of a serial slot leaves its interior attached to the other end. All foot incidences belong to the core. Take a neighbor of the apex there, or the joint of a hanging component seeing it. That site r is interior and lies on a proper foot passage, by splitting a core path at foot visits. Reach this passage from the designated foot at first interior hit, or use the passage itself if that foot is an end. The approach costs at most \(u_E\) by continuing it to a different foot. The remaining travel to r costs at most \(u_E\) too. A hanging side between r and the apex has full interior. Pruning a possible leaf at either end gives the pole description by [the end test](folded_t3_count.md#2-a-finite-end-test). The approach stays off that side. Each actual arm choice visits just one S site, and its open support misses all other surviving records.

Split the lists where S meets either rail. First discard any record whose contact hull meets S. Within one list every site between successive hulls requires at most one split. This operation costs \(O(b/D)\) losses and extra lists. Henceforth all intervening rails in a list avoid S. Neither the \(O(b/\sqrt D)\) earlier discarded hulls nor the failed folds required a split.

## 6. Either an opening or many numerical values

Set \(L=\lceil b^\xi\rceil\), so \(D\ge L^{170}\) eventually. In each list form consecutive packets of \(\lceil D/L^{12}\rceil\) records, at total remainder cost \(O(b/L^{12})\). In one packet reserve the first and last arms of §5. On the first rail between their tips pair the interior rungs successively in disjoint pairs, dropping at most one. Each pair gives a possible detour. Cross at one, turn on the second rail, cross back on the next. These choices are independent. Rung choices use only the stated two tips each, even when using the separately retained unit witnesses. Different detours have disjoint intervals on **both** rails. The two endpoint arms stay outside their open interiors.

Let \(S_i\) consist of zero and the gains on this detour over the first-rail interval. They are in \([-D,13D]\) and each has gcd one since there is a unit change. Fix as distinguished gain the use of the two designated prices, so \(D/2\le g_i\le13D\). There are \(n\ge D/L^{16}\) independent places. If no such gain occurs more than \(D/L^{110}\) times, [the batch calculation](batch_gains.md#1-an-integer-lemma) supplies a **full consecutive interval** of increments from \(O(D^2/L^{30})\) up to at least \(c nD\), for an absolute \(c>0\).

For this use of that proof, its selected half-batches have the stated cardinality and each gains difference gcd **one** on adjoining the extra whole menu. Thus keep the entire seed interval of width at least \(100D\) from Lev, without taking every other element. Add each remaining option \(\{0,g_i\}\) by overlap. This proves the consecutive version, with the same initial cost and no need for any parity condition.

Add the first rail baseline, the two prefixes, and the actual units of the two end descriptions. By (2) this changes the prices by \(O(DL)\). Thus, before adding the at most two remaining pole menus, we have an independently available interval \([l,u]\) with
\[
                        l=o(nD),\qquad u\ge c nD.
\]
This forces a power path between labels. In fact take the at most two poles from the successful **individual** folds, in fresh disjoint copies. Complete them to a ring by \(j=\max(3,\lceil l/2\rceil)\) copies of a fixed ordinary donor, using one unit at every join. All the additional cost, including all joins, lies between \(2j\) and \(v j+2\) with v the donor order, hence in \([l,u]\) for large b. Such a donor exists from any raw body on the sequence. The ring is simple, all degrees are at least three and the comparison is licensed since \(N=\infty\) along this denial. Each piece is dyadic-free, so a forced dyadic traverses all poles and all donors. Use just the resulting pole prices, each on its own original arm, and use the indicated member of \([l,u]\) on the packet. If there are no poles the interval alone contains a dyadic.

The actual S ends are determined **after** these choices. Equality would close a forbidden simple cycle. Otherwise we have a power path with no further S visits. These paths have disjoint interiors across packets, even if S contains rim sites, by the splits and the disjoint rails. The same power projection as in §5 pays \(O((b/D)\log b)\) packets, hence \(O(b\log b/L^{12})\) records.

For every remaining packet some gain occurs more than \(D/L^{110}\) times. Write \(x_i<y_i\) for the tip positions on the original arc in its realized physical metric on the bin, \(p_i\) for the designated price, \(s_i=y_i-x_i-p_i\). At successive rungs i,j in order of increasing x the distinguished gain satisfies
\[
                           g_{ij}+s_i+s_j=2(y_i-x_j).
\]
This follows by adding the two prices, adding the second rail separation and subtracting the first. The right side strictly decreases along the pairs. The repeated gain therefore gives more than \(D/L^{110}\) **distinct** values in \(2K_I\) of the corresponding node in §3, using each constituent saving on its own one-record passage. These are numerical sums, used only for the count. One such packet per original small-bin pair suffices to charge all its at most D records. By the bounded overlap in §3 and (1), the count over all depths is
\[
                  O\big(L^{110} b^{1-\beta/2}\log b\big).
\]
This again has a fixed power saving. It contradicts the surviving \(b^{1-o(1)}\) records and finishes the matching proof.

## 7. The cut

Mark the nonbare slots outside C by subdivision for the path test only. Apply [the marked-path transversal](weighted_return_cut.md#extracting-independent-exceptions) to the C sites as terminals in the graph without C edges. A matching of marked proper paths projects to the just bounded matching. Replace a cut midpoint by either endpoint, and include both ends of all nonbare C steps, costing \(O(1+b^{1-\kappa})\) by the path bill. Every surviving path between different surviving C sites splits at consecutive such visits into surviving C edges or unhit proper returns, hence is entirely bare. This gives the claimed cut.

No bound on the incidence loss at those cut sites is asserted. In particular private restorations hanging from the bare core may still cost a great deal. A long return composed only of bare edges need not have an available unit change. The conclusion leaves that possibility and the general case of sublinear width without a fixed exponent open.
[Finite controls](check_narrow_return_cut.py) and [receipt](check_narrow_return_cut.txt) exercise the two approaches, 6,000 alternating traces, the numerical charges for repeated gains and the small sumset inequality. The proof and its comparisons have had two further written reviews. These checks do not certify the asymptotic conclusion or the earlier dependencies.
