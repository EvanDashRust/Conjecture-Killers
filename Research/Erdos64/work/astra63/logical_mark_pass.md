# Short passage through some large slot in a qualified opening

31 December 2026 UTC. A logical variant of [short activation](cheap_terminal_marker.md) useful before an actual price descent. No bound on physical volume is required. The color here is assigned to a logical slot, not to an edge in its physical interior.

## Statement

Use one qualified rigid opening of an [ordinary derivation](shadow_prices.md#1-results-and-scope) below N, with common M tending to infinity, completed skeleton R and unavailable marker e. Let F be a connected logical subgraph with two distinct prescribed ends and with at most k sites missing an incidence of R. Color some of its edges green, requiring only that every nongreen slot have true maximum at most a fixed J. Suppose some terminal route in F uses a green edge. For fixed k and J there is such a route with **\(o(M)\) logical steps**. Its true minimum cost is \(o(M)\) by [short minima](shadow_prices.md#6-short-physical-minima).

In particular one may designate as green all slots exceeding J, and delete any one additional edge g besides e. Any surviving green edge is on an e-terminal route since \(R-g\) is 2-connected. This does not assert cheap access to an arbitrarily prescribed single green edge among others with unbounded maxima.

## Proof

Here are all changes required to the [short-activation proof](cheap_terminal_marker.md). Work throughout on logical test graphs with their actual full slot menus. By [route clipping](clipped_routes.md#1-scope) every **arbitrary** simple logical path in R minus e has \(O(M)\) edges and by [near-linear pricing](clipped_logical_distance.md#1-statement) its true maximum is \(O(M\log^C(2M))\). Write L for the greatest arbitrary logical length. A failure gives \(L=\Theta(M)\) and a lower bound \(\delta L\) on each logical green terminal route. Fix the bounded recursion depth and small \(\eta\) in the cited proof with scale L. The initial test has k lost stars and each subsequent test at most three, measured in R. Include e ends whenever present among the lost stars.

In a test with lower bound \(\lambda L\) on green logical length, some physical route has price at least \(\lambda L\). By [logical mesh](circumference_mesh.md#3-descent-and-scope) choose a physical terminal price in \([\eta L,2\eta L]\). The projection P cannot use green and hence has logical length in \([\eta L/J,2\eta L]\). Every use of the lower bound on P needs only \(\Omega_{\eta,J}(L)\). Every substitution, shortening and disjointness test henceforth is logical. The marked return transversal, using the logical L, gives a bounded initial cut \(Z_0\). All original lost stars and test ends are in this cut. At a recut use the shrinking return core T, and call a hanging component W at its unique joint x colored if an edge meeting W is green, including edges to the cut. A green edge directly from T to the cut is also a colored arm. Write B for the colored joints.

A colored W has a green x-to-label path, in the logical graph. For the initial cut add a formal merged label and a cap edge to x. Every W star is intact and the capped graph stays connected after a single deletion by 2-connectivity of R. Indeed any component away from the surviving contacts would have been isolated in R. Find the path through a specified green edge by two disjoint first-hit approaches or the direct incidence, and restore the final label. This argument needs no physical dyadic inference. The invariant under the two recuts is exactly [short activation, Section 4](cheap_terminal_marker.md#4-two-cuts-force-many-short-approaches), retaining a route to an original label and gaining a **logical** label incidence at each recut.

If \(|Z|=o(L)\), then \(|B|=\Omega(L)\). Retain T with Z and every hanging component at a joint outside B including edges to Z, and all direct edges from \(T-B\) to Z. Mark \(B\cup Z\). All retained edges are nongreen. All other logical sites have intact R stars and hence full physical stars. Any set of unmarked sites with at least three sites outside has three distinct logical neighbors outside by 3-connectivity of R. The expanded graph is simple, dyadic-free and below N. Apply [marked slot loss](marked_slot_loss.md) at cutoff J to obtain
\[
             |P|-|Z|\le |T|\le C_J(1+|Z|+|B|).
\]
This controls B even if the interior order of a single colored attachment is very large.

At most \(O(|Z|\log L)\) joints have some W with three or more logical label incidences. Select one such W per joint and expand just its edges to x, its interior edges and its edges to Z using whole true slots. Identify all its label ends. The merged site has degree at least three unless a duplicate is present. W sites and slot interiors have full physical stars. Prune x if a leaf. The resulting simple graph has minimum degree two and at most one bivalent. Its order is below N. Thus each record supplies either a duplicate or a forced physical dyadic which opens at the merged site. This gives a true power path of length at least two between **distinct** labels. With actual labels restored the path uses whole slots on a simple logical path. Its price is bounded by \(O(M\log^C(2M))\) as above. At a fixed power the projections are simple and dyadic-free by disjointness off Z, hence have at most \(2|Z|\) edges by strict comparison. Summing over the \(O(\log L)\) possible powers proves the exception count.

The two short-approach rounds of the cited proof now apply without alteration. They use the bounded \(Z_0\), the last two counts, integrality and duality for logical paths, and the global logical L in the recut. At the resulting two private children, retain only W with x and the designated label z at that joint and omit incidences to the other labels. Each has lost stars at its ends and at most one additional site. The shortest child passage has \(o(M)\) logical edges by [clipped distance](clipped_logical_distance.md#1-statement), including after this omission. The simple logical lifts through the two children and the continuation avoiding an already visited low pole use just the logical degree bound of two at z in the continuing child. Hence [the same contradiction by a long arbitrary path](cheap_terminal_marker.md#6-a-long-arbitrary-path-by-continuation-through-the-two-tests) holds in this one opening. This proves the lemma.

All bounds used here are qualitative written implications of the cited results. In particular the use of physical mesh at bounded logical damage is before making the larger cuts in each test. No control of its mesh on a graph formed by merging labels is needed.


## A bounded number of compatible expensive encounters on any short descent

Use a **proper** ordinary occurrence at the top, with its genuine exterior of price \(O(M)\). At a step to a raw child X inside slot g define its movement U as the entire menu of added costs compatible with passing through this child, omitting X itself. The actual two outer joins, other terms and all admissible terminal routes through g are included. This definition need not select a maximizing child. Put \(t=\max U\). Fix \(\lambda>0\).

Suppose an actual descending chain from this top has total movement minima at most \(C M\), with C fixed. Count the steps at which

* \(t\ge\lambda M\) and \(\min U=o(M)\) uniformly, and
* the step uses a rigid or parallel opening as above.

There are only \(O_{\lambda,C}(1)\) such steps. In particular this applies when the selected child lies on a short logical terminal route but has a compatible sibling of maximum at least \(\lambda M\) accessible only on some other route.

Here is the proof. Every individual counted step has
\[
                 |U|-1\ge c t,\qquad \gcd(U-U)=1.
\]
For the linear bound use [ordinary two tracks](ordinary_two_tracks.md#5-conclusion-and-ordinary-movement-menus) and its flanks. That argument applies without assuming maximization of the parent price, since it uses the maximum of the movement **conditional on this g**. Explicitly, with no incompatible nonbare slot, use its §1 for the two tracks and add the flanks. With an incompatible nonbare slot, use the two independent shore turns with at most three low vertices each, as in [the three-edge test](general_pole_geometry.md#nonplain-steps-and-the-possible-third-edge). In parallel just use the true flanks. Each nontrivial shore contributes a unit change, as does every raw sibling in g or a compatible slot. At a rigid node with no such variation, g is the only nonbare slot. Indeed an incompatible nonbare slot would give at least one nonsingleton shore. With g deleted, [bare loss](embedded_loss.md) at the at most four damaged sites bounds the skeleton order absolutely, so t would be bounded if g had no raw sibling. The parallel case with no raw sibling also has bounded t. Thus the unit change holds.

The gaps of U are bounded by \(C_1 M\). At any one logical route independently raising all raw terms other than X from their minima to maxima gives internal gaps at most the common \(K=O(M)\). All route minima are \(O(M)\) by [clipping](clipped_routes.md#1-scope) and [short minima](shadow_prices.md#6-short-physical-minima) on the constantly many exceptional positions. The same estimate covers a dipole. Taking the union of these route families gives the asserted gap bound. Since the selected minimum is \(o(M)\), we have \(t-2\min U\ge t/2\).

Freeze each uncounted step at its minimum, and the final raw at minimum \(o(M)\). The counted movements are independent on one actual root transit. With the fixed exterior, their sum translated by \(O_C(M)\) consists of genuine cycle lengths. The [independent list bound](clipped_routes.md#2-simultaneous-independent-pieces) with cap \(C_1 M\) now bounds the number above this cap, and the sum of all other maxima by \(O_C(M)\). This proves the claimed absolute count. A compatible sibling means a different raw term on the same or some other terminal route through g. A simultaneous short route through both terms is unnecessary.
