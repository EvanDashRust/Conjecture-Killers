# Simultaneous three-fans to adjustable patches

## Statement and hypotheses

Fix Δ≥3, ρ>0 and an integer k≥1. Let G be a finite simple **dyadic-free** graph of maximum degree at most Δ inside a 3-connected host H. Mark all z sites of G missing any incidence of H. Let A be the vertex set of a simple path P of length m→∞ in G, with z=o(m). Suppose at least ρm vertex-disjoint P-ears in G each reach distance at least r→∞ from A. Take a distance threshold b→∞ with Δ^b=o(r).

There are constants K and c>0 such that eventually one can choose at least cm pairwise disjoint patches W_i, each with three private links to A, as follows.

* Each W_i is induced and 2-connected, has between 3 and K sites, contains no mark, and lies at distance at least b from A. Between any two distinct boundary sites, the simple paths in W_i realize k+1 lengths in steps of two. The parities can be chosen as the sum of the endpoint colors for a single binary coloring of W_i. Boundary means the sites of W_i with neighbors outside it in G.
* All the links are vertex-disjoint, including their A ends. Every link runs from a boundary vertex of its own patch to a vertex of A, avoiding A and **every** retained patch internally. Thus all choices made in separate patches are physically independent off P.

The constants can be chosen in terms of Δ, ρ and k. The result uses no longest-path or minimality assumption. It is ineffective through the uniform-root input. The finite separator argument works without dyadic exclusion. The latter enters the supply of bounded patches, as discussed at the end.

## The finite separator calculation

Write ∂U=N[U]−U for the outside vertex boundary in G. For S disjoint from A let λ(S) be the maximum number of vertex-disjoint paths from distinct members of S to distinct members of A. For U disjoint from A put

    f_S(U) = |N[U] ∪ S| − |U| = |∂U| + |S − N[U]|.

Then λ(S) is the minimum of f_S. Indeed the last two sets on the right form a separator counting terminal deletions. Conversely given any vertex separator C, let U be the union of the components of G−C meeting S−C. Both sets on the right are subsets of C, so vertex Menger proves equality. The function f_S is submodular because closed neighborhoods preserve unions and the intersection of two closed neighborhoods contains the closed neighborhood of the intersection.

Suppose X is a jointly linkable set of d starts off A, so λ(X)=d. Put f=f_X. For i=0,1,2 define

    R_i = union of all U disjoint from A with f(U) ≤ d+i.

Then

    f(R_0)=d,          |∂R_2| ≤ f(R_2) = O_Δ(d+z).

Here it is important that we do not separately charge d for each near-minimizing set. Every U has f(U)≥d. Submodularity therefore makes the minimizers union-closed. Since the empty set is one, this proves the first assertion.

For any U with f(U)≤d+2 form components D on U by allowing steps of distance at most two in G, with intermediate sites unrestricted. The sets N[D] are pairwise disjoint. Hence

    f(U)−d = Σ_D (|∂D|−|X ∩ N[D]|) = Σ_D (f(D)−d).

Every summand is nonnegative. If D contains no mark and N[D] misses X, then |∂D|≥3. Otherwise deleting ∂D in H would separate D from a surviving member of A because all incidences at D are present. We assume |A|≥3, as we may. Thus every such D either contains a mark or lies in contact with X. No modification of f for marks is needed.

For i=1,2, let B_i consist of sites off A and outside R_(i−1) within distance two of R_(i−1), X or the set of marks. Then

    |B_i| = O_Δ(|∂R_(i−1)| + d + z).

Any U of cost at most d+i reaching outside R_(i−1) contains a member of B_i. Take a distance-two component reaching outside. If it meets R_(i−1), the first step out suffices. Otherwise use the mark or the contact with X.

For each v in B_i occurring in an eligible U, the union U_v of all eligible sets containing v has cost at most d+i. Indeed any intersection containing v has cost at least d+i, by integrality and v outside R_(i−1). Submodularity permits repeated unions. Now R_i is the union of R_(i−1) and these U_v. Adding each U_v increases f by at most i because the intersection with the current union has cost at least d. Therefore

    f(R_i) ≤ f(R_(i−1)) + i |B_i|.

Induction gives the claimed boundary bound, also when d=0. The argument gives the corresponding bound for any fixed number h of starts by going to R_(h−1) in an h-connected host with |A|≥h.

## What a maximal packing covers

Consider any finite collection of candidate patches, each off A with at least three vertices. Take a maximal subcollection of pairwise disjoint patches admitting three distinct starts in each that are jointly linkable to A. At this stage links may meet other patches. Write X for the starts and d=|X|.

Every further candidate W disjoint from the selected patches satisfies λ(X∪W)≤d+2. One can use the gammoid augmentation property, or argue as follows. Begin a vertex-split integral flow with one unit leaving the supersource for each x in X, allowing also source arcs at W. Unit vertex capacities and unit terminal arcs to the supersink implement λ. Augment by simple residual paths. These never enter the supersource, so the d used arcs at X stay saturated. Three augmentations would add three distinct starts of W and contradict maximality. Decomposing the final integral flow discards circulations without affecting the starts.

Choose U giving the minimum for X∪W. Then

    f_X(U) + |W − (N[U] ∪ X)| ≤ d+2.

Consequently U⊆R_2 and W has **at most two** sites outside N[U]∪X. Full containment is not guaranteed. Since W misses X and has at least three vertices, it must meet N[R_2]. This weaker conclusion suffices.

## The surviving graph and the quantifiers

Suppose the asserted linear packing before thinning fails for all choices of constants. Diagonalize with patch size bound K_j=j and packing size less than m/j on the j-th chosen instance, taking m,r arbitrarily large and in particular r≥j². The ratios z/m and Δ^b/r tend to zero. This is the standard uniform contradiction for fixed Δ,ρ,k. Use as candidates all patches of size at most K_j satisfying the first bullet above. For a maximum packing d=o(m), so |∂R_2|=o(m).

Let J be the component containing A in the induced graph G−R_2. All of A survives, since R_2 is disjoint from A. Any original ear meeting R_2 meets ∂R_2. By disjointness, at most o(m) ears are lost and every other ear lies in J. Each remaining ear has at least 2r−1 internal sites, giving

    n=|V(J)| ≥ (ρm−o(m))(2r−1) = Ω(mr).

Every vertex of J with a missing H incidence belongs to the original marked set or to ∂R_2. Mark both sets in J, even if a boundary site is not actually deficient. Their total is o(m). The previously selected patches occupy at most K_j m=o(n) sites, by the diagonal choice. The set within G-distance b of A has size O_Δ(m Δ^b)=o(n). If distance in H is desired as well, avoid also the G-distance-b neighborhoods of all original marks. Any attempted shorter route in H leaving G encounters a mark before the first missing incidence, so this costs only O_Δ(z Δ^b)=o(n) more.

Use the uniform-root argument of `two_rail_runs.md`, sections “Uniform roots after cleaning” and “The physical adjustment”, directly on J with the marks just specified. There is no need to clean J again or prove that the rails have vanishing density by a line theorem. Here that density estimate already follows from the ear count. For precision, the inputs are as follows.

1. The growing connected bounded-degree J has a subsequential unimodular local limit. Fixed balls miss the marks with probability tending to one. The limit is infinite, dyadic-free, has minimum degree at least three and has no nonempty finite set behind at most two outside neighbors. A violation with all incidences present would transfer to H, where another site survives outside the finite set and its boundary.
2. The splitting and block-counting proof of `integrable_ends.md` applies with all these marks included as initial damage, as in `two_rail_runs.md`. It needs no 2-connectivity of J. Any undamaged nonempty direction beyond a nonprivate block corner would be trapped behind that corner in H, since missing incidences are marked. The physical expander input applies inside the dyadic-free blocks of J. This yields at most two ends. The two-ended limit exclusion of `../shore_push/VertexSeparatorLimit.md` applies to the unimodular dyadic-free limit with no finite traps. Hence it is one-ended and 3-connected. In particular three disjoint rays exist by finite Menger to successive outer spheres and compactness.
3. By `universal_turns.md`, with positive probability a fixed-radius ball around the root contains an induced 2-connected patch of at least three sites with the first bullet's path and coloring property. In the bipartite case use the bipartition. Otherwise ask for 2k+2 consecutive lengths and take k+1 even terms, using the zero coloring. This is a finite ball test with one extra radius to determine the boundary.

In J take a witnessing ball avoiding all marked sites, all previously selected patches and all prohibited distance neighborhoods. Their union has o(n) sites and so does its neighborhood of any fixed radius. The patch passes the same test in G because all its sites have their full stars. It is disjoint from earlier patches, misses N[R_2], and eventually has order at most K_j. This contradicts the maximality consequence above.

## Private links and parity

Fix the resulting constants and a linear-size packing. Direct the joint links from their starts to A, trim each to its first visit to A, then begin at its last visit to its own patch before that endpoint. Thus every link now starts at a boundary site and misses its own patch internally. They still have distinct starts and ends. On the patch indices draw i→j for i≠j if any link for i meets W_j. The indegree is at most K−3 because the links are disjoint and three sites of W_j already start its own links. The underlying simple graph and each induced subgraph have average degree at most 2(K−3). Greedily take an independent subfamily of size at least the original number divided by 2K−5, proving the two bullets.

For one P, color each of a patch's three links by its length plus the P-index of its end plus the patch color of its start, modulo two. A pair has equal color. Thus this patch alone supplies an ear run of k+1 lengths in steps of two, each congruent to the P-span of its tips. These ear families have disjoint supports off P and distinct tips across patches. If different pairs are needed, each patch allows all three pair choices separately. The proof asserts no compatibility of deleted intervals along P and no common bound on link lengths.

## Allowing dyadics near the path

The same proof works if a set S of o(mr) vertices meets every dyadic cycle of G. For instance it suffices to have dyadic exclusion outside the distance-b neighborhood of A. Do the separator and linkage calculations in the original G. For the limit only, pass from J to J−S, marking also the surviving neighbors of S. There are o(n) added marks and n−o(n) remaining vertices. Connectivity of the entire remaining graph is unnecessary. It has at most 1+Δ|S| components, so a uniform root belongs to a component of order tending to infinity in probability. The splitting and no-finite-trap arguments above still apply since all lost incidences are marked. The transferred patch misses S and its neighbors and therefore has the same boundary in G. The links may use S.

## Why the patch-supply hypothesis matters

Without dyadic exclusion or some replacement guaranteeing patches in the limit, the bounded-degree 3-connected hypothesis alone does not suffice. Here is an elementary high-girth model. For an integer l≥4 take a finite connected simple l-regular vertex-transitive graph B of girth greater than 2l. To construct one, use the finite set of reduced words of length at most 2l in l involutive letters, with adjacent equal letters canceled. Each letter acts by left multiplication and reduction where the result remains in the set, fixing any word that would overflow. These are involutions. In the finite permutation group they generate, no nonempty reduced word of length at most 2l gives the identity, by its action on the empty word. The corresponding Cayley graph works.

B has edge connectivity l. Indeed a smallest-cardinality nonempty proper side of a minimum edge cut has disjoint or identical translates. If two distinct translates overlapped, the two nonempty differences would be smaller minimum-cut sides by the edge cut inequality for the two differences. The translates thus partition V(B). On a side of size s every vertex has the same positive number a of outgoing edges by transitivity. Simplicity gives l−a≤s−1, so the cut has size sa≥l. Also B has no cut vertex by transitivity, since a leaf of a spanning tree is not a cut vertex.

Replace each vertex of B by a cycle of length l, assigning its l external edges bijectively to the cycle sites. The resulting cubic graph is 3-connected. Deleting two vertices in different cycles leaves each connected and removes at most two external edges. Deleting two in the same cycle leaves all other cycles connected together by connectivity of B minus that vertex, and each surviving fragment still has an external edge. Its girth is at least l, since a cycle using external edges projects to a closed trail in B.

Take a simple path through l vertices of B, available by the degree bound. At each internal vertex of this path assign the incoming and outgoing edges to consecutive cycle sites. At the two end cycles choose consecutive sites including the one required port. The lifted path P uses one edge in each visited cycle and l−1 external edges. The complementary arcs of those cycles give l vertex-disjoint P-ears. The midpoint of each arc has distance at least floor((l−1)/2) from P. Indeed a shorter path stopped at first contact with P cannot remain in that cycle. Its external edges project to a nonempty trail of length less than l in B between two vertices of the chosen base path. Their union with that base path has fewer than 2l edges, hence is acyclic. The trail must therefore follow a subpath of the base path, requiring a P site even before its first external edge, a contradiction. Thus the distant-ear assumption holds with a positive fraction, but there is no bounded-order 2-connected patch at all as l grows.
