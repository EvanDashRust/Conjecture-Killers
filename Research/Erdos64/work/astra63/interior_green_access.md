# A short adjustable ear with an interior contact on a prescribed path

31 December 2026 UTC. A short route through a marked slot in [the terminal theorem](logical_mark_pass.md) could abandon the whole of a prescribed long path. Here a short ear must touch the path away from its ends. We keep a small fraction of forbidden **starting** sites in the return core, even if they have arbitrarily large degrees. They are allowed as destinations. This avoids a logarithmic loss on this whole forbidden set.

## 1. A one-sided marked-path transversal

In a finite undirected graph take disjoint sets A and B, with \(D=A\cup B\). Mark some edges green. Consider paths between distinct sites of D with at least one end in A, no internal D site and at least one green edge. If the maximum number of vertex-disjoint such paths is k, **at most \(3k\) vertices meet all of them**. End sites are eligible for deletion. Previously forbidden edges can be omitted before the test.

First delete B provisionally. The [marked A-path theorem](https://arxiv.org/pdf/2009.12230v2#page=3) after subdividing the green edges gives a cut S of at most \(2k\) sites for the green A-to-A paths. Replace a deleted midpoint by either actual end. Work next in the original graph minus S. With B also removed take the [return core](r2.md#the-return-core-and-a-separator-lemma) T of the remaining A, including isolated surviving A sites. Every core edge occurs on a path between distinct such sites, so no core edge is green. Every component outside T touching it has just one joint x in T.

Build an auxiliary graph on T and B. Keep the T edges. Join x in T to b in B when there is a path from x to b, green somewhere, with all its internal sites outside \(T\cup B\). Include direct green edges. Any packing of disjoint A-to-B paths in this auxiliary graph lifts to a packing in the original problem. Stop at the first B and begin at the last A. The last edges lift independently, because **distinct joints use distinct outside components**. Thus Menger gives an auxiliary A-to-B cut of at most k actual vertices. Conversely every surviving green A-to-B path of the problem gives an auxiliary path on a subset of its sites. Its initial part in T cannot leave T and come back, as it would repeat a joint. Its suffix from the last T site to B must therefore contain a green edge. This proves the claim. One can also test marked vertices off D by coloring their incident edges.

## 2. Ear theorem

Use a qualified rigid opening of an ordinary derivation strictly below the one-defect minimum N, with \(M\to\infty\), in the [short logical route setting](logical_mark_pass.md#statement). Write R for the completed simple 3-connected skeleton, e for its absent marker and G for \(R-e\). Fix J. Color edges of G green, requiring every nongreen edge to have true maximum at most J. Let P be any simple logical path with \(m=\Theta(M)\) edges.

There is a fixed \(\beta_J>0\) with the following property. Take B of at most \(\beta_J m\) P sites, including both tips of each P edge whose true maximum exceeds J. Along a subsequence one of the following holds.

1. There are \(\Omega(M/\log(2M))\) vertex-disjoint proper P-ears, each with a green edge and **at least one tip outside B**.
2. There are \(\Omega(M)\) green arms from distinct P sites outside B to \(o(M/\log(2M))\) actual labels. The labels may be on P or off P. Each receives uniformly diverging multiplicity. The arms meet P only at the ends indicated and are private except for their receiving labels, none of which is a start.

In either case the selected paths have \(o(M)\) logical edges and \(o(M)\) true minimum cost uniformly. A proper ear meets P only at two different tips and uses no P edge. If an arm ends on P it is a proper ear. Two arms to the same off-P label combine to a proper ear, with **one** visit to that label. The bounds are along sequences and all prices are for real slots.

In particular if only \(o(m)\) P edges exceed J, add strips of \(\lfloor\beta_J m/4\rfloor\) sites at both ends to the protected B sites needed above. Replacing one interval by such an ear preserves at least this many original P steps in total on the two outside parts.

## 3. Keeping the protected sites out of the fold

Let k be the maximum packing of green proper P-ears with at least one tip outside B, with no length restriction. Every simple path in G has \(O(M)\) edges by [clipping](clipped_routes.md#3-terminal-length-without-a-logarithm). Thus for fixed \(\delta>0\) the [stabbing and two-order count](deep_stem_cut.md#1-two-packing-facts) bounds the disjoint packing of such ears of length at least \(\delta M\) by a constant. This gives the first alternative by diagonal selection if k is sufficiently large along a subsequence.

Assume now \(k=o(M/\log(2M))\). In G without the P edges apply §1 with \(D=V(P),\ A=D-B\). Put the cut and both marker ends in Z, so \(|Z|\log(2M)=o(M)\).

Use the return core T on **all** \(D-Z\) in the graph with Z and the P edges removed. Let U consist of the components of \(T-B\) meeting \(A-Z\). Every T edge with at least one end in U is nongreen. Indeed the edge lies on a proper path between surviving D sites, splitting a core witness at consecutive contacts. If neither is in A, reach the interior of this path from A in U, starting at the last A site and stopping at first hit. Such an interior site exists by the endpoint in U. Continuing in the direction using the edge gives the required one-sided path. In the same way **every site of U off D is on such a one-sided path**. If a first hit differs from the designated site, choose the direction toward that site.

Take all components W off T in the undeleted graph of this test with joint x in U, keeping all edges meeting W, including to Z. Include individual non-P edges from U to Z as direct arms. A component arm is colored if any of its edges is green, and a direct arm if its edge is green. Write F for the set of joints in U with at least one colored arm. The disjoint linkage rank in U from \(A-Z\) to F, with trivial paths allowed, is \(\Omega(M)\).

Indeed take a minimum vertex separator Y for this linkage. Let V consist of the components of \(U-Y\) meeting \(A-(Z\cup Y)\). No site of V is a colored joint. Keep V and all Y, B and Z sites. Restore all original incidences at V, including every hanging piece touching V with its edges to Z. This uses only nongreen T edges, nongreen arms and P edges of maximum at most J. In fact an off-P-edge step within T from V can go only to V, Y or B. All P sites outside the marks \(Y\cup B\cup Z\) already belong to V, and no P edge of maximum above J touches V. The unmarked sites have their full R stars. Apply [marked slot loss](marked_slot_loss.md) at the fixed cutoff with constant \(C_J\). This gives
\[
                 m+1-|B|-|Z|-|Y|\le C_J(1+|B|+|Z|+|Y|).
\]
Choose \(\beta_J<1/(4+4C_J)\). This proves the rank bound by Menger. No bound on the number of edges from B to the kept region was used.

As in [the fold at a colored joint](logical_mark_pass.md#proof), all but \(O(|Z|\log(2M))\) joints of F have at most two label incidences on each colored arm. For clarity, labels here are **only Z**. Each W sees its joint and Z alone. Merge the Z ends of an arm with at least three logical label incidences. Its full restoration is strictly below N. A duplicate or the forced dyadic gives a private power opening between different original labels of Z. The power is polynomial in M by the arbitrary-path bound on true maxima in the cited proof. Taking one arm per joint, the fixed-power projection costs at most twice the number of labels. We call the joints charged here exceptional.

## 4. Simultaneous shortening without exposing a protected incidence

Take a linear linkage as just obtained, omitting exceptional destinations. Trim at last starts on A. The paths are now disjoint stems to prescribed joints in T, with no further visits to P, allowing trivial stems at joints on P. In the original graph G remove only \(Z-D\) so the whole P is intact. Minimize the total logical length for the same starts, destinations and pairing, still forbidding any later P hit and retaining disjointness.

The [simultaneous shortening theorem](simultaneous_short_access.md#1-statement) applies since \(|Z-D|=o(M/\log(2M))\). Thus all but \(o(M)\) stems have \(o(M)\) steps. The new stems automatically avoid \(Z\cap D\), as they start outside Z and meet P only initially. Hence they actually avoid **all** of Z and use no P edge. They stay in T, because they connect sites of T and could not leave and return through a single joint. They cannot meet B. In particular shortening did not spoil any of the private hanging arms, even though these were not deleted for the shortening theorem.

At each reached joint x take a colored arm. It admits an x-to-z path with a green edge for some actual \(z\in Z\). Indeed the [merged-label argument](cheap_terminal_marker.md#3-joints-carrying-the-original-color) uses 2-connectivity of G and the fact that each W star is present up to its exits. No removed P edge touches W. Restrict to x and z, W and the edges meeting W except incidences to other labels. At most three sites of this connected test are missing R incidences, namely the two terminals and at most one extra site by nonexceptionality. It still has a green passage, hence one of \(o(M)\) logical steps by [short logical activation](logical_mark_pass.md#statement). A direct arm uses just its one edge. The estimates are uniform by the countersequence test.

Attach these arms to their stems. Different joints use different W and no marked label lies on any stem. The true minimum on each resulting path is \(o(M)\) by [short minima](shadow_prices.md#6-short-physical-minima). Discarding labels with too few arrivals still retains linear size since \(|Z|=o(M)\). This proves the second alternative.

The conclusion says nothing about traversing all labels on one terminal path. A single repeated receiver cannot be treated as many separate sites. Nor is a short path required to have bounded price at its **maximum**.

[Finite checks](check_interior_green_access.py) and [receipt](check_interior_green_access.txt) concern the one-sided hitting construction and the eligible region in the core. The price and uniform asymptotic comparisons use the written inputs.
