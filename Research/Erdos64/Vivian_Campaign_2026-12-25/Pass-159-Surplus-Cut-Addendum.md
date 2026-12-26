# Pass 159 second addendum — arbitrary cut surplus and isolated-root repair

The triangle-free two-shore theorem for cuts of size 3–7 can remove the exact-incidence and positive-internal-degree hypotheses. Let G be a finite simple graph of minimum degree at least three, and A,B a partition into two nonempty triangle-free induced shores with exactly d crossing edges, 1<=d<=7. Each shore must have a tree decomposition of width at most six with **all vertices incident to the cut** in a single bag (including high-degree and isolated boundary vertices). Then G has a cycle of length 4, 8 or 16. If neither shore already contains a target cycle, a target cycle traverses exactly two crossing edges. The d<=2 instance has no qualifying shores at all.

Proof: In the exact rooted state bank, retain the actual root vertices, including vertices isolated in their shore; such vertices may only be in the root bag because all forgotten vertices have degree at least three. For each final root-edge completion, choose every nonnegative vector of actual cut incidence counts on root vertices, whose sum is d and whose ith entry is at least max(0,3-deg_shore(i)). The saturated state degree min(3,deg) is sufficient for this lower bound. The positive entries define the true boundary. We do not require incidence equality, nor an upper bound of two incidences, nor exclude high-degree boundary roots. This represents every such target-free rooted shore under the common-bag assumption. No nonempty qualifying root can have deficit <=2: with an isolated root the deficit is at least 3, without isolates this is the previous rooted deficit theorem, and with no actual root vertices a complete target-free minimum-degree-three graph is excluded by the complete closure.

Exhaustively assigning surplus incidences in the same 8,473 actual-root sets and 114,508 final root-edge visits yields 80,479 configurations of cut sizes 3..7. Canonical unordered-stub pair masks remain exact. The independent pair scan from the preceding addendum detects every simple cut incidence pairing as either impossible (duplicate edge or capacity obstruction), or giving a target cycle through exactly two crossing edges.

| d | Rooted configurations | Types | Unordered type pairs | Count rejects | Remaining rejected | Survivors |
|---:|---:|---:|---:|---:|---:|---:|
| 3 | 1 | 1 | 1 | 0 | 1 | 0 |
| 4 | 2 | 2 | 3 | 1 | 2 | 0 |
| 5 | 1,420 | 7 | 28 | 22 | 6 | 0 |
| 6 | 11,809 | 86 | 3,741 | 3,674 | 67 | 0 |
| 7 | 67,247 | 1,050 | 551,775 | 549,895 | 1,880 | 0 |

The independent literal length-list scan, with no primary row-domain pruning, agrees on every row. The impossible one-type size-three gluing is the pair of isolated one-vertex shores whose three crossing edges cannot be simple. This extends the arbitrary-degree theorem beyond cubic or incidence-equality hosts. For d=8,9 the earlier result still requires incidence equality and positive internal degree; no claim is made here for arbitrary surplus at those sizes.

Replay: `node TriangleFreeTw6SurplusCutAudit.js` in this directory; add `--catalogue` for all incidence types. The stronger common-bag requirement here includes every cut endpoint, not only degree-deficient vertices. Existence of such a cut in an unrestricted hypothetical counterexample remains unproved.
