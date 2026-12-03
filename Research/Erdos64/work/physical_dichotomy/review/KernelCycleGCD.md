# GCD of the crossing-cycle lengths

The proposed proof holds for a globally maximum cut of a finite connected triangle-free cubic physical graph when its crossing graph T is a subdivision of a connected simple cubic K with link lengths in {1,2,3}, crossing-degree-two sites are exactly the matching endpoints, and subdivision sites are private. In the prior reduction triangle and square exclusion guarantee this simplicity. The conclusion concerns the gcd of all simple cycle lengths in T.

For a physical vertex set with s branch sites, d marked sites, b crossing edges leaving, and m monochromatic edges leaving, the two internal edge counts are E_T=(3s+2d−b)/2 and E_M=(d−m)/2. Apply the four-fifths theorem to the full induced physical subgraph and randomly interchange the colors of its cut relative to the exterior. Optimality gives E_T+b≥(4/5)(E_T+E_M)+(b+m)/2, equivalently 2d+m≤3s+4b. All induced monochromatic edges, including chords between routes, are included. [Bondy and Locke](https://onlinelibrary.wiley.com/doi/abs/10.1002/jgt.3190100407)

If K has no edge cut of size at most two, use W=V(K). Otherwise minimize the shore cardinality over both shores of all bonds of size at most two, and write h=|δW|. Both W and its complement are connected. Any nonempty proper X⊂W has |δX|≥3. Indeed, if |δX|≤2, take a connected component D of K[X]. Its boundary has size at most two. If K−D is connected, D is a smaller bond shore. If it is disconnected, one component contains all of K−W, and any other component is a smaller bond shore contained in W: all components of K−D attach to connected D. The smaller shore in this last case need not lie inside X.

No cut of size at most two can separate vertices of W. If it splits W into X and Y, the sum of their boundaries is h+2e(X,Y)≥6. Thus h=e(X,Y)=2, exhausting that cut on edges between X and Y. Connected K−W lies entirely on one side, so the other side is a proper subset of W with boundary at most two. This is impossible.

Every edge inside W is the one-edge arm of a theta in K by edge Menger. For adjacent endpoints three edge-disjoint simple paths consume all three incidences at each endpoint, so one is the single edge. Two paths cannot meet at an internal vertex of a cubic graph. The other arms may leave W. Their lifted simple cycles in T show that the cycle gcd divides twice the physical length of the one-edge arm.

An odd prime dividing the gcd therefore forces every internal link to have length three and the prime to be three. Select the s=|W| branches and all subdivision sites on internal links. Precisely h crossing edges leave, and d=2|E(K[W])|=3s−h. The cut inequality yields s≤2h. If h=0 this contradicts nonemptiness. If h=1, parity and the bound require s=1, impossible in a simple cubic graph. If h=2, then s=2 or 4. Two vertices cannot span the required two internal edges; four must span five, forming a diamond. A triangle of the diamond lifts to a 9-cycle, contrary to bipartiteness. There is at least one internal edge in every case, since each branch has degree three and h≤2. Divisibility by eight would require that internal edge's length be divisible by four. Thus the gcd is 2 or 4.

## When all crossing cycles have length divisible by four

Under this hypothesis the theta relation above forces every link inside W to have length two. Write H=K[W] and s=|W|. Every simple cycle of H lifts via distinct private middles to a simple cycle of twice its length in T, so H is bipartite. If X,Y are its two parts and δ_X,δ_Y count their missing incidences relative to cubic degrees, degree balance gives 3(|X|−|Y|)=δ_X−δ_Y. Since δ_X+δ_Y=h≤2, the parts have equal size s/2. Either h=0, or h=2 and each part contains exactly one degree-two vertex.

The connected graph H has no bridge. Each side cut off by an H-bridge would need two further incidences leaving W for its boundary in K to have size at least three. This would require h≥4. If W=V(K), the same assertion follows from 3-edge-connectivity. The graph H has at least three vertices, by simplicity, cubic degrees and h≤2. A cutvertex in a bridgeless graph must send at least two incident edges into every component of its deletion, impossible at maximum degree three. Thus H is 2-connected. Subdividing all its edges preserves 2-connectivity. Adding the internal monochromatic edges between vertices of this subdivision preserves it as well. The resulting P is the full induced physical subgraph on these branches and private middles; P is triangle-free and subcubic.

Xuding Zhu's Theorem 1.3 gives a cut of P with at least 17/21 of its edges crossing, apart from the Petersen graph, the dodecahedron, and F₁ through F₅. Their orders are 10, 20, 5, 8, 8, 11 and 14 respectively, as shown in Figures 1 and 2. F₈ is only an exception to a separate strict inequality. The weaker non-strict bound suffices. [Zhu, Theorem 1.3 and Figures 1–2](https://www.math.nsysu.edu.tw/~zhu/papers/sparse/cubic2008-4-17-erratum-implemented.pdf)

For a nonexception substitute 17/21 for 4/5 in the cut-splicing argument above, using b=h and all internal matching edges. This gives 9d+4m≤12s+17h. Here d=|E(H)|=(3s−h)/2, so 3s+8m≤43h and s≤28. In an exceptional P the bound s≤20 is immediate. In either case each side of H has at most 14 vertices.

Apply the arbitrary-cut argument to H itself, taking X as branches and Y as middles. The budget is 2|X| if h=0 and 2|X|−1 if h=2. A repeated routed pair gives a C4 in H and hence a C8 in T. In the other case let Q be the nonempty simple branch graph of the construction after degree-one pruning and before optional bridge completion. Each retained middle supplies at most one edge. Each branch uses at most its original three H-neighbors. By the routing proof, all Q-vertices have degree three except possibly one with degree two. Consequently 3|V(Q)|−1 ≤ 2|E(Q)| ≤ 2|Y| ≤ 28, giving |V(Q)|≤9. No minimum-counterexample assumption enters.

The standard-library enumeration in check_small_near_cubic.py checks exactly these degree patterns. It fixes the exceptional vertex, when present, at label 0. For each vertex v in label order it chooses all its remaining neighbors among larger labels. Each admissible labeled graph therefore has a unique branch of the enumeration. A branch is pruned only when a residual degree exceeds the number of other available vertices. Two common neighbors of a vertex pair detect a C4; on the square-free graphs a direct DFS checks for a simple cycle on eight distinct vertices.

| Order | Degree-two vertices | Labeled graphs | No C4 | Neither C4 nor C8 |
|---:|---:|---:|---:|---:|
| 4 | 0 | 1 | 0 | 0 |
| 5 | 1 | 6 | 0 | 0 |
| 6 | 0 | 70 | 0 | 0 |
| 7 | 1 | 810 | 0 | 0 |
| 8 | 0 | 19,355 | 0 | 0 |
| 9 | 1 | 282,660 | 10,080 | 0 |

The other orders and degree patterns through nine have no graphs by degree size or handshake parity. All 10,080 square-free cases contain C8. Thus Q supplies a C4 or C8, which doubles first into H and then into T. Every crossing graph in the stated class whose simple cycle lengths are all divisible by four contains a **physical C8, C16, or C32 entirely inside T**. No large external graph census is needed.
