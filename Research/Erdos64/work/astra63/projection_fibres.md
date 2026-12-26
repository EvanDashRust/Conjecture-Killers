# A quantitative bound when incidence projections can collide

Here the ambient graph can be larger than both defect minima. Use finite simple graphs and dyadics \(4,8,16,\ldots\). Write N for the one-defect minimum and \(M_3\) for the subcubic two-defect minimum, as in [the terminal reduction](terminal_comparison.md) and [the cap search](cap_order.md). The results below use lower bounds on these two numbers. No cubicity of a global minimum is inferred.

## An unrestricted-degree consequence

Suppose a dyadic-free graph has a bipartite subgraph on t columns and t rows, with the sum of the row degrees truncated at three at least \(3t-1\). Then
\[
                          t\ge (3N-1)/2.                         \tag{1}
\]
Indeed trim to three at each row as necessary. In [the capacity argument](terminal_comparison.md#a-capacity-bound-for-arbitrary-degrees) free one column. The number of variables is greater than \(t+2(t-1)\). The binary indicator sum must vanish, giving a nonzero solution as zero is already a solution. Pairing the two used edges at each used row gives an actual price-two projection. It is simple by square exclusion. Every dyadic would lift to twice its length in the physical graph. There are at most \(2t\) incidences after projection, and only one column can have degree below three among the q active columns. If it is a leaf, prune it. A nonempty graph remains and in either case it has at most one bivalent and minimum degree at least two. To use \(3q-1\le 2t\) take q **after** the possible pruning. Thus \(3N-1\le 2t\).

In particular any dyadic-free graph of minimum degree at least three that becomes bipartite by deleting **at most one edge** has at least \(2\lceil(3N-1)/2\rceil\) vertices. Use the smaller side as columns and take that many rows on the other side. With one monochromatic edge the only possible losses are at its two ends on the same side. If the sides tie take that side as columns. Otherwise omit one endpoint when both are on the larger side. This yields (1). For \(N\ge40\) by [circumference](circumference_search.md) this gives **at least 120 vertices**, with no maximum degree condition.

## Subcubic incidence fibres

Consider any bipartite subgraph with u columns and v rows of a dyadic-free subcubic graph, all crossing degrees positive. Write \(u_j,v_j\) for counts at crossing degree j. Put \(c=u_3\). Choose any \(0\le t\le u_2\) columns of degree two. Add a separate private virtual row at each, and take as columns just these t triples and the c originally full triples. Use their binary incidence map A into \(v+t\) coordinates. This considers no actual edge incident to a new row when lifting a cycle.

Map every pair consisting of a binary column vector x and a token e, either zero or any single row vector of weight one, to \(Ax+e\). The largest preimage has size at least
\[
                            k=\left\lceil \frac{v+t+1}{2^{v-c}}\right\rceil .
\]
This conclusion needs no rank hypothesis. In such a preimage the inputs have distinct x. For two inputs, their difference on the columns selects a nonempty set meeting the rows oddly in at most two places. Drop one incidence at each odd row. Exactly as in [incidence packing](incidence_packing.md#binary-labels-in-the-subcubic-case), the selected columns remain active, the used rows all have degree two and are real, and the projection has total degree deficit at most two. If a leaf arises prune it, leaving a nonempty graph. Thus for any numerical even lower bound \(m_0\le M_3\) the two column vectors differ in at least \(m_0\) positions. At least \((3m_0-2)/2\) real rows are used.

For j between two and k take any j elements of the preimage. Let \(F_q(j)\) be the greatest number of unordered unequal pairs among j symbols in an alphabet of size q. Balancing the multiplicities maximizes this number, so
\[
  F_2(j)=\lfloor j^2/4\rfloor,\qquad
  F_4(j)=\lfloor3j^2/8\rfloor.
\]
Counting the column distances and then the used rows over all pairs gives
\[
\begin{aligned}
            m_0\binom j2 &\le (c+t)F_2(j),\\
       (3m_0-2)\binom j2 &\le 2v_2 F_2(j)+2v_3 F_4(j).            \tag{2}
\end{aligned}
\]
For the second bound assign an input's bit pattern of selected neighbors at each real row, including zeros at ignored incidences. Forget one fixed bit there. If the row is used for an input pair, the original patterns differ in at least two places, hence remain unequal. The retained alphabet size is one, two or four depending on the row degree. Thus (2) is a distance count, in the form of the elementary Plotkin bound, on both sides of the physical projection.

As one illustration with \(t=0\) and \(k\ge2\), the first inequality implies
\[
           u_3\ge 2m_0(1-1/k)
                   \ge 2m_0\left(1-\frac{2^{v-u_3}}{v+1}\right).
\]
In an almost balanced, almost cubic crossing graph this can approach **twice** the projected minimum on each side. This conclusion concerns a lower bound on the original order.

### Two refinements at small slack

If the average preimage size equals an even integer \(k\ge2\), the first inequality at j=k is tight, and k is not a power of two, this is impossible. Any k inputs at one output would have every pair at distance \(m_0\), with half of the k using each bit value at each column. An additional distinct input there is impossible, by exchanging it for one of the original k. Thus every preimage has size k. In the zero preimage compare each member to the all-zero input. Every column weight is even since \(m_0\) is even. The row sum parity of Ax equals the column-vector weight parity as every column has weight three. Hence no member has a nonzero token. The zero preimage is precisely the kernel, whose cardinality is a power of two, a contradiction.

Second, use \(t=u_2\) and suppose \(2v+1<3N\). No nonzero column selection can hit at most one row oddly. Otherwise its projection has at most one bivalent with order at most \((2v+1)/3\). Therefore the column vectors are independent and the real and virtual unit row vectors have nonzero images in their quotient, of dimension \(v-c\). Repetitions of these labels are still allowed. A single class of j equal labels satisfies both bounds (2), since after fixing one representative every other one differs from it by a unique column sum. All j tokens thus occur in one preimage. Use at most \(2^{v-c}-1\) classes. If \(2v<3m_0\), a real row of degree two must be alone in its class. At a collision its selected degree would be one, leaving it unused. Then there are at most \(v-1\) usable rows, contradicting the lower bound \((3m_0-2)/2\).

## Finite consequences by maximum cut

For a graph with exactly two bivalents and all other sites cubic, or a cubic graph, let b count the edges outside a maximum cut, equivalently the minimum number of edge deletions for bipartiteness. With [\(M_3\ge36\)](cap_order.md), [\(N\ge40\)](circumference_search.md), and [the four-deletion theorem](four_deletions.md), the following are lower bounds on the order if the graph is dyadic-free. A dash indicates a cut count impossible by degree arithmetic alone. The bounds are not constructions.

| Exact b | Two bivalents | Cubic |
|---:|---:|---:|
| 0 | 144 | 144 |
| 1 | 140 | — |
| 2 | 136 | 140 |
| 3 | 122 | 138 |
| 4 | 108 | 122 |
| 5 | Not tested | 114 |

To reproduce, use the [integer test](check_projection_fibres.py) with assertions enabled, giving [this output](check_projection_fibres.txt). The two classes have even order, already at least \(3m_0-4=104\) in these ranges by the four-deletion theorem. For the cubic case with b five, first delete one of the five edges. For crossing parts of orders \(u\le v\), the two degree deficits from three add to \(2b+2\) or \(2b\), respectively, with difference \(3(v-u)\). Neither side has an isolated vertex by maximality. Leaves must originally have been bivalents. In the cubic case both deficits are even. Enumerate these relaxed profiles, applying (2) in both orientations and the two refinements. For the subcubic class with just **one** bivalent, deleting it leaves exactly two and cannot increase b, so one may take one plus the weakest two-bivalent bound up to that b.

For example at b zero in the cubic case use \(u=v\) and \(t=0\). Up through \(v=70\) the first inequality fails. At \(v=71\), the average is 72 and equality would require the impossible kernel size 72. The inequality checks themselves are elementary. The numerical bounds use the separate computer-assisted inputs above and are not a Lean proof or a general bipartite exclusion.
