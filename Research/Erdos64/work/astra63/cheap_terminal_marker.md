# A short actual terminal path through a bounded full piece of arbitrary fixed price

31 December 2026 UTC. Written deduction from [fixed-scale support matching](terminal_scale_matching.md), the [bounded-loss distance estimate](gap_isolation.md#1-distances-inside-a-region-with-boundedly-many-exits), [vanishing gaps](vanishing_gaps.md), the marked-path transversal used in [the return cut](weighted_return_cut.md#extracting-independent-exceptions), and finite flow duality. The measure in this result is the length of a longest **arbitrary** path in the physical host. In particular, it does not impose a bound on the degrees at the cut labels. This choice of measure matters in both the nested-ear test and the final concatenation.

## 1. The statement

Let G be simple, finite, 2-connected, dyadic-free, of order at most the one-defect minimum N. Suppose its longest simple path has L edges, with \(L\to\infty\), and at most a fixed number of sites have degree below three. Specify two distinct sites s,t and at most a fixed number of further sites. Fix an integer \(J\ge1\). There is a simple s,t path of length \(o(L)\) traversing a two-contact piece U with these properties.

* U is connected and nonempty, with precisely two different outside neighbors a,b. All sites of the closed support \(U\cup\{a,b\}\) avoid the specified sites, s,t and the low sites.
* Its closed support has size at most the \(D_J\) of [fixed-price matching](terminal_scale_matching.md#1-fixed-price-matching-theorem). Its maximum open a,b transit through U is greater than J.
* Every transit through U can replace the used one in the same path.

Take as candidates **all** sets satisfying the first two bullets. Color every edge incident to their open interiors green. A simple s,t path using any green edge traverses a whole candidate, since both terminals are outside its closed support and the path cannot visit a contact twice. No packing among the candidates is needed.

There is at least one candidate for large L by the matching theorem. A path through a given green edge exists by 2-connectivity, using two disjoint approaches to its two ends. Thus it remains only to rule out a fixed \(\delta>0\) and a sequence in which every such path costs at least \(\delta L\). We keep **these same green edges of G** throughout the argument.

## 2. The recursive test and the short base

Test a connected subgraph X of G with specified terminals u,v. Let Z initially contain u,v, the originally specified and low sites present, and every site of X missing an incidence of G. Require this initial number bounded. Assume X has some green u,v path, and every such path has length at least \(\lambda L\) for a fixed \(\lambda>0\). The test starts with G and \(\lambda=\delta\). We will keep a fixed small \(\eta>0\), with \(4\eta<\lambda\).

Choose a simple u,v path P of length between \(\eta L\) and \(2\eta L\). In fact the minimum is \(o(L)\) by the bounded-loss estimate in [gap isolation](gap_isolation.md) and the maximum is at least \(\lambda L\). That estimate applies to X as a subgraph of the **same** 2-connected G, with ambient circumference \(O(L)\), at most a fixed number of lost stars, and terminal maximum \(O(L)\). Its proof of the bounded-loss statement uses just these conditions. Internal gaps are \(o(L)\) by the [connected version](vanishing_gaps.md) on X. The chosen P contains no green edge.

Here and below a proper P-ear has distinct P tips and otherwise misses P, and uses no P edge. Every such ear in X with a green edge costs at least \((\lambda-2\eta)L\), by direct substitution. There are only \(O_{\lambda,\eta}(1)\) vertex-disjoint such ears, counting the tips.

Indeed, for any collection of disjoint proper P-ears in G of cost at least h, there are \(O((1+L/h)^3)\) ears. At most \(L/h\) have disjoint closed spans, by substitution along P. Hit all spans with that many points by the earliest right endpoint algorithm. Across one such point a monotone sublist of r ears has a simple path using all r, with **unspecified ends**. Order their tips on each of the two sides so the two lists correspond, reversing one list if needed. Take the first ear, follow the rail there to the second ear, cross to the other rail and continue, alternating between the two lists. The successive rail intervals on each side have disjoint endpoints. A possible span tip equal to the hitting point causes no difficulty since the tips are disjoint. Erdős–Szekeres gives at most \(O((1+L/h)^2)\) spans per point. This argument would not be valid with an upper bound only for the u,v maximum.

Delete from X the edges of P for a transversal test, subdividing each green edge once and marking its subdivision point. By the [marked A-path theorem of Thomas and Yoo, Corollary 2.1](https://arxiv.org/pdf/2009.12230v2#page=3) with \(A=V(P)\), there is a transversal of size at most twice the maximum packing. One may also use a larger constant in this proof. Replace any chosen midpoint by either original end. Add the resulting sites to Z. Write \(Z_0\) for this enlarged, still bounded set of sites.

For each of our increasing cuts \(Z\supseteq Z_0\), let \(A=V(P)-Z\), and let T be the return core in \(X-Z\) of A. This consists of the sites in A and all sites on paths joining distinct A sites, taking the induced graph. Every component off T touching it has just one joint in T, and every T edge lies on a path between distinct A sites. These are the [block-chain properties of the return core](r2.md#the-return-core-and-a-separator-lemma), allowing isolated sites of A. Thus T contains no green edge. For the initial cut, split a path at successive P visits and use the transversal. The assertion persists since return cores shrink under increasing cuts.

## 3. Joints carrying the original color

Consider any component W of \((X-Z)-T\) meeting T by edges to its one joint x. Associate with it all edges meeting W, including its x incidences and all incidences to Z. Call it colored if one of those edges is green. Also treat each individual green edge from x in T to Z as a colored direct arm with empty W. A **label incidence** means an actual edge to Z, so two edges to one label count twice.

For \(Z=Z_0\) each colored W admits a simple x,z path through a green edge for some \(z\in Z_0\), with all interior sites in W. Indeed every W site has its entire G star in W and these exits. The component must have an exit to Z by 2-connectivity of G. Replace all its label ends by a single formal vertex and add the edge from that vertex to x. No deletion of a single vertex separates the resulting graph: the two contacts remain connected if present, and any remaining component missing both contacts after a deletion would be separated in G. This also handles deletion of a contact, since the other remains. Thus any specified edge meeting W is on an x-to-formal-vertex path. One can use vertex Menger to its ends and then that edge, with parallel edges kept distinct. The added edge cannot be on this path. Restore the actual final label. A direct arm satisfies the same conclusion.

We use the following invariant at rounds \(j=0,1,2\), beginning with the cut just made:
\[
 \begin{split}
 &\text{Each colored arm has at least }j+1\text{ label incidences.}\\
 &\text{It has a green path from its joint to a label of the original }Z_0,\\
 &\qquad\text{with no other visits to T or to the current Z.}
 \end{split}                                                     \tag{1}
\]
The reason for remembering the original labels is to keep a fixed number of targets in the flow argument, even after a large recut.

If \(|Z|=o(L)\), there are \(\Omega_\eta(L)\) distinct joints having at least one colored arm. To see this, put their set B and Z among the marked sites and retain T, Z, and the components hanging at joints of \(T-B\), with all their incident edges to their joint and to Z. Include all T edges and the edges from \(T-B\) to Z. No green edge was kept. At every site outside the new marks the original star of G is intact. In this graph a candidate of the matching theorem away from the new marks would be a genuine original candidate, since all its open stars are unchanged and the original specified sites are absent or marked. This contradicts the omission of its green edges. The matching theorem therefore gives
\[
              |P|-|Z|\ \le\ |T|\ \le\ C_J(1+|Z|+|B|).
\]
The assumption on the initial marks in that theorem is ensured by including all low sites and padding by a constant if necessary.

Of these joints, at most \(O(|Z|\log(2L))\) have an arm with at least three label incidences. Take one such arm per joint. Merge its label ends, keeping the joint and just the edges meeting W. A duplicate opens a path of length two between different actual labels. Otherwise the merged site has degree at least three and W sites are full. If x is a leaf prune it, leaving at most one deficient site and minimum degree at least two. With x of degree at least two there is already at most that one possible bivalent. The order is strictly below N since W and x miss all but at most one of the many A sites. Thus there must be a dyadic, necessarily at the merged vertex. Opening it gives a path between distinct actual labels of Z at a power price. A return to the same label would already have been forbidden. These paths have length at most L and are private off Z, since the joints chosen were distinct. At a fixed price their projection is simple by exclusion of the doubled power and is dyadic-free by lifting a cycle. It has at most \(2|Z|\) edges by the strict comparison on a minimum-degree-three subgraph. This proves the bound. Call the counted joints exceptional.


## 4. Two cuts force many short approaches

Put \(q=|Z_0|+1=O(1)\). At rounds 0 or 1 we claim we can obtain q disjoint paths in the current T from A to different nonexceptional joints of B, of total length \(o(L)\), after passing to a subsequence and allowing either round. Paths of zero length count. Trim the starts to their last visits to A. In particular the approaches miss P after leaving it.

Suppose instead at a given round the minimum total cost is at least \(\gamma L\) for fixed \(\gamma>0\), including the possibility that the paths do not exist. We give the recut. If the rank is below q, remove a separator of fewer than q sites. Otherwise use the integral minimum-cost flow from A to the nonexceptional sites of B, split at each vertex with capacity one and with unit cost on original edge traversals. There are nonnegative vertex tolls \(\theta_v\) and a number l such that every A-to-target path, with its endpoint tolls included, costs at least l after tolls, and
\[
                     ql-\sum_v\theta_v\ge\gamma L .
\]
Indeed the path formulation sends a total q units on simple paths, with vertex loads at most one. Its optimum is integral by the split network and deletion of cycles. The displayed inequalities are its linear programming dual. They include the constraint from a zero path. Thus \(l\ge\gamma L/q\) and \(\sum\theta_v\le ql\).

Put \(r=\log_2(2+L)\). Remove sites of toll greater than \(l r^6/L\). This costs \(O(L/r^6)\) sites. Any remaining A-to-target path of h edges satisfies \(h+(h+1)l r^6/L\ge l\), whence \(h=\Omega_{\gamma,q}(L/r^6)\). No target is still an A site. In this remaining graph every proper A-ear through a target has at least that length. For this test omit all P edges between A sites, which cannot occur on such an ear. All P sites still in T are in A, so the packing estimate of Section 2 applies on the original P, giving \(O_{\gamma,q}(r^{18})\) disjoint ears. Apply the same marked A-path transversal, now marking the surviving targets themselves. In the lower-rank case the initial separator already suffices.

Add to Z all sites just removed, the transversal and **all** the exceptional joints. Recompute A and T. No old member of B is in the new T. This follows by splitting paths at successive surviving A sites, and by the exclusion of target sites in A. The lower-rank cut is interpreted in the same way. The cost recurrence is
\[
                   |Z_{\rm new}|=O\big((1+|Z|)r+L/r^6+r^{18}\big).
\]
Thus even after two recuts \(|Z|=O(L/r^5)\).

Here is the proof of the increase in (1). All new cut sites are in the old T. A colored arm at a new joint \(x'\) must contain an old colored arm, possibly an old direct edge. Indeed the new core is contained in the old one, no old T edge is green, and an old hanging component can only be reached from the old core at its one joint, with old Z absent. A green edge of the new arm meeting the old Z either was itself an old direct arm from T or belongs to an old hanging component. In all cases its old joint x is still present off the new cut. An old joint deleted in the recut cannot contribute such an edge, because its open component has then lost all contact with the new core. The old joint is outside the new core by the elimination of B. Thus x lies in the new open component, which contains the old colored arm up to its final label edges. All its old label incidences still go to the cut. In particular a **new direct colored edge** is impossible.

Reach x from \(x'\) within the new arm, stopping before entering the old open component. This is possible within the old T since excursions into old hanging parts can only return to the same joint. Continue on the old green path from x to its original label. The combined path has the required privacy. There is an additional label incidence to a new cut site. In the old T take a path through x between two distinct old A sites, or use x itself if in old A. The latter is impossible, as surviving old A sites are in the new core. Following both directions from x, the old A sites at their ends are either new cut sites or in the new core. At most one direction can first leave the new open component through its single joint \(x'\). Neither direction can meet the old cut on this path in old T. The other must leave by an edge to the new cut, paying the extra incidence.

If neither round permits the short paths on a subsequence, apply both recuts with positive lower bounds on the two respective minimum costs divided by L. At round 2, (1) makes every colored joint exceptional, contradicting Section 3 since \(|Z|r=o(L)\). This proves the claim.

## 5. Two smaller tests inside the current test

For each of these q nonexceptional joints select a colored arm and a green path to its original label as in (1). Two chosen labels agree, say z. At the two corresponding joints \(x_i\) keep the approaches from distinct \(a_i\in P\), \(i=1,2\). For each joint take \(Y_i\) consisting of its W, its joint, z, and all edges meeting W in this arm except those to **other** cut vertices. For a direct arm take its one edge. This connected graph contains a green \(x_i,z\) path. It can lose incidences at no more than three sites of G: its two ends and possibly the W site at the one discarded label incidence. All original losses in X were among the sites of \(Z_0\). The two \(Y_i\) intersect only at z. In particular their approach paths are disjoint and miss the open pieces. They do not hit z.

Every \(Y_i\) has an \(x_i,z\) path of length \(o(L)\) by the same bounded-loss distance estimate. This includes the case of bounded terminal maximum. Now take **any** green \(x_i,z\) path in \(Y_i\).

* If z is on P, replace the P interval between \(a_i\) and z by the approach and this path.
* If z is off P, replace the P interval between the two starts by both approaches and both arm paths through z, using a shortest choice in the other arm.

These are actual simple u,v paths in X. They keep the green edge, and the added cost outside the tested path is at most \(2\eta L+o(L)\). The direct arm case is therefore impossible for large L. Each of the two \(Y_i\), with its specified pair, is a new test, with the same G and set of green edges and the lower bound
\[
                             (\lambda-3\eta)L .                  \tag{2}
\]
No claim that its through maximum is half the old one is needed. In particular this works when z blocks one side of the old terminal path.

## 6. A long arbitrary path by continuation through the two tests

Fix an integer \(b>2/\delta\). Take \(\eta=\delta/(20b)\) and perform the construction for b levels, passing to subsequences only finitely many times. Every test in this binary tree has its original green path lower bound at least \(\delta L/2\). The number of initially marked sites in each test is bounded uniformly by the original count plus a constant. The potentially large auxiliary cuts of Section 4 are **not** carried forward. Only the at most three lost-star sites of \(Y_i\) and the fixed global marks are needed in the new test.

From either specified terminal of a test of height h one can start a simple path of length at least \(h\delta L/2\), with no restriction on the other end. Prove by induction, starting with the trivial path. For the induction step enter P from the specified end.

* If z is off P or lies beyond both starts in this direction, go to the first start, take its approach and a green path in the first child to z. Continue in the other child starting at z.
* If z is met before both starts, go to z, take a green path in one child **backwards** to its joint, follow the reversed approach and proceed on P between the starts to the other approach. Continue in the second child from its joint.
* If z is between the starts, go to the first start and to z through the first child as in the first case.

These descriptions allow z at the entering terminal. In the second case one may take the start nearer z first. The starts are different from z as they lie outside the cut. Each new path meets the continuing child only at its entrance. In the second case, although z is its other terminal and has already been used, we must ensure the continuation will not visit it again. The next paragraph supplies the needed refinement.


Strengthen the induction assertion to avoid the other terminal if it has degree at most two **in the current test**. Neither start can be a terminal. If z is a terminal, its degree in the test is at least three, because it uses one edge on P and one distinct edge into each of the two children, neither on P. Indeed every edge of a nondirect child meets W away from P. Thus a low other terminal is not visited by any of the displayed prefixes and is not in either child. In the second case the z already visited has degree at most two in the continuing child, by the label-incidence bound at that joint. Applying the strengthened induction assertion there avoids the sole possible repetition. This proves the concatenation in every case.

At height b the length exceeds L, impossible. Hence the minimum length of a green terminal path is \(o(L)\), proving Section 1.

## 7. Fixed moduli

Fix an integer \(h\ge1\). Take J sufficiently large depending only on h. Then for every residue modulo h there is a terminal path of length \(o(L)\) in that residue. One can require that the h choices use the **same** exterior of one support of bounded size.

To check this, consider the full candidate U supplied by Section 1 and its two poles. Keep the edges meeting U only. The poles each have one or two incidences there by the strict one-defect comparison at the other pole, pruning a leaf if needed. There is no hanging component off the block chain by the same one-joint comparison. The poles may have a single unit lead at either end. After removing the leads the remaining terminal graph has both ends of degree at least two and all other sites full. If removal would otherwise create a new leaf, the original site off the poles would have degree at most two. Coincident lead ends can only give a bounded through price. Thus for \(J\) sufficiently large [the terminal runs theorem](terminal_runs.md) gives both parity runs of step two of at least h terms, shifted by the same leads. These cover all residues. Their prices are bounded by \(D_J\). Retain the used exterior and choose each price in turn. The conclusion follows.

Only a fixed h is asserted. The result does not compare L with the maximum between the two specified terminals. Long nested ears and the directed continuation in Section 6 both use arbitrary simple paths. The activated pieces have an order bound depending on J, not on L. This is a written proof relying on the upstream comparison results, not a formal certification.


[Finite controls](check_cheap_terminal_marker.py) and [receipt](check_cheap_terminal_marker.txt) exercise the two-core geometry, inherited cuts, ladder connections, continuations and pruning constants. The tests use small graphs and synthetic configurations. They do not certify the physical comparison and asymptotic arguments.
