# Pass 165 — pinned seam cutoff for cross-cut triangles

A conditional way to reuse the audited triangle-free rooted-width-six deficit-four theorem despite triangles crossing two individually triangle-free rooted shores. The unrestricted Erdős problem remains open.

Let A and B be the actual cut endpoint sets, contained together in a bag of each shore's supplied tree decomposition of width at most six. Delete a set F of cut edges hitting all crossing triangles. Keep original endpoint sets even for deleted last contacts. Write K for the surviving actual bipartite cut and D_A,D_B for the actual vertices of final internal degree below three. Require all deficiencies on these endpoint sets, positive minimum degree, total deficit at most four, and at least three vertices. The rooted deficit-four theorem applies if the seam can have capacity seven and a bag containing all of D_A∪D_B. Any resulting dyadic cycle avoids F.

## Exact pinned seam dynamic program

Start with all A vertices, and remove left vertices one by one; introduce right vertices by their first required incident edge, retaining them thereafter. At prefix T⊆A write N(T) for surviving right neighbors. Add a flag that all deficient endpoints have occurred in a common bag. Before flag, removing x∉T needs a−|T|+|N(T∪{x})| sites. Switching flag at T is legal only if T∩D_A=∅ and needs a−|T|+|N(T)∪D_B| sites. After flag, removing x needs a−|T|+|N(T∪{x})∪D_B| sites. Minimize the maximum load, including initial a and final b. This two-state subset DP is exact for the normalized end-to-end seam: delaying unneeded right labels until their first incident removal except for the required pin event only shrinks the bags. Conversely its minimizing removal order and pin event explicitly construct a valid pinned path.

Independent brute-order/event enumeration on 2,500 seeded tests gives no mismatches. In 738 cases the pin raised capacity, so an ordinary unpinned seam cannot simply assume co-bag deficiencies. Concrete example left rows 43,59,24 on six right labels, D_A bits 3 and D_B bits 52: ordinary capacity seven, pinned eight. For a single deleted edge a bag covering that edge in the original decomposition already supplies the pin.

## Finite cubic-cut certificate

Assume a cubic physical graph with individually triangle-free shores, no C4 (otherwise already solved), and at most two crossing triangles. In a cubic C4-free graph distinct triangles cannot share a vertex: two triangles at a cubic vertex would share an edge and form a C4. Each crossing triangle uses precisely two cut edges sharing an apex, plus an internal base edge; the two base endpoints each have cut-degree at most two. Delete one cut edge per triangle (optionally one additional cut edge when only one triangle exists). The positive-degree/deficit-four requirement holds automatically in a cubic graph (at most two deletions); all new deficient endpoints are within the seam pin.

Enumerate sorted nonempty bipartite row masks with a<=b<=6, total k edges, degrees at most three, no C4, every column active. Enumerate every potential triangle apex/base pattern and all vertex-disjoint pairs thereof. The actual cross-triangle collection must occur in this list; it is harmless to consider local patterns that do not extend to real shores. If the cut edges plus specified bases already exhibit C4 or C8, regard the case as locally resolved. Otherwise enumerate the triangle-hitting deletion choices and apply pinned DP.

| k | Seam representations | One-triangle configurations | Two-triangle configurations | Local target | Pinned successes | Unresolved |
|---:|---:|---:|---:|---:|---:|---:|
| 3 | 7 | 10 | 0 | 0 | 10 | 0 |
| 4 | 29 | 60 | 6 | 0 | 66 | 0 |
| 5 | 137 | 378 | 114 | 0 | 492 | 0 |
| 6 | 709 | 2,455 | 1,419 | 3 | 3,871 | 0 |
| 7 | 3,354 | 14,099 | 11,806 | 24 | 25,881 | 0 |
| 8 | 12,853 | 62,751 | 69,911 | 468 | 132,194 | 0 |
| 9 | 37,329 | 203,854 | 282,906 | 60 | 485,140 | 1,560 |

The k9 run tests pinned choices first and checks local targets only after failure. All 1,560 unresolved nine-edge representations have six actual endpoints on each side, and none is connected (connectedness would require eleven edges on 12 endpoints). Consequently **for a nine-edge cut with at most six endpoints on each shore and at most two crossing triangles, this pinned-deletion certificate always succeeds if the actual cut incidence graph is connected, or at least one endpoint set has size at most five**. For k<=8 it always succeeds under the endpoint and triangle-count hypotheses. The earlier Pass 160 exact path-menu theorem already covers cut size eight more broadly; this is a different constructive, deletion-avoiding proof and the stated nine-edge extension. No theorem for more than two crossing triangles or for all disconnected nine-edge seams is asserted. Larger connected-cut enumerations did not finish.

The extension to endpoint sets of size seven is not automatic: if a side has seven endpoints, any unpinned first left departure requires a new right neighbor (all vertices originally incident to the cut and any cut-isolated after deleting F must be pinned). A pinned first departure requires a right pin at the common-bag event. Either way capacity at least eight, for nonempty cubic F. The explicit seven-endpoint negative controls illustrate exactly this seam-specific limitation, not a statement about the full graph's treewidth.

Replay: `node PinnedSeamCubicAudit.js` reproduces the seeded controls and finite censuses; the result includes failing seam examples. The rooted theorem used is the Pass 154/155 independently checked computation. This does not prove an unrestricted minimum counterexample has a suitable rooted cut.
