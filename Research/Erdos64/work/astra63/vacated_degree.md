# Every sufficiently high vacated site supplies a local change

**Written finite theorem.** In the following track setting a site of logical degree at least **163** off the tracks always gives two differences of complete layout prices summing to two. There is no ratio test, shortest track requirement, order threshold or assumption of disjoint choices inside a single module.

Use a simple graph with a single marker making it 3-connected. Two real tracks P,Q lie on one actual simple cycle, closed by two caps, with a fixed pair of incoming and outgoing sites. W is a component off that cycle with no lost incidence from the marker. Every edge out of W leads to P or Q in the allowed module. Use unit edges or independent private weak intervals as in [the vacating construction](vacated_windows.md), with every simple cycle avoiding dyadics at every true choice. Allow the same-track detours and pairing exchanges through W of [the tree proof](paired_vacated_trees.md), leaving the rest fixed. Each layout closes to a simple cycle in either pairing. Write v for the designated site in W. All degrees in this theorem are logical.

## Proof by coverage

Assume the degree threshold and no two-role certificate. Use the [exact two-difference identity](two_differences.md) in place of the six-term bound throughout [the rooted test](rooted_track_test.md) and [the single-label argument](singleton_rail.md). No role count is added by using fixed flanks or by subtracting the same unchanged layout. Every unit step can be repeated. All tree counts use [the version without shortestness](no_shortest_tracks.md).

There are at least three distinct rail contacts, since deleting fewer than three sites cannot disconnect W from the rest of the cycle in the completion. If one rail supplies at most one, the single-label argument and tree count give degree at most 38. Otherwise each rail supplies at least two.

There are at most four direct rail neighbors of v by the three-spoke comparison. Reserve paths from v to two different contacts on each rail. At most four components of \(W-v\) are entered. Every other component U has the outside references required by the rooted test applied at v. Thus it is a tree with a single edge to v. There are at most 34 such trees in total.

Take any of the at most four exceptional components U. If both rails have at least two labels in U, [the mixed tree argument](mixed_vacated_tree.md) excludes two vertex-disjoint opposite-rail paths through U. The bound here is 162 after removing shortestness. By [the internal bottleneck proof](internal_bottleneck.md), U then supplies at most five neighbors of v.

For the other components [the singleton component argument](component_singleton.md) supplies at most two neighbors of v. This is a separate check because the component with v adjoined may have discarded incidences at v. The proof assumes three neighbors in that component before treating v as full, and verifies the contact condition after each vertex deletion before rerooting.

We get \(\deg(v)\le4+34+4\cdot5=58\) under the supposition \(\deg(v)>162\). This proves the stated threshold, not a threshold of 59.

## Independent check on the projected block in the internal bottleneck proof

Here is an alternative to its repeated-label rim test. Use the block X of that proof in the case of at least two distinct P labels on at least two different sites. Use its proven facts that every blank bivalent or indirect singleton needing two edges consumes the sole degree exception, and that approaches at different sites are disjoint until the rail. A blank bivalent means a site bivalent in X with no projected label.

If any site has only a single projected label, choose that label p. Use one short approach to p for **each site whose full projected set is exactly** \(\{p\}\). If only one such site exists take the approach as a fixed prefix, with that site as root c in X. Otherwise adjoin the common p and these approaches to X, getting a 2-connected graph with root p. If there are no singleton sites, choose any labelled root site c and one approach from its chosen label p as a fixed prefix.

Every remaining labelled site has an approach to a label other than p. Use one as its exit and charge its gain constant separately. There is at least one such exit away from the root in all cases. All tested paths are simple, since the p approaches use only their own sites' branches, while the exits use different branches. Each edge in the rooted block lies on a path tested by some exit, so all are bare or a unit change is already available. At most one nonroot bivalent has no exit. It can be a blank in X or the interior of a two-edge p approach, never both.

Now apply the [fixed-root classification](singleton_rail.md#classification-with-a-fixed-root) just to this 2-connected block. The proof needs only that any two nonroot bivalents without exits are not at distance two, automatic here. Its only nonbridge outcome would be a pentagon with **two** such bivalents. This proves the required contradiction independently of the rim test.
