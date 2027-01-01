# At each star almost every incidence has a bounded adjustable return

1 January 2027 UTC. This forces a prescribed starting edge and an adjustable physical two-terminal region onto the **same simple cycle**. The estimate is uniform over the degree distribution of all other vertices. It combines the [physical section theorem](../section_packing.md), the [marked-path transversal](../../astra63/cheap_terminal_marker.md#2-the-recursive-test-and-the-short-base) and two separate closures at shared labels. The order constants from the physical section theorem are unevaluated. The argument does not assert a single cycle using three edges at one vertex.

## 1. Result

Let G be either order minimum, of order n. The single-center result does not need an edge tie-break. There is at most one degree-below-three site and the [one-defect minimum](../../astra63/terminal_comparison.md#exact-reduction) N satisfies \(n\le2N-1\). Fix positive integers \(J,r\). An adjustable return for an edge e at y is a simple cycle through e with r pairwise vertex-disjoint ordinary physical bodies, each of maximum transit price at least J, disjoint from y. Each can use any of its actual terminal paths, independently on that cycle with the same exterior including e. In particular they provide an interval of width r using [unit changes](../../astra63/spare_unit.md). Count the **whole support**, including all alternatives, when bounding order.

For some absolute \(s>1\) the following hold.

1. At every y in a sufficiently large minimum, the number of incident edges with **no** adjustable return of order at most L is \(O_{J,r}(n L^{-s})\), simultaneously for all \(L\ge1\). Consequently the minimum such return orders \(a_e\) satisfy
   \[
                            \sum_{e\ni y}a_e^w=O_{J,r,w}(n)
                                      \qquad(0<w<s).            \tag{1}
   \]
2. Given **any** m selected incident edges at y, there is a family of t adjustable returns, \(m=O_{J,r}(1+t)\), with distinct selected starting edges. One of two conclusions holds for the whole family. Either they are disjoint except at y, or each cycle has a second contact z, with disjointness off y and the set of all such z. In this second case the contacts can repeat across cycles, but each individual cycle uses just one. It has two independent adjustable portions, one on each y,z passage, and both spokes at y are selected.
3. In that same family the number of supports above L is \(O_{J,r}(n L^{-s})\). In particular for \(m\ge\alpha n\) at sufficiently large n one gets \(\Omega_{J,r}(\alpha n)\) cycles on \(O_{J,r}(\alpha^{-1/s})\) sites each. With maximum degree at most \(\Delta\) off y one can require disjointness except at y at a further loss of order \(\Delta\) in the count.

The [simultaneous moment estimate](shared_spoke_moment.md) then charges all but a bounded number of incidences per center together. Section 7 also treats a prescribed family of many sparse centers. No conjectured interval ratio or half-density is used.

## 2. The bound needed only at neighbors of the labels

Use [physical section packing](../section_packing.md#1-statement) at \(J,\max(3,r)\), with constants \(A,D\). Increase A to at least two. A usable W in G is an ordinary two-port body of order at most D supplied by that theorem, with all nonport stars full in G. In particular there is a simple terminal traversal with r disjoint copies of a single ordinary body of maximum price at least J, with all choices independent on that traversal.

Take H any nonempty set of sites. Put \(F=G-H\), \(T=N_G(H)\setminus H\). Color green each F-edge incident with a nonport of **any** usable W disjoint from H. Let X be an induced subgraph of G containing H, with z marked sites including H, original low sites present and all sites having lost an incidence. Suppose X contains no usable W avoiding the marks. Then for a constant \(A_0\) depending only on A,
\[
                      |T\cap V(X)|\le A_0(1+z).               \tag{*}
\]
This bounds just the actual neighbors of the labels. Long serial chains consisting of small ordinary blocks need no charge.

Indeed let \(\mathcal B\) consist of the blocks of X containing at least one site of H, including bridges, omitting isolated vertices. Every site on the left of (*) belongs to a block on this list, via its edge to H. In each such block B mark all the old marks there and all articulation sites of X belonging to B, obtaining \(z_B\) marks. Every other site retains all its G incidences in B, so has degree at least three. In a nonbridge B the physical section theorem gives
\[
                         |B|\le A(1+z_B+|B|/N).
\]
Otherwise a nonempty packing in B off its marks would give a usable W in G avoiding H, with all nonport stars unchanged and its green edges inside \(X-H\). The estimate holds trivially for a bridge.

In all the ordinary incidence trees of blocks and articulation sites the total number of leaves of nonsingleton trees is at most \(z+4\). Every end block needs a marked site away from its joint or has order at least N by the one-defect comparison. A leaf bridge with an unmarked private tip is impossible. There are at most four large blocks since the total order of all blocks is at most \(2n\le 4N\). Thus the summed branching degrees are at most \(3(z+4)\). Each H site belongs to at most two blocks unless a branching articulation, proving \(|\mathcal B|\le 2|H|+3(z+4)\). For the selected blocks the total mark count is at most \(z+2|\mathcal B|+3(z+4)\), charging private marks once and counting all articulation incidences by block degrees. This proves (*) with \(A_0=100A\), for example. The argument uses the block estimate at its stated order, allowing a block larger than N.

## 3. Actual traversal and disjoint substitutions

A nonport of a usable W off H cannot be in T, since every G neighbor lies in W. Thus any simple path in F between distinct T sites using a green edge must traverse its corresponding W between the two different ports. No excursion through one port and back can occur. A possible direct port edge was not colored green on the strength of W alone. The exterior stays fixed for all the simultaneous choices.

If two vertex-disjoint paths of this kind use green edges, **their selected closed supports W are disjoint**. Both ports of either W are visited by its path. The other path cannot meet those ports or enter its interior. Therefore each W avoids the other path and in particular both ports of its W. An intersection would now let one connected W go from its own path to the other's interior without passing an entrance port, impossible. This works even if a W interior is disconnected. Consequently choosing all alternatives after the packing does not lose the disjointness in F.

## 4. A transversal with prescribed starting terminals

For \(R\subseteq T\), let p be the maximum number of vertex-disjoint simple paths in F starting in R, ending in T at a different site and using a green edge. Other T sites are allowed internally. There is a set S of at most \(3p\) vertices hitting all such paths.

Here is a two-step hitting argument using [Thomas–Yoo, Corollary 2.1](https://arxiv.org/pdf/2009.12230v2#page=3). First hit all green paths between distinct R sites with a set \(S_0\) of at most \(2p\) ordinary vertices. Subdivide each green edge once, take R as the endpoint set and the subdivision vertices as the visit set. A selected subdivision vertex can be replaced in the hitting set by either old end. A path with internal R sites can be split at these sites to find a green segment.

In \(F-S_0\) let J' be the induced graph on \(R-S_0\) and all paths between distinct sites of \(R-S_0\). Every edge of J' is on such a path. Every component outside J' meets it at at most one joint. These are the [return-core properties](../../astra63/r2.md#the-return-core-and-a-separator-lemma), also seen from the minimal block-incidence subtree on the retained terminals in each connected component. In particular no J'-edge is green.

Call x in J' eligible if a path from x into one of its hanging components reaches T, misses J' thereafter and has a green edge. Any mutually disjoint paths in J' from \(R-S_0\) to different eligible x, allowing zero paths, extend separately into the respective components. They give a packing counted by p. Distinct x cannot use the same component. By vertex Menger there is a set \(S_1\subseteq V(J')\) of size at most p killing all such approaches. With \(S=S_0\cup S_1\), **no** green R-to-T path remains in \(F-S\). Indeed such a path cannot leave J' and re-enter at a different site, and its last J' site would have to be eligible if the green edge were in a final hanging part.

In those components of \(F-S\) containing a surviving R site take the entire return core on **all surviving T**. Include also isolated T sites in these components. Write K for the induced graph on this set. It has at least \(|R|-3p\) sites and no green edge. For the latter assertion any edge on a T-to-T path in such a component can be used on an R-to-T path. Join a surviving R site to the former path at first hit and follow whichever of its two directions contains the specified edge.

## 5. Exits to the transversal without paying its degrees

Assume now that G is 2-connected. A component V of \((F-S)-K\) meeting K has exactly one joint \(x\in K\) and contains no T site. It has an actual incidence to S, since otherwise x would disconnect G. Every edge meeting V within \(G[V\cup\{x\}]\) is on a simple x-to-S path whose interior is in V. Indeed append a formal sink adjacent to the S-neighbors in V, and add the edge from x to that sink. The completion is 2-connected. Removing x or the sink leaves the connected V attached at its other end. After an internal deletion every surviving component in V still contacts x or the sink by 2-connectivity of G. An actual edge of the indicated kind can therefore be used together with the formal edge on a simple cycle. Open at the formal edge and restore the final incidence to its actual label of S. This argument, as in [the one-exit test](../../astra63/cheap_terminal_marker.md#3-joints-carrying-the-original-color), never travels through a merged label.

For this step call such an edge eligible if it meets the nonport portion of a usable W missing **both H and S**. Let B be the set of joints x that have one in an associated V. Write k for the maximum number of vertex-disjoint paths in K from \(R-S\) to B, permitting zero paths. Extend each through the corresponding V by the preceding test, keeping the eligible edge. This gives k simple paths from different R sites to actual S labels. They are vertex-disjoint except for those last labels. Each traverses its W fully, because its R end sees H and its S end is not in W. The disjointness proof of §3 still applies since the W's avoid all the shared ends.

Take a vertex separator Z of size at most k for the same linkage in K, including terminals as possible deletions. Keep the components of \(K-Z\) meeting \(R-S-Z\), with all hanging V at their sites. Include the labels \(H\cup S\cup Z\) and take the actual induced graph X. All kept nonlabels have their whole G-stars. Indeed an omitted neighbor in K must belong to Z and all neighbors off K are included through the groups or the old labels. Mark the labels and any original low site. No usable W in X avoids these marks. Otherwise an edge meeting its interior is either green in K or eligible in a kept hanging part, the latter contradicting the separation from B.

Apply (*) to X. This proves the degree-free estimate
\[
 \boxed{\quad |R|\le(A_0+1)(2+|H|+3p+k).\quad}                  \tag{2}
\]
The first paths and extended paths are two alternative selections. Only one selection will be used at a time. The large degrees of the actual cut sites S and Z have disappeared from this inequality.

## 6. Genuine closures at one y and the moment estimate

First work in a 2-connected G, with \(H=\{y\}\), R the opposite ends of the prescribed spokes. In this case no degree condition on y is needed. The p paths give p genuine cycles through y by adding the two spokes. For the other selection append the starting spoke at y on all k paths. Pair the paths ending at the **same actual** \(z\in S\), losing at most one per z. Each pair joins to a single simple cycle through y,z with independently adjustable W on both y,z passages. Different cycles in this second family can share z as well as y. No cycle revisits a label. The substitutions preserve privacy off the labels by §3 and §5.

Let t be the larger family size. Then \(p\le t,\ k\le2t+3p\), so by (2)
\[
                        |R|\le(A_0+1)(3+8t).                   \tag{3}
\]
Apply the [all-scale path estimate](../../astra63/all_scale_paths.md#1-the-result) to the ordinary disjoint open paths before enlarging to their W supports. We can choose one path per cycle, taking the longer in the second family. The entire support for that cycle costs at most twice the order of this path plus \(2D+2\). There is at most one original low site and \(n/N\le2\). Decrease the exponent to \(0<\delta\le1/4\) as necessary. For any t' positive number of these cycles the corresponding total order of the chosen paths is
\[
                         O(n(t'/n)^\delta).
\]
In particular for \(s=1/(1-\delta)>1\), the number of supports larger than L is \(O_{J,r}(nL^{-s})\), by using this estimate on just those members for \(L\ge4D+4\) and enlarging the constant at smaller L. This proves the asserted tail simultaneously on the chosen family. If \(|R|\ge\alpha n\) and n is large enough, (3) gives a positive multiple of \(\alpha n\) cycles and at least half have order \(O_{J,r}(\alpha^{-1/s})\). If desired just summing the disjoint lengths gives \(O_{J,r}(1/\alpha)\) with no path exponent.

For the number of individual bad spokes take R to be just those failing the order bound L. Every member of either family costs more than L. Hence (3) gives \(O_{J,r}(1+nL^{-s})\). For sufficiently large n the 1 can be omitted. Indeed mark y and the low sites in the section packing on G to get a usable W missing y. Every prescribed spoke and any one edge meeting the W interior are on a common simple cycle by 2-connectivity. Its order is \(O(n^{1/s})\) by opening and applying all-scale paths, and replacing its W passage costs at most D more sites. Thus when there is any bad spoke, \(nL^{-s}\) is bounded below by a positive constant depending on J,r. The claimed moment follows by summing at dyadic cutoffs. In the ordinary cutvertex case apply this argument on each of the [two 2-connected lobes](../../astra63/unrestricted_anchor.md#an-unrestricted-minimum-with-a-cutvertex). Their common vertex has degree four in G and each lobe is an order-N one-defect minimum. For a family with any prescribed starting set it suffices to use the lobe with at least half that set. All usable W in a lobe can be required to avoid its original low site, so the nonport stars remain true in G.

At bounded degree \(\Delta\) off y, the same pairing gives at most \(O(\Delta)\) cycles at any repeated z. In fact \(k\le\Delta |S|\le3\Delta p\) by the terminal incidence count in the second selection. Thus the first family alone gives \(|R|\le(A_0+1)(3+(3+3\Delta)p)\). This is the version with all intersections confined to y.

## 7. Many prescribed labels at once

Suppose on a growing sequence of edge-minimized minima that \(H_0\) consists of \(o(n)\) high labels and a prescribed selection of incidences at them has size at least \(\alpha n\), for fixed \(\alpha>0\). Then for every fixed parameter choice above there are \(\Omega(n)\) actual adjustable cycles on bounded supports each containing a prescribed incidence. Their supports are disjoint off a possibly enlarged set of \(o(n)\) labels along the subsequence described below. Each meets at most two labels.

Indeed enlarge \(H_0\) to H by the [slow degree cutoff](../../astra63/apex_limit.md#choosing-the-thresholds) to make the ordinary degrees uniformly integrable after passing to a subsequence. All added sites are high. Use the ordinary sites carrying selected incidences as R, choosing one of the prescribed edges at each. There are at least \(\alpha n/3\) such sites. If \(p=o(n)\), the cut S in §4 has size \(o(n)\), and its total degree in F is \(o(n)\) by uniform integrability. Thus \(k=o(n)\) too, since the k paths have distinct last edges into S. This contradicts (2). We may keep \(\Omega(n)\) first paths on a bounded number of sites by total disjointness.

For different ending labels project the resulting variable passages on their actual unordered pairs. The number of **distinct** pairs is \(O(|H|)\) by [the bounded-menu projection](../../astra63/repeated_leaf_groups.md#1-a-linear-number-of-different-label-sets). Indeed keep one passage per pair with its two consecutive prices. The finitely many possible price lists give fixed classes. Within any one class every simple circuit of labels uses disjoint open supports whose choices are simultaneous, so the bounded-density conclusion applies. This step does not bound the multiplicity at one pair. Pairing within each actual pair loses \(o(n)\) passages. The same-label passages were already closed individually. The two-lobe reduction again applies when needed, retaining a lobe with at least half of the prescribed incidences. This proves the assertion including the privacy for all alternatives. The constants in this last argument may depend on the subsequence.

The activation threshold and cost constants can grow rapidly with the required width. The argument gives neither a favorable ratio between interval width and physical starting cost nor an absolute vertex ceiling.

[Structural checks](shared_activation_check.py) and [receipt](shared_activation_check.txt) cover 1,076 choices of graph, labels and prescribed starting set, with 239 exit tests and 126 verified extensions to the first cut. A separate dyadic-free two-hub control has 16 adjustable passages but permits just one cycle through the first hub when all ordinary sites, including the second hub, are required to be private. The control has bivalent vertices. Run `python -B shared_activation_check.py` here.
