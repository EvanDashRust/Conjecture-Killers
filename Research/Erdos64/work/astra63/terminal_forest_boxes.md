# One terminal forest and simultaneous intervals near both extrema

31 December 2026 UTC. Written consequence of [path packing in a physical block](block_path_packing.md), [ordinary terminal counting](linear_terminal_unbounded.md), [the charged margin](general_pole_geometry.md#physical-bodies-and-decomposition), and [integer interpolation](uneven_sumsets.md). This argument requires **no ambient connectivity**. It gives one weighted forest for a prescribed sparse set of vertices and works for all disjoint path layouts on that set. It can preserve every incidence used at those vertices. The one-defect minimum N, including infinity, is used with the indicated physical order restriction. This proof is independent of the longer two-start and tripod approach.

## 1. Results

Take a finite simple dyadic-free graph G on n sites, \(n\le2N\), with \(z\) sites below degree three. Fix a set H of h sites. Assume \(h+z\le C_0 n^{1-\epsilon}\) for fixed positive \(\epsilon,C_0\). Throughout let a small quantity mean one bounded by \(C n^{1-\delta}\), with a fixed \(\delta>0\) depending only on \(\epsilon\) and C allowed to depend on \(\epsilon,C_0\). The exponent may decrease a fixed number of times.

Consider any family of vertex-disjoint simple paths with ends in H. We call it a layout. One may require or forbid any visits to specified H sites and any choices of the edges at those visits. An arbitrary sparse deleted set can simply be included in H and forbidden. Edge deletions of the same scale may be handled by including both ends or by making the deletions first and counting the additional low sites. This argument allows arbitrary losses of incidences next to deleted high vertices without charging their neighbors.

There is a forest containing the terminal names H with **two nonnegative integer edge weights**. The paths in a layout have ends joined in the forest. Let \(d_i,p_i\) be the lengths between those ends using respectively the first and second weights. They depend only on the ends. For every feasible layout the vector of its true lengths \(w_i\) satisfies
\[
                   w_i\ge d_i,\qquad
                      \sum_i(w_i-p_i)_+=O(n^{1-\delta}).        \tag{1}
\]
There are integer intervals \([a_i,b_i]\) with
\[
          \sum_i \left( |a_i-d_i|+|b_i-p_i|
                                      +(c p_i+2a_i-b_i)_+\right)
                                    =O(n^{1-\delta})             \tag{2}
\]
for an absolute \(c>0\). **Every vector in their product** is realized by a layout with the same paired endpoints and the same visits and incidences at H in the same order as the given layout. In fact all the changes use a fixed family of private two-terminal regions. The individual regions and their own intervals may be fixed before seeing a layout. Which ones are traversed is determined by the endpoint pairs. The unchanged outside contributions in (2) may depend on the layout. The error constants apply simultaneously to every feasible layout. Neither (1) nor (2) asserts that a pairing feasible in the forest alone gives a layout.

Consequently the sum in (2) also admits \(w_i\) in place of \(p_i\) in the last summand. For a fixed feasible list of paired ends and the indicated constraints on H, the joint set of attainable integer price vectors is within total absolute error \(O(n^{1-\delta})\) of the integer box \(\prod_i[d_i,p_i]\) in **both directions**. Indeed (1) allows clipping to this box, and (2) allows clipping in the other direction to an actual product. The joint **total** lengths therefore contain a consecutive interval missing at most \(O(n^{1-\delta})\) values of their entire integer hull. This last claim uses the sums of both endpoint errors. It need not hold with the sum of separate maximum prices obtained on overlapping paths.

For example, delete any \(O(n^{1-\epsilon})\) vertices and take one prescribed terminal pair per component, assuming distinct connected terminals and omitting components not requested. For \(O(n^{1-\epsilon})\) requested pairs include them all in H. Let \(l_i,r_i\) be the true separate minimum and maximum in each component. Then
\[
                \sum_i\big((a_i-l_i)+(r_i-b_i)
                                  +(c r_i+2a_i-b_i)_+\big)
                                     =O(n^{1-\delta}).           \tag{3}
\]
Here all the separate maxima can be achieved together, and similarly for all minima. This is a bound on the **total** number of omitted integers, with signed excess against the actual maximum. There is no need even to specify the number of components: for a deletion set Y their number is \(O(1+z+|Y|\log(2n))\) by §5 below, which merely decreases the input exponent.

## 2. Blocks at the terminals

We work along growing orders, so \(N=\infty\) under the comparison \(n\le2N\). This justifies every use of a strict order test on an entire block or region. At finite N the statement with unevaluated constants follows by allowing the bounded orders in the error and using zero weights and singleton intervals. The proof does not rule out a finite first counterexample.

Mark the vertices of H and all original low vertices. Use just components containing at least two marked sites. All other terminals can be included as isolated names. Construct the ordinary block-cut tree in each retained component, including bridges as blocks and articulation sites as separate nodes. Append a leaf for each mark, adjacent to its articulation node if it has one and otherwise to its unique block. Every leaf is now such a marked leaf. Indeed a leaf block with no marked site away from its attachment would either have a low leaf on a bridge or itself violate the one-defect minimum. A single block has at least two marks. Thus the total degree of nodes of degree at least three is \(O(h+z)\). Marked articulation nodes also have total degree \(O(h+z)\).

Call a block special if it contains any mark or has degree at least three in this enlarged tree. There are \(O(h+z)\) special blocks with summed tree degrees \(O(h+z)\). Their total order is at most \(2n\) by the block sum formula. The sum of their internal low counts is \(O(h+z)\), since only marks and articulations can be low, and each low non-articulation appears just once. Every other block is unmarked and has exactly two articulation sites.

Link the remaining blocks into maximal chains, joining across an articulation only when it belongs just to the two indicated nonspecial blocks. Every chain has two distinct ends, both articulation sites, and all stars in its open part are full and internal to the chain. These chain regions have no marks, even at their ends. Different regions meet only at common ends. Their number is \(O(h+z)\): either extreme of a chain meets a branching articulation or leads through a degree-two articulation to a special block. The count is bounded by the corresponding sum of degrees.

Every simple path between marks traverses the regions on its tree path in order. A used region is traversed from one end to the other. There is no exit at an interior site and no way to return to the entering end without repetition. A visit to one special block is likewise a single simple segment when it uses any edge there. A path may pass through an articulation within a block without changing blocks. No extra move is attributed to this event. For the forest of §1 put both weights zero on all tree edges except for one incidence edge in each chain, carrying there the true minimum and maximum prices of paths between the ends within that region. Give each terminal name to its appended leaf. This defines the two weights before choosing any routes.

## 3. Uniform price of every visit inside the special blocks

For every layout, in a given special block the visited nontrivial segments are vertex-disjoint. Their ends there are actual articulation sites or marks, so their number is bounded by the number of these sites in the block. Over all special blocks the sum of these bounds is small. This charge also works when an articulation carries high degree elsewhere.

We can bound uniformly the sum of the lengths of **all** these visits. Bridges cost at most one each. For each nonbridge block let w be its order and e be one plus its internal low count plus the number of articulations and marks present. The sum of all e is \(O(h+z)\). The blocks with \(e>w^{1-\epsilon/2}\) have total order \(O(n^{1-\epsilon/2})\), since \(w\le n\). In every other block apply [the arbitrary path packing theorem](block_path_packing.md#1-statement) with exponent input \(\epsilon/2\) to bound the length of any such packing by \(C w^{1-\gamma}\) for fixed \(\gamma>0\). The sum is small by Hölder, using the number of blocks and their total order. Hence if \(f_i\) denotes the frozen length in special blocks on path i, then
\[
                               \sum_i f_i=O(n^{1-\delta_1}).
\]
These bounds apply even to maxima chosen separately for the packings **within different blocks**. They do not multiply a single-path bound by an unbounded number of paths within one block.

## 4. Intervals on the clean chains

Consider a chain R, and write \(d_R,p_R\) for its true terminal minimum and maximum. Each nonbridge block in it is a body with its two chain contacts bivalent and all other sites full, since a higher degree at either contact would violate the one-defect comparison. Consecutive bridges cannot meet each other at an unmarked joint of degree two, so there are at most one more bridges than nonbridge blocks. Passage choices in the consecutive blocks are independent.

Write \(d_j,p_j\) for the terminal extrema of each nonbridge block. Its menu has a unit change and cardinality minus one at least \(\beta p_j\) for some absolute \(\beta>0\), by [unit passage](unit_passage.md) and [linear cardinality](linear_terminal_unbounded.md) with just two low sites. The [ordinary margin](general_pole_geometry.md#physical-bodies-and-decomposition) gives
\[
                           p_j-2d_j\ge 1+\nu(p_j+1)
\]
for some absolute \(\nu>0\). Thus \(p_R-2d_R\ge c p_R-C\) for absolute \(c>0,C\), since \(p_R\le1+2\sum_j p_j\).

Set \(U_R=\max(\{1\}\cup\{p_j\})\). On translating the nonbridge menus to minima zero, the summed excess cardinalities are at least \(\beta\) times the summed widths. The [uneven sumset test](uneven_sumsets.md#an-uneven-sumset-test) gives a genuine interval \([A_R,B_R]\) with
\[
          0\le A_R-d_R,\ p_R-B_R\le C' U_R,\qquad
                B_R-2A_R\ge c p_R-C''U_R .                      \tag{4}
\]
Indeed the trimming at either end is at most \(\lceil12 U_R/\beta\rceil\). If this would leave no interval, use the minimum singleton since the width is already at most twice that trim. A chain consisting of one bridge satisfies the same estimates directly.

Over all regions, \(\sum_R U_R\) is small. For each with a nonbridge block use a block attaining this maximum. These have two bivalents each and summed orders at most \(2n\). Apply [one path in a block](block_path_power.md#1-statement) and sum by Hölder since their number is small. Single bridges cost one each. This is the only loss in the prices of the chain interiors.

For the given layout put
\[
           [a_i,b_i]=f_i+\sum_{R\ \text{on path }i}[A_R,B_R].
\]
Each used chain occurs at most once in the entire layout. The replacements remain simple and disjoint since each such chain contains no visit from a different path, except possibly at an end already occupied by the chosen path, where simultaneous use by another path is impossible. Every edge at a mark is in a special block, so these edges and all required terminal visits are preserved. All integer sums between the stated endpoints are genuine. Summing (4) and the frozen bounds proves (1) and (2). For (3) observe also that \(d_i\le l_i\le a_i\) and that \(\sum_i(r_i-p_i)_+\) is small by applying (1) at the simultaneous maxima.

## 5. Counting connected components after deletion

Let Y be the deleted sites. Set aside components with an original low site, costing at most z, and those of order at least \(N-1\), costing at most a constant. In any remaining component every vertex is full counting its actual incidences to Y. A component with no such edge or a single such edge already violates the comparison. In the latter case drop that edge. Otherwise identify the Y ends to a single site. A duplicate gives a two-edge opening, and otherwise the resulting graph has at most one possible bivalent at the merger, so a forced dyadic opens between distinct actual Y sites. The open parts of these paths are disjoint. At each fixed power their projection on Y is simple by doubling, and a dyadic in it would lift simply by that common multiplier. Its order is below N for sufficiently large n, so it has at most \(2|Y|\) edges by 2-degeneracy. This proves the count used for (3).

The [local control](check_terminal_forest_boxes.py) and [receipt](check_terminal_forest_boxes.txt) concern the terminal forest, the aggregate errors and independent path substitutions. They do not check the asymptotic inputs.
