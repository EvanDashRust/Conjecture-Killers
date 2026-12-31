# Two fresh bins, III. The unarmed components

31 December 2026 UTC. This concludes the elimination of the **sparse alternative** of [simultaneous changes](simultaneous_changes.md) at \(m=n^{1-o(1)}\), assuming its physical setup. Use [the many-bin reduction](many_fresh_bins.md), then [services](paid_bin_services.md) and [spacing](paid_bin_spacing.md), in their stated original bins. We use no reserve hypothesis in this branch. No consequence for a small exact divisor is claimed here.

## 1. The remaining resources

At a position outside the sparse holes and tagged sites, there is a surviving chord or a surviving W with no H incidence. Such an unarmed W cannot have only one contact, and two in a single bin would give a unit variation contrary to the exact same-bin passage rule. With at least three contacts the last-separator argument of services §2 gives a movement, since an unarmed W cannot supply an H arm. With two contacts on separate bins it gives a full ordinary two-pole piece. Thus every retained unarmed W is on a retained movement bin pair. All its open vertices are full, it has no other contacts, and its order including its contacts is less than the one-defect comparison N. In this section a **site** means an actual contact position, not an incidence count. Each such W has one or two sites in each of two different bins.

Two distinct W cannot have strictly interlacing same-bin pairs, after one further negligible power error of sites. Indeed both of the returns have cost equal to their gap. The reversal using both changes the length of the bin by twice the inner separation, preserving its two ends. Thus a bin with a violation gives a universally variable test. A maximal list disjoint by bins and open resources has size \(O(n^{1-\beta/50})\) by [microscopic transfer](microscopic_transfer.md#1-data-and-claim). Delete the unarmed W at these bins and the used resources, costing \(O(BT n^{1-\beta/50})\) sites as before. This excludes every remaining violation, even if a used resource had two sites in another bin as well. Turns joining a same-bin pair always avoid the other fresh sites.


### One internal graph with three contact sites

We recall a useful consequence of [the low-port argument §2](three_small_ports.md#2-classification-of-one-turn), which does not require its extra port hypothesis for this particular comparison. Join a connected open graph to three different sites, keeping no edges between those sites. Require all open sites full in the piece. At most one of the three sites has more than two incidences into it. Otherwise the one-defect comparison applies after pruning the remaining site if it is a leaf. The comparison is in each case strictly below N.

If two different contact pairs have constant proper price, the piece must be a singleton with just three edges to the contacts, and both prices two. Indeed at least one of the two omitted contacts has degree at most two. For the pair omitting it the cited classification gives terminal degrees one and price two or three. Price three forces degree two at the omitted contact; then both other pairs vary by the same classification, since neither of those other pairs can have both degrees one. At price two the two turns through the remaining contact vary unless the piece is a singleton.

Consequently, at a W of type \(2+1\), write x,z for the same-bin pair and y for the singleton. The x,z turn has constant price equal to their gap and **at least three**, since a price two there gives a square. Both x,y and z,y therefore vary. Include both as comparison anchors throughout. We only need nonconstancy, not a unit step for this argument. They also have a joint supply of two powers to y: one at either site, or two different powers at one of them. Indeed this is precisely [the two exact offers](apex_positive_ladders.md#two-offers-in-the-exact-case) with the singleton y playing the role of the genuine apex. Each path is proper. There is no joint routing claim for these offers. Both actual price choices may start at x, leaving no power at z. Each price is at most the order of the piece.

With a \(1+1\) resource the corresponding anchor is the ordinary crossing. It varies, supplies a power and admits a menu U, E or B of [the aligned test](mixed_aligned.md#ordinary-columns-in-arbitrary-degree). Direct chords are treated separately as units.


## 2. Four contact sites

Let W have contacts x,z in one bin and y,w in the other. Form the x,z terminal core in W with just its x,z incidences. All its x,z paths have constant price, the x,z gap, at least three. Every x,z incidence belongs to the core by connectivity of W. Thus if there is a hanging component D off this core it has one internal joint a and sees y or w. No such contact would give a one-defect comparison on the one-joint side.

If D sees just y, its full two-pole piece to a,y with no edge ay has a unit variation. It extends to a y,w turn by going from a through W outside D to a neighbor of w. Such an extension exists because D attaches to the rest of W only at a and contains no w neighbor. The same applies for just w. Therefore D sees both y and w.

Now D with its incidences to a,y,w is a full three-site attachment. Its proper y,w turns are exact. If either of y,w, say w, has **any** neighbor in W outside D, its proper y,a prices are also constant by the same extension. This contradicts the preceding three-site comparison, since the y,w price is at least three. Thus all y,w incidences are inside D.

This is impossible too. In the x,z core every internal bivalent needs an additional incidence. When all y,w incidences are in D, there can be no other hanging component and only its one joint can be such a bivalent. But an exact terminal core of length at least three has at least two internal bivalents. For a path this is direct, and a nonpath has a nonbridge chain term with at least three internal bivalents by [the two-spare test](fixed_two_spare_step.md) in view of exactness. Thus there is no hanging component. The x,z core contains all of W and its internal edges, and likewise for the y,w core.


The x,z core must be a path. Otherwise in a deepest branching block take two distinct parallel alternatives with bivalent internal sites, as in [the exact decomposition](apex_positive_ladders.md#two-offers-in-the-exact-case). Briefly, in a nonbridge block two disjoint through paths have no connection between their open parts avoiding the block ends; exchanging across such a connection would enlarge the summed length. Thus the open parts belong to different parallel branches, to which the same argument applies until there are path branches. The common length on two parallel paths is at least three by simplicity and square exclusion. At least one common end a of the selected alternatives is internal to W. Indeed two path branches sharing x,z themselves with no further incidences on their internal sites would contradict connectivity of W after the two contacts are omitted.

At a the two first internal vertices on the alternatives must each see y or w. If they see the same one there is a square through a. If they see different ones the path through a gives a proper y,w turn of length four, which would close an octagon by exactness. Hence there is no branching. Both cores are paths by symmetry. All contact incidences in each core are its end edges. Thus the only possibility is
\[
        W=\{u,v\},\quad uv\text{ an edge},\qquad
          x,y\sim u,\quad z,w\sim v,                             \tag{1}
\]
after naming the contacts on the other side appropriately. Indeed any additional interior site on the common open path would have degree two in the whole piece. A single site would give a price two. The two same-bin gaps in (1) are both three. We call this a four-contact piece.

## 3. The comparison cuts

Use the comparison lists in [services §3](paid_bin_services.md#3-controlling-the-partner-lists) restricted now to unarmed pieces and units. Each \(2+1\) attachment has its two compared crossings, each piece (1) has its four. We shall apply the three cuts of [the matching proof §4](unordered_occupied_matchings.md#4-isolating-the-two-orientations-inside-one-bin-pair), with the following precise version of its stars and swaps.


Compare two records of **different resources** with contacts distinct on both axes. Their sign records whether the orders agree along the two chosen directions. An eligible pair can be any of the following.

* A pair containing a varying anchor, taken with its actual price variation.
* Two units. The cap saving is their gap sum minus two, strictly positive by square exclusion.
* A unit and one crossing of (1) for which, keeping one end of that crossing fixed, we can vary the other end between the two sites of that piece on that axis while preserving the same strict relative orders to the unit. Use both choices including the real prices two or three. The variation in the gap is three and the cost changes by one, so the cap saving really varies.

The last item includes an operation with different internal tip choices. On the two **whole intervals** containing the choices it has the same swapped pairing whenever the two compared records occur in opposite orders. The chosen rails run straight up to the chosen crossing points. No path uses a second passage in the same resource.

A star is a center with comparisons to two witnesses of opposite signs, both comparisons eligible, permitting witnesses from the same resource since only one is used. Define both hulls using **all the fresh contacts of every participating resource** on their respective bins. Two stars with disjoint hulls on both rows give a universally variable activation. Orient the rows to put the two hulls in corresponding orders. At each star use the compared pair now in opposite orders. Their swaps restore the original row pairing. Variation at either swap gives two different totals. If neither varies, both have a positive saving by the unit test, and keeping the original gives another total. The proof also prohibits two individual eligible pairs with such disjoint hulls and orders, each already in the opposite order within its hull. The enlargement of the hulls ensures disjoint actual resources even when the record has alternative contacts.


Delete all resources touching the bins of a maximal bin-disjoint collection of these activations, at negligible power cost by microscopic transfer. In each remaining bin pair the stars have a transversal of three coordinate cuts by [the interval argument](unordered_occupied_matchings.md#4-isolating-the-two-orientations-inside-one-bin-pair); this proof concerns any finite list of pairs of closed intervals. Drop every resource with a tip within \(2T+4\) of a cut in its bin pair, at total cost \(O((1+n/B)T^3 B^{.05})\) resources. This ensures the whole contact set of a remaining resource is in one cell between these cuts. A star in a cell would have neither hull hit by a cut, impossible.

If the anchors in a cell have matching number at most four, delete them. There are \(O(T)\) such anchors per cell by a maximal matching. Otherwise all anchors there have one common weak order, including relative to **every** other record of the cell. Indeed an anchor can compare with any other record at distinct sites, since its own paired crossing, if present, shares a tip with it. No two signs at this anchor are possible by the absence of stars. Among five independent anchors one can find an anchor not sharing either of the two tips of either of two specified anchors, so their signs agree. This remains true after any further deletions. Use the cell and partner run bound of services §3, deleting whole resources at sites of multiple list labels, for another negligible power loss. Thus the number of changes of list label among contacts, plus the number of sites not served by either a surviving record or a tag, is bounded by \(O(n^{1-c})\) for some \(c>0\). A site previously paid by a deleted movement resource is just part of this error. Labels in H on the ring also cost only such an error.

These cuts apply even when a holder of a single unit is incident with a large number of varying attachments. We neither contract a bin nor claim that two crossings in one attachment can be used together at its different tips.


## 4. The two interior sites of a four-contact piece

Index the first row as \(x_0,x_1,x_2,x_3\) on its indicated gap and the other as \(y_0,y_1,y_2,y_3\), so the piece has edges
\[
              x_0u,\ y_0u,\ uv,\ vx_3,\ vy_3 .
\]
Suppose neither \(x_1\) nor \(x_2\) is tagged or in the above error, and that the contact list has no cell or partner change within this gap. Each interior site then has a surviving assignment in this very cell.

It cannot be a tip of another (1), since the other length-three gap from that site would strictly interlace the given gap. It cannot be an anchor. Indeed a varying crossing from that interior site to any Y site gives a star with itself as center. Use \(x_0\) and \(x_3\) as the two other origins and the **same** tip of the given piece on Y, choosing it different from the anchor's Y tip. Their opposite signs and the anchor variation suffice, even though the two witnesses use the same piece.

Thus each interior site has a direct unit. If one of these goes to a site outside the closed Y gap in the partner bin, it is again a forbidden center. This time use \(x_0\) and \(x_3\) for its two witnesses, with either choice of Y tip in (1) available at each, giving the variation in the third eligibility rule. We have reduced to two unit edges into the four Y sites.

For \(x_1\) the target \(y_0\) makes a square via u, and \(y_2\) makes the octagon
\[
                   x_1,x_2,x_3,v,u,y_0,y_1,y_2,x_1 .
\]
Thus only \(y_1,y_3\) remain. By reflection at \(x_2\) only \(y_0,y_2\) remain. Adjacent choices give a square, leaving \(x_1y_3,x_2y_0\). But these give
\[
                   x_0,u,y_0,x_2,x_3,v,y_3,x_1,x_0 .
\]


The contradiction holds on **each** of the two axes, using the same reasoning with their roles reversed. Hence every tip of a remaining four-contact piece is within three sites of a tag, a list change or an error site, in its own bin. In particular there is no need to charge all tips on the opposite axis to the multiplicity at one exceptional site.

## 5. Cutting the varying lists

Mark the A-blocks meeting tags, with their three-site enlargements, and the final remainders likewise. Mark also the error sites and the two ends of each list change in either direction, enlarged by three, and the omitted portions of the original ring. They give \(o(m/A)\) intervals with total size \(o(m)\), by [the end of the spacing argument](paid_bin_spacing.md#3-selection-and-real-openings) and \(A=n^{o(1)},\ m=n^{1-o(1)}\). These marks contain **all** the remaining four-contact tips. Count the protected bins as errors of their total size, which also fits.

In each cell form the ordered list of all varying anchors with ties consistently ordered on the two axes, so the complete list is weakly increasing. Identical contact pairs can be listed successively in either order. Split it into chains at any gap containing a position with a different list label or with no unarmed record and no tag. The number of these cuts and chains is \(O(n^{1-c'})\) for some \(c'>0\). This follows from the [ordinary chain count](occupied_anchors.md#1-the-ordinary-chains) using the original runs: every label change interrupts a run, and errors in uninterrupted intervals are paid only once. In these initial chains keep the tags and four-contact positions; these will be omitted in the next step.

We must justify discarding also the **opposite** positions of anchors whose sites meet the marks. We detail the transfer since linked anchors can supply both powers at one of their two sites.


### A compressed coordinate

For any \(b=o(m/A)\) disjoint consecutive sublists of these chains, write x,y for their two projection orders in sites. As in [all spans §5](occupied_all_spans.md#5-cutting-the-ordinary-chains-without-losing-the-cost-estimate), we have
\[
                              \sum x=o(m)\ \Longrightarrow\
                              \sum y=o(m).                      \tag{2}
\]
Use one designation of the source X per chain at a time. Projection spans of sublists are disjoint up to end sites on any one axis. If a sublist is a singleton on one coordinate it can share that site, but all endpoint occurrences together can be charged by \(O(b)\).

Here is the argument. In the Y spans omit marked sites for covering purposes, at total cost \(o(m)\) including endpoints. At other sites between the extreme Y tips any ordinary or unit record has its X partner between the extreme X tips, by comparison with those two anchors. This assertion uses the list label of the cell; sites with other labels were cut. Choose an anchor at each Y site admitting one in the sublist, including both extremes, and one per such site. When the Y span is a singleton charge it directly. In each Y gap between neighbors of this selection, every other unmarked interior site has a unit going to the corresponding closed X gap. For tied X coordinates include these units in the ordered list. For a positive X gap d the Y gap has size \(O(1+d+e)\), where e counts its marked errors. Indeed the images \(i+1,i+7\) on that gap give length-eight openings between at most \(d+1\) X sites, so a maximal family of disjoint collision spans has size \(O(1+d)\) by projection. Removing their eight-neighborhoods gives the bound just as in the cited (5) there. Such positive gaps number at most x and sum to at most x in this sublist. Thus except for \(o(m)\) positions we have ordered unit or anchored choices, one per Y site.


For a selected linked occurrence of a \(2+1\) component, take the powers of §1. Use both when two occurrences are requested, otherwise one, with origins at their **actual** tip pairs. Omit selected Y positions within \(Q'=\lceil\sqrt A\rceil\) of the two sublist ends on Y, at cost \(O(bQ')=o(m)\). Also omit choices from components of order above \(Q'-4\), at cost \(O(n/Q')=o(m)\) since each component gives at most two anchors per role. A linked occurrence now has its partner inside the original sublist. If Y holds the singleton their Y coordinates agree and the site is strictly internal in Y. If Y holds the pair, their distance is the exact proper price, bounded by the component order plus one. Thus in either case both occurrences are strictly within the Y ends and must belong to the consecutive sublist. In this argument we only charge the number of chosen tips **before** assigning their actual prices to either of the two locations.

In the resulting coordinates the chosen pair list is still weakly ordered after sorting. Indeed any price shifted to the other pair now uses a pair already in the original anchor list, and each included unit agrees in order with every anchor. Include the charges from before the shift in counting origins, even if two actual price choices occupy the same site pair. At a sum-of-coordinates a place the images
\[
                           a+p,\qquad a-p+U
\]
for its true power p and a dyadic \(4Q'<U\le8Q'\). Different resources give no collisions, by the two real passages and their rail gaps, which may include a zero gap. Equal powered prices at the very same pair would double to a dyadic unless both are one, impossible by simplicity and keeping each direct edge just once. Inside a linked conflict pair at most one image is lost. The sum of the two images recovers a, which uniquely specifies the coordinate pair on a weakly ordered list. If both prices are at the same pair they are different by the two-offer rule. Consequently \((3/2)\sum y-o(m)\le\sum(x+y)+O(bQ')\), proving (2).


Remove all consecutive sublists touching a marked interval in either projection, and also split between consecutive anchors whose intervening gap crosses a mark. The number of resulting chains and of removed portions before combining the two roles is \(o(m/A)\). Indeed intervals of different initial chains on a row are disjoint up to end sites, so every clipped portion can be charged once to that chain or to the boundary of a marked interval, with the singletons and boundary repetitions paid per chain. On the clipped side, the summed orders of the affected projections are \(o(m)\). Hence by (2) all the **sites** of the lost anchor records on both sides together cost \(o(m)\). We do not infer a bound on the number of records at sites of high degree from that estimate. Each surviving chain occupies two spans entirely free of marks.

## 6. The bills in a clean chain

Write v for the sum of the two closed span orders of one such chain. Each site there has at least one unit or anchor record in the same cell. Between consecutive anchors the open positions on either side have unit contacts into the opposite **closed** gap, by comparison with the anchors and their tie order. The [local unit lemma](occupied_units.md#4-a-local-consequence) implies that the sum of gap sizes is bounded absolutely along the sequence. Its two prohibitions hold by §3 with the origins of comparison restricted to the units. Its cut counts for any fixed multiplicity are absolute by services §3; there is no dependence on T for that sublist.

At most two gap rectangles have a strictly inverted pair of units, because the first and last of three would give the prohibited two swaps separated on both axes by the middle gap. Omit the interior positions of such gaps. Take all the chain's anchors and the units of the other rectangles, each physical unit once. This gives a weakly increasing list covering both spans except for \(O(1)\) positions. All uses are between the indicated closed intervals.

Let e count the repeated tips on this list, counting one per occurrence beyond the first at its site, and w count v plus the order of every anchoring component, charged once per anchor in the chain. Then w sums to \(O(n)\) across the chains. Let N' be the number of selected records on this chain, so
\[
                                   v-O(1)+e\le2N'.
\]


For the power count now take **every** linked pair present in the chain with both offers, and if only one occurrence is present take just one offer of its component. It can move outside the chain. Omit components of order above \(\lceil\sqrt w\rceil\), losing \(O(\sqrt w)\) prices. Every shift of the others is of size at most \(\lceil\sqrt w\rceil+1\) by the exact same-bin length. Even the shifted pairs outside the chain occur on the original cell's ordered anchor list, since the two linked choices were kept or removed together at the earlier comparison stage. They agree in weak order with all the included unit contacts too. Thus the image argument of §5 works with capacity \(v+O(\sqrt w)\), using the true rail portions and extended coordinates if necessary. This is a calculation within one chain, with no simultaneous test on another chain.

Only the two occurrences of a linked component can conflict. In fact the total loss to conflicts is at most
\[
                                     2e/3+O(1).
\]
Charge a conflict at the shared site of the two original listed pairs, which is the singleton of the component. For a site appearing t times, each occurrence can pay at most once, so when \(t\ge3\) charge \(\lfloor t/2\rfloor\le2(t-1)/3\). At \(t=2\) the two original opposite sites were at distance at least three. Every open site in that gap of the **original list** is uncovered, since otherwise another occurrence reaches the shared site by weak order. Gaps charged to different such sites on a given side are disjoint on the opposite side; both sides combined thus use \(O(1)\) holes. At the exact same coordinate after a shift a conflict pair still gives at least three images as proved in §5. These charges count only the nominal occurrences in the list, and do not count a shifted tip twice toward e.

It follows that \(v-O(1)+e\le 2N'\le v+O(\sqrt w)+2e/3\). Thus \(e=O(1+\sqrt w)\). Remove every column at a repeated tip, costing \(O(1+\sqrt w)\) records.


A linked occurrence remaining at this point had its partner outside the clean chain, since otherwise their shared site would have been repeated. Thus the occurrence is at one of the two ends on its shared axis: the chain is a consecutive sublist and the partner has that very same coordinate there. At most four such records remain by nonrepetition. Drop those too. We now have an actual unit or an ordinary two-pole column at each listed record. Break into genuinely aligned runs wherever one coordinate has a gap. There are \(O(1+\sqrt w)\) runs since each break costs an uncovered position, including dropped records. The summed bill for [quadratic alignment](mixed_aligned.md#a-quadratic-consequence-and-a-stationary-consequence) is \(O(w)\). Cauchy–Schwarz gives
\[
                            v=O(1+w^{3/4}).
\]
Thus on \(b=o(m/A)\) clean chains the summed order is \(O(b+b^{1/4}n^{3/4})=o(m)\). We used the choice in part I that \(A\gg(n/m)^3\) with diverging ratio. Together with (2) this costs only \(o(m)\) sites at any ordinary or linked anchor.

## 7. Conclusion

The unarmed direct units alone must cover all but \(o(m)\) sites of the original bins. The tag neighborhoods, errors, four-contact positions and ordinary or linked positions have all been paid in sites without any need to bound the number of records per paid site. The remaining direct units satisfy [the global unit lemma](occupied_units.md#1-scope): the rows are the B bins, labels are unique at each site, the two prohibitions hold by §3 and the bounded-multiplicity cut tests have absolute constants by services §3. The total number of runs is \(O(nB^{-.8})=o(m)\). This is impossible.

Consequently the sparse alternative in [simultaneous changes](simultaneous_changes.md#2-physical-setup) cannot occur on the stated near-linear scale. No claim is made here about the small exact-modulus alternative. These are written deductions. [Finite controls](check_sparse_bins.py) with [receipt](check_sparse_bins.txt) address only local geometry and counting identities, not formal verification of the theorem.
