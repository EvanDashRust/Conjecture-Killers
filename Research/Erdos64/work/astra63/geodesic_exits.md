# Isolating a geodesic with separately tested exits

31 December 2026 UTC. A shorter route to the one- and two-apex input for residual progress. It also works with a growing number of deleted sites under a **summed** sparse-count hypothesis. The key is to cut out one inexpensive part in the metric with all the exits removed. The path-shortening test for the cut itself takes place with the exits still present. This avoids repeating the multi-scale proof of [sparse logical detour](sparse_logical_detour.md).

## 1. Statement

Take the [extremal sparse sequence](extremal_sparse_root.md) with raw cutoff H, ratio \(\rho\), genuine rigid occurrence and 3-connected logical graph R. Let G be a connected logical subgraph with its actual whole slots, missing the incoming marker e, and with \(o(H)\) sites losing any R incidence. The full expansion is dyadic-free and strictly below N. Use the bounds \(O(H)\) for true total maxima on every simple path and \(o(H)\) for true minima on simple paths with \(o(H)\) logical steps.

Take a set Y of \(r=o(\sqrt H)\) logical sites. Suppose in \(G-Y\) there is a logical geodesic Z of \(\Omega(H)\) steps with total cost at minima at most
\[
                          \min(1/100,\alpha/4)H,\qquad
                   0<\alpha<1/(4\rho)
\]
for a fixed \(\alpha\). For every \(y\in Y\) choose an entry \(a_y\) at **either** end of Z and a protected set \(J_y\) off Y. It misses \(a_y\) and the interior of Z and may contain the other end. In \(G-Y\), every fixed interior fraction of Z must be at distance \(\Omega(H)\) from the **union** of these protected sets. More precisely take any fixed positive trimming fraction at both ends. The lower bound may depend on that fraction.

An eligible path to y is a simple \(a_y,y\) path avoiding \(J_y\) and all other members of Y. Let \(k_y\) count the distinct actual prices of these paths up to \(0.95H\). Assume
\[
                      \sum_{y\in Y} k_y=o(H).                  \tag{1}
\]
On eligible templates costing at most \(\alpha H\) at minima suppose every slot has maximum \(o(H)\), uniformly. In the applications this follows by [extremal suppression](extremal_sparse_root.md#4-range-of-the-conclusion) after including a small fixed exterior. For one exit alone it suffices to have (1) up to any fixed positive fraction of H, decreasing the cost allowed on Z and the constants below accordingly.

**Conclusion.** Such a geodesic cannot exist. The tests for different exits may have different orientations and exteriors. There is no simultaneous use of those exteriors. In particular this statement applies for one and two exits. For many exits, sparsity of each separate count without the sum condition is insufficient for this proof.

## 2. A cut close to the actual geodesic

For any fixed subinterval I of Z of linear length, inside a fixed trimmed interior, take all the sites at distance at least \(\epsilon H\) from I in \(G-Y\), for fixed \(\epsilon>0\). There is a cut of size \(o(H)\) separating I from those sites, allowed to include sites of I but **not** the targets. Indeed otherwise integral flow gives \(\Omega(H)\) paths disjoint except possibly at targets, starting at distinct sites of I. Trim at last I and first target visits. Omit the last edge from each. What remains consists of disjoint stems from I to different designated sites at distances at least \(\epsilon H-1\).

Apply [simultaneous shortening](simultaneous_short_access.md) in **G**, with I as base, keeping the pairs. To check the scale in that proof, the [deep-stem cut](deep_stem_cut.md) uses the \(O(H)\) logical path bound. The two resulting cuts have bounded size. In the private open parts after the cuts drop any part containing an original lost star, at cost \(o(H)\). The remaining folds have just boundedly many outside labels, with \(O(\log H)\) powers by the physical path bound. The private failed projections and the four-loss successful pieces of that proof apply without change, using [sparse logical detour](sparse_logical_detour.md) at the four damaged sites with the \(O(H)\) physical maximum. Thus all but \(o(H)\) shortened stems have \(o(H)\) steps. Since the stems are still disjoint, at most r touch Y. This contradicts the original distances in \(G-Y\).

By slow diagonal choice take the same conclusion for a radius \(o(H)\), tending to infinity. Delete the cut and keep every component in \(G-Y\) meeting a surviving site of I. Restore the cut sites adjacent to those components, the whole of I and its edges. Keep all incidences within these retained vertices. Every retained vertex is within \(o(H)\) of I in the deleted metric, and all stars there are intact apart from Y, the old losses and the restored cut sites. Add also the segment of Z between the first and last retained Z sites. The additional sites are \(o(H)\) by isometry, so mark all of them. Call the first and last Z sites of this region x,z in Z order. The region contains the full segment from x to z but no other Z site. Its edges have the actual slot expansions. All Y incidences at interior sites can be restored in the degree tests. This construction can be performed simultaneously for any fixed number of linearly separated intervals. Their enlarged regions are mutually disjoint, by isometry, and miss every protected set.

## 3. The ordinary test in one cheap region

By sparse logical detour the diameter of G is \(o(H)\). If Y is empty this finishes. Otherwise from a midpoint of Z go to Y by a shortest path of \(o(H)\) steps, stopping at the first exit y. Before y it stays within \(o(H)\) of the midpoint in \(G-Y\). Use Z from \(a_y\) spliced at the last Z hit of this route. Take test intervals well inside the half of Z between \(a_y\) and its midpoint, away from both ends of that half. Thus any x,z passage in one such region of §2 can be used on this eligible path. The ending route is disjoint from the region by isometry.

Use as many disjoint regions as needed, always a fixed number. Their maximum x,z prices **without Y** sum to \(O(H)\) by simultaneous substitution along Z. Given a sufficiently small constant \(\xi>0\), one can therefore take a region in which this maximum b satisfies
\[
                         \Omega_\xi(H)\le b\le\xi H .            \tag{2}
\]
Its Z portion gives the lower bound. All its through prices supply eligible prices below the cutoff in (1), since the held exterior costs at most \(H/100+o(H)\). Thus they number \(o(H)\).

Remove x,z and take the open component containing the interior of the Z portion. Restore x,z with just the edges from that component into them. In this graph let K be the union of all x,z paths. Every edge in K is on such a path and has maximum at most b. Every internal vertex has approaches from **both** ends of price at most b, avoiding the opposite end. Every simple logical cycle in K has physical price at most \(2b\) even taking all its slot maxima, by two disjoint approaches from x,z after adding the formal edge xz for connectivity, or inside its through block. Thus a path portion in K closed by a connection with no internal visit to that path costs at most \(2b\). An original single step costs at most b.

## 4. What remains attached to the core

Every component off K has just one joint in K by the through-core property. Discard any carrying an old or new lost star and mark the joint. This costs \(o(H)\) marks. Keep all direct incidences from internal K sites to Y. Any remaining open hanging component has full stars up to its joint and the Y sites it sees. It must see at least two different Y sites by 3-connectivity. Its joint is internal to K since we took the connected open part before restoring x,z.

For each hanging component fold its Y contacts to one vertex, keeping the joint. A duplicate or dyadic opens to a power path between different actual members of Y, possibly visiting the joint. Select just one failure per offending joint. Its open path misses every other hanging component and visits no other joint, so these paths have disjoint interiors. At each power the projection to Y is simple and dyadic-free since an equal pair or a projected dyadic would lift. It has at most \(2r\) edges by the order comparison. There are \(O(\log H)\) powers. Thus we can discard **all** failures and mark their joints, paying \(O(r\log H)=o(H)\) sites. We did not count two paths through a common joint as private.

At any successful fold the merged physical degree is two by the one-defect comparison, pruning a leaf at the joint if necessary. Thus exactly two labels occur, with one incidence each. The [chamber comparison](extremal_folded_apices.md#2-chambers-in-the-same-rigid-opening) applies at each pair. Indeed from the prescribed end for each exit use Z up to x or z, then a core approach to the joint from that end. Its cost with the prefix is at most \(H/100+b\). All proper turns from the joint to that exit through the chamber give eligible paths after that translation. Hence they have sparse ordinary count through \(0.9H\). Even at a shared joint use just one chamber at a time for this test.

For each fixed \(\lambda>0\) at most eight successful chambers per pair have a turn of price at least \(\lambda H\), by [two simultaneous turns](extremal_folded_apices.md#3-two-simultaneous-turns). This is uniform over the pairs by choosing a violating pair on a subsequence. Since \(r^2=o(H)\), discard all such chambers at a sufficiently slowly decreasing threshold and mark their joints. Direct slots from the internal K sites to Y have maximum \(o(H)\) too. For each one use the prescribed core approach and its last slot at minimum, \(o(H)\) for the latter, and require \(\xi<\alpha/4\). The eligible template then has minimum below \(\alpha H\).

Let F consist of K, its surviving hanging components and all the indicated incidences to Y, omitting Y sites with no remaining incidence. Its open part after removing x,z and the Y sites is connected. Deleting parts attached at one joint cannot disconnect the original open part. It has \(o(H)\) lost sites and the same long x,z segment. Every proper passage from x or z to Y consists of a path in K followed by a last step of price \(o(H)\), a direct slot or one whole turn in a hanging component.

## 5. Two approaches to the same suffix

Take the greatest proper price from **either** x or z to **any** Y site in F. The exit achieving it need not be tested from the maximizing end. Suppose this price is at least \(H/16\), and let the maximizing passage start at x after relabeling. Use a final portion of price t starting at a K site \(v_j\), by going back just far enough to reach \(H/256\). Write \(v_0=x,\dots,v_l\) for the K path up to the last step, and \(d_i\) for the actual cumulative price through \(v_i\). Thus
\[
             H/256\le t\le H/256+b+o(H),\qquad d_j>H/32
\]
for \(\xi\) small. All increments before the final step are at most b.

As in [the suffix tile](apex_suffix_tile.md), keep the K suffix starting at \(v_j\), its chords, and all off-path components of K avoiding z and having all their path contacts on the suffix. Keep all direct steps to Y and whole hanging components at retained sites. Take the open component of the chosen suffix after removing \(v_j\) and all Y sites, restoring its incidences to those contacts. The suffix has K steps since the last step alone costs \(o(H)\). A connection in K from any suffix site to z missing the rest of the path would extend the old prefix to an x,z price greater than b. A connection from a suffix site to an earlier site has span at most \(2b\) in cumulative physical coordinates by §3. Consequently only the first \(2b+2\) K sites of the suffix can lose stars, in addition to the \(o(H)\) prior losses. This argument also treats omitted direct edges. Every proper \(v_j\)-to-exit price is at most t by extending with the original prefix. The greatest of them equals t. Any proper passage between two exits has price at most \(2t\) by first hit from \(v_j\) in the connected open part.

The [prescribed entrance count](proper_terminal_count.md#1-statement), with the sharper \(O(r\log(2+H))\) projection term there, gives \(\Omega(H)\) prices from \(v_j\) summed over the individual exits. Indeed the terminal maximum is at least \(H/256\) and we choose \(\xi\) so small that the \(2b+2\) loss can be absorbed using the absolute count constant. This choice does not use the possibly much smaller lower coefficient in (2).

Here is the orientation check. Put i equal to the first index with \(d_i\ge d_j-4b\). This is positive and \(d_i<d_j\). Take an x,z passage in K through \(v_i\). Approaching from **either** end to \(v_i\), stop at the first \(v_h\) with \(h\ge i\). From x the first path visit has coordinate zero. From z the very first path hit has coordinate at most b, since otherwise the old prefix from x together with this z approach gives too expensive a through path. Between successive hits the positive jump is at most \(2b\) by §3. Hence \(i\le h<j\). Follow the maximizing path from \(v_h\) to \(v_j\). This is simple, costs at most \(5b\) including the approach, and sees no other site of the retained tile. An earlier visit to an off-path part of that tile in K would have required a suffix visit. The approach does not pass the other endpoint x or z.

For each exit use the corresponding end of Z, this cheap approach from its designated side and one of its tile prices. These are eligible paths, costing at most \(H/100+5b+t<0.95H\). For each fixed exit distinct tile prices give distinct tested prices. This contradicts (1), proving the bound \(H/16\) for **both** orientations and every exit. With the lower one-exit cutoff of §1, rescale the three fixed thresholds used for the tile and Z by the same factor. There are then no unmarked hanging components, so the \(0.9H\) comparison of §4 is unnecessary.

## 6. Counting the through length with independent directions

Apply the proof of [proper terminal counting §§2–3](proper_terminal_count.md#2-counting-all-the-extra-powers) to F with the **specified pair** x,z, after deleting Y for its longest physical rail. Denote this pair maximum by m. There is no need to select a largest pair among all contacts. We bound m itself and already have \(m=\Omega_\xi(H)\). Its ordinary prices number \(o(H)\) by §3.

The power-spoke bound on any proper x,z rail holds here with
\[
                    \sum_y k_y+O(r\log(2+H))=o(H).
\]
For a fixed y orient the rail from its prescribed side, x or z. Append each private power spoke to the corresponding prefix. This is a proper passage to y unless the foot was the other endpoint. Its price is below \(H/16\) by §5, and with the fixed preceding Z portion it is eligible at the original threshold. The prices for this y are distinct. An equality would close the rail gap and two spokes into a cycle of twice the larger power, or duplicate a unit edge. At the excluded endpoint at most one per power survives. All powers are \(O(H)\) by extension from one end and the true path bound between logical ends. Reversing the rail for different y does not combine physical choices.

In the cited proof, assignments to chord ends and wide or repeated returns use only x,z prices. The damaged components cost \(o(H)\) by the actual losses and the same pair count. The number of components with an exit-to-exit power is \(O(r\log(2+H))\) by fixed-power projection. The spoke bound just proved applies both on the initial rail and on the replaced rail in the final service count. The safe folds there keep the entire list of exits, and only the **absence** of a power to any of them is used for validity. These are all occurrences of the other terminal counts. The proof therefore bounds m by \(o(H)\), a contradiction.

This uses [simultaneous shortening](simultaneous_short_access.md) with the original star losses, [the folded comparison](extremal_folded_apices.md) only on genuine smaller comparisons, and two cheap entries to the **same** retained suffix when appropriate. It does not apply ordinary detour with uncharged losses at the neighbors of a deleted apex.

[Finite controls](check_geodesic_exits.py) and [receipt](check_geodesic_exits.txt) test the two entry splices and the different orientations on small weighted cores. They do not certify the asymptotic count or the extremal inputs.
