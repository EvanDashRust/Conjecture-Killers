# Pass 159 — exact twice-crossing small-cut obstruction

Status: finite conditional theorem; not a solution of Erdős #64.

Let a simple graph of minimum degree at least three have a partition into two induced shores A and B joined by exactly d edges. Assume each shore has minimum internal degree at least one, and every vertex with internal degree below three is incident to the cut. Ignore any surplus crossing incidences for vertices of degree above the saturated threshold **only if** the actual cut coincides with the degree deficit: specifically, require every vertex to have exactly max(0,3-deg_shore(v)) cut incidences. Assume the deficient vertices of each shore are contained together in a bag of the stated rooted tree decomposition.

* For d=3 or 4, if both shores have treewidth at most four with those common root bags, the graph contains a cycle of length 4, 8, 16 or 32.
* For d=5 or 6, if both shores are triangle-free and have treewidth at most six with those common root bags, the graph contains a cycle of length 4, 8 or 16.

More strongly, when neither shore already contains a target cycle, a target cycle can be chosen to traverse exactly two distinct cut edges. These statements apply in particular to cubic hosts satisfying the common-bag requirement and with no isolated vertex in either shore. Rooted-width assumptions cannot be inferred merely from the number of cut edges.

Proof: The complete Pass 158 catalogues for degree deficit 3,4 (general tw4) and 5,6 (triangle-free tw6) encode every shore of the prescribed kind avoiding the respective target cycles. For each unordered pair of catalogue types, enumerate every bijection between the d labelled cut stubs. Reject a bijection only when two cut edges have the same pair of endpoints, contrary to simplicity. For any two distinct cut edges e and f, look up the exact physical simple-path length sets in the two shores joining their respective endpoints; if they coincide at one shore, use the zero-length path. Since the interiors of A and B are disjoint, the paths plus e,f form a simple cycle, except the prohibited duplicate-edge case. Its length is x+y+2. The exact scan finds such a sum in the target set for **every** valid bijection. It does not require four-edge or six-edge crossing cycles.

| d | Type pairs | Bijections tested | Duplicate-edge rejects | Valid | Two-cross successes |
|---:|---:|---:|---:|---:|---:|
| 3 | 21 | 126 | 0 | 126 | 126 |
| 4 | 15,753 | 378,072 | 260 | 377,812 | 377,812 |
| 5 | 15 | 1,800 | 40 | 1,760 | 1,760 |
| 6 | 2,346 | 1,689,120 | 3,776 | 1,685,344 | 1,685,344 |

Independent replay uses literal length lists, explicit cut endpoint pairs and an independent permutation generator, not contact masks from the first scanner. All counts match. The primary scan prioritizes crossings of two edges; an earlier unsorted order found four-edge witnesses first in 32 six-cut cases, but the separate literal two-edge scan proves even these have a two-edge witness. No exception remains. The matching-specific multiple-path masks are therefore unnecessary for this theorem.

Consequence for a hypothetical cubic counterexample: along any such 3/4-edge cut, at least one shore fails the general rooted-width-four condition, and along any such 5/6-edge cut in a triangle-free host, at least one shore fails the rooted-width-six condition (subject to no isolated vertices). This is stronger than merely saying the glued graph must have high treewidth because the prescribed dyadic cycle uses just two cut edges. It does not show that a qualifying cut exists or rule out a shore of arbitrary rooted width.

Replay: `node SmallCutTwiceCrossingAudit.js` from this directory, with the two Pass 158 JSON catalogues. The result includes independent counts and no counterexamples.
