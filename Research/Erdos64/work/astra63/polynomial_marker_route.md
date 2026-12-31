# Short routes to a prescribed class of slots with a power saving

31 December 2026 UTC. This makes the recursion of [logical marked access](logical_mark_pass.md) quantitative using [the finite logical edit result](quantitative_strip_partition.md). It is important that the loss in number of missing stars resets at every split. This does not give a cheap route through an arbitrarily prescribed *single* slot when many other slots can be large.

## 1. Result

Use a rigid opening \(G=R-e\) of an ordinary derivation strictly below the one-defect minimum N. Let M be the maximum opened logical circumference throughout this derivation, increased to at least three, and let w bound its starting interval width. Assume \(0<\epsilon<1/8\) fixed, \(w\le M^{1-\epsilon}\), and put
\[
                 \alpha=\epsilon/10^6 .
\]
Color any logical edges of G green, requiring only that **all nongreen** edges have true slot maximum at most a fixed J. All references to green are to these original edges with their true slots.

Let X be a connected logical subgraph, with at most a fixed number of sites missing any star incidence of R. Specify two different sites u,v such that the whole physical u,v menu in X lifts, up to one fixed translation, to the starting price set. Suppose some u,v path in X uses a green edge. Then one such path has
\[
                   O_{\epsilon,J}(M^{1-\alpha/2})              \tag{1}
\]
logical steps. The threshold may also depend on the fixed bound on missing stars. By [rank transfer](rank_transfer_mesh.md#5-quantitative-consequence) the same order holds for its physical minimum when X is G and the ends are the marker ports. This last assertion is also true if the path between those ports avoids one more specified slot.

## 2. Logical mesh inside the recursive tests

We record why [the quantitative logical shortening theorem](quantitative_strip_partition.md#1-result) still holds for these X,u,v, requiring no extension of any other terminal pair. In particular their internal gap bound in logical lengths is \(\lceil M^{1-\alpha}\rceil\) for all large M. Here M always denotes the common original bound. This remains true if the fixed bound on damage is increased to three.

First, \(L=O(M)\) for the longest arbitrary logical path, the slot maxima are polynomial in M and \(\operatorname{diam}(G)=O_\epsilon(M^{1-\epsilon}\log^3(2M)+M^{2/3})\), by [width rank](width_rank_budget.md) and [global diameter](unbounded_fan_diameter.md). Each site of X is within this last bound inside X of a damaged site: follow a shortest route in G to a marker end and stop at the first missing edge or that end. The balls of this radius about all damaged sites cover X, and their intersection-or-adjacency graph is connected. Thus at bounded damage the same diameter order holds inside X. This is the bounded-mark case of [visible cuts](visible_cuts.md); see also [connected exterior pieces](exterior_levels.md) for larger cuts.


The [finite strip partition](quantitative_strip_partition.md) uses just this diameter estimate, the logical length bound and the opposite pair test. Here are all changes to [opposite pair exclusion](opposite_strip_exclusion.md).

* In the stem cut work in X, using the prescribed path and the open crossing E there. Omit from comparisons any hanging part with an originally damaged open site or a damaged joint. The joints and parts are distinct, costing only boundedly many discards. Every remaining open part has all original stars including its contact incidences. The near-quadratic test on a surviving three-contact part still uses its actual exterior in G, not in X. The estimate that brings a target to one of those three contacts follows by a shortest path in X to the base. There is no hidden access via omitted incidences, since every edge out of a remaining part leads to one of those contacts.
* Each isolated \(G_j\) therefore retains the original open-damage estimate plus a fixed constant. Include any such damaged open site in the off-rail cut before using mixed tests. The number of affected disjoint crossings changes by at most that constant. The rank-coordinate and clipping arguments there are unchanged, since all ordinary retained interior stars are full in R after restoration. The one-joint comparisons once more use actual outside approaches in G when called for. The missing-label test on a hanging part uses the indicated path between u,v in X and hence the same translated menu bound. Its use of [sparse thinness](fan_thinness.md#8-sparse-damage-and-auxiliary-terminals) permits auxiliary terminals. The interval and short-rung comparisons require the route through E and the original P in X only, so all tested end prices still lift.
* Finally the prescribed ends and all end changes in the finite partition are in X. No new marker edge has to be a real edge between u,v.

This proves the required uniform mesh. For contradiction in §1 it actually suffices to find a path in a stated intermediate interval inside the mesh, not to keep any of the shorter path's logical edges.

## 3. Choosing the intermediate length and the depth

Fix \(L_*=C_L M\) with \(C_L\ge1\) an upper-bound coefficient for the length of any simple logical path. Put
\[
  \nu=\alpha/2,\quad U=C_* M^{1-\nu},\quad
     b=\lceil4L_*/U\rceil,\qquad h=\lfloor U/(20b)\rfloor .
\]
Choose \(C_*\) so large that \(h\ge 4\lceil M^{1-\alpha}\rceil\) eventually. This works since \(h\sim C_*^2 M^{1-\alpha}/(80 C_L)\). Also \(b=O(M^\nu)\) and every bounded-damage test in §2 has minimum below h for large M. Assume every green path at the initial terminals has length at least U.

Construct the two child tests of [short activation](cheap_terminal_marker.md#5-two-smaller-tests-inside-the-current-test) to depth b. A node at depth i has these data:

* a connected logical subgraph with damage bounded by the larger of the initial bound and three;
* two distinct sites, all of whose simple-path prices in the test lift after one translation;
* existence of a path between the sites with a green edge, every such path having at least \(U-3ih\) logical steps.

This is at least \(U/2\) throughout. In particular each node before depth b has a nongreen terminal path P of length between h and \(2h\) by §2. All counts in constructing the children use this one path. Every P-ear through a green edge has length at least \(U/2-2h>U/4\) since substitution is permitted. The elementary packing charge of [the initial cut](cheap_terminal_marker.md#2-the-recursive-test-and-the-short-base) is \(O((1+L_*/U)^3)=O(M^{3\nu})\). Apply the marked-path transversal there after deleting the P edges for the cut calculation, subdividing green edges once and replacing each cut midpoint by an endpoint. Include every damaged site and both test ends in this cut \(Z_0\). Thus
\[
                           |Z_0|=O(M^{3\nu}).
\]


## 4. The two recuts with a growing target count

Use \(Z\supseteq Z_0,\ A=V(P)-Z\) and its return core T off Z. All edges of T are nongreen. A colored arm is a hanging component at one T joint with its incidences to that joint and to Z, at least one edge green; a direct green edge from T to Z is also allowed. Use exactly the invariant of [the two-recut argument](cheap_terminal_marker.md#3-joints-carrying-the-original-color). At round \(j=0,1,2\) a colored arm has at least \(j+1\) label incidences and a green route from its joint to an **original** \(Z_0\) label, otherwise off T and Z. At round zero this follows by merging its label ends formally and completing the two terminals by a temporary edge, as in [logical marked access](logical_mark_pass.md). This is a connectivity test, using full stars outside \(Z_0\). The temporary edge is not priced.

If \(|Z|\log(2M)=o(h)\), [marked slot loss](marked_slot_loss.md) gives \(\Omega_J(h)\) distinct colored joints by removing the colored pieces and marking their joints and Z, as all nongreen slots have maxima bounded by J. Joints having any arm with three or more label incidences are exceptional and number \(O(|Z|\log(2M))\) by the [power-opening projection](logical_mark_pass.md#proof). These use actual slots and full stars at the open sites. In particular the third round is impossible under this cut bound.

In each of the first two rounds ask for
\[
                          q=|Z_0|+1=O(M^{3\nu})
\]
disjoint paths in T from A to different nonexceptional colored joints, of total logical length at most h. Zero-length paths are allowed. The recut if this fails is as follows. At rank below q use a vertex cut of size below q. Otherwise use the [minimum-cost flow dual](cheap_terminal_marker.md#4-two-cuts-force-many-short-approaches) with vertex capacities including the ends. There is a common \(\ell\ge h/q\) and nonnegative tolls of sum at most \(q\ell\) such that every such single path, adding its vertex tolls, has cost at least \(\ell\).

Remove vertices of toll exceeding \(\ell/M^{9/10}\). This costs at most \(qM^{9/10}\) sites. Every remaining A-to-target path of length l satisfies
\[
             l+(l+1)\ell M^{-9/10}\ge\ell,\qquad
                      \ell\gtrsim M^{1-5\nu}.
\]
In particular \(l\gtrsim M^{9/10}\), and no surviving target is itself an A site. Mark those surviving targets. A disjoint packing of remaining A-ears through the marks has size \(O(M^{3/10})\) by the same elementary packing estimate. Apply the marked-path cut once more. In either case put the new cuts and all exceptional joints in Z. No old colored joint belongs to the new core. Indeed any path in the old core through a surviving nonexceptional one between new A sites could have been trimmed about that mark.

The cost at each recut is
\[
             |Z_{\rm new}|=O\big((1+|Z|)\log(2M)+M^{9/10+3\nu}\big).
\]
Hence through round two \(|Z|\log(2M)=o(h)\). The invariant advances for the same reason as in the cited proof: a surviving colored arm contains an old colored arm, with its old joint now outside the new core, as the old core had no green edge. The old label route can be prefixed inside the retained old core. A path in that core through the old joint to two distinct old A sites supplies a new-cut incidence, since only one direction can pass through the new joint. The old joint cannot be a surviving old A site outside the new core. Thus the extra incidence and the original label witness are both retained. These steps do not use a constant bound on q. The impossibility of the third round forces the requested short paths in one of the first two.


## 5. Uniform children and the path bound

Trim the found paths at their last visits to A and use any corresponding green route to an original label per target. Two routes reach the same label z. Use their two arms individually as in [the original child construction](cheap_terminal_marker.md#5-two-smaller-tests-inside-the-current-test), retaining the open arm with its joint and z and just the incidences to these two sites. There are at most three damaged sites in each child. All old damage was in \(Z_0\), and a nonexceptional arm had at most two incidences to Z. The children meet only at z. Their accesses of combined length at most h meet P just at their distinct starts and otherwise miss both children except at the respective joints.

If z is on P a single arm traversal inserts between the two sites. Otherwise both traversals can be used together via z. Thus the whole menu of each child separately has a common translation into the parent menu, using any fixed price on the mate when needed. The logical minimum in each child is \(o(h)\) by the bounded-damage distance estimate in §2. A direct edge causes no difficulty for this estimate.

To test the length of an arbitrary green traversal in one arm, use the shortest mate if required. The new path in the parent contains green, and besides the tested traversal costs at most \(2h+h+o(h)\). More precisely the two rail portions used together cost at most \(2h\). To retain a bound \(3h\) without the error, choose P originally in \([h,3h/2]\), which §2 permits by \(h\ge4\lceil M^{1-\alpha}\rceil\). Then the total additional cost is at most \(3h\) eventually. This gives the child lower bound of §3. It also excludes a direct-edge child since its green length would be one.

All constants and eventual bounds are uniform over the tests with this fixed damage allowance: the geometry and width bounds are those of the single original derivation. There is no subsequence choice at a variable collection of recursive nodes. Consequently the indicated tree exists to depth b on every sufficiently late hypothetical example.

The [continuation proof](cheap_terminal_marker.md#6-a-long-arbitrary-path-by-continuation-through-the-two-tests) gives one simple path of length at least \(bU/2>L_*\). We recall the avoidance point. Starting at either parent end, if z is not on P or comes after both starts, use the first access and its green child to z, continuing in the other from z. This also works with z between the starts. If z comes first, take it and the first child backwards, its reversed access, the rail to the second start and its access, and continue from that second joint avoiding z. The entering label z has at most two incident edges in the second child. The induction can always avoid a nonstarting terminal of degree at most two: it cannot be a start, and if equal to z it would have at least three parent incidences, one on P and two to the children. This verifies the needed simple concatenation without a repeated hub, even at growing depth.

This contradiction proves (1), with all path lengths for the construction measured only in logical edges. The criterion for a slot to be uncolored concerned its actual physical maximum. No cost comparison on the temporary merged graph was used in the final route.
