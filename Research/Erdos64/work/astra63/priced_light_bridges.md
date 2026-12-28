# The damaged offset bound with priced light bridges

This variant of [the diameter theorem](metric_exterior.md) allows some bridges of the light graph to retain two real prices. Only chosen prices are used on a bridge whose true minimum is smaller or true maximum is larger.

## Statement

Let H be a connected finite simple graph with a nonempty set F of m links. The remaining graph U keeps all vertices. All edges of U are bare of length one except possibly some **bridges of U**. On each such priced bridge f retain two positive integers
\[
                      d_f\ge1,\qquad b_f\ge 2d_f+1 .
\]
Use \(d_f=b_f=1\) on ordinary edges. Require every nonbridge block of U to be dyadic-free and of order strictly below the [one-defect minimum](terminal_comparison.md#exact-reduction) N. Let \(\Delta\ge1\) bound the diameters of all U components at d-cost, and also bound the retained upper bridge costs \(b_f\).

Each link e offers an integer interval \([\ell_e,u_e]\) of positive prices, \(u_e\ge2\ell_e+1\), and \(W=\min_F(u_e-\ell_e)\). Every independent sum on a simple circuit misses the dyadics, including when one chooses either retained price at each priced bridge. Let Z be a set of z marks including all sites of degree below three. Both sides of every edge cut of size at most two separating link ends must contain a mark.

Contract U components to get the multigraph Q on the links. Suppose its simple paths have at most n vertices, and put
\[
     C_n=24+4n(2n+1)+3\sum_{j=0}^{n-1}6^j .
\]
Then
\[
            W\ge 6 C_n\Delta\quad\Longrightarrow\quad
            m\le596z .                                           \tag{1}
\]
If H is 2-connected with at most two marks the left side is impossible. No degree or order comparison is made on a graph with substituted dummy vertices.

## Prices on the original graph

Subdivide the priced bridges according to d **only for the price construction**. The resulting components have ordinary diameter at most \(\Delta\). Indeed each new site lies on a subdivided bridge. For any pair a shortest path can be extended past each new endpoint to the old site at that end, still as a shortest path, since these edges are bridges. Endpoints on the same bridge can also use the whole bridge for the bound.

Use the [forest tailored to a parity join](metric_exterior.md#a-forest-tailored-to-a-parity-join). For any even set A of links in Q, a shortest completing join of unit edges is contained in a spanning forest of the light graph with all turn lengths at most \(6\Delta\). On this forest and the links, the [bounded quotient path lemma](short_quotient.md) gives additive lower powers on every simple circuit with links. Its inputs are valid. Q is unchanged, the independent cycle test holds at d, and \(W\ge6C_n\Delta\). If all turns are trivial, any circuit of just links is already impossible by doubling, and its absence means there is no nonempty even A to test.

Fix the link coefficients \(p_e\) from the forest for the empty join. The sums for each simple projected circuit D agree across these forests and also on lifts with shortest turns. Indeed the total turn costs are at most \(6n\Delta\). The preceding power minus the sum of the link lowers is strictly between zero and the turn cost, and the powers are multiples of the least power at least \(W+2\), by [the band inequalities](band_prices.md). This pins the same power. Decomposing A into simple projected circuits gives the same sum of coefficients on A for every forest. Now decompose A together with its minimum completing join into simple circuits in the forest tailored to that join. Each contains a link. For nonempty A the strict lower tests show that the join length strictly exceeds \(\sum_A r_e\), where \(r_e=p_e-\ell_e\). The light edges of any simple circuit project to a feasible such join after the subdivision. Hence on the original graph
\[
                      \sum_{e\in C\cap F}r_e<d(C-F)              \tag{2}
\]
whenever C uses at least one link. This includes repeated visits to one light component.

For a simple projected circuit use each turn's chain of light blocks. Start with shortest turns and change one block or bridge at a time. The maximum needed at a nonbridge block K between two distinct sites i,j can be chosen to be a **real** path length dominating
\[
                    \min\{b_K(i,j),\,2\Delta+1\}
\]
and at most \(6\Delta+3\), where \(b_K\) is the actual longest path length in K. This follows from [bounded first passage](metric_exterior.md#a-bounded-first-passage), since K has diameter at most \(\Delta\) and has unit prices. Use zero at coincident sites. On each bridge take \(b_f\).

Each change is smaller than \(W+2\), so the link interval keeps the same lower power by the band-gap test. The sum of all changes need not be small. These lifts are simple since D visits each component at most once. With \(B(D)\) the total turn cost chosen in this way, the upper test gives
\[
                    2\sum_D r_e\ \ge\ B(D)+|D|+1 .               \tag{3}
\]
In particular every nonbridge light block supplies all the thresholds in [the block argument](metric_exterior.md#the-upper-tests-actually-needed-in-a-block). The via-third-site test uses at most \(2\Delta\), and the two-exit test at most \(2\Delta+1\).

## Verification of the bridge charges

Apply [the damaged offset proof](damaged_offsets.md) on each nonbridge block of H having links. We check each change it needs. For this paragraph use m,z for local link and projected mark counts, and Q for the local quotient. Each outside branch has its marks projected to its attachment. The cut condition transfers by putting each outside branch on the side of its attachment. Distinct light components in this block stay distinct in the whole graph, since an excursion leaving the block can return only at the same site. No new light turns between sites of the block can be obtained outside it. The light nonbridge blocks in it are whole such blocks. All price comparisons therefore apply locally. We first assume the marks include all local bivalents, and verify this condition in the connected reduction below.

By finiteness, increase every offset in this block by a sufficiently small common positive amount. Inequality (2) remains valid with weak inequality and (3) becomes strict. This permits the same proof for **one** link without needing an order test on its whole light return graph. In the [signed dual account](component_offsets.md#two-comparisons-on-the-same-sum) use capacities \(d_f\) on light edges as in [weighted turns](weighted_turn_charge.md#weighted-cut-comparison). Let R be the sum of the increased offsets, \(\Lambda\) the retained cut mass, B the sum of \(B(D)\) at the twice-normalized cover weights, and p the number of blocks of Q including loop blocks. We have
\[
                        B+m+p<2R\le2\Lambda .
\]
Each light bridge contributes at least \(b_f\) to B. The rounded-cut bound becomes
\[
           2\Lambda\le 2\sum_K\Lambda_K+
                       \sum_{f\ {\rm bridge}}d_f+
                       \sum_{f\ {\rm exceptional}}d_f ,
\]
where exceptional means it forms a cut of size two with some link. A priced bridge pays even both appearances outright, since \(b_f>2d_f\). An ordinary bridge costs at most one additional unit if exceptional. Thus it is safe to charge one unit for **every** exceptional bridge as in the original bound.

Within each nonbridge light block the three-exit estimates and two-exit charges hold at the chosen upper tests. All such blocks are real unit graphs below N. Thus with \(b_*\) exceptional bridges and c available distinct unmarked two-exit credits we obtain
\[
                        m+p < b_*-c+3z/2.
\]
No cost depends here on the degree or size of a chain inside a priced bridge. The [serial classes, compatible mark partitions and removable-edge calculation](damaged_offsets.md#how-many-exceptional-bridges-can-remain-unpaid) now use only this inequality, the cut condition and unweighted topology. In particular an unmarked part between light bridges still contains a nonbridge light block, since its sites are full in H, and a path of only bridges there would give a bivalent. The same count yields \(m\le198z\).

For \(z\le2\) the inequality before the \(3z/2\) relaxation is decisive. If both marks occur off the exits of a single two-exit block there are no exceptional bridges, since such a cut must separate the marks while missing that entire block. This gives \(2\Lambda\le B+2\), impossible even at \(m=p=1\) by the strict increase. Otherwise every two-exit block has nonnegative slack. The serial class count gives \(b_*-c\le m\), since each mixed class has precisely two marked parts (or no such class exists). This also contradicts the strict bound.

## Connected case

Every leaf block of H has a mark away from its sole attachment. For a bridge leaf this uses the degree condition. A nonbridge leaf without links is a unit graph below N, since a priced light bridge cannot belong to a link-free nonbridge block. It cannot be full away from that attachment. For a nonbridge leaf with links and no such mark, use just its attachment as a local mark. The projected cut condition holds, and the local conclusion at one mark is impossible. As a result every articulation is a projected mark in each of its nonbridge blocks, so every bivalent used in those local comparisons was indeed covered. If H itself is just one block use the original marks.

Use the [connected count](damaged_offsets.md#connected-regions) to sum. Each nonbridge block containing links has at least three projected marks. The compatible-partition bound gives at most \(3z\) projected marks in total over such blocks, returning to global z. Thus there are at most \(594z\) links in them. The links that are bridges of H number at most \(2z\) by the same tree-of-parts argument, since every part of degree one or two needs a mark. This proves (1) and its two-mark assertion.
