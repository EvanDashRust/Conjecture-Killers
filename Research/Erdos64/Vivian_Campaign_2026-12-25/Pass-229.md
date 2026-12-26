# Pass 229 — The tight prism cannot occur below order 52

**Status: OPEN.** We complete the first order boundary after [Pass 228](Pass-228.md). A dyadic-free simple subcubic graph of minimum degree two with at most two bivalent sites containing the twenty-site pentagonal prism P must now have order at least **52**. The proof is independent of whether P is contained in a balanced cut. It removes all order-50 extensions and also rules out order 51. This is a conditional fixed-pattern exclusion, not an assertion of a prism in every hypothetical witness.

The principal's latest [updated Vise handoff](https://github.com/EvanDashRust/Conjecture-Killers/blob/6d6c344a4e5ef57bfc347d781a8b01caf26404b1/Research/Erdos64/work/astra63/ViseHandoff.md) correctly separates its growing pendant-pruning route from the finite rank/order comparisons here.

## 1. Exact path checks and a useful final-layer obstruction

Use the socket labels, exterior paths and layers of Passes 227--228. A root is the first neighbor outside P of an active socket, and a child is a second-layer vertex. When a root is cubic with two distinct private children joined by their sibling edge, call it a **triangle root**. Each of its two children is already incident with that root and with the other child, so can have only one edge to a further vertex. If such a third-layer vertex z is reached from this triangle root's child, there are two exterior routes from the socket to z of lengths three and four, differing in whether they use the sibling edge.

The physical prism path enumeration gives the following opposite-color socket pairs admitting a parity-correct return of length seven without an already forced dyadic:

    (2,14), (6,17), (7,12), (8,11), (9,16).

At length nine the corresponding list is

    (2,11), (2,16), (6,12), (6,16), (7,11),
    (7,17), (8,12), (8,14), (9,14), (9,17).

The sets are disjoint. Recall every same-color return of length eight is excluded. Hence an edge between two third-layer vertices of different triangle-root groups is forbidden: they would give exterior returns of lengths 7,8,9 between the associated sockets, by choosing the direct or sibling-detour route independently. If their colors agree use length eight; otherwise one of lengths seven and nine closes a dyadic. The routes used have disjoint internal vertices because the children are private. If the third-layer vertices belong to the same triangle root, they use different children (each child has just one forward edge); joining them makes a square via the sibling edge. Thus **two third-layer vertices reached by triangle roots cannot be adjacent**. This remains true if the vertices have additional parents in other root groups.

For later use, the exact two-return tables (from the literal prism simple path masks and crosswise disjoint closure test) give:

| Wrong-parity lengths | Closed / disjoint endpoint patterns |
|---|---:|
| 4,4 | 190 / 200 |
| 4,5 | 250 / 300 |
| 5,5 | 90 / 130 |
| 5,6 | 170 / 300 |
| 6,6 | 50 / 200 |

A set of pairwise compatible disjoint length-four endpoint pairs has size at most two. There are exactly ten two-pair families surviving the test and no three-pair family. The new replay verifies this and the old length-five family bound. All remaining compatibility claims below use only sufficient physical cycle closures; repeated endpoints are not treated as disjoint paths.

## 2. At order 50 an internal chord is impossible

In the internal-chord case Pass 228 proves that the exterior order is at least 36-3tau, where tau is the number of original bivalent sites inside P. At order 50 the exterior has thirty sites. Thus tau=2, with no exterior bivalent sites, and exactly six active sockets attaching outside P (two others are the original bivalents, and the internal chord consumes two). The Pass 228 lower bound must be attained: six distinct roots, twelve distinct children, and twelve distinct third-layer vertices; all six roots are triangle roots. The saturation claims follow from the counting proof: no return through six is possible between the six active sockets, each root has two distinct children, and to achieve only twelve forward incidences every pair of siblings must be joined. Each of the twelve third-layer vertices has just one edge to its parent child.

All exterior sites are now counted. Since each root and each child is cubic and already supplied, and every prism socket is either supplied or a genuine bivalent, a third-layer vertex must receive two further edges from other third-layer sites. But section 1 forbids any edge between these sites, including within a single group. Contradiction.

## 3. At order 50 a shared first neighbor is impossible too

With no internal chord, Pass 228 shows that if two sockets share a first neighbor x they have opposite colors, and there is only one such shared neighbor. For tau=0 the ordinary-root lower count alone exceeds thirty. For tau=1 the ordinary-root count is at least 29 if the one possible exterior bivalent is in that portion, plus the cubic shared root and at least one child disjoint from it. If the exterior bivalent is instead the shared root, the ordinary-root count has no terminal loss and is at least 31. Hence tau=2 is necessary.

There are then six ordinary roots and no external bivalents. As in Pass 228 section 4, the four-site branch through x consists of x, its child and that child's two further neighbors. These four vertices are distinct and avoid all the ordinary first three layers. The ordinary portion must attain its lower count 26 exactly: six roots, twelve children, at least eight third-layer sites (the only possible overlaps are the at most two matched endpoint pairs surviving the (2,6) return test). In particular the ordinary third-layer count is eight.

Every ordinary root supplies at least two forward incidences, with equality only if its siblings are joined (no cross edges within the ordinary first two layers can survive the disjoint short-return test with the shared length-two return). If a pair of roots can share a third-layer vertex, their two sets of outgoing incidences occupy at least the maximum of their individual sizes, and the allowed collision pairs are a matching of size at most two. To attain eight vertices, both allowed pairs must be used, each with exactly two forward incidences from each root; the two remaining roots each supply two. Thus all six ordinary roots are triangle roots and there are exactly twelve incoming incidences to their eight third-layer vertices.

There are no unused exterior vertices. The ordinary roots and children are saturated. The eight ordinary third-layer sites need total remaining degree 3*8-12=12. By section 1 there cannot be edges among them, so all remaining edges would have to go to the two last sites of the four-site shared branch. Those two sites have at most four residual incidences together, since each already has an edge to the child of x (x and the child are saturated). This cannot supply twelve. Contradiction.

## 4. At order 50 there is no root-root edge with distinct first neighbors

The prior lower bound for the one-root-edge branch is 33-2tau exterior sites (Pass 228 section 3), hence tau=2. There are six ordinary roots, the two adjacent special roots, their twelve ordinary private children and two distinct special children. All first- and second-layer sites are cubic, and there are no shared children of ordinary roots. The special children have four distinct third-layer neighbors, with at most two total incidences at any third-layer site counting both ordinary and special sides, by the unique length-seven partner argument of Pass 228. The ordinary forward count is at least 2*6-2=10, since only one distinct length-five group pair is compatible with the special length-three path, and even a double pair saves only two net incidences relative to the sibling baseline. Thus the new layer has at least seven vertices. The exterior total is already at least 6+12+2+2+7=29.

We exclude the one unit of possible slack by using the same sibling-detour physics as in section 1. At order 50, tau=2 and all roots/children are cubic. There are exactly eight third-layer sites (30 exterior minus 8 roots and 14 children). Every new site can receive at most two of the counted incidences, and the four special-child incidences reach four distinct sites. With F ordinary forward incidences we have F+4<=16, and F is even: if e counts ordinary cross edges and b missing ordinary sibling edges, F=12+2b-2e. The net reduction is at most two, so **F=10 or 12**.

An ordinary triangle root at socket u cannot supply an incidence at a special third-layer site at all. Suppose it does, on the branch at r (the special roots have sockets x,y, of the same color). One length-six return from u to x is obtained using the two direct three-edge accesses. If u agrees in color with x, that is forbidden. Otherwise the sibling detour from u gives a length-seven return to x; using instead the direct u access and the path from the other special socket y via the root-edge gives a length-seven return to y. These lie wholly outside P and give two different opposite-color length-seven endpoint pairs using u. But the allowed length-seven pairs form a matching, impossible. The argument on the other branch is identical.

Now call an ordinary triangle root **incompatible** if its socket is neither of the two length-seven partners of x and y. There are at most two ordinary sockets not incompatible. Every third-layer site z reached from an incompatible triangle root u has no incoming special incidence by the preceding argument. Its possible residual neighbors w have the following exclusions.

* If w is a special third-layer site on the branch at r, there is a return from u to x through zw of length seven (using the two direct accesses). If u has the opposite color, this is forbidden because u is not x's length-seven partner. If u has the same color, using the sibling detour at u makes a length-eight correct-parity return, forbidden. The same holds on the other special branch.
* If w has two ordinary parents, one has the same color as u (the two parent roots must have opposite colors by the correct-parity length-six test). If that parent differs from u, the length-four sibling detour from u to z and the direct length-three access at w plus zw give a forbidden correct-parity length-eight return. If it is u, the two different children of that triangle root and zw form a square.
* If w has a triangle-root parent, then it is forbidden by section 1, including when w is a singleton.

Thus every residual neighbor of z would need to be an **ordinary-only singleton with a nontriangle parent**. The two incoming incidences of a double site cannot both use the same root (C4), and the special sites were excluded above.

If F=12, all eight third-layer sites have two incoming incidences, so no singleton exists. There are at least three ordinary triangle roots supplying forward incidences: e=b<=2, hence at least four of six ordinary roots have sibling edges, and at most one of those can send no forward incidence (a double H5 pair cannot have both sibling edges). At least one supplying triangle root is incompatible. Its third site must receive a further edge because it has at most two incoming incidences, contradicting the neighbor exclusion.

If F=10, then e-b=1. In the single-cross-edge case all six ordinary roots have sibling edges, and in particular more than two supplying triangle roots; again there is no possible neighbor of the specified kind. In the double-cross-edge case exactly one sibling is missing, at one of the two H5 roots. That nontriangle root supplies two incidences; the other H5 root has a sibling but no forward incidence, and the remaining four triangle roots supply two each. At most two special third sites could have an ordinary incidence, since no triangle root can give one to a special site and the sole nontriangle root has only two. Therefore at least two of the four special sites are singletons. The fourteen counted forward incidences at eight sites permit exactly two singletons altogether. Both must be special sites, leaving **no ordinary-only singleton**. At least two of the four supplying triangle roots are incompatible; again their third sites need an impossible residual neighbor.

This excludes the last root-edge branch at order 50. The argument uses the full graph's residual degree, which was not accounted for by just the earlier lower-bound layer calculation.

## 5. No-root-root case at order 50: complete exclusion

Assume no chord, no repeated first neighbors and no root-root edge. The bound 34-2tau in Pass 228 section 4 again forces tau=2. Thus there are eight roots, every outside vertex cubic. Let k count shared children. These pair roots in an opposite-color matching. Pick one length-four path for each such pair (there are no shared endpoints or interiors across distinct pairs). The (4,4) table implies k<=2.

The second layer has exactly 16-k vertices; each shared child must send one edge to its own new third-layer site, private to that child, by Pass 228. If F is the total forward incidence count from private children, the remaining new sites can each receive at most two incidences, from opposite-color root groups. The lower bound F>=12 was proved in Pass 228. At outside order thirty we must have

    30 >= 8 + (16-k) + k + ceil(F/2).

Consequently F=12 exactly, the private third layer consists of six sites each with two incoming incidences from opposite-color roots, and all sites of G are accounted for. The six private sites each still need one edge, and the k distinct shared-third sites each still need two edges. Those edges can go only to other third-layer sites: all other degrees are already supplied. This is the critical saturation gained from the exact order count.

### A triangle root cannot supply a private third-layer incidence

Suppose a private third site z has a triangle-root parent r, with socket x. Any possible third-layer neighbor w has a parent socket y of the **same color as x**, because a private site has two opposite-color parent roots, and a shared site has the two opposite-color parents of its shared child. If y differs from x, take the length-four sibling-detour route from x to z and the length-three direct route from w to y. They have disjoint internal support (root groups distinct; r is unpaired). Together with the new edge they make a length-eight exterior return of the correct parity, forbidden. If y=x, then w must also be a private site using r's other child; they cannot use the same child since a triangle root child already has its sibling edge and root edge. The edge zw would make a square via the siblings. A shared site cannot have r as one of its parents since r has no shared child. Therefore **z has no possible residual neighbor**, contradiction.

### Equality in the forward budget

Let e count cross edges between private children, and let b count unpaired roots lacking their sibling edge. With all exterior sites cubic,

    F = 16 + 2b - 2e = 12, so e-b=2.

Every paired root has one private child and cannot have a sibling edge to its shared child. Thus its private forward baseline is exactly two. All other roots have baseline two if they have a sibling edge, otherwise four. This gives the displayed exact equality.

As before there are at most two cross-edge root-group pairs (length-five returns). Each pair can save net at most one in e-b (a double cross edge requires a missing sibling), and any missing sibling outside those pairs decreases the net. Equality forces exactly two such pairs, each with net saving one, and no missing sibling at an unpaired root outside the pairs.

Any unpaired root outside those pairs would be a triangle root with two private forward incidences, which was just excluded. Thus at most four unpaired roots exist, so 8-2k<=4. Combined with k<=2 this forces k=2, and the four unpaired roots must be precisely those in the two H5 pairs. Both pairs join same-color sockets. In fact each of these pairs must have a double cross edge and exactly one missing sibling: with one cross edge each triangle root still supplies a forbidden private forward incidence. These extra facts are not needed for the next count.

If the two original bivalents in P have the same color, the active sockets are split 3/5. The two H4 pairs use two sockets in each color. The unpaired roots are therefore split 1/3, and cannot be partitioned into two same-color H5 pairs. Contradiction.

If the original bivalents have opposite colors, the active sockets are split 4/4. The two H4 pairs account for two of each color, leaving one H5 pair of each color. All four returns are mutually vertex-disjoint outside P and at their socket endpoints (H4 uses both paired roots and their common child; H5 uses unpaired roots and their private children; the groups are separate). Consequently their six pairwise combinations must survive the relevant (4,4), (4,5), (5,5) two-return closure tests. Independently enumerating the ten allowable H4 two-pair families and all disjoint possible H5 pairs of each color gives **90** candidate combined families, **zero** surviving all six tests. This excludes the opposite-color case as well.

## 6. Independent equality replay for the same-color case

A background deduction supplied an alternative necessary-condition test for the same-color case. We have independently reproduced it in `PrismBoundary229.js`: in the 3/5 split, the six private third sites each require an opposite-color pair, hence each color must supply exactly six private forward incidences. The large side starts with at least ten and must spend both net-two group reductions on that side. The two H5 pairs each contribute a combined two forward incidences (splits (0,2),(1,1),(2,0)), the unpaired large root contributes two, and each of the three small roots contributes two. Enumerate the destinations of these six length-six returns with the required demands, rejecting each new pair whose disjoint-endpoint (5,6) or (6,6) closure test succeeds. Repeated endpoint pairs are allowed; no closure is assumed for overlapping endpoints. The census has 900 profiles (two color orientations, ten placements of inactive sockets, five surviving big-side H5 pairs of pairs, nine demand splits), 3,360 recursive partial states and zero complete assignments. This reproduces the independent deduction without relying on it for the stronger saturation argument above.

## 7. Precise current conclusion

Every order-50 branch has been excluded, and Pass 228 ruled out smaller orders. Order 51, which has exactly one bivalent vertex by degree parity, is excluded in every branch by the earlier layer lower bounds using its actual exterior terminal count: for the shared-neighbor branch tau=1 entails no exterior terminals and raises the ordinary portion to at least 31 plus the cubic shared root and its branch; the other cases give strictly more than 31 exterior sites. Thus **any subcubic dyadic-free graph with at most two bivalent sites containing the prism has order at least 52**. We do not assert realizability at order 52, a prism in any hypothetical global minimum, or an unrestricted ceiling. No Lean certification. The next target is the remaining balanced-cut additive-triple bound or the direct finite rank descent.
