# Pass 161 — triangle-free minimum-degree-three graphs of carving width at most six

**Theorem (finite conditional proof with independently audited closure).** Every finite simple triangle-free graph G of minimum degree at least three admitting a carving tree of width at most six contains a cycle of length 4, 8 or 16. This removes the previous restriction to at most one internal node of high traffic. It is a bounded-decomposition result, not an unrestricted solution and not a Lean proof.

A carving tree is a subcubic tree with the graph vertices at its leaves; each tree edge induces a cut and the width is the maximum number of crossing graph edges. Root at a subdivided tree edge, so subtrees form a binary partition. A shore is **ordinary** if it is target-free and has a width-six tree decomposition with every cut endpoint in one bag. If there are d<=6 cut incidences, the complete Pass 159 surplus catalogue describes its exact single-pair path menus, with surplus incidences and internally isolated roots allowed. A target-free ordinary nonempty shore has d>=3. A leaf is ordinary because its only vertex has degree 3..6.

## 1. Ordinary low-traffic joins preserve the rooted class

Let two child shores A,B be linked by a crossing edges. Let b,c be their respective external edges to the rest of the graph. Thus child cut sizes are a+b,a+c and parent cut size b+c, each <=6. Traffic is m=a+b+c<=9. If m<=7 there is a width-six decomposition of their union having all parent boundary vertices together: take a central bag of all parent-boundary vertices plus one chosen endpoint of each AB edge (at most m). Connect this to each child boundary bag by dropping irrelevant labels, then replacing each remaining external endpoint label by its inside endpoint, one edge at a time. During a replacement the bag has at most d_child+1<=7 vertices; repeated endpoints only reduce the count, and labels are retained while any assigned edge still needs them. The running-intersection property and coverage of crossing edges hold because each label retained from the center either belongs to that child or is replaced after covering its AB edge. Attach the given child decompositions at their boundary bags. No physical clique edges are introduced.

## 2. Exhaustive high-traffic joins

For m=8 or 9, the possible ordered triples (a,b,c), up to swapping b,c, are (2,2,4), (4,2,2), (2,3,3), (3,2,3), (3,3,3). Use the exact 96-type surplus catalogue for cuts 3..6. The group of a cross edges may be relabelled so their A endpoints are sorted; the unjoined stubs of each shore also have an arbitrary order which can be sorted. Enumerate all remaining permutations and distinct physical-labelled pair menus. Any duplicate cut edge or simple cycle of length 3,4,8,16 crossing two AB edges makes that assembly inadmissible.

For each remaining assembly create a co-bag skeleton: clique up each child endpoint bag and the parent boundary set, and add the actual AB edges. These are bookkeeping cliques. A width-six elimination order of the skeleton provides a decomposition having all three specified bags, into which the child decompositions can be attached. This is sufficient, not necessary. Independently generated labelled permutations and literal length-list conflicts give exactly the same candidate lists; every claimed elimination order has also been independently checked by explicit fill.

| (a,b,c) | Variant pairs | Two-cross compatible | Skeleton width pass | Needs physical audit |
|---|---:|---:|---:|---:|
| 2,2,4 | 6,450 | 282 | 282 | 0 |
| 4,2,2 | 20,847,816 | 150 | 120 | 30 |
| 2,3,3 | 2,310 | 138 | 106 | 32 |
| 3,2,3 | 257,845 | 46 | 46 | 0 |
| 3,3,3 | 9,834,945 | 1,583 | 1,203 | 380 |

Of the 442 remaining assemblies, all involve just 16 single-pair types with fixed physical orders 5..12. A new exact physical reconstruction enumerates their graphs without assuming the first profile representative is unique. Root-root edges are fixed by length-one bits, and each pair of roots has at most one common neighbor because C4 is forbidden. Required length-two incidences not supplied by a root must be supplied by exactly one interior vertex. Enumerate all multisets of interior root neighborhoods consistent with the pair incidences, triangle-free condition and degree lower bounds; sorting is just interior relabelling. Then enumerate all edges among interior vertices, requiring minimum degree three there, internal degree >=max(0,3-cap) at each cut root, no target cycles, and the exact physical pair length menus. The independent explicit reconstruction uses literal common-neighbor lists and enumerates each remaining interior edge subset before checking complete physical graphs. Both reconstruct exactly one graph (up to the chosen interior labels) for each of the 16 types, agreeing on all edge sets.

Physically glue all 442 cases. Thirty (all in the second pattern) contain a C8. Of the 412 remaining, 398 have a rooted width-six decomposition, independently witnessed by explicit elimination of the physical graph with only the parent-root clique added. The last 14 (all pattern 3,3,3) have order 17, cut size six, six distinct parent roots each of degree two in the shore. Call any of these **dense exceptional shores**. The exact physical paths in every one give **every pair of its six roots all lengths 6,7,8,9,10,11,12,13,14**. The certificate records 1,890 explicit simple paths witnessing that statement. There is no assumption that these exceptional shores have width six.

A separate optional full multi-path mask substitution scan was negative: none of the 59 ordinary distinct-six-root types has all of its path-family masks included in any of the 14 exceptions under a root permutation. The induction below does not rely on such a substitution.

## 3. An exceptional shore cannot be extended in a width-six carving tree

Suppose a dense exceptional child (six distinct cut endpoints) joins any other target-free child with d<=6 cut incidences, leaving at most six parent incidences. It must use a>=ceil(d/2) edges of that other child, since 6+d-2a<=6. By induction, that other child is either ordinary or dense exceptional.

For an ordinary child, the exact surplus catalogue verifies that any selection of ceil(d/2) cut stubs contains two whose inside endpoints have a physical path of length y<=5. Zero is allowed for two stubs at the same endpoint. The literal subset scan gives:

| d | subsets | largest minimum available pair length |
|---:|---:|---:|
| 3 | 3 | 0 |
| 4 | 12 | 1 |
| 5 | 70 | 2 |
| 6 | 1,720 | 5 |

This covers arbitrary larger selected sets by taking a subset. The corresponding two distinct roots of the exceptional shore have a path of length 14-y (9..14), so the two paths and the two connecting edges form a simple C16. They are vertex-disjoint across the two shores, and a coincident endpoint on the ordinary shore is simply a zero-length turn. If both children are dense exceptional, any two linking edges give a C16 using length seven on each side. No dense exceptional child may be extended at a target-free internal node. The standalone direct labelled-stub diagnostic independently finds no compatible links of the indicated sizes.

## 4. Induction and conclusion

If G were target-free, every rooted parse node would be target-free. Leaves are ordinary. At a binary join with two ordinary children, the low-traffic construction or complete high-traffic audit gives either an ordinary parent or a dense exceptional parent. A join involving a dense exceptional child instead forces a C16. These are all possibilities. At the final root join the parent cut is empty, so it cannot be dense exceptional; an ordinary nonempty parent with no cut incidences is a target-free minimum-degree-three graph of treewidth at most six, contradicting the independently audited Pass 154/155 theorem. This proves the stated carving-width-six result.

Replay: `node TriangleFreeCarvingWidthSixAudit.js` in this directory, using the published complete parent-state checkpoint and order-rigidity data. Add `--substitution` to reproduce the optional negative full-mask substitution diagnostic. The certificate includes the 442 physical cases, explicit elimination orders or target cycles, and all 1,890 dense paths. No claim is made that a hypothetical unrestricted counterexample admits a width-six carving tree.
