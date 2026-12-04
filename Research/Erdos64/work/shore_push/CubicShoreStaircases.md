# Cubic shores beyond the bounded-variation extraction

Let H consist of two open unit rails x₀,…,xₙ₋₁ and y₀,…,yₙ₋₁, a matching xᵢy_π(i), and the right join xₙ₋₁yₙ₋₁. Assume that this join duplicates no matching edge. Top ascending, then bottom descending, is a spanning longest path between x₀ and y₀. These two sites have internal degree two; all others have degree three. Two disjoint copies joined at corresponding terminals by single edges give a connected simple cubic host with a distinct-ended two-edge cut. We choose permutations also making the shore terminals nonadjacent. No least-counterexample hypothesis enters the constructions.

## Why positive-density three-rail extraction fails

In any qualifying three-rail strip, restrict to m columns whose arms to the outside rail of bounded variation have the same fixed length r. Two successive retained columns give a single physical cycle of length 2r plus the central socket gap and the absolute outside-coordinate gap. The rail arcs are on disjoint paths and the two private arms have distinct contacts. If the original strip has n columns, each total variation/span budget is Kn, and m≥δn, one such cycle has length at most 2r+2Kn/(m−1). This reasoning still applies after changing the central rail or routing an arm through a discarded interval, provided the result really does satisfy the strip theorem. A bounded total arm cost and a positive common-type fraction give bounded r.

In fact there are linearly many vertex-disjoint cycles of bounded length. Pair consecutive retained columns disjointly. A positive fraction of pairs have both gaps bounded by a fixed H by summing their costs. Their central intervals are disjoint. Their outside intervals of length ≤H have distinct integer left endpoints, and each meets at most 2H others. Greedy selection leaves linearly many disjoint outside intervals. All used arm interiors were private. Thus vanishing density of short cycles already obstructs extraction, even when the girth itself stays small. This statement detects cycles of bounded length, without saying their lengths are dyadic.

Genuine cubic shores of unbounded girth exist, including those in [the earlier CRT work](CrtSeparatedRungCycles.md). The unconditional candidate in [the test statement](SpanningShoreExtractionTest.md) is therefore false even if all admissible changes of rails are allowed. Nothing in the contact-count bound changes this: on the designated spanning spine there are no exterior components. A restricted conjecture imposing global leastness remains a different question.

## An alternative cycle from a physical staircase

Let L≥2, and let m=AB with A,B odd coprime and coprime to L. Write n=Lm. Choose a≡1 mod A, a≡−1 mod B, so a²≡1 mod m. Choose any permutation τ of the L residues. Use the unique matching π on n positions given by

    π(i) ≡ τ(i mod L) (mod L),       π(i) ≡ ai (mod m).

These congruences are bijective by the Chinese remainder theorem. They imply π(i+L)≡π(i)+aL modulo n, and the same increment relation for the inverse permutation. Coordinates modulo n here help find a placement; every rail segment actually used must avoid the cut of its circular coordinate.

For integer box dimensions w,h≥1 suppose

    ||aj||_m > w   (1≤j≤h),     ||ai||_m > h   (1≤i≤w),
    m > 2wh+w+h,

where the bars denote distance to zero modulo m. At origin z the matched point for box coordinate (i,j) has top and bottom coordinates

    z+L(i+aj),       π(z)+L(ai+j)       (mod n).

For a fixed j the entire horizontal top segment has length Lw, and the h+1 rows have disjoint closed intervals by the first spacing inequality. The analogous w+1 vertical segments of length Lh on the bottom are disjoint. At most Lw(h+1) origins would put a top edge across the missing wrap, and at most Lh(w+1) would put a bottom edge there, since π permutes the origins. Their sum is less than n. Choose an origin avoiding all wraps. Ordinarily the unused interior of a top segment includes additional matching sockets; their unused incident edges cause no identifications or intersections.

A monotone top-right staircase with t interior steps, 0≤t<min(w,h), preserves the perimeter of the rectangle and adds two corners per step. Its successive corners can be taken as (0,0),(w,0),(w,h−t), then (w−k,h−t+k−1),(w−k,h−t+k) for k=1,…,t, then (0,h). Horizontal sides occupy separate physical top rows, vertical sides separate bottom columns. Use the actual matching edge at each corner. This gives one simple internal cycle of length

    D = 2L(w+h)+4+2t,

using precisely 4+2t matching edges. No new edges or seam projections are involved. For L divisible by four, an ordinary four-turn rectangle in this stride grid has length 4 modulo 8 and exceeds four. More generally a dyadic divisible by 2L when L is a power of two requires a positive multiple of 2L turns in such a grid polygon: the perimeter in logical steps is even. This restriction is on that construction, not on all four-matching-edge cycles in the graph.

For every even D between 4L²+4L and L min(A,B) there is such a realization. Choose t∈[0,L−1] congruent to D/2−2 modulo L, then choose w,h differing by at most one with sum (D−4−2t)/(2L). Both exceed t and their sum is at most min(A,B)/2. If a bounded representative of aj had absolute value ≤w, it would equal j modulo A and −j modulo B. The inequalities w+j<min(A,B) force equality with both j and −j as integers, impossible. The second spacing inequality follows identically. The area condition follows from 2wh+w+h≤(w+h)²/2+(w+h)<AB. This interval of exact lengths is internal; it does not supply the original shore terminal spectrum.

## Simultaneously high girth, no two-arm dyadic, and an actual many-arm dyadic

Here is a self-contained existence and construction argument for every fixed desired girth g≥4. Choose a sufficiently large power of two L and begin with two L-cycles and the single protected right join. Add a matching permutation τ of opposite index parity producing girth at least g in this auxiliary cyclic base. The following exchange establishes existence and gives a finite algorithm. Maximize the number of admissible matches while keeping girth ≥g. An incomplete parity class has an unmatched top u and bottom v. All unmatched bottoms of its class lie within distance g−2 of u or could be matched directly. In maximum degree at most four every radius-g ball has at most b=2·3^g−1 sites. There are at least L/2−b matched edges in the class. If L/2>3b, one such ordinary edge xy (x top) has both sites outside the two radius-g balls of u,v. Remove xy, then add uy,xv, gaining one edge. A new cycle using just one new edge must be long by the original distances. One using both either connects x to y in the remainder, costing at least g−1 without xy, or connects a distant pair u,x or v,y. Thus girth is preserved, a contradiction to maximal size. Equivalently extend greedily whenever possible and use the same augmentation whenever blocked. The protected join is never exchanged. The initial cycles can be chosen longer than g.

Set A=3^e, B=5^e and take e sufficiently large after L. The open physical shore with its right join maps locally injectively to the high-girth auxiliary base by reducing coordinates modulo L. At the right corners the join and the matching edge have distinct images by opposite parity, and the two ordinary rail directions at internal sites have different images. A projected simple cycle is a cyclically nonbacktracking closed walk and has length ≥g. This lower bound uses no claim that the projected walk is itself simple. The two left terminals have distance at least g−3: in the base there is a reduced three-edge path between their images, using both omitted left wraps and the right join. A shorter-than-(g−3) physical path would project to a reduced path; in a graph of girth ≥g two distinct reduced paths of this combined length cannot have the same ends. It cannot equal the three-edge path since the first backward wrap is absent at x₀. Any cycle traversing the seams of the doubled host has length at least 2(g−3)+2≥g.

Color both rails by index parity. All ordinary edges flip color, while the single right join preserves it, so any cycle of H using this join is odd. All internal dyadics are in the two open rails and matching, and use a positive even number of matching edges. For just two rungs at i<j the length is 2+(j−i)+|π(j)−π(i)|. An increasing pair gives length 2 modulo B, a decreasing pair length 2 modulo A. The orders of 2 modulo 3^e and 5^e are 2·3^(e−1) and 4·5^(e−1), respectively, by binomial lifting from 2²−1 and 2⁴−1. Choose e so that one plus the smaller order exceeds log₂(2n). This excludes every possible two-rung dyadic in H. These congruences are the two-rung obstruction of the checkpoint; here each fiber has a freely chosen high-girth base permutation, and the commutation and staircase give positive conclusions on the same graph.

For the same choices enlarge e so min(A,B)≥8L. The interval just proved includes D=8L², a power of two. Here t=L−2 and one may take w=2L−1,h=2L, giving exactly 2L matching edges and a physically simple dyadic. As g grows this yields a sequence simultaneously defeating all uniform strip extractions, excluding every dyadic with fewer than four matching edges on either shore, and admitting an explicit alternative. No general upper bound on the number of matching edges in an arbitrary dyadic, and no conclusion about globally least graphs, is inferred.

## Three stored finite examples

The full double-host edge sets are stored in the files ending in `.edges.gz`. Each decompressed line after the header represents one ordinary undirected edge. Its two entries are differences from the corresponding endpoints of the preceding line, starting at (0,0). No edges are implicit. The companion JSON contains the literal cycle vertex list. The checker reads those persisted edges independently of the generator, verifies simplicity and connectivity, the degrees, both seam edges, both spanning paths, and every step and vertex of each witness. It tests all possible dyadic lengths up to the shore order for two matching edges, using the sorted diagonals i±π(i). A two-rung hit of length D has an increase D−2 on one diagonal and a strictly positive top-index increase less than D−2; conversely those two tests certify a hit.

| Base | Whole host order | Whole host girth | Shore span | Simple dyadic | Matching edges |
|---|---:|---:|---:|---:|---:|
| Scrambled, L=34 | 64,600 | 8 | 32,299 | 1,024 | 4 |
| Reflected digit, L=16 | 32,832 | 8 | 16,415 | 1,024 | 32 |
| Lifted scrambled base, L=170 | 348,840 | 10 | 174,419 | 1,024 | 4 |

All three shores excluded every two-rung dyadic. In the L=16 example the base reflects the two low bits of its digit. The 32 turns repair the modular failure of all four-turn stride-16 rectangles. Across the three examples the verifier also constructed six direct layouts (either central half, three opposite cuts) and 36 reroutings per graph. In each rerouting the other central rail runs through pairs of early and late contacts, one arm uses an actual discarded middle edge, and the second arm is a single matching edge. It verifies the disjoint rails and columns, all routed edges, private arm interiors, and the physical spans, arm costs and variations. Only these prescribed selections were tested. For the lifted base the least observed cost bound per column fell from 7,423.836 to 6,687.092. For the reflected base it fell from 896.336 to 26.469. These finite numbers are not a universal lower bound. The short-cycle packing obstruction proves the impossibility statement on the growing-girth family.

The 348,840-site host also has **no C4, C8 or C16 anywhere**. Here A=19,B=27. In a closed rail-and-rung cycle let U,V be the signed totals of its top and bottom steps. The successive coordinate invariants modulo A and B force U+V=0 mod A and U−V=0 mod B. At length ≤16 the absolute values are smaller than both moduli, hence U=V=0 as integers. Every cycle in the open strip alternates nonzero monotone rail runs with matching edges. The verifier enumerates every signed run list satisfying these two balance conditions for D=4,8,16, and every starting residue in the 170-site base, with no symmetry pruning. At length 4 no balanced list exists. At lengths 8 and 16 none of the 680 and 34,000 tests respectively closed even as a projected walk. The odd-join argument rules out any omitted even internal cycle. Independent breadth-first search gives terminal distance 23 on both shores, hence a seam-crossing cycle costs at least 48. This finite-prefix avoidance is not a new size record; its purpose is to test the four-arm repair on a graph where even the shortest three dyadic targets are unavailable. The saved 1,024-cycle proves directly that this graph cannot be a counterexample.

The L=170 base was selected by a five-sheet lift of the L=34 permutation. The independent matching-edge offsets had 78 forbidden linear equations modulo five after short-word symmetries. Seed 6406 satisfied all of them in three coordinate sweeps. The persisted full-graph verifier uses neither those equations nor the optimizer. On this base the unit successors failed to commute at every one of the 87,210 labels, whereas their 170th powers commuted at every label. The general high-girth existence argument and staircase construction are written proofs; the three named graphs and cycles received exact finite checks.

    python work/shore_push/choose_shore_sheets.py
    python work/shore_push/spanning_shore_examples.py
    python work/shore_push/verify_spanning_shore_examples.py

[Verification output](spanning_shore_verification.log) · [Local almost-commutation theorem](CommutingStrideShore.md)

**A second, independent choice of scale and arms.** A direct scan of equal-width pairs of top intervals and equal-width pairs of bottom intervals allows both relative orientations and does not assume global commutation. In the lifted example it found a simple **32-cycle** with top widths two and bottom widths twelve, using four matching edges. Together with the certified exclusions and seam distance this makes 32 the smallest dyadic cycle length of the entire 348,840-vertex host. The reflected example also has a four-arm 1,024-cycle with top widths one and bottom widths 509, even though four arms on the stride-16 grid cannot give this length. Hence the 32 turns in the original reflected witness really are a constraint of that choice of grid. The separate checker re-read both new vertex lists and verified all their edges against the saved graphs. These are individual certificates; the algorithm exhausts just its equal-width rule on a miss.

    python work/shore_push/physical_four_arm_probe.py lifted_shore_170 32 --save
    python work/shore_push/physical_four_arm_probe.py reflected_shore_16 1024 --save
    python work/shore_push/verify_spanning_shore_examples.py
