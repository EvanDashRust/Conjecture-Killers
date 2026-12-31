# Polynomial diameter in every two-connected physical graph below twice the comparison

31 December 2026 UTC. The two ingredients are the [three-path estimate](polynomial_three_paths.md) and the ordered test on **all** intervening panels, using [the price windows](ordered_price_windows.md) and [power offers on quiet panels](quiet_series_panels.md). We need no hypothesis on the signed excess, width, relative sizes of connected components at any cut, or maximum degree.

## 1. Claim

Take a 2-connected finite simple dyadic-free graph G of order \(n\le2N\), with N the one-defect minimum order (possibly infinite). Let z be its number of bivalents. There is an absolute \(\delta>0\) such that
\[
                 \operatorname{diam}G\ll n^{1-\delta}(1+z)^\delta .
                                                               \tag{1}
\]
Thus the distance itself has a fixed power saving on every such sequence with \(z\le n^{1-\epsilon}\) at a fixed positive \(\epsilon\). This includes every ordinary raw strictly below N, even without a physical exterior. The result asserts no numerical upper threshold on order.

Use the unrooted [skeleton tree](three_path_reduction.md#2-a-tree-of-skeletons) there. Choose distinct s,t and a shortest tree path between their bags, with b nodes. A panel is an internal node with both path links omitted and every link away from the path expanded in full. Retain the original physical interfaces as in [the panel definition](quiet_series_panels.md#1-panels-and-units). The sum of all panel orders is \(O(n)\): successive bags share two sites with the preceding union and the number of bags is \(O(n)\). Indeed the number of separating splits in the elementary construction is at most \(n-3\) since on a proper split the two new simple sides each have at least three sites and their orders minus two add to the old order minus two. Each such split adds at most one bundle as well.

We first work on a consecutive list satisfying the panel conditions. To get such lists, break at every panel of order at least N, and for each bivalent in the original graph belonging to some panel choose just **one** such panel and break there. Count the break panels separately. These are \(O(1+z)\) in number. In every remaining list all open sites are full; a bivalent persisting in the list must be on an extreme face by the subtree property. The same is true on further substrings. Here no high-degree site loses its incident edges by simply being near an earlier break.

## 2. Grouping and activation

Write W for the summed orders on one such list. We prove an absolute power saving in W for its **number** of panels. A one-panel list needs no test. Group each polygon with an adjacent nonpolygon, choosing any one if there are two. Each group now has a single central rigid panel or bundle and at most two polygon wings. The remaining physical network of a central panel is connected. Indeed the rigid skeleton remains connected after deleting two edges, and a bundle has a remaining link. Every group has linkages between the faces. In a polygon the two sides after deleting its pair of links traverse the two remaining path portions, allowing a stationary site, with any real passage independently on each link. At a rigid node use a skeleton cycle through both links, omitting these two from it. In a bundle use both stationary sites.

Call a group active if at least one of its panels is not quiet. We give every active group a sublist of linkage totals of positive diameter with difference gcd g at most 2000. It also has a reference linkage with a transverse connector of price c, whose open part misses both tracks, such that \(2c\bmod g\) occurs at arbitrarily large powers of two. These choices are simultaneous only as stated.

* A nonbare link on a polygon wing gives a unit variation. Its nonempty network has a nonbridge constituent on the through chain and all open sites are full. Apply [the physical decomposition](general_pole_geometry.md#physical-bodies-and-decomposition) and [the unit step](spare_unit.md). A nonbare link in \(R-u\) at a rigid step sharing u likewise gives a unit, since \(R-u\) is 2-connected and every edge lies on a path between the moving ends.
* At a rigid node with disjoint marked edges the available totals give a difference of one or two. Indeed if any other nonbare link is compatible with both marks on a skeleton cycle, vary its internal term. Otherwise an incompatible nonbare link must be the unique third edge of a cut with the two marks, by [the three-edge criterion](two_track_circumference.md#the-three-edge-use) and symmetric difference of cuts. The two nonsingleton shores are 2-connected and have three distinct contacts each, by 3-connectivity. Both are nonsingleton since the marks are disjoint. The actual turns give a unit by the one-spare test. In the all-bare case use [the two-mark theorem](two_mark_step.md). No cycle using either virtual edge was tested physically.

In these cases use just the indicated pair at the changing panel, fix all other choices in the group and use any transverse connection between the two tracks in the central panel, trimmed at the contacts. It exists by connectivity, and the residue condition holds automatically. If none of these cases holds, activity requires an adjacent-mark rigid step with a bare moving part having nonconstant lengths of difference gcd \(3\le g\le2000\), or a step of gcd one or two. For gcd one or two just take the whole moving menu and any connector, with the wings fixed.

For the other g the bare moving network \(R-u\) has an internal bivalent by [the two-spare test](fixed_two_spare_step.md), and all such sites have genuine private decorations to u. Take the full moving menu, wings fixed, and apply the [varying-link arm calculation](nonbare_path.md#what-a-varying-slot-must-offer), with the one-incidence allowance there. This gives a reference traversal with a power arm to u of price c, \(2^{\nu_2(g)}\mid2c\). Thus \(2c\) recurs modulo g by periodicity on the odd part. The stationary side of the linkage in this panel is just u. No attachment reaching it needs to be traversed on a moving track.

For each active group, write \(u_i\) for the reference total and \(l_i,r_i\) for the two caps obtained with its connector and the two respective track prefixes or suffixes. Thus
\[
                         l_i+r_i-u_i=2c .
\]
One cap from each of two different groups gives the actual prices in [the ordered test (1)](ordered_price_windows.md#1-data-and-claim) with all intermediate linkage choices. Indeed the tracks are disjoint and each repeated face site has trivial passages throughout its repetitions. The two facing caps use disjoint edges, touching only the corresponding same-lane joins when adjacent faces have a shared site. Their interiors are disjoint across the intervening cut pairs, since a site seen on both sides must be on the pair at every cut between. Closing the two tracks gives one simple cycle, including when a track is stationary. If both sides stay still between two connectors, the two independent transverse passages have the same two ends and cannot both be bare edges by simplicity.

## 3. The large groups that spend real travel

Take \(H=\lceil W^\epsilon\rceil\) as in [ordered price windows](ordered_price_windows.md), replacing n there by W. Groups of summed order at most H that are active will be the stations, with \(K_0=3,\ G_0=2000\) as uniform bounds. All their prices are at most \(3H\), and every active through total is positive. There are \(O(W/H)\) large groups, meaning those above the order cutoff. Split each large group into its individual panels for arithmetic. The following are the choices for the large groups. Smooth means exactly [condition (2)](ordered_price_windows.md#1-data-and-claim).

**Disjoint marks in a rigid panel.** Use the entire linkage menu V. With \(p=\max V\),
\[
                             |V|-1\gtrsim p .                    \tag{2}
\]
Here are the checks on the [ordinary two-track bound](ordinary_two_tracks.md#1-statement). In the absence of an incompatible nonbare link use the disjoint-mark proof there with the two virtual labels removed. It uses only a 3-connected simple capped skeleton, true slots on the remaining links, order below N of the panel and full stars outside the four contacts. In particular:

* The upper linkage itself visits the four sites missing stars. All components off both paths used in the power and tripod arguments have their full stars after restoring their rail incidences.
* A crossing of the two rails has logical tips and the resource distinction there holds since interiors of slots are private and a used slot has access only to its own rail.
* The [ordinary rung proof](ordinary_repeated_vines.md#1-statement) and the ordered reversals use 3-connectivity **before** omitting both labels and unrestricted pairing. They neither require a price on the omitted slot nor use degree three at an end of either mark. The common-end reduction of that theorem, which uses such a degree, is not invoked.

Thus both contacts can be arbitrary virtual links here. If an incompatible nonbare link exists instead, use the two independent one-spare turns of §2. [The linear count](linear_terminal_unbounded.md) with at most three low sites and the unit step give (2) by addition.

The difference gcd is one or two by §2. Once p is beyond a fixed absolute constant take a median member of V as reference. This gives (2) of the ordered test by counting the distinct entries on either side. Below that constant just freeze, costing \(O(W/H)\) across these panels.

**Other panels of large groups.** A bundle has no through cost. A polygon has one or two independent nontrivial corridors between successive contacts. Each is a connected two-terminal graph with full internal stars and at most two low ends. At a rigid panel with shared u use the one moving passage, measured after deleting u with its actual incidences. Before deleting it only the two other face sites and u might be deficient. Thus each of these at most two terminal problems in a panel of order w has
\[
                        E\ge c d-C(1+w^{2/3})
\]
by [signed vertex deletion](physical_mesh.md#2-intrinsic-distances-on-both-sides-of-a-sparse-cut), where d is its true minimum. This estimate applies even when the logical edges of the moving part are not bare: use the true physical subgraph after deletion, so no travel can enter a dangling slot at u and return at its same pole. Such a part has no other contact after deletion.

If a best integer interval \([a,b]\) has \(b\ge2a\) and \(b\ge4\), use it as a smooth piece with its middle integer as reference. Otherwise freeze at d. In this case \(E\le3\) and \(d=O(1+w^{2/3})\). The total frozen cost in the large groups is
\[
                       O(W/H+W/H^{1/3})
\]
by Hölder and the order sum. Every smooth choice has a common sufficiently small positive \(\theta\), including (2) above.

## 4. Covering the axis

Between active stations and large groups use the [quiet strings](quiet_series_panels.md), keeping their chosen paths and measuring lengths by their total travel. Count the initial and final stretches too. With v the summed panel orders in such a string, both its number of panels and its axis length are \(O(v^{3/4})\) when nonempty. Their lengths and all other maxima cost \(O(W)\) together.

* Quiet strings next to a large group or at an end number \(O(1+W/H)\). Their summed length is \(O(W/H^{1/4})\) by Hölder.
* Among the others those longer than \(H^3/2\) have \(v\gtrsim H^4\) and their length costs \(O(v/H)\). Each remaining one, together with its preceding station, is within \(H^3\) of the station origin, since that station costs at most \(3H\).

Together with the previous frozen bill this proves [the coverage condition (3)](ordered_price_windows.md#1-data-and-claim). All spacing and interpolation constants are absolute, so choose \(\epsilon\) as required there. There are \(O(W^{1-\eta})\) stations. The number of large groups has a fixed power saving as well. The number of remaining quiet strings is at most one plus the sum of these two counts. Apply Hölder once more to their **panel counts**. This gives \(O(W^{1-\eta'})\) panels on every nonempty list, with some fixed \(\eta'>0\).

The grouping can start or end with a polygon. If there is no nonpolygon there is at most one panel. We count these trivial cases directly.

## 5. Whole physical distances

Sum over the \(O(1+z)\) lists from §1, including the omitted panels separately. Their order sum is \(O(n)\). Thus the number b of bags on the selected tree path, including its ends, satisfies
\[
                            b\ll n^{1-\eta'}(1+z)^{\eta'} .
\]
The count applies also when one list is empty and when only one bag is needed. It gives a bound on the distance in the reduced skeleton tree independently of the original terminal connectivity.

Use the local physical graphs \(F_i\) of [the three-path reduction §4](three_path_reduction.md#4-retaining-every-relevant-path-inside-a-short-stretch-of-bags) on the **whole** path of bags, including the breaks. They are actual subgraphs of G, each with its two outer interfaces truncated. Write \(a_i,z_i\) for their orders and low counts. The same counting gives
\[
                        \sum a_i=O(n),\qquad
                        \sum z_i=O(z+b).
\]
Indeed each low site of G is charged to at most five windows at its first appearance, and when it persists in later windows the one incoming pair at the start of such a window includes it. Extra losses are among at most four sites per window. No comparison at an order above N is needed on open slots of these local graphs, since we use just actual paths and actual stars.

Choose one site on each interface, using s and t at the ends. At a rigid or bundle node their distance in the local graph is at most \(C(z_i+a_i^{1-\alpha})\) by [three physical paths](polynomial_three_paths.md), since the local graph preserves three disjoint routes. At a polygon the two complementary chains have only their ends in common. The low counts there sum to at most \(z_i+4\); hence the [physical signed charge](true_nested.md#1-a-local-distance-charge-beyond-the-comparison) and genuine cycle closure give distance \(O(z_i+1+\sqrt{a_i\log(2+a_i)})\). Coincident sites need no travel. Take \(\alpha\le1/3\). By triangle inequality, then concavity,
\[
       d_G(s,t)\ll z+b+\sum_i a_i^{1-\alpha}
              \ll z+b+b^\alpha n^{1-\alpha}
              \ll n^{1-\alpha\eta'}(1+z)^{\alpha\eta'}.
\]
This proves (1).

The reduction is by order, not by a presumed short signed terminal passage. On a long series with many articulations the estimate need not apply. A single large 2-connected body can still have huge volume relative to its through maximum. No numerical upper bound independent of n or proof of Erdős–Gyárfás follows. [Finite controls](check_biconnected_diameter.txt) test the new panel and arithmetic calculations separately. The geometric, order and additive inputs remain written dependencies.
