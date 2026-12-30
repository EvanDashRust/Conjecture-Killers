# Triangle tolls obstruct exact dyadic subdivisions even with sparse bare sites

30 December 2026 UTC. Extension of [the all-triangle obstruction](uniform_arms.md#a-genuine-obstruction-to-using-only-lengths-two-and-four). This concerns subdivisions with a **fixed** path of length two or four per edge, all open interiors disjoint and off all branch vertices. It includes genuine bivalent branch vertices even when their missing spokes are available to other paths. These hosts test a proposed local reduction. They do not refute the conjecture.

## Counting what the triangles cost

Let Q be finite simple cubic. Replace any of its vertices by triangles, with one socket per incidence. Leave b original vertices bare. In the resulting cubic G suppose that a nonempty simple graph with minimum degree at least two is realized as a uniform length-four subdivision, with t branch sites and r of them bivalent. Then
\[
                                  t\le4b+3r .                    \tag{1}
\]

Call an edge external if it came from Q. Orient both halves of each subdivided edge toward its midpoint, and assign \(+1\) to an external final step of a half and \(-1\) to an internal triangle step. A midpoint on a triangle receives at most one external edge, so has total at most zero. A bare midpoint contributes at most two. Write \(b_m\) for the number of bare midpoints.

A cubic branch on a triangle must use its two triangle edges. At each resulting first neighbor the next step must be external, since otherwise the two arms would share that neighbor or a triangle would occur in the subdivision. Its third arm contributes at least minus one. Thus the branch contributes at least one. A cubic bare branch contributes at least minus three and a bivalent branch at least minus two, with no restriction on its unused spoke. Writing \(b_c\) for the number of cubic bare branches gives
\[
                     t-4b_c-3r\le 2b_m,
\]
which implies (1) since \(b_c+b_m\le b\).

For length two a cubic branch on a triangle must again start along two triangle edges, but **no** length-two donor edge can use two such starts at cubic branches. Both branch ends would be on the same triangle, and their mutual edge would then have to be used although adjacent branches cannot be joined by a single step. Therefore \(2(t-r-b_c)\le(3t-r)/2\), giving (1) again.

There is a second restriction not requiring an estimate on b for length four. Each donor edge between two cubic branches on triangles using a triangle edge at each end must contain a bare vertex. The two extreme internal steps leave two steps to connect distinct triangles. Both must be external since each first neighbor must continue by its own external edge. With all vertices inflated this is impossible. The midpoint argument allows the resulting loss without assuming either independence of the triangles or distance three at the bivalent branches.

## A mixed family passing all three short tests

Take a connected simple cubic base Q of girth at least \(g=3\cdot2^j\) with a designated cycle of length \(p=4\cdot2^j\), \(j\ge7\). Such bases exist by this elementary construction. Begin at \(K_4\) with a four-cycle. At any stage lift each site to copies indexed by binary vectors on the current edges. For an edge join corresponding endpoints with the vector changed in that edge's coordinate. Retain the component through a chosen lift of the designated cycle. The covering is still simple and cubic. Any simple cycle projects to a cyclically nonbacktracking closed walk, using every edge an even number of times. Its supporting graph has minimum degree at least two and contains a cycle. Thus the lifted girth at least doubles. Traversing the designated simple cycle twice gives a simple lifted cycle of twice its length because after one tour the nonzero vector change separates the two laps. Iterate.

Leave \(b=p/2+1\) consecutive sites bare on the designated cycle and inflate all other vertices. Every cycle of G outside a single triangle projects to a simple cycle of Q, since a visited triangle boundary of size three is crossed exactly twice. Consequently no cycle has length \(4,8,16\). The graph is cubic and connected. On the designated quotient cycle the number of visited triangles is \(p/2-1\), and all possible physical prices on that traversal are
\[
                    [\,3p/2-1,\ 2p-2\,].
\]
Thus the same cycle also defeats the sufficient triangle-majority test for simply contracting **all** the triangles. No assertion about other cycles or other contractions is made.

There is no uniform subdivision as above with \(r\le2\), for either length. The donor would have girth at least \(g/4\), since a lifted cycle has length a multiple of the subdivision length and cannot be a triangle. It must have a cubic branch since a nonempty simple graph of minimum degree two cannot have only two vertices. The tree ball around a cubic site through depth \(d=g/8-1\) has at least \(2^{d-1}+2\) vertices in its last layer. The first layer has three and each new one has at least twice the previous size minus two. The last layer alone exceeds \(4b+6\) for \(j\ge7\), contradicting (1).

The order of these examples is unbounded. Their role is to distinguish genuine physical toll changes from a fixed-subdivision demand, even for a two-defect comparison. The [mixed row test](mixed_four_rows.md) allows different choices for a turn in a triangle.
