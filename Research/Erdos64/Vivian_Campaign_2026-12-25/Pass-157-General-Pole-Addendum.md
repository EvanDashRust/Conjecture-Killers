# Pass 157 second addendum — general three/four-pole direct completion families

The exact general treewidth-four rooted deficit classification permits a small complete catalogue of low-deficit poles even when triangles are present. Use all 6,742 ordinary state representatives, enumerate every legal root-internal edge subset as before, and retain configurations in which every actual root degree is at least two and exactly three or four distinct sites have degree two. All other vertices have degree≥3. Thus each residual root has just one available stub, and total deficit equals the residual root count. These are general graphs, not assumed triangle-free.

For each configuration directly enumerate all simple residual root-pair path lengths through 31, grouping by the number of residual roots and exact set of turn masks. The catalogue has **835 eligible configurations**, 170 distinct turn signatures: six three-root types and 164 four-root types. The six three-root signatures' path-menu sets (unshifted) are particularly simple:

| Type | Menus |
|---:|---|
| 0 | {1,2} (triangle control) |
| 4 | [3,6], [2,6] |
| 5 | [2,6] |
| 7 | [2,7] |
| 9 | [3,7], [2,7] |
| 39 | [5,14], [3,14] |

The full catalogue and representative origins are archived in [GeneralTreewidthFourPoleFamilies.json](GeneralTreewidthFourPoleFamilies.json).

## Mixed direct completion theorem

Suppose a true minimum counterexample consists of copies of any selected three/four-root signatures, with all actual local root edges absorbed and remaining single stubs paired by direct inter-module edges only. No extra connector graph or further intra-module edges permitted. The mate projection's degree equals the residual root count three or four. For parallel contacts with distinct roots, their two local nonzero path lengths plus two interface edges make a forbidden dyadic cycle if the lengths sum to one of 2,6,14,30,62. All selected family cross-mask pairs pass this necessary exclusion, so the projection is simple. It already has min degree three; unlike doubled-root cases, independent socket selection or six-root density is unnecessary.

Choose a coefficient c∈{2,4,8,16,32}, shift every turn menu by +1 and require every quartet of pooled turns to contain 4c. The smaller simple projection has a dyadic cycle k≥4 by minimality. Every group of four actual modules admits shifted total 4c, hence a physical simple cycle of length ck, itself dyadic. Contradiction. The following verified families meet both conditions:

| c | Selected signatures | Three-root types | Four-root types | Catalogued configurations represented | Distinct masks | Contact mask pairs | Pair sums | Quartet pair tests | Failures |
|---:|---:|---|---:|---:|---:|---:|---:|---:|---:|
| 2 | 1 | 0 | 0 | 1 | 1 | 1 | 1 | 1 | 0 |
| 4 | 8 | 4,5,7,9 | 4 | 91 | 13 | 91 | 44 | 990 | 0 |
| 8 | 91 | 7,9,39 | 88 | 445 | 74 | 2,775 | 403 | 81,406 | 0 |
| 16 | 5 | none | 5 | 22 | 7 | 28 | 11 | 66 | 0 |

The c=2 family is the pure triangle module control. The other families allow genuine arbitrary mixtures of three- and four-pole signatures with the designated common dyadic transfer. No maximum family-size claim. The full list of 91 types at c=8 is in the data. In particular the two low/high three-pole families do not imply arbitrary mixing with triangle poles; a common coefficient must be supplied.

Replay `node GeneralTreewidthFourPoleFamilies.js tw4-general.json`. It materializes the recorded parent derivations, conducts literal root-edge/cycle/path enumeration and checks exact pooled masks. Separately, direct physical DFS verified absence of C4/C8/C16/C32 in all 6,742 ordinary representatives of the general width-four bank. This is a further physical control, not a second exhaustive general join closure audit.

No unrestricted solution, supply of compatible modules in the general minimum host, or proof of arbitrary connector completion is claimed.
