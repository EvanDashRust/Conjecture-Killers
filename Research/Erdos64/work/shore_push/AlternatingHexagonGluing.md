# A physical dyadic from a theta of edge-sharing hexagons

Give each vertex of a finite simple subcubic graph Q its own unit hexagon. Assign the incident edges to distinct members of an alternating triple of edges of that hexagon. For every Q edge, identify its two assigned edges by either endpoint bijection. Make no further identifications between these hexagons. This construction embeds as a subgraph in an otherwise arbitrary host. If Q contains a theta (three internally disjoint paths between distinct poles), the host contains a **physical simple cycle of power-of-two length at least four**. In particular this holds for every such gluing over a nonempty finite simple cubic Q, with arbitrary twists. No bipartition of the physical graph, planarity or orientation is required. The theorem also applies to an embedded strip with unused seams and arbitrary other host edges.

The edges being glued on each hexagon have disjoint ends. Every identification class therefore has size one or two. Two index neighbors meet in exactly their common seam and no other vertices. Nonneighbors are disjoint. After coalescing the two copies of a seam, the graph is simple: a private edge joins different seam classes, and parallel private edges would require the same two index vertices to share two distinct seams. With Q cubic the physical graph is cubic. Any finite minimum-degree-three graph has a theta: the last vertex on a longest path has at least three neighbors there; using its first and third neighbors gives a cycle with the edge to the middle neighbor as a chord.

## Choosing and following a balanced cycle

Color each individual hexagon alternately with two colors. At a glued edge the colorings either agree at both ends or disagree at both; label the Q edge by that discrepancy in F₂. In a theta the three path discrepancies include two equal ones. Their paths make a balanced simple cycle. Choose a shortest balanced simple cycle in Q, of length k. Swapping local colors at vertices lets us make every edge of this cycle have label zero. Any chord then has label one, or it produces a shorter balanced cycle.

Chords have disjoint ends since Q is subcubic. Two noninterlacing chords replace two disjoint open arcs of at least two edges by single edges and leave a shorter balanced cycle. For two interlacing chords the two cycles using both chords and opposite pairs of intervening arcs have lengths summing to k+4. Both are balanced, so one is shorter if k>4. Thus there is at most one chord for k>4. A triangle has none.

At each visited hexagon the incoming and outgoing seams bound two private connecting arcs of lengths 1 and 3. The longer one passes through both endpoints of the unused third seam. Choose one arc per face, using a bit xᵢ equal to 1 for the longer arc. At each consecutive interface add its edge exactly if the selected tips differ. Write cᵢ=1 if the tips differ in the all-short setting. Switching either adjacent bit toggles this mismatch. The closed physical length is

    L(x) = k + 2 Σᵢ xᵢ + Σᵢ (cᵢ xor xᵢ xor xᵢ₊₁).

L₀=k+Σcᵢ is even. Indeed local colors agree at each interface on the chosen balanced ring and each physical edge reverses color. Nonconsecutive ring faces can meet only across a chord, on their unused seam. It suffices that one end of each chord is short, hence misses that entire seam. The consecutive joins then concatenate to a simple cycle: coincident tips are a single joint, distinct tips use their shared edge once, and interiors of the remaining pieces are disjoint. Only the chosen physical edges are required even when the host has others.

## A dyadic with one face kept short

In fact if L₀ is even one may prescribe any one short face. Cut the cyclic bit string at its fixed zero. There are n=k−1 free bits, with zero bits at either end and edge discrepancies c₀,…,cₙ. Write y=(L−L₀)/2. Flipping a zero bit to one increases y by 0, 1 or 2, so its range has minimum zero and maximum M=n+1−c₀−cₙ, attained with every free bit one. Every integer between 2 and M−2 occurs.

For the interval assertion let Aₙ(c) be the set of y. Splitting according to the final free bit gives

    Aₙ(c) = Aₙ₋₁(c₀,…,cₙ₋₁) ∪ (δ + Aₙ₋₁(c₀,…,cₙ₋₂,1−cₙ₋₁)),
    δ = 2−cₙ₋₁−cₙ.

For the second term fixing that bit to one flips the preceding effective boundary condition. The offset is its cost when all other bits are zero. For n≤6 the check of the interval is finite and printed in the companion script, which directly enumerates all bit patterns. For n≥7 the first interval starts at 2 and ends at least at n−4≥3. The translated second starts at δ+2≤4 and ends at M−2. They overlap or are consecutive, proving the induction.

If L₀ itself is a power, take all short. Otherwise let D be the next power of two. Since L₀ is even, D≤2L₀−4. Let h count zeros in c; it is even, as L₀=2k−h. Our desired y=(D−L₀)/2 satisfies y≤k−h/2−2. For h≥4 this is at most M−2. For nonconstant c a singleton at a change of edge discrepancy gives y=1; at least one such change is at a free bit because a nonconstant cyclic word changes at least twice.

For h=2 and c nonconstant the only extra upper value potentially needed is M−1, and only when c₀=cₙ=1. With every free bit one, end discrepancies are reversed and internal discrepancies unchanged. If this resulting word has a change, removing the singleton at that change loses exactly one. If the resulting word is constant it must be all zero since its ends are zero, and removing two consecutive bits loses one (two bits removed, two new mismatches). At least two free bits exist. If h=0, all c are one. A run of j consecutive free bits with 1≤j≤k−1 yields y=j−1, covering all values through k−2. Finally if c is all zero a run of j such bits yields y=j+1, covering 2 through k. If the missing y=1 was requested, k+2=D and k≥6 (k≥3 and k even). Use 2D instead: y=(k+4)/2 lies between two and k. This completes the physical menu argument for one fixed face.

Freeze a chord endpoint if necessary. The only leftover case is k=4 with two chords. Here L₀ is 4, 6 or 8. For 6 there are two ones and two zeros in c, so a single long face at a change produces 8. A singleton never violates either chord constraint. This finishes the theorem.

**Consequence for extraction.** Wherever a subcubic host contains an identified patch with exactly these intersections, its index graph must be a cactus if the host avoids all dyadics. Indeed a graph fails to be a cactus exactly when one of its blocks contains a theta. Moreover any balanced index cycle already suffices, by selecting a shortest one. Opposite shared edges on a hexagon give two length-two arcs and fall outside the alternating-port hypothesis. Triple overlaps at one vertex also require a separate argument. The source of exact simultaneity is the shared-edge geometry and the bound on chords of the shortest balanced cycle.

**Evidence.** The graph argument is written. The accompanying `alternating_hex_gluing.py` checks the finite arithmetic base and independently builds and traverses the physical hexagons for small signed index graphs. No Lean replay of this theorem is claimed.
