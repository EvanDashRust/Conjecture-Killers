# A forced dyadic cycle in the double cover and its two odd witnesses

This is a finite result at the actual least order, with no maximum degree bound. A simple cycle in the cover is not sufficient for Erdős–Gyárfás. The emphasis here is on how much freedom there is to choose the incidences **before** forcing that cycle, and on exactly what has to go wrong on projection.

## Statement at either order minimum

For \(k=1,2\) minimize order, then size, in the class of nonempty finite simple dyadic-free graphs of minimum degree two or more with at most k bivalents. Use the [one-defect](terminal_comparison.md#exact-reduction) or [two-defect](two_defect_hubs.md) comparison respectively. Suppose the minimum is finite and G attains it, of order n with b bivalents. In particular \(b\le k\). Put
\[
                 L=\left\lfloor(2n+k)/3\right\rfloor .
\]
We use \(n>k\). No global growth hypothesis enters. In the order convention the comparison is on all graphs of order at most L. The rank convention below has a different justification.

Write \(v_c,v_r\) for the column and row copies of v in the bipartite double cover. Its edges are the ordered incidences \(u_c v_r\) with \(uv\in E(G)\). Both orders occur independently.

* At each row keep **any** three incidences, or both if bivalent. Then remove up to \(2k-b-1\) further incidences, at arbitrary locations and in arbitrary directions. There is a simple dyadic cycle of length \(2D\le 2L\) in the surviving cover.
* Its projected walk in G contains **two different odd simple cycles** \(C,C'\). In the graph F of physical edges of the walk,
\[
                   |C|+|C'|+2d_F(C,C')\ \le\ 2D .                \tag{1}
\]
The distance is the minimum over their vertices, including zero. Thus D is at least the next power at or above half the minimum left side, evaluated even in the larger G. In particular it is at least the first power at or above the odd girth. An odd cycle of length g alone cannot account for this by winding twice.
* If all odd cycles in F pass through z, then the walk visits z twice and splits there into two simple odd cycles of **exact** length sum \(2D\), of opposite residues modulo four. Neither cycle need be disjoint from the other away from z.
* For \(k=2\) a packing bound permits a different deletion budget. For example when G is subcubic, even deleting arbitrary **column copies** of t sites and then j more incidences from the full cover leaves such a cycle whenever \(2^{2+t+j}<n+1\). The analogue with charges for higher degrees is given below.

Here and throughout a dyadic cycle has length a power of two at least four. The obtained \(D\) is itself at least four.

The same result holds for the [rank minimum](rank_split.md#the-measure), with order minimized second. Indeed G is connected in either convention. For a surviving component K after pruning, write S for its column names. Its degree at each name is bounded by the physical degree there, since each incidence is used at most once **in this column role**. Thus
\[
 2(r(K)-1)=\sum_{v\in S}(\deg_K v-2)
        \le\sum_{v\in S}(\deg_G v-2)
        \le\sum_{v\in V(G)}(\deg_G v-2)=2(r(G)-1).
\]
This comparison is valid even when the projected walk can use a physical edge in both directions across roles. If rank ties, order drops strictly since \(|S|\le L<n\). Neither convention assumes a growing family.

## Projection at the finite threshold

Take any subgraph of the double cover. If one can select incidences so that every row has degree zero or two in the selection, pair its two columns in the latter case. This gives a graph K on the used columns. It is simple. The two neighbors of a row are distinct, and a parallel pair would give a square in G with the two row names distinct from the two column names by absence of loops. Every simple cycle in K gives a simple cycle of twice its length **in the cover**, since different K edges use different rows. Original vertex names may coincide across roles.

Suppose the selection is nonempty and can be pruned to a nonempty graph of minimum degree at least two with at most k bivalents. With q surviving sites, \(3q-k\le 2n\) since there were at most n edges. Thus \(q\le L<n\), so the pruned graph contains a dyadic of length D by the defining minimum. This proves the cover conclusion from such a selection.

In particular the selection can have total deficit at most k on the used columns. This needs only the elementary leaf pruning in [incidence packing](incidence_packing.md#the-projection-and-its-budget). We can also allow k specified free columns each of degree one or two if used, the rest of the used columns having degree at least three. For two free columns choose them with no common row in the trimmed graph. Then they cannot be adjacent in K. The selection has a nonfree active vertex because it has an edge. Prune any free leaves. Two leaf losses at the same site can create one more leaf, whose pruning costs at most one new bivalent. With two losses at different nonfree sites each stays of degree at least two. With only one free leaf its neighbor stays of degree at least two. The other free site, if used and of degree two, has lost no edge in this last case. Nonemptiness follows from the original nonfree degree of at least three in a simple graph. With a single free column the argument is the one-leaf case.

Two columns without a common retained row exist since n rows of degree at most three can account for at most \(3n\) pairs and \(n>7\). For this small lower bound one can use [the ordinary two-terminal comparison](extended_terminals.md) giving \(M\ge24\). Alternatively the pair bound suffices for \(n\ge8\). The two-free case is used only for \(k=2\).

For a nonempty selection use the following adaptation of the [tight-cut polynomial](high_opposite.md#projection-and-equality). Give each remaining incidence a bit. Require each row sum to vanish over the binary field. At every nonfree column impose
\[
                       \sum x_i+\sum_{i<j} x_ix_j=0 .
\]
This excludes weights one and two. Each row now has weight zero or two by the trim. The product of one plus each left side has degree at most \(n+2(n-k)=3n-2k\), while at least \(3n-2k+1\) variables remain. Its binary sum over all assignments vanishes because each monomial misses a variable. The zero assignment contributes one. Another assignment therefore exists. This proves the first assertion uniformly over the trims.

## Why two odd cycles are necessary

This part needs only a simple cycle of length \(2D\) in the cover, with D a power of two at least four, and no physical simple cycle of length \(2D\). It does not require minimality. Mark the cyclic list of its projected vertices. Every name occurs once or twice. Two occurrences necessarily have different roles and hence odd separation in either direction. At least one name repeats. Join the two positions of each such name by a chord of the list.

If every two chords cross, split at any chord. Each of the two odd closed walks is simple, since another repeated pair within a piece would not cross the splitting chord. Both are cycles, since there are no loops. If they are identical as undirected cycles their common length is D, which is even. Thus (1) holds, with equality.

If there are two noncrossing chords, choose one interval on each with disjoint position sets. Inside each interval choose a shortest closed subinterval between repeated occurrences, allowing the whole interval. Each gives an odd simple cycle, with the starting name used twice in that interval. They are different because the first starting name has no occurrence left in the other interval. The two remaining portions of the list both give walks between the two cycles. Twice the distance is at most the sum of their lengths, proving (1). The cycles here can share physical sites, so disjoint position sets are essential in this reasoning.

If z hits every odd cycle, it has to occur twice. Indeed, on splitting at a repeated name other than z, both odd closed walks contain an odd cycle and thus meet z internally. If z is itself the repeated name there is nothing to show. Split at z. A repetition internal to either piece would enclose an odd closed walk missing z, impossible. The two odd simple lengths therefore sum to \(2D\), proving the residue assertion.

A further constraint holds at maximum degree three. A repeated name uses two pairs of different incident edges at its two visits. They must share an edge. Each physical edge occurs at most twice, once per lift. The graph of twice-used edges has maximum degree two and has the repeated names as its nonisolated vertices. A cyclic component would exhaust the visits there and thus the entire walk, giving a double traversal of one odd cycle, impossible at length \(2D\). Hence the twice-used edges form a nonempty union of disjoint paths. The edges used just once form a union of vertex-disjoint cycles by degree parity. In particular it is possible to keep a prescribed vertex from being repeated by removing **one** copy. It is not necessary to remove the vertex physically.

## A packing bound for arbitrary oriented deletions

Use \(k=2\). On any surviving incidence graph let the two role degrees at v be \(a_v\) in the column role and \(d_v\) in the row role. Define
\[
 \begin{aligned}
 T(a)&=2^{\lceil\log_2(a+1)\rceil},\\
 B(0)&=1,\quad B(1)=1,\quad B(2)=2,\quad B(3)=4,\quad B(d)=d\ (d\ge4).
 \end{aligned}
\]
If there is no simple dyadic cycle of length between eight and \(2L\) in the surviving cover then
\[
             \frac{\prod_v T(a_v)}{\prod_v B(d_v)}
                    \ \ge\ 1+\#\{v:d_v>0\}.                    \tag{2}
\]
In fact take the stronger [incidence packing inequality](incidence_packing.md#tags-at-arbitrary-degrees) for the abstract incidence graph, not the original graph. Its injectivity proof needs only that every nonempty feasible selection with total used-column deficit at most two is impossible. This was proved above under the indicated absence in the cover, **even though the cover may be larger than M**. In the notation of that proof every positive-degree row has exceptional list size at least its basic list size. Isolates cost one.

For full original degrees \(d(v)\) the ratio on the left is
\[
                      R=2^b\prod_{v:d(v)>3}\frac{T(d(v))}{d(v)} .
\]
Deleting one incidence costs a factor at most two, since T cannot increase and B drops by at most a factor of two. Deleting a whole column of original degree d costs at most \(2^d/T(d)\), using the simultaneous drop in its numerator. Thus after deleting a column set Z and j more incidences there is a forced cover cycle whenever
\[
 R\,2^j\prod_{v\in Z}\frac{2^{d(v)}}{T(d(v))}
             <1+\#\{v:d_v>0\}.
\]
This bound and the arbitrary-trim theorem are different tests. They are not claimed with additive deletion budgets.

In the subcubic case one can keep all n row coordinates even if some become isolated. The following proof gives the slightly stronger bound stated above. Use only degree-three columns of the surviving graph, at least \(n-2-t-j\) in number. Use their neighbor triples as binary vectors with n coordinates. If any nonempty sum has weight at most two, drop one selected incidence at each odd row, costing at most two deficit units. Every row then has zero or two selected bits and no selected column has disappeared. Thus in the absence of a cover cycle the vectors are independent and their span contains no word of weight one or two. In the quotient the n coordinate units are nonzero and distinct. Its dimension is at most \(2+t+j\), proving \(n+1\le2^{2+t+j}\). This is the [label argument](incidence_packing.md#binary-labels-in-the-subcubic-case) on a different incidence graph.

Consequently the family of sets of repeated names of these short cover cycles has transversal number at least
\[
                         \lceil\log_2(n+1)\rceil-2
\]
in the subcubic two-defect case. Every repeated name on any one selected cycle lies on one of the twice-used paths just described. This is a bound against a prescribed set of names, without any physical deletion of those sites in the original graph. It does not prove that the paths belonging to different cycles can be packed disjointly.

## Discarding columns and keeping three choices at each high row

There is a separate freedom that remains strong with many high vertices. Fix all the triples in the first assertion, **before** any further erasures. Let \(U\) be the columns with at least three retained incidences. All others may be deleted simultaneously, with the same budget \(2k-b-1\) for additional individual erasures. The resulting cover still has a simple dyadic of length at most \(2L\) and at most \(2|U|\).

In particular every initially cubic site whose name is omitted by even one adjacent high row becomes unavailable in the column role. All bivalents are likewise excluded. High sites in either minimum are independent by edge deletion, so the remaining columns are **entire physical stars**. Any high column faces only rows whose incidences were all retained. Each surviving cubic column lost nothing by definition.

Here is the count with the small cases included. Write \(u=|U|\), m for the number of retained incidences with those columns before further erasures. Then
\[
                      m\ge n+2u-b .                            \tag{3}
\]
We still count all n row equations. For \(u\ge5\), if two columns with no common row are needed in the polynomial argument, use the following [five-column observation of Vivian, Pass 223](https://github.com/EvanDashRust/Conjecture-Killers/blob/de77066c505b34f6f77321edcabf424c15ccfc70/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-223.md) **after** erasures. If all five are pairwise linked at rows, each pair occurs just once. At most two triples occur among the five. Indeed two triples must share exactly one site, and no third triple can use the shared site or avoid using two of the four others from the same earlier triple. A triple spoils two of the five four-sets. A remaining four-set has six distinct pair rows, so gives an eight-cycle directly. Otherwise a free pair exists. Use (3) in the same parity argument with u columns instead of n, keeping the free columns even if individually reduced by later erasures.

For small u, the absence of squares implies \(m-n\le\binom u2\) by counting pairs at the rows of degree at most three. Comparison with \(2u-b\) excludes two and three, as well as zero by (3) itself. A single column has at most \(n-1\) incidences, also too few. With four columns equality is required throughout. All six pairs occur at different rows, and losing at most one incidence leaves at least a complete graph on four columns minus one edge in the projection. This gives an eight-cycle in the cover. In fact the case of four columns **before** the extra erasure is impossible at the stated minima. Equality makes every row nonempty, of degree one or two. Since the remaining columns are entire stars, \(G[U]\) has degrees one or two, and is either two disjoint edges or a path on four vertices. In the first case all six pair rows are outside U. In the second, naming the path \(1,2,3,4\), the two internal pair rows represent only \(13,24\). Either way a square on the columns can use four different rows outside U, giving a physical eight-cycle. This proves \(u\ge5\) and the deletion assertion.

More generally for any choice of at least five columns and at most three incidences per row, the threshold is simply
\[
            \#\text{incidences}>n+2(\#\text{columns}-k) .
\]
It forces one of these short cover cycles by the same proof. For instance at M one can remove the column copy of **any** cubic site, even if it had survived the initial trim. The price in the inequality is at most one since it removes three variables but saves two degrees of constraints. Use all other columns in this calculation.

## An exact two-step control and the limitation of weighted compression

In a subcubic G let S consist of cubic sites. If
\[
            |\{v:|N(v)\cap S|\text{ is odd}\}|\le k,             \tag{4}
\]
and S is nonempty, take the full stars of S in the column role. At each odd row discard exactly one incidence. This gives a nonempty selection with total deficit at most k. Thus \(|S|\ge D\) for some D satisfying (1). One can compute the distance bound using only physical edges of the selected incidences. Even a set S containing some bivalents works if their number plus the left side of (4) is at most k. In the latter case an isolated selected column cannot result since deleting both incidences of a bivalent would already cost three units including its original deficit.

An alternative exact compression illustrates the issue. Suppose for simplicity that the left side of (4) is zero. The induced graph on S is then a union of cycles and isolated vertices. Keep all its actual edges at weight one and pair the S-neighbors at every row **outside** S, giving edges of weight two. The resulting weighted graph on S has the original degrees of the selected sites. A short and a long edge can be parallel. Every simple circuit, including such a parallel pair, expands to a simple cycle of its exact weighted length by the private intermediate vertices. This is a valid reduction to a weighted problem.

The weighted analogue already fails on the complete graph on four vertices. Give a triangle weight one along its edges and give the three spokes to the fourth site weight two. All circuit weights lie in \(\{3,5,6\}\). Physically this is the graph obtained by subdividing just the three spokes, with three bivalents. Take S to be the original four sites. All rows are even, with the triangle sites serving both roles. Pairing at **all** rows gives an ordinary complete graph on S. A square now lifts to a simple eight-cycle in the cover but not in the physical graph. Equality in (1) is possible, from the triangle and a five-cycle. This also disproves the shortcut that even a connected ordinary projection of minimum degree three can simply be used without checking the roles. It does not meet the original minimum-degree hypothesis.

## An inequality for columns inducing a forest

Here is a strengthening of the role test at \(k=2\). Take a set U of cubic sites in a subcubic physical graph with no dyadic cycle, put \(V=N(U)\) for the union of their open neighborhoods and let \(u=|U|,\ v=|V|\). Assume the order comparison
\[
                      \min(u,\lfloor(2v+2)/3\rfloor)<M .
\]
This holds in particular in a subcubic graph attaining M. Allow U and V to overlap. Suppose the induced graph on U is a forest. Use each column's three physical neighbors as its binary vector on V. Then the u columns are independent. In the quotient by their span the v unit labels are nonzero and each occurs at **most twice**. A repeated pair consists of sites of U in one tree at distance at least three. In particular, writing \(c\) for the total order of the tree components of diameter at least three,
\[
                          1+v-\lfloor c/2\rfloor\le 2^{v-u}.     \tag{5}
\]
No comparison of unrestricted graph orders is needed beyond the one displayed. If U is independent this recovers the triple-column label bound.

Indeed suppose a nonempty set \(S\subseteq U\) has column sum of weight at most two. The incidence projection from (4) supplies a cover cycle of length \(2D\), using only the stars of S. The order assumption is enough after pruning, since the surviving order is at most both u and \((2v+2)/3\). The used rows have at least two neighbors in S. If S is independent no name can repeat, impossible.

The forest induced by S now has at least one edge. Every odd-degree vertex in it contributes to the column sum. There must be at least two such vertices. Thus the sum is of weight exactly two, proving independence and exclusion of zero labels. The nontrivial part of the forest must be a single path, since two components with edges or a branching tree would give more than two leaves. Its ends are the two odd rows i and j, so the entire unique forest path between i and j belongs to S. Only its interior sites can be repeated in the cover cycle, and at least two must be repeated by the twice-used edge argument. The distance is at least three.

If i,j,h had the same label, each pair would be such a pair of odd rows for a unique selection of columns. The three selections would sum to zero over the binary field by column independence. But the three tree paths contain their common median, the single junction of the three pair paths, which can itself be one of the sites. All three selections therefore contain that column, a contradiction. This proves (5).

One can also use columns of degrees below three by adjoining one private row for each unit of deficit. With p such rows add p to v on both sides of (5), but keep the *physical* order comparison as stated. In any nonempty selection with at most two odd rows, every used private row is odd and its incidence is dropped. No active column can lose all three bits. The same path argument then forces the only two odd rows to be physical, hence no deficient column in that selection. The statement and its proof concern an arbitrary physical subgraph of maximum degree three. It may lie in a larger graph of unbounded degree. When the subgraph lies in an actual rank minimum, one can use the degree-sum comparison above and strict order drop in place of the displayed comparison with M.

The possible double label and the distance three are real. Start from a path \(i,a,b,j\). Add three bivalents, joining them respectively to the pairs \(i,a\), \(b,j\), \(i,j\). The physical cycle lengths are \(3,5,6,7\). For U equal to the original four vertices their column sum is the pair of unit vectors at i and j. The two internal rows a,b represent \(ib,aj\) in the projection. Together with the three added rows this gives a complete graph minus one edge, and its square has to repeat physical names on lifting. Again this graph has three bivalents, not two.

## Scope and reproduction

The double-cover conclusions do not give a simple physical dyadic. They require two odd cycles on the actual incidences used by the projection, including whatever rows and columns were excluded. To finish by this approach it would suffice to find a choice passing the incidence threshold without any such self-intersection, or with no pair meeting (1). A general way to do so remains open.

Run [check_double_cover.py](check_double_cover.py) with assertions enabled using Python 3.10 or later. It tests the odd-walk deduction directly on small simple cover cycles, checks the two physical controls and scans forest column sets in small dyadic-free graphs. See the [receipt](check_double_cover.txt). The finite structural deductions and the two elementary counting arguments are written proofs.
