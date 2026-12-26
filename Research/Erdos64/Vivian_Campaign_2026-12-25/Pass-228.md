# Pass 228 — The tight prism cannot occur below order 50; a stricter hexagon budget

**Status: OPEN.** This pass completes the prism-extension exclusion begun in [Pass 227](Pass-227.md) and uses the principal's exact rooted A-overlay catalogue to strengthen the small balanced-cut hexagon count. The conclusion is **not** that every small-branch candidate contains the prism. The principal's newer [modulus-eight](https://github.com/EvanDashRust/Conjecture-Killers/blob/4b5a46cd38fedfb72328a4eba750c020f429da89/Research/Erdos64/work/astra63/eight_block.md), [modulus-four access](https://github.com/EvanDashRust/Conjecture-Killers/blob/4b5a46cd38fedfb72328a4eba750c020f429da89/Research/Erdos64/work/astra63/four_access.md) and [endblock exclusion](https://github.com/EvanDashRust/Conjecture-Killers/blob/4b5a46cd38fedfb72328a4eba750c020f429da89/Research/Erdos64/work/astra63/paired_endblocks.md) concern the separate embedded growing hypotheses; no finite comparison is inferred from those results.

## 1. The physical theorem and additional exact tests

**Theorem.** A finite simple dyadic-free subcubic graph G with minimum degree two and at most two bivalent sites, containing the 20-site pentagonal prism P of Pass 227 as a subgraph, has order at least **50**. In particular the small balanced five-edge branch (18<=u<=24, order 2u) cannot contain P, not even as a noninduced subgraph of its crossing graph.

The socket labels and P itself are exactly those in Pass 227. Write tau for the original degree-two sites lying in P (0<=tau<=2) and T=2-tau as an upper bound for all original bivalent exterior sites. A socket's active edge is its third actual edge, if present. No interior site of P has capacity for an additional edge. All statements below concern the full graph G; in particular exterior triangles are **not** excluded.

We extend the independent literal path enumeration of Pass 227:
* All same-color socket pairs have a dyadic closure for every exterior length 2,4,6,8,10. All opposite-color pairs have a closure for lengths 1,3,5. At length seven the only opposite-color pairs without this closure are the perfect matching
  `(2,14), (6,17), (7,12), (8,11), (9,16)`.
* For two parity-reversing exterior returns with disjoint endpoints and outside interiors, the two crosswise disjoint interior paths test of Pass 227 gives the following additional results:

| Lengths | closed / tested |
|---|---:|
| 3,3 | 130 / 130 |
| 3,4 | 300 / 300 |
| 3,5 | 240 / 260 |
| 3,6 | 250 / 300 |
| 4,4 | 190 / 200 |
| 4,5 | 250 / 300 |
| 5,5 | 90 / 130 |

For each fixed length-three endpoint pair there is **exactly one** disjoint length-five pair still compatible under this test. For length-five returns, a family of pairwise compatible vertex-disjoint endpoint pairs has size **at most two** (40 two-pair families, no three-pair family). This is an exact ten-socket finite check, not an assumed geometric generalization. All path tests include physical vertex-disjointness inside P, and the outside paths used in the arguments below are disjoint whenever the two-return test is applied.

Pass 227 sections 3--4 already show that a prism in a graph with fewer than 50 sites can have neither an internal chord nor a shared first exterior neighbor: their proofs did not depend on the maximum-cut structure, just on the 28-site exterior order upper bound. More precisely they give exterior lower bounds at least 30 in the chord case, and at least 29 in the shared-first-neighbor case with tau<=1 (at least 30 with tau=2). Since G's order parity equals the number of its bivalents modulo two, 29 exterior sites with tau=1 would still allow order 49 if G has exactly one bivalent. But in that subcase T can be taken as zero (the actual number of exterior degree-two sites), sharpening the Pass 227 count from 29 to 31. The chord lower bound is 36-3tau>=30. For the shared-first-neighbor case tau=0 gives at least 32, tau=2 at least 30. These are therefore incompatible with order below 50 in all cases. Alternatively one may simply use the following proof with the weaker goal of excluding orders at most 48, which suffices for the balanced small branch.

We now exclude the remaining extensions without either an internal chord or a shared first neighbor.

## 2. The elementary layer restrictions

There are a=10-tau active sockets with pairwise distinct outside neighbors, called roots. A return through two adjacent roots has length three, so it must be parity-reversing: their sockets have the same P color. Two adjacent root-root edges would give a return of length four between their two outer sockets, of the correct parity (both outer sockets have the same P color), forbidden. Thus the graph induced by the roots is a matching. Two distinct root-root edges would give disjoint returns of lengths 3,3, excluded by the table. **There is at most one root-root edge**.

In a region without root-root edges, each root has two children if cubic and one if bivalent; children are distinct exterior vertices, not roots or prism vertices. A child shared by two roots gives a length-four return, so the two corresponding sockets have opposite colors. It cannot be shared by three roots (two of their socket colors would agree). Two roots cannot share two children (a square). If a root shares its two children with different roots, the other sockets have the same color and the path through the two children and the common root gives a length-six return of the correct parity, forbidden. Thus shared children pair the roots in a matching.

A **private child** is incident to just its own root. With roots having no further edges between themselves, a cross edge between private children of different roots gives an exterior length-five return; their sockets must have the same color. Such edges pair groups of children in the following sense:
* A private child cannot join two children of another group (the two children and their root together create a square), nor children of two different groups (return length six of the correct parity between the latter groups). Thus each private child has at most one cross edge.
* If the two different children of one root meet children from two distinct other root groups, the exterior path between the latter sockets through that middle root has length eight, of the correct parity. This is excluded by the length-eight same-color test. Therefore the group pairs supporting cross edges form a matching.
* A pair of groups can support one edge or two edges. In the double case both groups have two distinct private children. If both sibling edges are present within the two groups, the two sibling edges and two cross edges form a square.

For each distinct group pair pick one cross edge and its length-five return. These chosen returns are vertex-disjoint outside P and at their socket ends. By the (5,5) compatibility enumeration there are at most two such group pairs, or at most one if there is a disjoint length-three return to compare with them.

The last bullet about sibling edges is important for the counting. Relative to a lower bound on outward incidences that permits every potential sibling edge, a single cross edge reduces the incidence count by two. Two cross edges reduce by four, but at least one of the two sibling edges must be absent, increasing the count back by at least two. Thus the **net reduction is at most two per group pair** (not four). A group with only one private child cannot support two cross edges.

Finally a new third-layer vertex incident to private children of two distinct roots is an exterior length-six return. It cannot join roots of the same socket color, and it cannot have three incoming private-child incidences because some two of the corresponding colors agree. Two children of the same root cannot share that vertex by square exclusion. Hence at most two such incidences can use any one new third-layer vertex.

## 3. If a root-root edge exists, at least 29 exterior sites are needed

Let the unique root-root edge be rs with sockets x,y, which have the same color. Call these two roots special and put m=a-2=8-tau for the number of other, ordinary, roots.

An exterior path from an ordinary socket to one special root, first avoiding the other special root and of length l<=4, would give two returns to x,y of lengths l+1 and l+2. One has the correct parity and length at most six. Thus no such path exists. In particular the ordinary roots' first two child layers avoid the special roots and their immediate outside children, and the ordinary third layer also avoids the special roots and their immediate children.

Among ordinary roots there can be no shared child because a length-four parity-reversing return, disjoint from rs and its socket endpoints, is excluded by the (3,4) table. The ordinary private children therefore satisfy all the preceding group-pair rules, and at most one H5 group pair may have cross edges (the unique compatible 3,5 pair). Let t_or,t_oc count original bivalents at ordinary roots and their children. We have at least m ordinary roots, 2m-t_or ordinary children, and at least

    F = 2m-t_or-t_oc-2

outward incidences from the ordinary children to new third-layer vertices. Indeed within each root's children permit the sibling edge, so the baseline is two outward incidences per root less terminal losses, and the single possible group pair yields a net reduction at most two.

The two special roots are adjacent, and have respectively at most one child other than the other special root. There are exactly 2-t_sr such children, where t_sr counts original bivalent special roots. The children are distinct: if both special roots joined the same child, a return of length four between the same-color sockets x,y would result. Their children cannot be adjacent (that would make a square with rs), and cannot share a grandchild (that would give a length-six correct-parity return to x,y). They thus give

    S = 4-2t_sr-t_sc

incidences to new vertices, where t_sc counts original bivalent special children. None meets an ordinary root or ordinary second-layer vertex by the short-return comparison above. Thus all these incidences end either at fresh vertices or at ordinary third-layer vertices.

A third-layer vertex meeting a special child and two ordinary children is impossible. If the two ordinary children have the same root, they form a square. Otherwise for either ordinary socket z there is a path of length five from z to the special root, giving returns of lengths six and seven to x,y. For a meeting along the branch at r, the length-six return to x would be forbidden unless z has the opposite color from x. The length-seven return to y then must be one of the five surviving opposite-color pairs in section 1. For this fixed y there is **at most one** such z. Thus two distinct ordinary roots cannot meet that third-layer vertex. The same argument holds for the branch at s. Two special children cannot share a vertex as already noted. It follows that every new vertex in the union of these layers receives at most two of the counted ordinary/special incidences.

The outside order is consequently at least

    m+(2m-t_or)+2+(2-t_sr)+ceil((F+S)/2)
       >= 4m+5-2T = 33-2tau >=29.

The first four summands count distinct sites; no new counted vertex can be a prism site because every active socket's attachment is already a distinct root. At tau=2 the graph has exactly two bivalents, so its order is even; at tau<=1 the exterior lower bound is at least 31. Thus this case has order at least 50.

## 4. If no root-root edge exists, at least 30 exterior sites are needed

Use all a active sockets. Let k be the number of shared children (a matching between opposite-color roots as shown in section 2). The second layer has exactly 2a-t_1-k sites, where t_1 counts original bivalent roots. Each of the 2k paired roots has one shared child and also one private child if cubic.

A shared child c has two parent roots of opposite socket colors. Its possible third edge cannot go to any other root (three parents would include same-color sockets), or to any second-layer site d. To see the latter take a root t of d; if t is outside the pair, one of the two opposite-color parent sockets of c is opposite in color to t, so following its root, c, d, t gives an exterior length-five correct-parity return. If t is one of the pair, use the *other* parent socket for the same argument. If d itself is shared, the identical choice of a distinct root works. A shared child cannot join a prism vertex because every prism-extra-edge endpoint has already been classified as a root.

Hence a cubic shared child has one edge to a new third-layer vertex; a bivalent shared child has none. This new third-layer vertex is private to that shared child: if it also met a private child of one of its parent roots we would get a square. If it met a private child of another root, use the same-color choice among the opposite parent sockets of c to get a correct-parity length-six return. If it met another shared child, their two parent pairs are disjoint and again a same-color choice gives that length-six return. Thus the shared children give exactly k-t_sh distinct new vertices separate from all the incoming private-child edges.

Count private-child forward incidences, allowing sibling edges in every unpaired root group. For each unpaired cubic root this gives at least two (less applicable terminal losses). For a paired cubic root, its single private child cannot join its shared sibling and so gives at least two (less its child's terminal loss); a paired bivalent root has no private child, a loss of two. In total the lower bound is at least 2a-2T before cross edges, including all possible original bivalent losses conservatively. The group-pair rule applies to private children even when a root is paired by a shared child. There are at most two distinct group pairs supporting cross edges, with a net reduction of at most two incidences each relative to the sibling-allowed baseline. A paired root has at most one private child, so double edges between groups can only arise between two unpaired roots, where the square exclusion supplies the necessary missing sibling edge. Thus there are at least 2a-2T-4 private-child forward incidences. They reach new sites: edges to other roots would make the child shared, and every edge inside the second layer was already accounted for as a sibling or cross edge. Each new site receives at most two such incidences.

We need take care not to spend a terminal twice in the last estimate. Let t_pr, t_pc count the original bivalents among paired roots and among private children, and let t_ur count unpaired bivalent roots. More precisely, the baseline loss is at most 2t_pr+t_ur+t_pc, bounded by 2(T-t_sh), and it does not count original bivalents among the shared children. Thus the number of outside vertices is at least

    a + (2a-t_1-k) + ceil((2a-2(T-t_sh)-4)/2) + (k-t_sh)
       = 4a-t_1-T-2
       >= 4a-2T-2 = 34-2tau >=30.

This counting includes k=0. It is independent of whether k=0,1,2 or any other size allowed by the pair restrictions; no enumeration of a putative entire graph is required. This finishes the physical theorem.

## 5. A stricter local A-anchor budget in the small five-edge branch

Retain the principal's exact [short-representative count](https://github.com/EvanDashRust/Conjecture-Killers/blob/cf3a9c6ba1f8d2c227d4219ab84f1877e6357e80/Research/Erdos64/work/astra63/hexagon_budget.md) under its balanced five-edge assumptions. All comparisons and local template classifications here are under those assumptions, with u<=24. In particular any additive triple is represented by a singleton, triangle, or one of the two seven-column shapes A and B (the fifteen-column shape has already been excluded by the exterior count). Let L be the number of additive triples, T_hex the number of hexagons, n_A,n_B the counts of the corresponding seven-column shapes. Let H_A be the number of hexagons anchoring at least one A representative. Each A has two anchors; an anchor supports at most two A's. The principal proved

    L <= u + T_hex + n_A + n_B,
    n_A <= H_A <= 2n_A.

We add the following local deduction: **if a hexagon anchors two A's and each of its two non-root columns lies on another hexagon, then the physical prism P occurs.**

Here is the complete finite check conditional on the principal's already verified two-A overlay catalogue (see [pair receipt](https://github.com/EvanDashRust/Conjecture-Killers/blob/cf3a9c6ba1f8d2c227d4219ab84f1877e6357e80/Research/Erdos64/work/astra63/pair_patterns.txt), fixed triangle 1 1). Use the A0 template numbered

    (0,1,2), (1,3,4), (3,5,10), (4,5,6),
    (6,7,8), (2,7,9), (8,9,11).

The anchor is columns 1,2,3, with root column 2. The two simultaneous A overlays at that anchor are exactly the following extensions, up to identifying the template symmetries as specified in that receipt:

* overlap four: append columns (6,12,13), (0,12,14), (13,14,15);
* overlap six: append column (0,9,12).

The principal's checked extra-hexagon patterns at column 1 require a new column touching row pair (0,3) or (2,3), while at column 3 require (5,7), (4,8), or (5,8). The two extensions cannot be the same new column because the required row pairs are disjoint. In each of the two overlay cases test every possible third row for each extension in turn: it is either an existing row (including ones outside the first A already in the overlay) or one fresh row, subject to row degree at most three. Test independence of column triples, no span word of weight one or two, and literal C4,C8,C16 exclusion. Tests include both extensions simultaneously; shared fresh rows are allowed. The extra required hexagons are distinct from the old anchor, which by the principal has t(2)=1 and t(1),t(3)<=2.

Results:
* Overlap four admits no extra at column 1 and no extra at column 3, even taken separately.
* Overlap six permits two first choices at column 1, (0,3,13) and (2,3,13), and two at column 3 in isolation. Exactly one simultaneous extension survives, `(0,3,13),(5,8,14)`. It is precisely the principal's ten-column padded prism: retain physical rows 0 through 9. Therefore it cannot appear in the small branch, by sections 1--4.

This calculation is independent of how the remaining leaf rows are attached outside the templates, and does not assume that a row which appears as an odd leaf in one template is globally degree one. It does rely on the principal's full local overlap/extra-hexagon classification and the absence of mixed short-representation rows established in that source; it is not a new full classification of triples.

Now use the principal's unit allocation (1/t(v)) to each hexagon through v. A hexagon anchoring one A has at least (1+1/2+1/2=2) allocated units (root t=1, other two t<=2), but requires only 1.5 units (itself plus half the cost of its one A). It yields spare at least 0.5. A hexagon anchoring two A's requires two units, but one of the other two columns must have t=1 by the deduction and prism exclusion. It receives at least 2.5, again spare at least 0.5. Thus every anchor yields at least half a unit not used by the principal's original bound.

These spares are separate from the principal's theta/unused-middle savings: theta hexagons and the additional hexagons used for the small-tree (1/6) saving there cannot anchor any A, as established in that argument. The original small-u proof bounded the net extra charge from t=4 columns after those nonanchor savings by a number strictly less than one. Subtract our new spare for H_A anchors to obtain

    T_hex+n_A+n_B + H_A/2 < u+1,
    L <= 2u - floor(H_A/2) <= 2u - floor(n_A/2).               (1)

Also if any A exists then H_A>=2, so L<=2u-1 in that situation, even when n_A=1. This strictly sharpens the principal's small-branch budget whenever any A is present. It does not yet exclude the small branch; in particular we have not forced enough A anchors or a large enough additive-triple lower count at every u.

## 6. Verification and next directions

`PrismClosure228.js` independently enumerates all full physical path masks between prism sockets, verifies the short-return tables and the unique length-seven partner for each socket, classifies compatible length-five return families (40 maximum families of size two), and evaluates the finite layer bounds for tau in {0,1,2}. It reproduces the two explicit rooted A overlays from the principal receipt and checks all 213 local row-extension candidates (75 and 138 by overlay, including the separate single extensions). The sole simultaneous completion is the ten-column prism. No actual graph from the unrestricted class is fabricated, and no numerical search cap is extrapolated. No Lean certification is claimed.

Next targets: strengthen the additive triple lower bounds and the no-prism hexagon budget, or prove the required supply of saturated configurations. The independent large-branch four-loss search remains pending beyond the verified prefix. The finite rank-minimum descent and its cubic block test of [Pass 226](Pass-226.md) remain complementary attack routes; the unrestricted problem is open.
