# Prescribed even cycle in a maximum cut

The proposed exchange holds. Its spacing bound is sharp even when the specified cycle is a shortest cycle of the graph. In particular the best universal bound on a specified C16 is four monochromatic edges. A C8 has at most two, and that bound is also sharp.

## Exact exchange

Let a cut maximize the total number of crossing edges and, subject to that, minimize the number q of monochromatic edges of a prescribed simple even cycle C. For any set T of physical vertices let g be the number of monochromatic C-edges leaving T minus the number of crossing C-edges leaving T. Let s be the number of crossing edges outside C leaving T minus the number of monochromatic edges outside C leaving T. Flipping T changes the total cut by g−s and changes q by −g. Consequently s≥g for every T, and s≥g+1 whenever g>0. This applies to every choice of T outside C, including extensions along paths. A proposed rerouting along an outside path must count all of its incident edges crossing the flip boundary.

The number of crossing edges on a closed cycle is even. Hence q is even. If q>0, removing its q monochromatic edges leaves q vertex-disjoint path intervals around C. For a union of intervals with b>0 cycle boundary edges one has g=b, including the two-boundary case q=2. For a single interval I take T exactly its vertex set. Write aᵢ for the number of non-cycle chords with both endpoints in I and mᵢ for the number of monochromatic non-cycle edges leaving I. Cubicity leaves exactly one non-cycle incidence per cycle vertex, so s=|I|−2aᵢ−2mᵢ. Therefore

    |I| ≥ 3 + 2aᵢ + 2mᵢ,
    L ≥ 3q + 2Σaᵢ + 2Σmᵢ.

An inter-interval monochromatic chord occurs in two mᵢ terms. A same-interval chord occurs in one aᵢ term regardless of cut color. These conclusions give q≤2 on C8 and q≤4 on C16.

## A 24-vertex C16 obstruction

For i modulo four, place the sixteen vertices around C16 in blocks aᵢ,uᵢ,vᵢ,bᵢ. Join each bᵢ to the next a. Add xᵢ adjacent to uᵢ and vᵢ, yᵢ adjacent to aᵢ and bᵢ, and xᵢyᵢ. This is connected, simple and cubic. Give uᵢ,vᵢ,yᵢ one color and aᵢ,bᵢ,xᵢ the other, alternating this choice by block. The only monochromatic edges are uᵢvᵢ.

For each marked pair its endpoints are joined by two even paths whose edges all cross in the reference coloring:

    uᵢ−xᵢ−vᵢ,     uᵢ−aᵢ−yᵢ−bᵢ−vᵢ.

These eight paths are edge-disjoint over all four pairs. Every coloring separating k of the marked pairs makes at least one edge monochromatic on each of their 2k paths, in addition to the 4−k marked edges still monochromatic. Thus it has at least 4+k defects. The reference cut attains four, so every maximum cut leaves four on this C16. Its crossing graph is connected, which makes the optimum unique up to interchanging the colors. The two-block version gives the C8 bound with equality.

## Sharpness of every allowed spacing, including at large girth

Fix any even L≥4 and any prescribed pattern of a positive even number q of cycle defects with at least three vertices in each interval. Color the cycle accordingly. Such a coloring exists because L−q is even. Attach a private rooted full binary tree to each cycle vertex i by one edge to the root, with a separate leaf indexed by every other j. For each unordered pair i,j connect the reciprocal leaves by a fresh path of length at least L. Choose the path parity so it crosses throughout when the tree colors are extended alternately from the cycle. This finite connected partial graph has only degrees two and three. Its girth is exactly L: deleting the intertree links leaves the cycle with trees attached, while a cycle using a link traverses its entire length.

In any new coloring, interchange colors globally if necessary so the flipped subset S of the cycle contains at most L/2 vertices. Pair each vertex of S to a distinct vertex of C outside S. The corresponding paths through the two private trees and their reciprocal link are edge-disjoint, since each terminal tree is used at most once. They were crossing throughout. Their endpoint flip flags differ, so the new coloring loses at least |S| crossing edges outside the cycle. If S is nonempty, decompose it into consecutive runs. The cut gain on C from each run is −2, 0 or 2. A run with gain 2 has two marked boundary edges and hence at least three vertices. Every run gains strictly less than its length. The total cycle gain is therefore strictly below the unavoidable exterior loss. Every maximum cut agrees with the reference on the cycle up to color interchange, and the reference attains the global optimum.

For cubic completion without a girth requirement, take two copies with opposite reference colors and join corresponding degree-two sites. For completion preserving girth L, let d be the number of degree-two sites and choose a connected finite bipartite d-regular edge-colored index graph B of girth at least L/2 with one incident edge of each color at each vertex. One explicit construction starts with the ordinary matching decomposition of the complete bipartite graph K_(d,d) and iterates the mod-2 homology cover. Each cover preserves the coloring and at least doubles the girth: a nonbacktracking closed projection contains a circuit and has even traversal multiplicity on every edge, giving the length bound. Even multiplicities follow from zero chord parities since the remaining odd edges would be an even subgraph of a spanning tree.

Use one partial-graph copy at each index vertex, reversing all reference colors on one index shore. Across each index edge of color t join the corresponding degree-two site t in its endpoint copies. Each deficit receives one edge, all new edges cross, and every copy separately forces its old cycle colors in any optimum of the whole graph. A simple cycle traversing between copies cannot immediately reverse an index edge: only one physical joining edge realizes it. Between consecutive joining edges there is at least one physical edge within a copy, since distinct index colors have distinct deficit sites. Its length is at least twice the girth of B. This gives a finite connected simple cubic graph of ordinary girth exactly L with the prescribed pattern forced on its designated shortest cycle in every maximum cut.

In particular q can attain the largest even integer at most L/3 whenever that integer is positive; arbitrary outside flips, alternate optima, and the absence of chords or shorter cycles do not improve the universal C16 bound.
