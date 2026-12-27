# Repeated socket pairs can pass every bounded connector test

The controls here are **physical graphs with extra bivalents inside the slots and on the accesses**. They do not meet the full degree assumption or the fixed positive interval-excess assumption on large real slots in folded_density.md. They test a proposed inference from the true three socket price sets, successful folds, short-shift comparisons and repeated label pairs. No assertion about the existence of a full bad block is made.

A dyadic is a power of two at least four. All paths and cycles are simple, and all prices count ordinary edges. A price set can use a different physical path at each price. Sums of sets below are ordinary sumsets. An interval has excess equal to its upper end minus twice its lower end.

## What the example achieves

There are arbitrarily large 2-connected subcubic pieces K with three specified bivalent sockets u,v,w. After two unit exits from v,w to actual labels y,z write

    Y = lengths(u,v) + 1,     Z = lengths(u,w) + 1,
    W = lengths(v,w) + 2,     F = Y union Z,     M = max F.

The following statements hold simultaneously.

1. K is dyadic-free, and folding the labels into one new vertex is simple, 2-connected and dyadic-free. The three sockets sit in distinct triangles. With the three long bundles recorded as slots, adding an apex at the sockets gives a simple cubic 3-connected logical completion.
2. Every one of Y,Z,W,F has linearly many distinct prices in M, minimum and largest ordinary gap (including the gap from zero) of order at most √M up to constant factors, and consecutive runs of order at least √M up to constant factors. The ratio of maximum to minimum tends to infinity. Yet even F has **no interval of nonnegative excess**. Each internal socket pair has a dyadic and a dyadic minus one, with its third socket avoided. The two entry pairs also supply a dyadic minus two. Neither W nor W+W has a dyadic.
3. There is an integer h tending to infinity, proportional to √M. In any sum of k≥1 menus chosen from Y,Z,W, every integer shift t with |t|≤kh/16 gives a dyadic, **except exactly** W or W+W at zero. This works even if all chosen paths must avoid their respective unused third sockets. It implies a universal comparison result below for any number of copies and arbitrary connector topology.
4. There is a 2-connected dyadic-free physical host with a fixed-end longest path P, a linear number in |P| of disjoint copies of K, one shared pair of actual labels on P, and private accesses of length 64h from distinct sites of P. All copies have the same scale and the accesses are o(M). In the binary test of two_label_conflicts.md the conflict graph is **edgeless** even using all connectors between sources avoiding the labels. The host also avoids cycles using both labels, several returns, or switches in the underlying pieces.

The density in item 4 is on the path scale. It is not a fixed density in host order at a growing threshold. The missing degree and slot hypotheses matter even if all positions, ordinary gaps and simultaneously usable socket-pair prices in this example are retained.

## The price construction

Choose a power of two h≥64, and put q=1024h, T=q² and Q=T/2. Use the notation

    [i,j]q + [x,y] = { nq+r : i≤n≤j, x≤r≤y, n and r integers }.

The initial arc prices, including the indicated charges, are

    A = [3,q/4]q + [h,3h]  union  (4q + [−1,1]),
    B = [3,q/4]q + [h,3h]  union  (8q + [−1,1]).

Use for C the union of the eight rows below.

| Row | Prices |
|---|---|
| R1 | [4,q/2+2]q + [h/4,6h] |
| R2 | [q/2+4,q−1]q + [h/4,6h] |
| R3 | Q+3q+h/4 |
| S | 8q + [1,h/4−1] |
| L | 3q+2h−5 |
| U | 3q+2h+1 |
| V | Q−3q−2h |
| H | T + [−4h,−3] |

The letters in this table name rows, not vertices. The arc between u,v has costs A−1, between u,w costs B−1 and between v,w costs C−2. An arc includes the first edge at each socket. At each socket join its two arc neighbors by an additional edge, forming a triangle.

In a path between two sockets, either take their arc or go via the other two arcs. At either end one can detour through the other corner of its triangle for a gain of one. On the indirect route bypassing the third socket costs one less than using it. These are all the possibilities since every corner triangle has only two incident bundles. Hence

    Y = (A+[0,2]) union (B+C+[−3,0]),
    Z = (B+[0,2]) union (A+C+[−3,0]),
    W = (C+[0,2]) union (A+B+[−1,2]).

Avoiding the third socket in an entry turn changes [−3,0] to [−3,−1]. The direct C+[0,2] always avoids u. Since all mixed or regular rows of A+B+[−1,2] are contained in R1+[0,2],

    W = (C+[0,2]) union (12q + [−3,4]).

These formulas give M=5T/4+3h−3 and the stated elementary menu properties. In detail, every price has a remainder in [−12h,12h] about a multiple of q, and every minimum exceeds q. No run can cover a full period. Consecutive occupied coarse indices differ by at most three, including the artificial initial index zero. This follows directly by adding the index intervals in the tables. In particular all gaps are at most 4q. Even one regular row for each menu has order q choices of coarse index and order h consecutive prices per index. At each socket pair the direct arc witnesses the stated exact prices, using 4q, 8q and 8q respectively as the powers.

## A realization, including internal cycles

This part specifies unweighted graphs. An interval grid [i,j]q+[x,y] can be made from a path of length iq+x, marking j−i+y−x vertex-disjoint interior edges. Keep these edges. Give the first j−i a parallel route of length q+1 each, the remaining marked edges a route of length two each, always with fresh interior vertices. The choices are independent on a traversal, and the only cycles within this chain have length q+2 or three.

To install a bundle with 2 or 8 rows, make a binary tree at each of the two sockets, with the first two steps unbranched and branching into two at every subsequent nonleaf vertex. Use depth d=3 for A,B and d=5 for C. Match corresponding leaves in the same order at both ends. Between each matched pair put the chain for its row decreased by 2d and by the charge (one for A,B and two for C). The corner triangle uses the first neighbor on each of the two respective bundles. There is room for the marked edges. Indeed the chain's shortest length after these subtractions is at least twice the number of its marks plus one, by substitution in the rows. The construction is subcubic, with disjoint interiors and only the prescribed socket identifications. The logical graph with the apex has three triangles joined cyclically by three edges between distinct corners, and the three remaining corners see the apex. It is 3-connected, also checked by the 45 two-vertex deletions.

The identical order of the binary trees makes each bundle a series and parallel construction. In particular a traversal uses one leaf pair, and a cycle crossing two branches of a split uses one traversal from each. These facts follow by induction because at each split the two subgraphs meet only at the common entrance and exit. The entire piece is 2-connected. One may start with a through path from each bundle forming a circuit, add the unused branches recursively as ears between old split vertices, and then add the marked-edge alternatives and corner edges.

Here are complete dyadic checks for the price construction. Within a bundle a two-branch cycle adds a price from each of two **different** rows, then subtracts twice the charge and twice the common prefix depth. This depth is one of 2,...,d−1, equal at the two ends. Outside the bundles the remaining cycles are corner triangles and turns all the way around the three bundles, the latter having prices in A+B+C+[−7,−4]. The fold only adds cycles of lengths in W. Two disjoint copies joined at their two labels supply W+W.

For clarity, all these tests except the triangles and the single-switch cycles reduce to checking grids [i,j]q+[x,y] with minimum at least q and −q<x≤y<q. Such a grid meets a dyadic exactly when 0 belongs to [x,y] and [i,j] contains a power of two. The following details give the principal exclusions, with the complete grid test reproduced by check_repeated_turns.py.

* The A or B split uses a regular and exceptional row, giving positive remainder after subtracting at most six. In C any two positive-remainder rows except possibly S have remainder at least h/4 each. Even S plus another positive row exceeds the subtraction, which is at most twelve. Row H plus any other lies strictly between T and 2T after subtraction. Row V with R1 or S lies strictly between Q and T, with R2 between T and 2T, with R3 just below T. With L or U its totals before subtraction are Q−5 and Q+1.
* In A+B+C+[−7,−4] a regular contribution from A or B makes the combined A+B remainder at least h−1. Adding a positive C remainder therefore cannot leave zero. The two exceptional contributions together are at coarse index 12. With S the resulting coarse index 20 is not a power, and the other positive C rows have remainder too large for cancellation. Row V gives a total strictly between Q and T, and row H strictly between T and 2T.
* For W itself the only row with zero among its remainders is at index 12. For W+W the positive-remainder pairs give no zero. A row at index 12 can cancel a small remainder only at total index 20 or 24, neither a power. Row H, now extended up to T−1, still gives sums strictly between T and 2T including with itself. The V cases with R1,R2,R3,S stay on the same sides of the powers as above. With L and U the sums now lie respectively in Q+[−5,−1] and Q+[1,5]. Twice V lies below T and above Q, and V with the extra index 12 lies between Q and T.

## Every bounded shifted sum

Both proper entry menus include every price jq+r with

    j in [q/2,3q/4−3] union [q+3,5q/4],     |r|≤7h/8.

Combine the regular part of the opposite entry arc with row V or H and bypass the third socket. On the label turn, C+[0,2] gives jq+h/4 for every j from 4 to q−1, and the entire interval T+[−4h,−1].

Let s entry menus and w label turns be selected, k=s+w. Put b=floor(w/3) and r=w−b. Use b copies of the last interval and r of the regular label-turn choices. Except for w=0,s=1 or 2, the available coarse indices include every integer from

    L = sq/2 + 4r + bq     to     U = 5sq/4 + (q−1)r + bq.

Indeed changing an entry menu to the upper interval shifts the next left endpoint by q/2+3. The common width is at least s(q/4−3)+r(q−5), which covers this shift when s≥3 or r≥1. With no entry menu there is only one interval. Now U≥2L because r≥2b. In the two exceptional cases L itself is a power. Thus choose a power as coarse index in all cases.

The simultaneous remainders include every integer in

    [−7hs/8 + hr/4 − 4hb,     7hs/8 + hr/4 − b].

This contains [−kh/16,kh/16] if w=0, if s≥1 and w≤2, or if w≥3. For the last assertion use w/5≤b≤w/3. Hence any required shift in that range can be canceled. For one or two label turns alone, positive shifts are handled by H and negative ones by S, except that for two terms and shifts ±1 use V with L or U as above. Zero is impossible for these two words, as proved earlier. This proves the shift statement with actual proper turns, without prescribing a common power between different tests.

## Arbitrary comparisons using whole copies

The shift statement has a graph interpretation. Take any nonempty finite system of copies. Identify socket vertices or attach them at vertices of an ordinary simple connector graph J, in any pattern. Include isolated vertices of J as needed. Count two incidences per attached socket. Require at least three total incidences at each vertex of J, except possibly one with two. Assume no nonempty subgraph of J has minimum degree at least two and at most one bivalent. In a comparison below the one-defect minimum this last condition follows from dyadic-freeness of J. Here it is an explicit hypothesis.

Project each piece to a new three-edge star, retaining parallel spokes. On every simple circuit through k stars require at most kh/16 ordinary connector edges. Two parallel spokes count as a circuit. Then the assembled physical graph **must contain a dyadic cycle**. The count is required only at J, despite the extra deficiencies inside these controls.

Indeed a circuit with s entry turns and w label turns costs a sum of their charged prices shifted by the number of connector edges minus s+2w. Its absolute shift is at most kh/16. Proper choices lift even when the unused socket belongs to a connector vertex elsewhere on the circuit. At a parallel pair the endpoints alone are identified. So in a dyadic-free assembly every circuit through stars has only one or two label turns and exactly two ordinary edges per star in total. Every entry spoke is a bridge.

In a component containing a star delete bridges and look at a leaf of the resulting tree of components that avoids the possible deficient connector vertex. There are at least two leaves. If this leaf has no star, its connector vertices retain full degrees except possibly the endpoint of the deleted bridge. If the leaf is nontrivial that endpoint retains at least two incidences by bridgelessness. A singleton would have had total incidence at most two. Both options are excluded.

If a leaf contains a star it contains just one, since each must send an entry bridge out. The other two spokes stay inside, and their endpoints v,w are distinct since otherwise there is a zero-connector circuit. Every simple v,w path in this leaf's connector subgraph has length exactly two, and one exists by bridgelessness. Write it v,x,w. The middle site x is ordinary, full, and has a third neighbor. If a path from that neighbor avoiding x reached either v or w, stopping at the first of them would give a longer v,w path. Otherwise its entire component off x, restored with x and the edges into it, has all sites full except possibly x. Prune x if a leaf, leaving at most one bivalent in a nonempty subgraph of J. This is the last contradiction.

Thus even comparisons with arbitrary identification patterns and any number of repeated copies will give their required hits if their connector costs per turn are bounded on this scale. This is separate from an argument modifying the interior of a piece.

## The real repeated pair with access

Make a path P from y to z of length 5T+256h. Place one source at each edge coordinate

    2T+128h + jq+i,          0≤j<q,   0≤i<h.

Use a different K at every source, with the two actual exit edges to y,z and a private path of length 64h to u. This gives qh=T/1024 sources. The graph is simple and 2-connected. For example start with P and one return via a piece, add the other returns by ears, complete the interiors, and then add the accesses. The natural y,z path P is longest between its ends. Any alternative y,z path uses one W turn, or replaces at least one of the two outer rail portions by an arm of length at most M+64h<2T. Each outer portion to a source costs more than 2T. A two-arm alternative has length less than 4T plus the middle span, which is less than T.

Each cycle outside the local pieces uses each visited record once, as there are only three joining edges. It uses at most four records since every such traversal touches y or z. The following intervals are for remainders about multiples of q, in units of h.

| Contribution | Remainder bounds |
|---|---|
| Access plus entry turn | [52,76] |
| Label-to-label turn | [−7,7] |
| Rail interval from label to source | [127,129] |
| Rail interval between sources | [−1,1] |

Split the rail at all used source positions if needed. A full y,z rail has remainder 256. At most two outer rail portions and at most four middle portions occur. If a cycle uses any access or outer portion, its summed remainder is strictly positive and strictly less than 1024. Its length exceeds q, so cannot be dyadic. Otherwise it uses just two label-to-label turns and was excluded by W+W. In particular after deleting the labels the only simple connector between two sources is their rail interval, and even the sum of any two access arms plus this distance has remainder in [103,153]. The binary conflict graph has no edges.

All blocks are actual, including the socket alternatives and the use of both labels. In contrast, the graph is far from full degree. Each long bundle contains ordinary subdivisions with no missing-degree repair, its large price does not come with proportional interval excess, and the logical completions do not grow with the price. Thus the result limits a price-only implication. It does not rule out using the full slot structure, inside comparisons, or the degree requirements of the genuine folded blocks.

Run `python -B check_repeated_turns.py` and compare [the receipt](check_repeated_turns.txt). A separate [bounded connector probe](connector_probe.py) has [its own receipt](connector_probe.txt). The checks include literal small switch networks, all projected rail circuit types, logical connectivity, exact grid arithmetic at three scales and the inequalities on short words. The all-scale and arbitrary-connector statements are written arguments.
