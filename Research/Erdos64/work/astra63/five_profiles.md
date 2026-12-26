# A local count for five bipartizing edges

These are **computer-assisted necessary conditions**, using the existing [incidence projection](incidence_packing.md), [three-port data](extended_terminals.md) and [order exclusion](cap_order.md). None is an unrestricted proof. All graphs are finite, simple and undirected. A dyadic cycle is a simple cycle of length 4, 8, 16, and so on. Write m for the least order of a dyadic-free graph of minimum degree at least two, maximum degree at most three and at most two bivalents, with infinity if none exists. We use the established lower bound m ≥ 36. This parameter is the subcubic two-defect minimum, usually denoted by \(M_3\).

**Results.** Suppose G is dyadic-free with precisely two degree-two vertices and all others cubic. Suppose its order n is at most \(3m-4\). Write b for the minimum number of edges whose removal makes it bipartite.

* One has **b ≥ 5**. In particular a graph in this degree class at b ≤ 4 must have order at least \(3m-2\), since n and m are even. The same bound holds with at most two bivalents. For a single bivalent delete it, and in a cubic graph delete one edge. For cubic graphs the bound applies even with five deletions, by first deleting one of the five edges if required.
* If **b = 5**, every maximum cut is balanced. Its crossing graph has exactly six bivalents in each part and all other sites cubic. Neither original bivalent touches a monochromatic edge. The two original bivalents lie in the same part, with two monochromatic edges in that part and three in the other.
* In this last case the order of each part u satisfies \(m/2\le u\le57\). One has \(u\le31\) **or** \(u\ge48\). For \(u>31\), in either orientation each of the six virtual rows defined below belongs to at least \(u-31\) distinct additive triples whose representing sets have **at least 33 columns**. This last numerical gap uses the new [apex search](apex_order.md). The earlier results here use only the classification through order 19.

[The hexagon count](hexagon_budget.md) further reduces the first range to u at most 24. [The hyperplane argument](four_projection.md) restricts the second range.

The calculation below replaces an extension through all labels by a local compatibility test. The 15-column shape requires too much room for its first three layers of exterior neighbors. For the seven-column shapes it suffices to check simultaneous placements at one column. We do not assume either subcubicity or a five-edge cut for a minimum from a different class.

## The comparison for projected supports

Fix b ≤ 5 and take any maximum cut. Keep only its crossing edges, writing \(u=w-\Delta, v=w+\Delta, n=2w\), with \(\Delta\ge0\). Use the smaller side as columns. The degree deficits from three are
\[
d_U=b+1-3\Delta,\qquad d_V=b+1+3\Delta.
\]
Every site has positive crossing degree by maximality. A crossing leaf was originally bivalent. The formula gives \(\Delta\le2\), \(u\ge16\), \(v\ge18\).

Ignore any degree-one columns, pad each degree-two column by one new private row, and form the binary matrix A of the resulting triples. With l degree-one and t degree-two columns, the row count is \(y=v+t\), the number of columns is \(u-l\), and
\[
d=y-(u-l)=b+1-\Delta-l.
\]
If a nonzero binary column set meets at most two rows oddly, drop one selected incidence at each odd row. The remaining rows with positive selected degree each join a pair of selected columns. The projection is simple by square exclusion. Every cycle doubles through distinct actual rows, and no virtual row is used. At most two incidences have been lost. If a leaf occurs, prune it, leaving a nonempty dyadic-free graph in the definition of m. Thus the selected set has order at least m, and it uses at least \((3m-2)/2\) real rows.

We give the detail at the upper endpoint of the order interval. If \(v\le(3m-4)/2\), such a nonzero set is impossible immediately. For larger v, consider inputs \((x,e)\) mapped to \(Ax+e\), where e is zero or a row unit vector. Different inputs at one output have different x, and their difference is a selection as above. No output has three inputs. Otherwise summing the three pairwise distances in the columns gives \(3m\le2(u-l)\), impossible since \(u\le(3m-4)/2\). Counting inputs gives \(y+1\le 2^{d+1}\).

* If \(d\le4\), this contradicts \(y\ge v\ge(3m-2)/2\ge53\).
* In the only remaining case \(\Delta=1, b=5, l=0\) and \(v=(3m-2)/2\). A collision must use every real row and lose exactly two incidences. Thus the two tokens differ. A real leaf precludes a collision altogether, impossible by the input count with multiplicity one. Otherwise there are nine real rows of degree two. A unit token at any such row cannot occur in a collision, since its odd degree would be one and that row would be unused. Counting those inputs with multiplicity at most one and the rest with multiplicity at most two gives \(y+1+9\le 2^{d+1}=64\), whereas \(y=v+3\ge56\).

We have therefore reduced to \(v\le(3m-4)/2\). As in [binary labels](incidence_packing.md#binary-labels-in-the-subcubic-case), the columns are independent, and the unit rows have distinct nonzero images in the d-dimensional quotient by the column span. In particular \(y\le2^d-1\), so \(d\ge5\). Each column gives three different labels summing to zero. Conversely any triple of different row labels summing to zero has its indicator represented by a unique set S of columns.

For any such S, drop one incidence at each odd row and project as before. The resulting Q uses at most v real rows for edges, so that
\[
3|S|-3\le 2v\le3m-4.
\]
Its order is odd. Except for a singleton S the [three-loss argument](four_deletions.md#all-words-of-weight-three-have-small-physical-representatives) applies. In detail, an isolate or leaf would leave a nonempty comparison below m on deletion and any necessary further pruning. All three losses must be at distinct sites. Disconnectedness would give a component with at most one loss. At a cut vertex keep one off-component having at most one loss, together with the cut vertex. Its new degree might be one. Prune it in that case and also its neighbor if necessary. This leaves a nonempty graph with at most two bivalents, again impossible. Thus Q is 2-connected and has precisely three bivalents.

For \(|S|\le19\), the [three-port classification](extended_terminals.md) yields only the triangle, the two 7-site shapes and one 15-site shape. The degree-four cases are ineligible. None of the odd rows meets S three times in these shapes, by the [mixed-row check](check_four_deletions.py). A mixed row would consist of a dropped incidence at a port and the two endpoints of one projected edge. A simple path of order 2, 4, 8 or 16 from that port to an endpoint avoiding the edge gives a physical dyadic using the row, and the check verifies this for every choice. The subgraph of all incidences at S is consequently Q subdivided once with one additional row leaf at each port. A virtual row is one such leaf. Rows that are leaves relative to S may have other incidences outside it.

## Exterior of the 15-column shape

The following applies also to a **larger** S known by other means to have this 15-site shape, with no mixed row. For any two of its 21 edge rows and each \(d=1,2,3,4\), there is a path in Q off the two corresponding edges from an endpoint of one to an endpoint of the other of order k with
\[
                        k+d\in\{2,4,8,16\}.
\]
The constant path has order one and is allowed when the edges meet. The [local checker](check_five_profiles.py) verifies all \(210\cdot4\) choices on the adjacency masks from the terminal receipt. This gives an old path of length \(2k\) between the edge rows, so no path of length \(2d\) with all internal sites outside the subdivision can connect them.

At least \(t'=21-d_V\) edge rows have degree three and thus an exterior third column. These columns X are different by the two-edge test. They have at least \(2t'-d_U\) further incidences in the real crossing graph. None goes to an edge row of the subdivision. Their other row endpoints Y must be distinct, by the four-edge test and simplicity. Each member of Y has no neighbor in S unless it is one of the three port leaves. To handle those directly, the checker below also tests the two-edge return between an edge row and a port leaf. Consequently no member of Y is a port leaf.

The rows Y have at least \(2|Y|-d_V\) further incidences to columns Z off S and X. A second X neighbor would violate the four-edge test. Two of these incidences cannot share a Z. For two different initial X this would give a six-edge return, while for a common X it gives a square. Therefore
\[
                    u\ge15+5(21-d_V)-2d_U-d_V .
\]
In particular for \((d_U,d_V)=(6,6)\) this requires at least 72 columns, for \((5,5)\) at least 80, and for \((3,9)\) at least 60. All are impossible in the cases below. We used separate upper bounds on the losses at different layers, which only weakens the inequality.

## At most five short triples at a virtual row

Fix a virtual row a. Assume the 15-site configuration has been excluded. Count the additive triples through its label whose S has size at most 19. In fact the count applies to all the indicated shapes independently of other, larger representatives.

The unique column at a gives one singleton. A triangle projection uses a six-cycle through that column and its two other rows. There are at most two such triangles, by the [two-return argument](four_deletions.md#starting-at-a-virtual-row). Equivalently the four-edge returns between the two rows have at most two possible first and last columns each. Two returns cannot differ in both choices, as their middle rows would differ by square exclusion, giving an eight-cycle.

Write A for the 7-site graph with port distances 2,2,3 and B for the one with distances 2,2,2. With the column at a as root, A has two types. A0 is rooted off the triangles and A2 on a triangle. Every root of B is equivalent. For two distinct projections at a, their two other leaf rows in each copy must be disjoint **as sets of leaves**, since a and one more label determine the third. A leaf in one copy may still be an edge row in the other.

Here are all allowed pair counts from [the finite check](check_five_profiles.txt). The counts refer to partial identifications of fixed numbered copies. An empty entry indicates no placement. Each entry gives the number of common columns and, in parentheses, the count.

| | Triangle | A0 | A2 | B |
|---|---:|---:|---:|---:|
| Triangle | 2 (4) | 2 (4) | 3 (2) | 1 (4) |
| A0 | | — | — | — |
| A2 | | | 4 (1), 6 (1) | 1 (2) |
| B | | | | — |

The same A2 cannot have two partners of the same intersection size. In the numbering of the [checker](check_five_profiles.py), a four-column partner has row 4 as an extra leaf and a six-column partner has row 8. Two partners of one kind would thus repeat a leaf. Nor can both kinds occur together. In the four-column case the common columns are 0,1,2,3 with identical numbering. In the six-column case columns 0,1,2,3,4,5 of the partner map to 0,4,3,2,1,5 in order. The two partners share at least the original columns 0,1,2,3 and at most one more. Only overlap four is allowed, which would have to preserve the numbering 0,1,2,3. But the second partner uses column 4 for the original column 1. Thus there are at most two A2 copies. If A2 occurs, every triangle in the count is its unique rooted triangle, by the three-column overlap in the table.

These facts give **at most five** triples. With A2 one may count the singleton, one triangle, two A2 and one B. Without A2 one may count the singleton, two triangles and at most one seven.

For completeness the program first compares the templates with the masks in [the earlier classification](spare.md), over every numbering. For each pair of templates, enumerate partial injections between their columns, identifying the two roots. A shared column has exactly three incident rows in *both* copies. Hence shared columns must induce isomorphic subgraphs after suppression of the edge rows. The row between any such adjacent pair is forced by square exclusion. For the remaining slots at a shared column try every permutation, respecting the fixed leaf a. At rows touching no shared column try every partial matching with total degree at most three, giving any fresh row its next unused number. No second pair of leaves may coincide. This includes identifications even when the shared columns are disconnected.

A surviving union of at most 13 columns must still have independent column triples and no sum of weight one or two. The checker reduces unit rows modulo the column span to test this. It then walks column paths with the used columns and used rows recorded separately, checking returns after 2, 4 or 8 steps. These are exactly the possible dyadic cycles in this bipartite union. Virtual rows cannot occur on a cycle. The count tests necessary conditions only and need not realize every surviving union in a full system.

## Applying the count

For a row label a there are at least \(y-2^{d-1}\) additive triples through a. Intersect the label set with its translate by a. Each pair of labels in the intersection is counted twice, and neither zero nor a occurs.

* At b ≤ 4 the remaining possibility \(d\ge5\) needs b = 4, equal sides, no leaves in either orientation, and five degree-two sites per side. Then \(23\le y=v+5\le31\), so \(|S|\le17\). A virtual row has at least seven triples in dimension five, whereas only five are possible.
* At b = 5 and \(\Delta=1\), we have \(d_U=3,d_V=9\) and \(l=0\), so \(y=v+3\le31\). The original bivalents split one per side by parity. Thus the row side has at most one leaf. Here \(19\le v\le28\) and \(|S|\le19\). A virtual row has at least \(22-16=6\) triples in dimension five. Again this is impossible. The label count does not need a condition on the placement of the row leaf.
* At b = 5 the parts must therefore be equal in **every** maximum cut. Flipping a crossing leaf would give another maximum cut with unequal parts, so no leaf occurs. The two original bivalents lie in the same part by parity. Both orientations have \(d=6\), \(y=u+6\le63\). Each virtual row requires at least \(u-26\) triples, hence at least \(u-31\) whose representatives are outside the short list. By [the apex search](apex_order.md) all such S have order at least 33. Even for a large S the earlier inequality \(3|S|-3\le 2u\) holds. This gives \(u\ge48\) whenever \(u>31\).

A separate full line extension for the unequal b = 5 case used the same [576 seeds](check_four_deletions.py) as for b = 4. The program [five_unequal.cpp](five_unequal.cpp) allows the two possible row count pairs (three degree-one and nine degree-two, or four degree-one and seven degree-two after padding). It even permits multiple leaves at a column. With 17 to 26 columns it closed after 116,885,175 calls, including 20,159 sampled comparisons to literal bipartite walks. See [the extra receipt](five_unequal.txt). This is a redundant check of the unequal case.

## Reproduction

First reproduce the stated earlier inputs. Then run with Python assertions enabled and, for the optional long line search, a C++20 compiler.

~~~sh
python -B check_five_profiles.py
python -B check_four_deletions.py line_seeds.txt
g++ -std=c++20 -O3 five_unequal.cpp -o five_unequal
./five_unequal line_seeds.txt
~~~

Compare [local output](check_five_profiles.txt) and [line output](five_unequal.txt). The first command and the earlier inputs suffice for the new local count. A fresh local build and run of the additional line check with the regenerated 576 seeds agreed on all 11 receipt lines. The separate Python output also matched on replay. The last three commands are the redundant comparison. The apex search has its own [replay](apex_order.md). No Lean verification is claimed. A balanced leaf-free cut with either remaining size range is still a necessary profile, not an example or proof of existence.
