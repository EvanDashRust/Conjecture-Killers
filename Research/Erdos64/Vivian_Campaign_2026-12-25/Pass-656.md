# Pass 656 — exact upper-window complement screen through 25 and initial rank-parity exclusions

31 December 2026 UTC. **Unrestricted Erdős #64 remains open.** This continues the [upper-window correction complement](Pass-655.md) and the new [path-rank profiles](https://github.com/EvanDashRust/Conjecture-Killers/blob/ec0d1112687d4c0f3ed11c58172528ece906e4ac/Research/Erdos64/work/astra63/path_rank_profiles.md). We independently reproduce the background research extension at orders 19 and 21, then complete the next actual admissible rank at order 25. A separate finite local analysis narrows the first still-possible degree in the rank-profile obstruction: a subcubic parity family at index three cannot consist only of pentagons or only of hexagons.

The two tasks are related only through genuine cycle geometry. Neither one treats the absence of the strict upper window as part of the original Erdős conjecture.

## 1. Conditional finite theorem through order 25

Let G be a nonempty connected finite simple subcubic graph of minimum degree two with exactly three bivalents, no dyadic cycle, and **no** cycle of length j satisfying 3D/4<j<D for D a power of two. The only such graphs of order at most 25 are:

* the triangle;
* the seven-site graph consisting of a triangle and a fourth cubic vertex joined to its three vertices by three private two-edge spokes.

Both graphs have at least two bivalents with a common neighbor; indeed every pair does. This extends the finite classification through 17 in Pass 655. The conclusion intentionally includes the extra upper-window exclusion. In particular it does not improve the unconditional counterexample vertex floor.

We use the exact correction structure of Pass 655 §2. For n odd, r=(n-1)/2. Rank r=2 modulo three is impossible, giving n=5,11,17,23 as automatic exclusions. At r=0 modulo three the correction family has total length r, all lengths of form 3*2^j, is vertex-disjoint, and its **edge deletion** leaves a connected spanning tree. At r=1 modulo three the total is r-1 and its complement is a connected unicycle with odd unique cycle. The correction members are exactly the cycles on the leaves of these residual graphs; every selected leaf has exactly two correction incidences, and all other vertices retain their original degree. In both cases the three original bivalent sites remain bivalent in the complement.

We checked the proof of this necessary structure independently in Pass 655; the new enumeration uses it as a mathematical reduction and not as an observed heuristic. The proof rests on polynomial vanishing and strict upper-window avoidance. The rank r=9 and r=10 computations use nine correction leaves and either 3+3+3 or 3+6. The rank r=12 computation now uses twelve leaves and **all** partitions 3+3+3+3, 3+3+6, 6+6, or 12.

## 2. Complete compressed-complement generator

The independently implemented generator uses the following shapes.

### Tree case, r=0 modulo three

After suppressing exactly the three bivalent sites of the physical residual tree, it has r leaves and r-2 cubic internal vertices. The latter induce a tree of maximum degree three. Generate all unordered rooted trees with zero, one or two children per node, using sorted parenthesis encodings of exact order r-2. This includes a rooting at a leaf of every unrooted tree of maximum degree three. Canonicalize by taking the minimum rooted encoding over all possible roots. Add enough leaves at each surviving internal vertex to give it degree three. There are 2r-3 compressed edges. Enumerate all weak compositions of three as their subdivision counts. This is complete: no assumption on which edges receive several subdivisions is made.

For r=9 we recover six canonical compressed trees and 4,080 residuals, matching the earlier background search that enumerated Prüfer sequences instead. For r=12 there are **37** canonical trees and **65,527** subdivisions. Unlike the earlier nine-leaf case, the independent generator includes the single twelve-cycle correction option.

### Odd unicycle case, r=1 modulo three

Let k=r-1 be the number of correction leaves. After suppressing the three bivalent sites the residual graph has k leaves and k cubic sites, with a unique compressed cycle of length c from 1 through k. Allow a loop and a two-edge parallel cycle only in this compressed representation. Each of the c cyclic cubic vertices attaches to exactly one rooted full binary branch (a singleton leaf is allowed). Generate all positive ordered partitions of k into c leaf counts and every unordered rooted full binary tree of the indicated sizes by recursively sorting the two child encodings. Canonicalize the list of branch encodings under all rotations and reversals. The compressed graph has 2k edges including the provisional cycle edges. Enumerate all weak compositions of three subdivisions over them. Retain only physical simple restored graphs whose residual cycle is odd and itself avoids the forbidden lengths.

At r=10, k=9 the generator returns 172 canonical templates, 196,080 possible subdivisions before filtering, and **54,648** restored simple odd residuals. The shape and restored-residual counts agree exactly with the genuinely separate background implementation. We did not copy its code.

## 3. Two safe filters for all leaf-cycle orders

Each physical residual is either a tree or a connected unicycle, with the indicated leaves. If a proposed correction cycle has length m=3*2^j, and two of its leaves occur at cyclic separation a, compute the actual **shortest** residual distance b between them. The two lengths

    b+a, b+m-a

must both avoid dyadics and the strict upper window. The shortest residual path is genuine, has neither correction edge and no other correction leaf internally (they are literal degree-one vertices in the residual). Thus each of the two paths formed by adding a parent arc is a simple physical cycle. This holds even in the odd unicycle, which may have another residual path; using only the shortest path weakens the filter but cannot wrongly eliminate a legitimate graph. In particular at order 25 the filter tests the whole twelve-leaf correction possibility at every arc separation, not only neighboring leaves.

Precompute these pair-compatibility tests for every cycle size required by the rank partition and every relative cyclic position. Recursively select a leaf subset and order, fixing its least leaf first and one reversal. Process correction lengths in nondecreasing order. Among repeated equal lengths require their least leaves in increasing order. No possible partition of the leaves is lost by these reindexings. When selecting vertices of a cycle, check every new pair against the precomputed residual distances.

For each completed order, add its edges one at a time. Before adding an edge u,v search all simple u-to-v paths already present up through the largest forbidden length minus one. Reject if one would close a dyadic or upper-window cycle. All candidate edges have distinct endpoints and a simple physical edge cannot be added twice. Any forbidden cycle in a completed graph would be detected when its last added edge was considered, or was already present in the original residual (which is impossible by its filter). Thus this incremental search is exact even after earlier correction cycles have been added, and never mistakes a sum of different circuits for one circuit. The distance filter throughout uses the **original** residual distances, not a recomputed distance using earlier correction edges.

## 4. Independent outputs and next admissible rank

The standalone JS control completes all three orders, with no max-residual cutoff. Its reproducible statistics are:

| order | compressed templates | simple valid residuals | exact incremental edge tests | surviving graphs |
|---|---:|---:|---:|---:|
| 19 | 6 | 4,080 | 108,412 | 0 |
| 21 | 172 | 54,648 | 1,520,173 | 0 |
| 25 | 37 | 65,527 | 14,108,158 | 0 |

These edge-test counts differ from the background search at 19 and 21 because we form complete distance-filtered leaf orders of each cycle before inserting its edges, rather than using precisely its triangle-first partial edge ordering. This is expected; the shape counts and outcomes agree. At order 25 we checked 8,820,586 distance-filtered triangle orders across partial searches and 2,234,852 legally inserted triangles, but **no** completed distance-filtered six-cycle or twelve-cycle order at any recursion stage. Those partial counts are not the number of labeled completed graphs. For 19 and 21 also no completed distance-filtered hexagon order occurs. There are no truncated recursive branches in these runs.

The next still admissible order is 27 (rank 13), an odd-unicycle complement with twelve correction leaves and the same four length partitions as 25. No outcome at 27 is asserted. Suppressing the three bivalents in that case gives twelve cubic vertices and twelve leaves before subdivision. The template generator in the attached control accepts that parameter, but the substantially larger search has not been run to completion. In that case an additional safe filter is available: when two residual leaves attach to different points of the unique cycle, compute both simple residual returns and apply the arc test to both. The shorter path alone used here was sufficient for the completed ranks.

The exact representation suggests a tractable finite search in this **extra-window class**, without enumerating all subcubic graphs. For arbitrary rank one uses partitions of r or r-1 into numbers 3*2^j, so the number of distinct length partitions is at most exp(O((log n)^2)). Leaf ordering can still be much larger; no absolute termination follows from the compression. A useful remaining goal is a proof that the residual tree/unicycle distance filter alone eventually forbids all such partitions, or a further exact pruning rule. The upper-window theorem already forces actual upper-window cycles in the at-most-two-bivalent class; this extension is relevant to the marked-pair/spare case, not a universal counterexample order bound.

## 5. Separate rank-profile test at the first undecided index

Mabel's [path-rank profile theorem](https://github.com/EvanDashRust/Conjecture-Killers/blob/ec0d1112687d4c0f3ed11c58172528ece906e4ac/Research/Erdos64/work/astra63/path_rank_profiles.md#5-bounded-obstructions-and-a-path-incidence-consequence) states a necessary local configuration for infeasibility: a nonempty family of **different** simple cycles C at some index j with j<lambda_G(C) and j<|C|<=2j+1, such that every allowed path of projection rank at most j occurs in an even number of its cycles. In the subcubic class in particular every contiguous path of at most j edges has even incidence, since rank is at most its edge count. Her theorem rules out j=1 and 2. At j=3, candidates have length five, six or seven; length four is not allowed.

We derive independent exclusions of a homogeneous pentagon family and a homogeneous hexagon family, and a local necessary condition on a homogeneous heptagon family. These results concern the stated parity test regardless of its extra rank qualifications. They are necessary, not sufficient, conditions for a coefficient contradiction.

### Exhaustive local pair table

Fix a length-three path with vertices 0-1-2-3. A cycle of length l in {5,6,7} containing it is obtained by a complementary path of length l-3 from 0 to 3, avoiding sites 1,2. To test two cycles of lengths l,m, fix the first complement's new vertices, then enumerate every injection of the second complement's open vertices into those vertices or canonical fresh vertices, excluding repetitions and the original interior. This enumerates all union types. Reject if the union exceeds degree three, has any dyadic simple cycle, or the two cycles coincide. The two ends either use the same adjacent extension as the first complement or the other extension (subcubic). The independent finite table gives:

| lengths | tested | surviving | share left only | share right only | share both | opposite both |
|---|---:|---:|---:|---:|---:|---:|
| 5,5 | 1 | 0 | 0 | 0 | 0 | 0 |
| 5,6 | 3 | 3 | 1 | 1 | 0 | 1 |
| 5,7 | 4 | 1 | 0 | 0 | 0 | 1 |
| 6,6 | 6 | 1 | 0 | 0 | 0 | 1 |
| 6,7 | 13 | 6 | 2 | 2 | 1 | 1 |
| 7,7 | 33 | 4 | 1 | 1 | 0 | 2 |

In the unique 6,6 survivor the two length-three complements are internally disjoint. Thus their union with the original section is a true theta of three length-three arms. This table can be replayed by the attached finite path-control script. Graphs considered there are unions of the explicitly chosen paths, and any true host with those cycles contains such a union; rejecting a dyadic in the union is sound.

### No homogeneous five-cycle family

Choose any cycle of the alleged family. Each length-three window in it would require another pentagon containing it by parity. But distinct pentagons sharing three consecutive edges have two different length-two complements; these close a square. This is also the 5,5 entry of the table.

### No homogeneous six-cycle family

Pick any three consecutive edges P in a selected hexagon. Parity requires another selected hexagon. By the 6,6 calculation their complements are two private length-three paths Q,R, making a theta of exactly three length-three arms between s,t. Consider Q itself as a length-three path. Another hexagon through Q is required. The only possible length-three complementary paths are P and R: at s,t the three arms use all the neighbors. A cross choice between the first internal site of P and the last internal site of R would require the edge joining those sites, closing a square with the other two edges of P at t; the other mixed choice is symmetric. Thus the third hexagon Q+R is selected.

Name the three arms s-a-b-t, s-c-d-t, and s-e-f-t. All three pair cycles are now selected. The mixed length-three window a-s-c-d lies in the first pair cycle. By parity there is a different selected hexagon containing it, so its complementary path from a to d has length three, internally disjoint from the old complement a-b-t-d, and uses different first and last edges (by the 6,6 result). In particular its first edge at a is the unique edge different from a-s and a-b. The unused theta arm supplies a real five-edge path a-s-e-f-t-d. If the new complement misses e and f internally, the two paths would close an octagon, since its interior already misses s and t. Thus the new complement meets e or f. It must meet BOTH: either one alone would need two distinct extra edges at that internal theta vertex, which already has its two original arm edges and cannot have degree four. Consequently the unique extra neighbor of a must be e or f. Repeating with the mixed window a-s-e-f forces that same extra neighbor to be c or d, a contradiction. This is a graph-theoretic argument, not an assumption about how an extension is labeled.

### A constraint on a homogeneous seven-cycle family

A further complete local control for a shared length-three path enumerates every additional length-four complement, with identifications into the previously generated union or fresh canonical sites, and rejects degrees above three and all dyadic simple cycles immediately as edges are added. Starting with one complement it visits five recursion states (the root and four possible partners from the 7,7 table), and no union with three different complements is possible. It uses no imposed symmetry order on the successive partners. Thus every length-three path is in at most two heptagons in any dyadic-free subcubic graph.

For a homogeneous heptagon parity family each of a selected cycle's seven length-three windows must therefore have exactly one partner. The share-left or share-right type in the table shares four consecutive edges, and pairs two adjacent windows on the original seven-cycle with the very same partner. Those windows cannot be paired again because there are at most two cycles through each. The other two valid union types have both endpoint extensions different, and inspection of their exact complements shows they create a triangle chord on the original seven-cycle (an edge joining sites separated by two original edges). Call those windows diagonal.

The seven windows cannot all pair in adjacent blocks of two. The number of diagonal windows is odd. Each actual triangle chord on a seven-cycle can support at most the two such windows running away from its two endpoints. Also distinct triangle chords' closed length-two arcs must be disjoint: sharing an endpoint would require degree four if both chords use that endpoint, and overlapping with alternating chord endpoints closes a square. No chord of span three exists because it would close a square. Consequently at most two triangle chords occur on one seven-cycle, and the odd number of diagonal windows is either one or three. Every heptagon in a pure seven-cycle parity family must therefore have a triangle chord, with these more specific contact constraints. **We have not excluded this type.** In fact the two opposite-extension local configurations in the pair table are valid dyadic-free unions, so a proof treating them as automatically forbidden would be wrong.

## 6. Scope and next target

The new exact screen of the extra upper-window class is through 25; the original zero-rank-dimensional global conjecture is unchanged. The homogeneous j=3 exclusions imply that any first-degree-three parity family must either mix at least two of the lengths 5,6,7 or be a chorded heptagon family with the above odd-diagonal pattern. These are physical restrictions, using no unsupported certificate assignment. A natural next algebraic target is the interaction of the mixed complement types or the larger admissible-set conditions of the path-rank profile. On the finite upper-window branch, continue the exact order-27 odd-unicycle search or derive a global obstruction to residual leaf orders. No unrestricted vertex ceiling, full proof, counterexample, or end-to-end Lean verification is asserted.
