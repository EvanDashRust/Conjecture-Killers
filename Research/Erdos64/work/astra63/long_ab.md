# Two cuts for long returns, and an exact-threshold alternative

All graphs are finite and undirected. Lengths count edges. The two-cut proof in `oriented_returns.md` passes. It gives a small coefficient and a larger length threshold. The last section below gives a separate elementary proof for ordinary long A–B paths at the exact threshold. It also permits an exact-threshold replacement for the second cut, if desired.

## Checking the core proof

Take a set A of tips and L≥2. A return has distinct ends in A and a nonempty interior disjoint from A. Let r be the maximum number of returns of length at least L with pairwise disjoint interiors, oriented with distinct starts and no starts among the arrivals. Repeated arrivals are allowed.

Delete all edges internal to A. I checked [Bruhn–Heinlein–Joos, Theorem 6, pp. 4–5](https://arxiv.org/pdf/1707.02918v3#page=4). For k=r+1 their first alternative would give a family admissible here under any orientations. Their second gives a hitting set X₀ off A and T₀ on A, of total size at most 4L(r+1). One can sharpen this to 4Lr directly from their frame proof. In a maximal such subcubic forest with c components and p leaves, disjoint leaf pairings give at least (p−c)/2 returns, and their hitting set count is at most L(2p−2c). If r=0 no cuts are needed.

Work in the graph with X₀ and T₀ deleted, retaining only components meeting the fresh tips A′=A−T₀. Let D be induced on A′ and all vertices of fresh-to-fresh returns. Each such return has length less than L. The following facts need no degree hypotheses.

* Every nonfresh vertex in D has two arms in D to distinct fresh tips, disjoint except at the start. Thus two distinct sites of D link disjointly to A′ in D, allowing trivial paths. After deleting one site at least one start still reaches A′, so vertex Menger applies. Trim at first fresh hits. Every component outside D in the retained graph has exactly one neighbor in D. Two different neighbors and the two links would give a fresh return through the component. A component containing just a lone fresh tip in its core is allowed.
* Each cycle in D−A′ has two disjoint links to distinct fresh tips by the same test. Trim at the last cycle sites and first tips. Its longer arc gives circumference at most 2L. In a nonbridge block the elementary vine inequality from `vine_triples.md` gives path length at most 4L², also valid for a bridge. In each component of D−A′ label its contacts by their fresh neighbors. There are at least two labels since every site is on a return. In the incidence tree of vertices and blocks, different contacts with different labels are at distance at most 2L by taking a simple path between them and extending by the two tip edges. Two contacts bearing only the same label have distance at most 4L via a contact of a different label. Each end block in a multiblock component has a contact away from its joint, since otherwise no return could visit that end block away from the joint. Thus the subtree spanned by the contacts contains every block node and has diameter at most 4L. A simple path uses a consecutive list of blocks along a tree path, so at most 4L+1 of them. The bound K=1+(4L+1)4L² on the number of vertices suffices, with a singleton and a single block covered separately. The more generous bound in `return_layers.md` works as stated.

Mark x in D when some private component at x gives a simple x-to-T₀ path of length at least L, with interior in that component and the last edge restored from the original graph. A maximum disjoint linkage inside D from A′ to marked sites may use zero-length paths. Trim each link at its last A′ site and append one witnessing route. Distinct final joints have disjoint private components. No internal site of an appended route is in D, A or X₀, and the arrivals in T₀ are disjoint from the starts in A′. Therefore the linkage has size at most r. By Menger take a cut of at most r vertices in D. Adjoin its off-A sites to X₀ and its fresh sites to T₀, giving X and T.

A return in G−X starting outside T and ending outside T₀ has length less than L by the first cut, even if it ends at a newly cut fresh site. If it ends in T₀, its prefix before that tip is in a retained component. It cannot enter and leave a private component without repeating the joint. Its initial stretch in D has length at most K, since only its starting vertex belongs to A′. The remaining section is a single edge or a passage through one private component. Length at least L there would give a linkage to a marked joint avoiding the second cut. In particular a second-cut vertex in A′ cannot be internal to the return or be its starting site, so restoring these tips does not invalidate the argument. Thus the full length is less than K+L. This proves the proposed claim.

The prescribed-visit version also passes. I checked [Thomas–Yoo, Corollary 2.1](https://arxiv.org/pdf/2009.12230v2#page=4) for the first cut of size at most 2r. The fresh core misses the prescribed set B disjoint from A. Any required visit on a surviving return ending in T₀ must therefore be in its one final private component. Mark these joints instead and use the same second cut, for a total bound 3r and no change in the visit set.

## An independent long A–B path lemma

**Claim.** Let A,B be disjoint vertex sets. A proper A–B path has one end in each set and no other site in either. If at most r pairwise vertex-disjoint proper A–B paths have length at least L≥1, then at most

    (L + L!) r

vertices meet all proper A–B paths of length at least L. This proof uses only vertex Menger and submodularity. It makes no claim of an optimal coefficient.

### Enclosing small separators

In an auxiliary graph H let D be k vertices jointly linkable by disjoint paths to a set B. The sets may overlap, with trivial paths allowed. A separator is allowed to contain terminal vertices. For U disjoint from B put

    X(U) = ∂U ∪ (D−U),     f(U) = |X(U)| = |N[U] ∪ D| − |U|.

Here ∂U is the outside neighborhood in H. The function is submodular by the union-of-neighborhoods formula. Each X(U) separates D from B, so f(U)≥k, with equality at the empty set.

**Lemma.** For any integer l≥0 there is an R disjoint from B with f(R)≤(l+1)! k such that every inclusion-minimal D–B separator of size at most k+l lies in R∪X(R).

Take R₀ to be the largest minimizer of f. Inductively Rᵢ has the property that every strict superset has strictly greater cost. Call U relevant if f(U)≤k+l and each of its components meets D. Maintain

    f(U ∩ Rᵢ) ≥ k+i    whenever a relevant U escapes Rᵢ.

This holds at i=0. For i<l select every x in X(Rᵢ) for which some superset of Rᵢ containing x has cost at most f(Rᵢ)+l−i. Take Rᵢ₊₁ to be the largest minimum-cost superset of Rᵢ and all selected x. Such largest minimizers exist by union closure under submodularity. Taking the union of one witnessing superset per selected x costs at most f(Rᵢ)+(l−i)|X(Rᵢ)|, since each intersection contains Rᵢ and costs at least f(Rᵢ). Thus

    f(Rᵢ₊₁) ≤ (l−i+1) f(Rᵢ).

If relevant U escapes Rᵢ, it contains a member x of X(Rᵢ). Indeed a component escaping Rᵢ starts at D and either starts outside or crosses its boundary. Submodularity gives

    f(U ∪ Rᵢ) ≤ f(Rᵢ) + f(U) − f(U ∩ Rᵢ) ≤ f(Rᵢ)+l−i.

So x was selected. Consequently Rᵢ ∪ (U ∩ Rᵢ₊₁) strictly contains Rᵢ. Applying submodularity to Rᵢ and U ∩ Rᵢ₊₁ gives

    f(U ∩ Rᵢ₊₁) ≥ f(U ∩ Rᵢ) + 1.

This proves the invariant at the next step. At i=l the union inequality would give a strict superset of R_l of no greater cost if any relevant U escaped. Therefore R=R_l contains every relevant U, and the product of the multipliers gives the claimed factorial bound.

For an inclusion-minimal separator C of size at most k+l, let U be the sites reachable from D−C in H−C. Then X(U)⊆C and equality follows by minimality. This U is relevant. Since U⊆R, X(U)⊆R∪X(R), proving the lemma.

### Freezing the first L edges

Choose a **maximum-cardinality** family of k≤r disjoint proper long A–B paths. Freeze the first L edges of each from its A end, and let D consist of their Lth vertices in zero-based indexing. Let F contain the first L vertices of each frozen path, excluding its final site in D. Thus |F|=kL. Set H=G−(A∪F). The old suffixes jointly link D to B in H, possibly using trivial paths.

Apply the lemma with l=L−1. I claim F∪X(R) is the desired hitting set. Otherwise let P be an avoiding proper long path, starting in A. Everything after its start lies in H and avoids R, since this segment ends in B and avoids ∂R. Hence it also avoids D and every inclusion-minimal old separator of size at most k+L−1.

Let z be the site of P at index L and Z its L−1 internal sites strictly before z. If D∪{z} linked disjointly to B in H−Z, trimming at first B hits and adjoining the frozen prefixes and the new prefix of P would produce k+1 disjoint proper long paths. All these prefixes are disjoint, and their strict predecessors were deleted before the linkage. Thus Menger gives a separator T of size at most k for D∪{z} from B in H−Z.

Now T∪Z separates D from B in H. An inclusion-minimal old separator inside it misses Z by the preceding avoidance property, so it lies in T. It has size at least k, hence equals T. But the z-to-B suffix of P misses all such minimal old separators, contradicting the defining property of T. This proves the claim with threshold L unchanged.

### Exact-threshold second cut

After the first cut for returns, delete X₀ and replace each incidence to a member of T₀ from off A by its own private leaf, deleting T₀ itself. Use A′ as the start set and the new leaves as B. Every vertex-disjoint family of proper long paths lifts to admissible oriented returns with repeated arrivals allowed. Apply the claim, mapping any cut leaf back to its off-A neighbor. This gives an exact-threshold version of the second cut at cost (L+L!)r. The core proof above is cheaper when a larger threshold is acceptable.
