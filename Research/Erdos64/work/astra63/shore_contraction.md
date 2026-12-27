# Simultaneous contraction and the exact prices it forces

Use the [shore forest](shore_forest.md) at the actual finite one-defect order N. Let \(\mathcal U\) be the inclusion-maximal bodies between high poles with two contacts at each pole, defined there. Each open body omits the bivalent q and both its cubic neighbors. Its closed piece, including the two poles, is denoted \(F_e\). Write \(L_e\) for all simple path lengths between its poles **in the closed piece**. Write B for the real exterior obtained by deleting the open bodies but keeping their poles. The multigraph T of these pieces on their poles is a disjoint union of stars and single edges. Every shared pole has physical degree at least five. This uses only finite minimality, with no evaluated constant or other comparison order.

The components of the initial minimal-shore forest having a pole of degree at least five are all represented. Each such initial arm consists entirely of two-sided high shores by the degree tie-break. Each of those shores lies in a maximal body. The maximal family may absorb several initial shores, including ones strictly inside another two-terminal region. No assertion is made that a shore with a cubic pole must occur separately in T.

## A simultaneous operation

Independently for every edge e of T one may

* keep \(F_e\),
* replace it by a direct edge between its poles, or
* identify its poles and remove the open body.

If there is at least one change, the result is a **simple graph of order strictly below N with exactly q bivalent and all other degrees at least three**. Consequently it contains a dyadic cycle. This is a legitimate family of smaller comparisons. A cycle of the comparison need not have the same length after opening the identifications and restoring the bodies.

Here are the physical checks.

**Separation.** Between any two distinct poles in one component of T, the union of the closed pieces on their unique T path has exactly its ends bivalent. If there are two pieces, their common pole has degree four in this union. All interiors retain degree at least three. The union omits at least q and its two neighbors. Connect its ends to a fresh bivalent vertex and apply the smaller one-defect comparison. A dyadic must use that vertex, so the union contains an actual end-to-end path of length \(D-2\) for some dyadic D. Therefore the two ends cannot have a common neighbor **in B**. A two-edge exterior return would close the forbidden cycle. In this argument the interior of the union includes the common pole of two pieces. That pole cannot serve as the common B neighbor because high vertices are independent.

**Simplicity.** Contracted classes consist of poles connected by the zero choices. No B edge joins any two high poles. No two poles in one class have a common B neighbor, by separation. Thus the operation creates no B loops or duplicates. Retained bodies have disjoint interiors and their two poles do not collapse together. Direct replacements remain distinct and nonloops, since contracting edges of a forest leaves a forest. No retained body contains an edge joining its own two poles. This checks all potential duplications, including simultaneous operations on different components.

**Degrees.** First replace every changed piece by a single ordinary edge. A physical pole of degree d with t changed incidences loses t from its degree, where \(2t\le d\). If \(d=4\) it is incident to at most one maximal body, giving degree at least three. For \(d\ge5\) the lower bound is \(\lceil d/2\rceil\ge3\). The ordinary edges designated for zero can now be contracted. With no duplicate or loop beyond the contracted edge, degrees at a merger are at least \(3+3-2=4\). The same simplicity proof works for every intermediate set of zero choices. All other degrees are unchanged. Every changed body has a nonempty open interior, giving strict order decrease already before the zero identifications. The only old bivalent is outside all pieces and is untouched.

## The exact all-cycle test

For an assignment as above put \(A_e=L_e,\{1\},\{0\}\) respectively. Consider the following data on the **unchanged** T and B.

1. Choose some nonempty set of star components, and in each choose one pair of distinct poles. Use the unique T path between that pair. Write \(\mathcal P\) for the family of chosen paths.
2. In B take vertex-disjoint simple paths matching all the chosen pair ends. Their pairing together with the star pairing must be connected, counting a repeated pair twice. Avoid the internal T pole of each chosen T path. An unused pole may occur in a B path. Let b be the total B length.
3. Assemble this cyclic sequence of B paths and T paths. In the cyclic list regard each T edge as one step for the moment. Require each zero class to be visited either at a single vertex or along **one consecutive run of its zero edges**, allowing the run to cross the start of the list. It may also be missed. A second separated visit, even via two uncontracted B subpaths, is forbidden.

Then the changed graph has a dyadic cycle **if and only if** some such data satisfy
\[
              \left(b+\sum_{P\in\mathcal P}\sum_{e\in P} A_e\right)
                     \cap\{4,8,16,\ldots\}\ne\varnothing .           \tag{1}
\]
Sums are exact sumsets. With the **same** data the original prices satisfy
\[
              \left(b+\sum_{P\in\mathcal P}\sum_{e\in P} L_e\right)
                     \cap\{4,8,16,\ldots\}=\varnothing .             \tag{2}
\]

For necessity start with a dyadic of the changed graph. It cannot lie in a single retained body or lift unchanged within B. A retained body used externally supplies just one simple terminal path, since any further passage would repeat a pole. At every contracted class used, the two incident cycle edges have definite original sites in that class. Join these sites by the unique path of zero edges, possibly empty. Distinct visited classes are disjoint. This opens the cycle to a simple cyclic sequence with true B edges and traversed T edges, with the stated consecutive-run property. If it used no T edge at all it would be old. Every nonempty T path in a star uses its center, so no component can contribute two separate transits. The remaining portions are precisely the stated B paths. They cannot pass through an internal pole of a T path because the opened sequence is simple. The length is exactly the tested sum.

Conversely choose the actual paths in retained bodies supplying the summands and take the indicated ordinary edges. The cyclic sequence is simple before zero compression because of vertex disjointness, distinct stars and the internal-pole restriction. Each class used occupies just a single connected run. Contracting the zero steps therefore preserves simplicity, with the harmless proviso that the tested total is at least four. This proves (1). For (2) instead put any simple physical transit in every used body, including each of the changed ones. The interiors are disjoint and outside B. This gives one simple physical cycle, so no total may be dyadic. In particular every forced system actually uses at least one changed piece.

Thus the simultaneous comparison gives an obstruction for **each** nonidentity assignment of the three choices. It is insufficient to contract the whole forest and treat the resulting dyadic as a physical dyadic without restoring its prices.

## One component, including a bare exterior

For a fixed component one may keep the whole rest of H in the exterior. Write \(P_{ij}\) for the paths there between any two of its poles i,j, avoiding the center if i,j are different leaves. Under full zero contraction at this component, the forced witness is a path of dyadic length in the exterior between two different poles, avoiding **all** other poles of that component. Indeed there is only one merged class, visited once with the two indicated preimages. For those same endpoints every addition of a sum of true prices along their T path misses all dyadics.

For one selected body alone the zero and unit choices force prices D and \(D'-1\) respectively between its endpoints in its exterior. More generally if the star center has degree at least five in H and the central block of [the arm decomposition](shore_centre.md) is used, adding the q slot and making arbitrary single omissions strengthens the family to a matching-or-triangle condition.

The residual issue is the one common to all these comparisons. There is no general equality between a cost in \(\{0,1\}\) and a price in \(L_e\), and (1) permits the witnessing exterior paths to change with the assignment. A proof still needs to contradict the simultaneous tests or produce a different exact descent.


## Independent local control

The companion `check_shore_identities.py` uses a star on four labels, with its exterior the complete graph on those labels subdivided into three-edge paths. A kept piece is a pair of private paths of lengths four and five. The script compares all cycle lengths by direct physical enumeration and the path rule under all 27 assignments. They agree throughout. Dropping the zero-class restriction changes the length set in 19 assignments. The control intentionally admits extra bivalents. It checks the lifting rule only.
