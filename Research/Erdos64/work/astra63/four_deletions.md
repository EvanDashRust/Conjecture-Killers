# Four edge deletions at the subcubic two-defect minimum

Let \(M_3\) be the least order of a nonempty finite simple **subcubic** graph with minimum degree two or more, at most two bivalents, and no simple cycle of length \(4,8,16,\ldots\). Set it to infinity if there is none. The [extended terminal search](extended_terminals.md) gives \(M_3\ge30\). The following is a finite computer-assisted result. It uses the three-socket classification through order 17, the [binary packing argument](incidence_packing.md) and a new exhaustive extension calculation.

**Theorem.** If a graph as above becomes bipartite by deleting at most four edges, then its order is at least
\[
                              3M_3-4.                            \tag{1}
\]
Thus a graph attaining \(M_3\) needs **at least five** edge deletions. Unconditionally, a graph in the degree class on at most 85 sites that becomes bipartite after four edge deletions has a dyadic cycle. For a cubic graph on at most 85 sites one may allow **five** deletions, since if at least one is needed one can delete a member of a minimum deletion set first, leaving just two bivalents. None of these claims assumes that \(M_3\) is the unrestricted two-defect minimum M. A graph attaining M need not be subcubic. Nor does attaining either auxiliary minimum automatically give a counterexample to Erdős #64.

## The only cut to consider

Suppose there is a violation of (1). If the graph has just one bivalent remove it, and if there are none delete an edge, leaving exactly two bivalents. These operations keep the order below the claimed lower bound and do not increase the minimum number of deletions for bipartiteness. Write n for the current order. It is even and at least \(M_3\).

Take a maximum cut and only the crossing graph. Write \(u\le v\) for the part sizes and b for the number of monochromatic edges. Every site retains at least one neighbor. With \(\Delta=(v-u)/2\) the degree deficit from three on the smaller part is \(b+1-3\Delta\). Therefore \(\Delta\le1\) and
\[
                 v\le n/2+1 < (3M_3-2)/2 .
\]
Every projection in the proof of [the subcubic packing bound](incidence_packing.md#subcubic-cuts) is itself subcubic and has at most \(\lfloor(2v+2)/3\rfloor<M_3\) vertices, in either orientation. Thus we can use (6) and (7) of that proof with n in place of M. They give \(b=4\), \(u=v\), no crossing leaves on either side and exactly five degree-two sites per side. Write
\[
                              15\le u=v\le26.
\]
The remaining sites are cubic. No property of the four discarded edges will be needed.

## A labelled triple system

Choose one part as columns and the other as rows. Pad each degree-two column with one new private row, called virtual. All columns are now triples. The row degrees are one at five virtual rows, two at five real rows and three at the others. There are \(y=v+5\) rows in total. A virtual row is a leaf and cannot lie on a cycle.

Use the [row labels](incidence_packing.md#binary-labels-in-the-subcubic-case) in the quotient of the binary row-coordinate space by the span of the columns. Independence and exclusion of weights one and two give **y distinct nonzero labels in dimension five**. Each column is a line, consisting of \(a,b,a+b\) for distinct nonzero labels. Every three different labels adding to zero, even if they are not a column, have their indicator vector represented by a unique subset of columns.

The incidence graph is connected. Otherwise for each component write \(y_i\) for the number of rows and \(d_i\) for the number of rows minus the number of columns. The same quotient within the component gives \(3\le y_i\le 2^{d_i}-1\), so \(d_i\ge2\) and \(\sum d_i=5\). With at least two components this gives \(y\le3+7=10\), impossible.

## All words of weight three have small physical representatives

Consider any three labels adding to zero. In the representing set S of columns, exactly those three rows are hit oddly. Drop one incidence at each odd row, pairing every remaining positive row through its two selected incidences. As before the pairs form a simple dyadic-free subcubic graph Q on S. Each virtual row has disappeared. We have
\[
                    3|S|-3\le 2v\le52,
\]
and \(|S|\) is odd. Thus \(|S|\le17\). For a single column the three labels are just its own neighbors.

Otherwise the losses have to occur at three distinct columns. Indeed the total degree deficit in Q, including isolated vertices, is three. An isolated vertex would leave a nonempty cubic graph on removing it. A leaf can be pruned, decreasing total deficit to two, and any remaining leaf may be pruned again. This leaves a nonempty smaller graph excluded by \(M_3\). Thus Q has three bivalents. It is connected, since a component with at most one would otherwise be too small. It is 2-connected as well. At a cut vertex keep one off-component containing at most one bivalent and restore the joint. If that joint is a leaf, delete it. If its neighbor is now also a leaf, delete that neighbor too. All remaining sites except at most two have full degree. The component cannot have consisted only of the one possible bivalent since all its sites originally had degree at least two. This again contradicts \(M_3\).

Take any two bivalents as terminals. The maximum price is at most 16 by order. By [the three-socket result](extended_terminals.md), Q is a triangle, one of the two seven-site shapes or the fifteen-site shape. The eight-site shapes have a degree-four site.

In fact **none of the odd rows can meet S three times**. In that case the incidence at one bivalent u of Q was omitted and some edge xy of Q uses the same row. In each of the four shapes, for every choice of u and edge xy off u, in \(Q-xy\) there is a path from u to x or y of length \(D-1\), where \(D=2,4,8\) or 16. This finite test is the function `mixed` in [the seed checker](check_four_deletions.py). There are 102 choices in total. Its path lifts through distinct rows avoiding the indicated row, which can now close it to a physical cycle of length \(2D\). This is impossible. Thus S and the rows it meets have a particularly simple form, the once-subdivided graph Q with one extra leaf at each bivalent, retaining only incidences to S. Those three leaves need not remain leaves in the total system.

## Starting at a virtual row

Fix a virtual row of label a. There are at least \(y-16\ge4\) different additive triples among the row labels through a. Indeed, intersect the label set with its translate by a. This gives at least \(2y-32\) labels in pairs, each pair avoiding zero and a. Just one triple can come from a single column, namely the unique column z at this virtual row.

At most **two** triples can come from triangle projections. Each such projection gives a physical six-cycle through the same turn at z. Write x,y' for the two real neighbors of z. These cycles give different length-four returns from x to y' off z. For one fixed first and last column of such a return there is at most one possible intervening row by square exclusion. Two returns with different first and different last columns must have different middle rows, since two distinct first columns cannot join x to the same middle row. Nor can a first column on one be a last column on another, since that would join x to y' just like z. The two returns would therefore close an eight-cycle. There are at most two choices of first and two of last column. With neither two disjoint choices nor repetitions, at most two returns occur. A given return determines its three selected columns and the triple they represent.

It follows that the graph contains a starting configuration on **seven or fifteen columns**, with one of the three outer leaves fixed as virtual.

## Enumerating all label assignments on the starting configuration

For each of the three possible shapes Q make one row per edge and one extra row per bivalent. At every vertex take the three incident row positions as a column. The [seed checker](check_four_deletions.py) eliminates these column vectors to get coordinates for the rows in the local quotient. The actual five-dimensional labeling must be a linear map from this quotient, injective and nonzero **on the individual rows**. Injectivity on the entire local space is not assumed.

Choose the first independent row classes as an ordered basis. Enumerate images of their successive basis vectors. With k independent images so far put their span on the first k axes. An image in the old span can be any nonzero member. For an image outside it use the next unit vector when \(k<5\), by an invertible change of coordinates fixing the old span pointwise. Reject a zero or repeated row image as soon as it is determined. Independently the checker lists the possible kernels by reduced binary bases. They must avoid all the row vectors and all pairwise differences and have codimension at most five. Two linear maps with the same kernel are related by an invertible transformation of the five-dimensional space, by extending an isomorphism of their images. The two lists of kernels agree exactly.

| Shape by port distances | Rows | Local dimension | Maps up to change of basis |
|---|---:|---:|---:|
| 2,2,3 | 12 | 5 | 2 |
| 2,2,2 | 12 | 5 | 1 |
| 3,3,5 | 24 | 9 | 189 |

Try each of the three leaves as the fixed virtual row. This gives 576 starts. The three bivalent positions need no further ordering, since the two remaining leaves have no special roles.

## Extending in the five-dimensional space

[The C++20 search](four_deletions.cpp) represents the 31 possible nonzero labels as bit positions. Keep the old columns, their binary span, the degrees of the rows and their status. At an active row x either freeze it as final, or add a triple through x. Freezing at one or two is allowed only within the respective quota of five. Two virtual rows on one column are impossible. A row hitting degree three is finished automatically. Add at most 26 columns. No new column is allowed to be dependent on the preceding ones. These are necessary conditions of the original labelled system.

An added line through x is determined by its other two labels t and \(x+t\), where addition is bitwise exclusive-or. Both must be available. In the graph on row sites each old column gives a triangle, with every edge tagged by its column. Test each two old feet of the new line for a row path of 1, 3, 7 or 15 old steps giving a new physical 4-, 8-, 16- or 32-cycle. For this test rows cannot repeat. A single column cannot be used on two consecutive steps. On a step from x to t this excludes \(x+t\) at the **next** step only. Two nonconsecutive uses would require four distinct members of one triple, so this also ensures column simplicity. An exhausted target can still be used internally. The additional direct comparison on sampled states walks the bipartite graph itself, marking both rows and columns.

Choose an unfinished row with few options. When adding a column at that pivot, require that future columns incident there have larger minimum of their other two labels. An actual extension can always take the least remaining pair at the pivot. This maintains all ordering restrictions previously made at any of the three sites, even when the pivot changes. Truncated counts are used only to discard a pivot that cannot improve the previous best. If there is no unfinished row, connectedness requires that the whole target has been reached. A qualifying terminal state aborts the run. Thus a genuine target has at least one branch at every stage leading to an abort. Every step adds a column or finishes a row.

The exhaustive run closed all 576 starts after **39,793,148** calls and 175,001,080 mask computations. On sampled states 7,107 rows agreed with the separate bipartite traversal. There is no search timeout or omitted family at the stated cutoff. This proves (1) subject to the stated finite calculations.

## Reproduction

First reproduce the [extended terminal rows](extended_terminals.md#certificates). From this directory with Python assertions enabled and a C++20 compiler run

~~~sh
python -B check_extended_terminals.py
python -B check_four_deletions.py line_seeds.txt > seed_checks.txt
diff -u check_four_deletions.txt seed_checks.txt
g++ -std=c++20 -O3 four_deletions.cpp -o four_deletions
./four_deletions line_seeds.txt > search.txt
diff -u four_deletions.txt search.txt
~~~

[Seed checks](check_four_deletions.txt) · [search output](four_deletions.txt). The seed file is generated from the completed graphs in the terminal receipt. The computation used Python 3.14.7 and Zig 0.14.1 as C++ driver with native optimization. This is a written reduction with exhaustive computations, without Lean verification of the graph searches.
