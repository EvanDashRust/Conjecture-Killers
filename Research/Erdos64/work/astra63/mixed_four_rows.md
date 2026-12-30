# Pairing short physical arms through a common exterior path

30 December 2026 UTC. This extends [the four-edge arm test](uniform_arms.md) and [fourfold triangle matching](fourfold_triangle_matching.md). The choices below can discard an entire candidate triangle or star as well as individual arm incidences at high degree. A simple comparison cycle may visit a path used for pairing more than once. The routes in that path will be physically disjoint.

## A test for mixed cells

Let G be finite and simple, with no cycles of length four or eight. Take a collection of k nonempty vertex-disjoint connected subgraphs called cells, \(1\le k<|V(G)|\). Take r mutually vertex-disjoint paths called rows, allowing singletons, off all cells. An ordinary incidence i joins a site of its cell to a site on its row by a fixed simple lead of positive length. Distinct leads are internally disjoint and miss all cells and rows except for their specified ends. Use a different edge for every one-edge lead. Require these row capacities.

* At a singleton use at most three incidences.
* On a positive-length path use at most two at either end and at most one at any interior site.

Rows without incidences can be removed. Optionally a direct edge between two distinct cells can be a formal row with exactly two incidences and no material except that edge. Its connector cost is one. In the other rows the connector cost \(c_{ij}\) between two different incidences i,j is the sum of their lead lengths and the distance along the row between their contacts. The direct edges are distinct and disjoint from every other lead or row except at specified cell sites. Formal rows are counted in r.

At each cell, for each pair of incidences i,j take an interval \([a_{ij},b_{ij}]\) of genuine integer passage lengths between the indicated contacts in that cell. Use zero at coincident contacts and allow a singleton interval. It suffices that there are two real numbers \(x_i,y_i\) per incidence with
\[
 \begin{array}{rlrl}
        a_{ij}&\le x_i+x_j,  & b_{ij}&\ge y_i+y_j
                                      \qquad \text{at a cell},\\
        x_i+x_j&\le 4-c_{ij}, & y_i+y_j&\ge 4-c_{ij}
                                      \qquad \text{at a row}.
 \end{array}                                                    \tag{1}
\]
In particular they need not be equal or integral. The two tests apply to all different incidences at the indicated object. They can be solved as ordinary linear inequalities. In fact if each cell has exactly three incidences, and one uses just one price per turn, the three pair sums determine a natural trial weight at each terminal.

No cell can use a row twice. Otherwise its two incidences make a simple physical cycle of length four by (1). Likewise two different cells cannot share two rows, by the eight-edge test below. Thus the incidence relation is a simple bipartite graph without squares.

Choose any subset of the incidences with even count at each row. On a row pair consecutive chosen contacts in path order, sorting ties arbitrarily. At either end two contacts there must be paired with one another, and interior sites never carry two. Thus these paths of the row are pairwise vertex-disjoint. A singleton pairs at most once. Join the corresponding cells in a graph J, discarding cells of selected degree zero. Its degrees are the selected counts. For each simple h-cycle in J (allowing a parallel pair before proving simplicity), fix its row connectors. Summing (1) over the cell turns and over the connectors gives
\[
             \sum a_{ij}+\sum c_{ij}\le4h\le
                                     \sum b_{ij}+\sum c_{ij}.
\]
The intervals add independently since each cell is used once and the fixed row paths are disjoint even across different visits. Therefore \(4h\) itself is physically realized on a simple cycle. The same calculation with two specified cells and two common rows gives eight directly, choosing just those four incidences. This proves simplicity. In particular **every dyadic cycle in J lifts**. Also every simple cycle in the incidence graph itself doubles, by the same calculation with one visit to each row. A degree or order comparison on the incidence graph would require its own order test, especially when formal rows have been used. The graph J always has strictly smaller order.

## Trees as rows

The row can be an arbitrary finite tree, provided at each site its row degree plus its number of incidences is at most three. The same inequalities (1) use the unique tree-path distance. Ignore the previous path order and pair an even selection as follows. Use a tree edge precisely when one side of its deletion receives an odd number of selected incidences, equivalently both sides do. Counting selected leads, the used degree of each site is even by this parity prescription. It is therefore zero or two. Inside the tree the resulting components are vertex-disjoint connecting paths, allowing a single site where two leads meet. This proves the same lift, including the option of using only a prescribed pair on a row. A connected subgraph with the same incidence capacities can be reduced to a fixed spanning tree before testing (1).

For example a three-leaf star row can take two incidences at each leaf, giving six contacts in one equation. Use one-edge leads from triangle terminals of values \(x_i=0,y_i=1\). Two contacts on different leaves cost four and those on the same leaf cost two. In a realization all six contacts must be at different cells. The remaining arms of each triangle must meet their own inequalities with the reduced allowance on this arm already counted.

## Degree and parity consequences

Use N and \(N_2\) for the least orders of dyadic-free simple graphs of minimum degree at least two with respectively at most one and at most two bivalents, allowing infinity. Suppose G is dyadic-free. Assume now each candidate cell has at least three incidences, and write e for their total. If \(|G|\le N\), then
\[
                           e-r\le2k-2.                         \tag{2}
\]
The same inequality holds at the unrestricted order minimum whenever \(2k-1<|G|\), in particular when all cells use at least two sites. Both apply to every subfamily, keeping only its nonempty rows.

Here is the algebra with the actual route test made explicit. On the binary space of even row choices, of dimension \(e-r\), choose one free cell and multiply, over the other cells, the polynomials
\[
                  1+\sum_i z_i+\sum_{i<j}z_i z_j
\]
on their incidence bits. Each factor vanishes at selected degree one or two. If \(e-r>2k-2\) the product has degree smaller than the number of free binary variables, so its sum in the binary field vanishes. A monomial cannot involve all variables. Since the zero selection contributes one there is a nonzero selection contributing one. Apply the lift above. After dropping inactive sites J is full except possibly the free cell. Prune a possible leaf there. Another site remains and has degree at least two, with at most one bivalent overall, since J was simple and nonempty. This contradicts N. For the unrestricted comparison, if a bivalent remains, identify it in two disjoint copies as in [the exact reduction](terminal_comparison.md#exact-reduction), using at most \(2k-1\) sites.

If all cells have exactly three incidences, form the \(r\times k\) binary incidence matrix M. If \(|G|\le N\), the columns are independent and their span contains no unit vector. Indeed select the whole nonempty set of cells specified by a nonzero x. A unit syndrome \(Mx\) requires dropping just one selected incidence at the odd row. This gives at most one bivalent in J. The zero syndrome requires no loss. In particular (2) gives \(r\ge k+2\). At equality the row labels in \(\mathbb F_2^r/\operatorname{im}M\) are all nonzero and each cell sees the three different nonzero labels, since the three labels sum to zero. This three-color condition must hold for every admissible row grouping of that size.

If \(|G|\le N_2\), the syndrome has weight at least three for every nonempty selection. Otherwise drop one selected incidence at each odd row. A cell losing two incidences is a leaf and can be pruned, leaving at most one bivalent, and in all other cases there are at most two bivalents. No selected trivalent cell can lose all its incidences. Equivalently the r row labels are distinct and nonzero in the same quotient, so
\[
                        r+1\le 2^{r-k}.                       \tag{3}
\]
At the one-defect minimum the same weight-two test is valid if a selected cell meets both odd rows, since one can choose its two incidences for the losses.

### Two free cells

For arbitrary degrees of at least three, if \(|G|\le N_2\) and some two cells have no common row, then
\[
                            e-r\le2k-4.                        \tag{3a}
\]
Omit those two cell factors in the product. A nonzero permitted state must have a full cell, since the two free cells are not adjacent in J. Drop any degree-zero cells. If neither free cell is a leaf we are done. Otherwise remove all free leaves. They are nonadjacent, so the remaining graph is nonempty and has total deficit \(\sum(3-d)_+\le2\). Indeed every removed leaf lowers the deficit by at least one. This bound prohibits isolated sites and survives any further leaf pruning, so we get a smaller two-defect graph as required.

For \(k\ge4\) the only possible exception to (3a) has exactly \(k-1\) cells at a common row, with the last cell sharing a different row with each of them. To see this assume all pairs of cells have a common row. Each such row is unique by the square test. Every four cells must include three on one row. Otherwise the four consecutive pairs in a cyclic ordering use different rows, and their eight-cycle of incidences gives a physical sixteen-cycle. Choose a row of largest size, at least three. If it omits two cells, their unique common row has at most one site in common with the large row. Take two cells on the large row outside that common row. Together with the two omitted cells they give the prohibited four. Thus all but at most one cell lie on the large row. If all do, \(e-r=k-1\) by counting row sizes minus one. If exactly one is omitted, \(e-r=(k-2)+(k-1)=2k-3\), which is the exception. In particular if all cell degrees are three and \(k\ge5\), this exception cannot occur.

## Actual two-step arms and flexible turns

Use the following examples of cells with three contacts, and ordinary leads of length one into rows. Each used pair requires a passage only in its own cell.

* A bare star has three leaves as contacts, joined through its center in exactly two steps. Take \(x_i=y_i=1\). If the underlying center is cubic these are the three tips in the exact length-four problem. An alternating triple on a six-cycle offers the same price two via its intervening sites, so can be used in the same role.
* A triangle has one contact at each corner. Use \([1,2]\) and \(y_i=1\). For \(x_i\) one may use \(1/2\) throughout, or give one corner zero and the other two one.
* A bare star with a physical edge between two leaves permits the interval \([1,2]\) just at that pair, and price two at the other pairs. Use \(y_i=1\) throughout and \(x_i=1/2,1/2,3/2\), with the large value at the third leaf. Only the turn between the two adjacent leaves can save an edge.
* A second role for the six-cycle is to use four steps on the longer arc at every turn, with \(x_i=y_i=2\). Its arms can connect by direct edges to a cell of weight one. At a heptagon the contacts \(0,2,5\) in cyclic order have choices including \(2,3,2\) successively, so weights \(1/2,3/2,3/2\) can be used for both potentials. These are separate candidate choices.

With just ordinary stars and triangles, a singleton row accepts any combination of the first two kinds. On a two-site row, cross pairs require \(x_i+x_j\le1\). This is automatic for triangles at half price. A site receiving bare spokes can still have a partner whose contacts all have triangle value \(x_i=0\). On a **three-site** row the two outer sites can have triangle arms with \(x_i=0\) and the middle one an ordinary arm, allowing up to five simultaneous candidate contacts with just one equation. An actual retained cycle through a triangle always uses just one of its turns, regardless of how many incidences were selected in total at other cells.

### A matching criterion and all its subfamilies

In a cubic graph take **any** nonempty collection of k disjoint triangles with no edges between them, even when many other triangles are left unchosen. Let R be the set of their distinct exterior neighbors. Form the induced graph on R and choose a matching M in it. The matching pairs make two-site rows, and all unmatched sites make singletons. The incidences are precisely the edges from triangle corners to R. The capacities follow from degree three, and (1) holds at half price on every triangle. In the absence of a descent,
\[
                     |R|-|M|\ge k+2                           \tag{4}
\]
at N, and at \(N_2\) the stronger test (3) holds with \(r=|R|-|M|\). At a least unrestricted-order counterexample (4) holds as well by the two-copy test. The same statement holds for every nonempty subset of the chosen triangles with a **new matching**. In particular the estimate measures all subfamilies of overloaded exterior regions, not just exposed vertices globally. The induced graph on R has maximum degree two. A maximum matching is explicit by alternating along each path or circle.

If all uncovered sites have at least one such neighbor in the chosen triangles, let \(p_m\) count uncovered paths on m vertices, isolated sites included, and \(c_m\) uncovered cycles. A path contributes \(m+2\) contacts and a cycle contributes m. Taking maximum matchings gives the following necessary inequality from (4):
\[
       \sum_{m\ge1}\big(3\lceil m/2\rceil-m-2\big)p_m
          +\sum_{m\ge3}\big(3\lceil m/2\rceil-m\big)c_m\ge6.    \tag{5}
\]
Thus isolated sites and paths on four sites cost zero, paths on two sites give **minus one**, paths on three give one. This rules out any number of isolated sites mixed with paths on two and four sites, and also paths on three sites up to five more than the number of paths on two sites when there are no other types. The odd-component count itself may be arbitrarily large. Only the binary choice of some nonempty subfamily is needed for the contradiction. No match covering all triangle stubs was assumed.

## Repeated choices and a rank obstruction

Assume trivalent cells. An arm may in addition have **two** possible lead placements. Require that every simultaneous choice of one alternative per arm meet the cell, lead and row conditions above. A fixed set of rows may include unused rows. No test uses both alternatives of one arm at once. This includes bare cubic stars with singleton midpoint rows and private tips as in [the power-arm test](uniform_arms.md).

Fix a nonempty set S of cells to activate. On all other cells first fix one admissible option per arm. On the r rows join the two possible row names of each flexible arm at a cell in S, ignoring coincidences. Write \(r_S\) for the number of components, including isolated rows, and compress binary vectors by summing on each component. Write A for the compressed matrix on the cells outside S and s for the compressed vector of all arms of S, independent of their choices.

After selecting any further subset x of the remaining cells the least possible number of odd rows is exactly
\[
                              |s+Ax|_1 .                       \tag{6}
\]
Indeed the switches at S toggle the two ends of their own edges. These vectors span exactly the even-weight space on each component, by taking a spanning tree. Therefore the best parity is attained simultaneously. In the absence of descent the minimum over x is at least two at N, and at least three at \(N_2\). In particular
\[
      r_S-\operatorname{rank}A\ge2\quad\text{or respectively}\quad
      r_S-\operatorname{rank}A\ge3.                             \tag{7}
\]
The unit row vectors span the quotient by the columns of A, so each coset has a representative of weight at most the quotient dimension.

For example at N suppose \(r=k+2\). Choose one prescribed cell as S, and consider its switch vectors **modulo** the other \(k-1\) fixed columns in the original row space. Their rank is at most one. Indeed the fixed columns are independent by the preceding argument restricted to them, and the remaining quotient dimension after the switches is just the left side of (7). Since the starting quotient has dimension three, two independent switches would cross the threshold. This applies for every choice of the other columns. More generally a rank of at least \(r-k\) at a single cell suffices for descent.

## Adjacent triangles and a parity improvement

There is another test in which the direct links between triangle cells need not satisfy (1). Use disjoint selected triangles with one stub at each of the three corners. Pair all but at most one stub overall by disjoint connectors of costs one, two or three, the one-edge case being a direct seam. All connector interiors must miss the triangles. A loop cannot have cost one by simplicity. The two other loop costs force a square using the suitable triangle arc. Two parallel connectors of any of the three costs close with the two endpoint turns to a square if their sum is two and an octagon if the sum is four through six. For sum three the pair itself instead has lengths five through seven. **Exclude this last parallel type as a hypothesis.**

Let D, M and L denote respectively the one-, two- and three-edge connectors. Along any simple projected h-cycle the full interval of physical prices is
\[
              [\,3h+|L|-|D|,\ 4h+|L|-|D|\,],
\]
where counts are on the cycle. The lower end is always at most \(4h\). Thus \(|D|\le |L|\) on every dyadic cycle suffices. In particular when no two-edge connectors occur, it is enough that **at most one triangle has two or more direct incidences**. Indeed on a cycle the excess \(|D|-|L|\) equals the number of turns between two direct links minus the number between two long links. It is at most one and is even on an even cycle. If the direct links form an edge cut, so their count is even on every cycle, then it suffices to have at most three such triangles because on dyadic cycles this excess is divisible by four.

Consequently take any cubic graph with a nonempty collection of disjoint triangles, allowing seams between them. Suppose each uncovered site has exactly one neighbor in those triangles. The uncovered sites are circles. If all but at most one circle are even and at most one triangle sends more than one seam to the triangles, match consecutive sites on the circles with one omission if necessary. Retain **every** triangle seam. There are only one- and three-edge links, so no extra parallel hypothesis is needed. This gives a smaller one-defect comparison, with no restriction on circle sizes. If all are even the comparison is cubic. More generally with two-edge links present, assign incidence scores \(1,0,-1\) at the ends of the three connector types in increasing price order. If the sum over cells of the positive part of the largest sum at any pair of incidences is at most one, then each cycle has \(2(|D|-|L|)\le1\), which suffices with the stated parallel exclusion.

## Controls and scope

The [checker](check_mixed_four_rows.py) and [receipt](check_mixed_four_rows.txt) verify path and tree pairing, the two-free incidence classification through seven cells, switch projection, the intervals and the adjacent-triangle arithmetic independently of the general mathematical arguments. They include a concrete mixed example on 746 sites. This example is **not** dyadic-free. The checker verifies simplicity, cubicity, connectivity after at most two vertex deletions by the low-link criterion, and that the only cycle length below 17 is three.

For reproducibility start with the bipartite cubic graph with classes \((i,x)\) and \((j,y)\), where \(0\le i,j\le2\) and \(x,y\) are modulo 31. Join when \(y=x+D_{ij}\) with
\[
                    D=\begin{pmatrix}
                         0&0&0\\0&1&26\\0&22&14
                       \end{pmatrix}.
\]
Take two copies and exchange the two sheets at the single edge both of whose labels are \((0,0)\). Expand every first-part site to a triangle. Split each copy of the second-part site \((0,2)\) into two adjacent sites with its first two contacts on one and its remaining contact on the other, joining the two latter sites across the sheets. The exterior now has 184 isolated sites and a four-site path. Pair the latter by its two disjoint edges.

Select only first-part sites \(i=1,2\) in the first sheet. Each chosen row has exactly two marks. The resulting cubic graph on 62 sites has the 16-cycle in the receipt, which lifts using both two-edge and three-edge connectors to the displayed simple 64-cycle. This tests an actual proper subfamily of triangle cells with far more than one odd uncovered component. It makes no order-minimality claim.

The tests give sufficient conditions. In particular (4) gives no contradiction by itself when every uncovered component is a long circle. The [mixed obstruction](triangle_step_cost.md) explains why a proof via fixed subdivision paths alone would need stronger restrictions than just the three excluded lengths.
