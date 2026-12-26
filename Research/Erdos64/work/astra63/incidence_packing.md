# A packing inequality for two-defect comparisons

This is a finite graph argument. Use [the two-defect minimum](two_defect_hubs.md) M. It is the least order of a nonempty finite simple dyadic-free graph of minimum degree two or more with at most two bivalents, and is infinity if none exists. Here a dyadic is a cycle of length \(4,8,16,\ldots\). All graphs are finite simple and undirected. In particular \(M\le N\) for the [one-defect minimum](terminal_comparison.md). The distinction matters. Excluding M would prove Erdős #64. Exhibiting M alone would not disprove it.

## The projection and its budget

Take any bipartite subgraph B of a dyadic-free graph with parts U (columns) and V (rows), with \(u=|U|,\ v=|V|\). Isolated sites can be dropped. Suppose
\[
                      \min(u,\lfloor(2v+2)/3\rfloor)<M.           \tag{1}
\]
This applies to either orientation of any nonempty crossing graph on at most M sites. No maximum degree hypothesis is needed.

One cannot choose a nonempty set of incidences in which every used row has two and
\[
              \sum_{\text{used columns } i}(3-d_i)_+\le 2           \tag{2}
\]
for the selected column degrees \(d_i\). Indeed pair the two chosen columns through each used row, forming a graph on the used columns. It is simple by square exclusion. A cycle lifts through distinct physical rows, disjoint from the columns, to twice its length. With q used columns, \(3q-2\le2v\). The projected graph consequently has order below M. In case of a leaf, all other vertices have degree at least three, so prune that leaf, leaving a nonempty graph with at most one bivalent. Otherwise the projected graph already violates the minimum. The proof needs the comparison only on such smaller graphs.

## Tags at arbitrary degrees

For a column of degree k let \(K(k)\) be the smallest power of two at least \(k+1\). Over the binary field take a vector space of order \(K(k)\), using a separate copy for each column. Assign different nonzero vectors to its k incidences in any order. There are \(K(k)-1-k\) nonzero vectors still unused.

Choose the following local binary words at a row of positive degree d. Their coordinates are the incident edges. Write \(b(d)\) and \(e(d)\) for the sizes of the basic and exceptional lists.

| Row degree | Basic list | Exceptional list | \(b(d)\) | \(e(d)\) |
|---|---|---|---:|---:|
| \(1,2,3\) | even weight | odd weight | \(2^{d-1}\) | \(2^{d-1}\) |
| at least four | weight one | weight zero or two | \(d\) | \(1+\binom d2\) |

Then the inequality is
\[
 \frac{\prod_{i\in U}K(\deg i)}{\prod_{j\in V} b(\deg j)}
  \ \ge\
 1+\sum_{i\in U}\big(K(\deg i)-1-\deg i\big)
       +\sum_{j\in V}\frac{e(\deg j)}{b(\deg j)}.                  \tag{3}
\]

**Proof.** Form an input by taking basic words at all rows, with one of the following optional changes. Either replace the word at one row by an exceptional word, or specify one column and one of its unused nonzero vectors. For each column output the sum of its incidence vectors at the selected bits, adding the extra vector if specified there. Counting the inputs and the possible outputs gives (3) once this map is injective.

Suppose two inputs agree in output. Select the incidences where their bits differ. If there are none then all row words agree, and basic and exceptional lists are disjoint. The extra vectors also agree, including their locations. Thus the two inputs coincide.

Otherwise let a count the exceptional **row** words in the two inputs and c the extra **column** vectors. Thus \(a+c\le2\). At every column with no added vector, a nonempty difference has weight at least three by distinct nonzero incidence tags. At a column with just one added vector that weight is at least two if nonempty, since the extra vector is unused. Two added vectors at one column allow even weight one. Hence the total deficit at the active columns is at most c.

Two basic words at one row differ in zero or two positions. With one exception at the row the distance is one or three, and with two exceptions it is zero, two or four. Drop one incidence at distance one or three and two at distance four. This costs at most a incidences altogether. The total deficit on the **original active columns** is now at most \(c+a\le2\), so none became isolated. All row degrees are zero or two. This contradicts the projection. The use of the entire unused-vector list accounts for the middle sum in (3).

## A maximum cut

Suppose M is finite and choose a graph G attaining it with fewest edges. It is connected by minimality. It has exactly two bivalents. With none, deleting one edge would improve the edge count. With just one, removing that site leaves at most two bivalents at smaller order. High vertices (degree above three) are independent by deleting an edge between two such sites.

Write b for the minimum number of edges whose removal makes G bipartite. This is the number of monochromatic edges in any maximum cut. Every site has positive crossing degree k by the single-site flip. Apply (3) to the crossing graph in both orientations. For every degree \(e(k)/b(k)\ge1\), so, writing u,v for the two part sizes,
\[
 (1+u)(1+v)
    \le\prod_{i\in G}\frac{K(k_i)}{b(k_i)}
    \le 2^{2b+2}\prod_{i:k_i\ge4}\frac{K(k_i)}{k_i}.
                                                               \tag{4}
\]
Here \(b(k_i)\) denotes the list size, distinct from the cut count b. The factors for crossing degrees one and two are two, that for three is one, and at most \(2b+2\) sites have crossing degree below three. This keeps the cost at high degrees separate.

## Subcubic cuts

If G is subcubic there is a sharper statement
\[
                       M\le 2^{b+2}-2b-4 .                       \tag{5}
\]
It also holds with any larger upper bound on b since the right side increases. Indeed in **any** subcubic bipartite graph satisfying (1), using \(u_j\) to count columns of degree j, (3) reduces to
\[
                            1+v+u_2\le 2^{v-u_3}.                 \tag{6}
\]
The low-degree column tags cost one extra position at each bivalent, including when that column is adjacent to a low-degree row.

In the cut of G take \(u\le v\) and \(\Delta=(v-u)/2\), an integer by the degree sum \(3M-2\). Let l be the number of degree-one columns in the crossing graph. Its degree deficit on the column side is \(u_2+2l=b+1-3\Delta\) by the equality of the two crossing degree sums. Put \(q=\Delta+l\). Then (6) reads
\[
               M/2\le 2^{b+1-q}-b-2+2q,\qquad 0\le 2q\le b+1.     \tag{7}
\]
The right side is largest at q zero, since a move to \(q+1\) when allowed loses \(2^{b-q}\ge2\) in the first term. This proves (5).

For instance b at most three forces \(M\le22\). At b four and \(M>24\), (7) forces \(q=0\). Exchange the two now equal sides to conclude that there are no leaves on either side. Thus both parts have size at most 26 with exactly five bivalents each. This is a restriction at the **two-defect** minimum. It cannot be applied solely from knowing that a physical graph has at most one bivalent.

## Binary labels in the subcubic case

Here is a useful equivalent counting argument for (6), keeping the information at equality or close to it. Ignore degree-one columns. Give each degree-two column one new private row, so every remaining column has a triple of distinct incident rows. Regard the triples as vectors over the binary field in \(v+u_2\) coordinates.

Every nonempty selection of columns has **at least three odd rows**, counting the private ones. Otherwise drop one selected incidence at each odd row. All remaining row counts are zero or two, and private rows are unused. No selected column can have lost more than two of its three positions, and the total deficit is at most two. This violates (2). Hence the column vectors are independent and their span contains no vector of weight one or two. In the quotient of the row space by that span, the coordinate unit vectors have distinct nonzero images. They label the rows in dimension
\[
                         v+u_2-(u_2+u_3)=v-u_3.
\]
The three labels on each column add to zero. Conversely, any three different row labels adding to zero have their three-place indicator in the span, represented by **a unique selection** of the columns. This also proves (6) directly, with no asymptotic step or assumed classification of small graphs.

## A second bound insensitive to high degrees

For clarity the following version of the [incidence parity argument](terminal_comparison.md#a-capacity-bound-for-arbitrary-degrees) also works at M. Assume \(u<M\) throughout this paragraph. Trim each row to at most three edges and let e be the number of retained edges. One always has \(e\le v+2(u-1)\). If there are two columns having no common retained neighbor, then
\[
                             e\le v+2(u-2).                       \tag{8}
\]
For the first bound free one column, and for (8) free the indicated two. Use one binary variable per incidence. Impose even parity at each row and, at each nonfree column, the equation
\[
                    \sum x_i + \sum_{i<j} x_i x_j = 0
\]
on its variables. The equation excludes selected weights one and two. A nonzero solution would yield a simple dyadic-free projection on active columns, with degree at least three off the free columns. Up to two free columns of degree one or two are harmless here. To see this, the free columns have no edge between them, and one cannot have a nonempty projection entirely on them. Remove any leaf among them. With one removal at most its nonfree neighbor and the other free site can be bivalent. With two removals either there are two possible new bivalents or their shared neighbor is the only possible low site. In the latter case prune that site too if a leaf. A nonempty graph remains, since an originally nonfree site had at least three distinct neighbors. Thus the zero input is the only solution.

Sum the product of one plus each left side over all assignments in the binary field. This gives one, so some monomial must involve all variables. Bounding total degree proves (8) and the one-free version. At equality every constrained column must have degree at least two to provide a quadratic term.

In particular, at the two-defect minimum of order **at least 24**, regardless of high degrees, \(b\ge3\). Suppose \(b\le3\). Write \(d_V=\sum_{w\in V}(3-k_w)_+\) and similarly for U. The total is at most \(2b+2\le8\). Applying the one-free version with \(e=3v-d_V\) and reversing gives \(|v-u|\le3\). The smaller size is at least 11. After any row trimming, at most \(3v\) pairs of columns have a common row, less than \(\binom u2\), and likewise in reverse. Applying (8) both ways gives \(d_U+d_V\ge8\). Thus b is three and equality holds throughout, in **every** trimming.

This also rules out crossing degree one. Otherwise choose the orientation with the leaf as a column. Two other columns with no shared row can still be freed since \(\binom{u-1}2>3v\). More generally no trim can reduce a column below two. No high site has a monochromatic edge, since such an incidence would have been wasted in the bound \(d_U+d_V\le 2b+2\). High sites are independent. Their neighbors must all be cubic of crossing degree three, since any other neighbor could be trimmed down below two. No two high sites have a common neighbor, by omitting the two incidences in the separate trims. None of this eliminates the high sites altogether.

[Finite controls](check_incidence_packing.py) and [receipt](check_incidence_packing.txt) check local tags, the count against literal outputs and the small-parameter arithmetic. The graph proof above is written, without a Lean verification. The needed numerical lower bound on M for the final applications is a separate obligation.
