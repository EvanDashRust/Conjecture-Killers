# High degrees on opposite sides of a tight bipartite cut

This is an elementary finite comparison for Erdős–Gyárfás. A dyadic means \(2^k\) with \(k\ge 2\). Paths and cycles are simple and lengths count edges. The [one-defect minimum](terminal_comparison.md) \(N\) is the least order of a nonempty dyadic-free simple graph with minimum degree at least two and at most one bivalent vertex, or infinity. A vertex is high if it has degree at least four.

## Statement

Let \(X\) be a nonempty simple bipartite dyadic-free graph with parts \(A,B\) of common size \(n<N\). Suppose exactly two vertices in each part are bivalent, every other vertex has degree at least three, and high vertices are independent. Write \(t,u\) for the numbers of high vertices in \(A,B\) respectively.

**If \(1\le t\le2\), every high vertex in \(B\) has degree four.** The conclusion also holds with the colors exchanged.

Both parts have the same total excess \(\sum(\deg-3)_+\) by degree sums. Thus if \(1\le t\le u\le2\), then \(t=u\) and all high vertices have degree four. If \(t\le2\) and \(A\) contains a degree above four, then \(u>t\), every high vertex in \(B\) has degree four and the excess of \(A\) is \(u\).

In particular this applies to a bipartite exterior of the genuine defect with nonadjacent neighbors in [the terminal comparison](terminal_comparison.md). There \(t,u>0\) by the earlier subcubic exclusion. One high vertex on each side automatically gives the degree-four case of [the earlier extraction](bipartite_exterior.md). The mixed case of two high vertices of degree four opposite one of degree five is impossible.

## Projection and equality

Call \(A\) the columns and \(B\) the rows. For any selection of incidences using zero or two at each row, project the two selected column neighbors of each used row to an edge. Parallel edges would lift to a four-cycle, and every simple cycle lifts to one of twice its length using the distinct physical rows. A nonempty selection with at most one used column below degree three is impossible. If this column has degree one, prune it. Its neighbor still has degree at least two and all others at least three. In all cases a nonempty graph contradicts the order comparison.

Keep an arbitrary triple of edges at every high row. There are \(3n-2\) retained edges. For any column \(h\) put a binary variable on each retained edge, require even parity at each row and impose
\[
       q(x)=\sum_i x_i+\sum_{i<j}x_ix_j=0
\]
on the variables at each column other than \(h\). This excludes weights one and two. By the projection only zero solves the system. The product of one plus the respective left sides sums to one over all assignments in \(\mathbb F_2\). It has degree at most \(n+2(n-1)=3n-2\). A monomial missing any variable sums to zero. Thus the product must attain full degree, so every column other than \(h\) has at least two retained neighbors. This holds for every \(h\) and every trim. No high row meets a bivalent column or shares a neighbor with another high row, since the offending incidences could be omitted independently. The same facts hold with colors interchanged. By independence all neighbors of high vertices are cubic.

## Delete one high row

Suppose a high row \(z\in B\) has \(r\ge5\) neighbors \(I_1,\ldots,I_r\). Keep any three incidences at every other high row. Delete \(z\), leaving each \(I_i\) with two neighbors. Write \(h_1,\ldots,h_t\) for the high columns, with degrees \(d_1,\ldots,d_t\). All their incidences survive. Put
\[
     E=\sum_{a=1}^t(d_a-3)=\sum_{\text{high }w\in B}(\deg_X(w)-3).
\]
Take the binary coordinate space on the remaining \(n-1\) rows and quotient by the incidence vectors of the columns still cubic. Denote this quotient by \(W\) and the image of a row's unit vector by \(y_b\). The number of cubic columns is
\[
             n-t-2-r-(E-(r-3))=n-t-E-5.
\]
Their incidence vectors are independent. A dependence selects cubic columns hitting each remaining row evenly, so zero or twice by its degree cap, giving an impossible projection. Hence
\[
              \dim W=t+E+4=\sum_{a=1}^t d_a-2t+4.
\]
Let \(s_i\) be the sum of the two row labels at \(I_i\). Define
\[
    U=\bigoplus_{a=1}^t U_a,\qquad U_a=\mathbb F_2^{d_a},
    \qquad \phi:U\longrightarrow W
\]
by sending each coordinate of \(U_a\) to the row label of the corresponding incidence at \(h_a\). Call a block of an element of \(U\) bad if its weight is one or two.

1. If \(\phi(x)=0\) with \(x\ne0\), or \(\phi(x)=s_i+s_j\) with \(i\ne j\), then \(x\) has at least two bad blocks. In particular all \(s_i\) are distinct.
2. If \(\phi(x)\) is any of
\[
           s_i,\quad s_i+s_j+s_k,\quad y_b,\quad y_b+s_i+s_j
\]
with distinct displayed indices, then \(x\) has at least one bad block.

For test 1 select the high-column incidences indicated by \(x\) and the remaining incidences at the two indicated \(I\)'s if present. The quotient equation permits a selection of cubic columns to make every remaining row even. Pair the two indicated \(I\)'s via \(z\) when present, restoring their degrees. At most one bad block would give the forbidden projection with its high column as the only possible low vertex.

For the first two expressions of test 2 do the same, leaving one indicated \(I\) bivalent. For the last two expressions leave row \(b\) odd and discard one selected incidence there. Its degree is at most three, so this leaves each remaining row at zero or two. Pair the indicated two \(I\)'s via \(z\) when present. With no bad blocks the only possible deficiency is the loss at \(b\). In the case \(y_b\) alone, the odd incidence ensures that some column was used, and with no bad blocks every used column had at least three incidences before the loss. In each case the projection is nonempty.

## Rank and the one-high case

Represent \(U_a\) by the even subsets of a set of \(d_a+1\) symbols, adjoining a dummy symbol exactly when the coordinate weight is odd. Addition is symmetric difference. Bad blocks correspond to two-element subsets, called edges. Two distinct edges sum to an edge exactly when they intersect. A family of pairwise intersecting distinct edges lies in a star or is a triangle. Indeed two incident edges force any edge missing their common symbol to be the third edge of that triangle, after which no further distinct edge is possible. A subspace with every nonzero vector an edge therefore has dimension at most two. Two independent elements already force the three edges of a triangle.

For any distinct \(i,j,k\) the map
\[
  (x,\epsilon,\eta)\longmapsto
       \phi(x)+\epsilon(s_i+s_j)+\eta(s_i+s_k)
       \quad\text{from }U\oplus\mathbb F_2^2\text{ to }W
\]
has kernel of dimension at least \(2t-2\). Its projection to \(U\) is injective on this kernel because the \(s_i\) are distinct. Every nonzero projected vector has at least two bad blocks by test 1.

For \(t=1\) the kernel is zero. For \(t=2\) it projects injectively to either block with every nonzero image an edge, so its dimension is at most two. In either case the displayed map is onto for **every** triple.

In \(W/\phi(U)\) the two indicated differences thus span the quotient for every triple. If its dimension were one, some three of the at least five indices would have the same binary image. If it were two, some pair would have the same image among four possibilities. Both cases contradict spanning for a triple. Thus \(\phi\) is onto. For \(t=1\) this is impossible since \(\dim W=\dim U+2\), proving the first case. For \(t=2\) the map is an isomorphism.

## Two high columns

Identify \(W=U_1\oplus U_2\) via \(\phi\). By test 1, in either block the \(r-1\) differences \(s_i+s_1\), \(i\ne1\), are distinct pairwise intersecting edges. Since \(r\ge5\) they form a star. Label the common symbol by \(1\) and the others by their indices \(i\). In each block this identifies a distinguished copy of \(R=\{1,\ldots,r\}\), with any remaining symbols outside it. Thus
\[
                s_i+s_j=(\{i,j\},\{i,j\})
                \qquad(i\ne j).                             \tag{1}
\]

For each \(y_b\) and each \(s_i\), test 2 says that the label itself and its sum with any vector in (1) have at least one edge block. For \(s_i\) this uses a singleton if one of the indices in (1) is \(i\), and a triple otherwise.

Up to swapping the blocks, all pairs \((X,Y)\) with this property have the forms
\[
 \begin{array}{ll}
    (e,\varnothing) & \text{for an edge }e,\\
    (\{u,i\},\,R\setminus\{i\}) & \text{for }r=5,\ i\in R,\ u\notin R .
 \end{array}                                                  \tag{2}
\]
Call the first type pure and the second exceptional. For the proof assume \(X\) is an edge. For any pair \(p\) from \(R\setminus X\), the set \(X\triangle p\) has size four, so \(Y\triangle p\) is an edge. There are at least three symbols in \(R\setminus X\). A fixed two-element \(Y\) cannot meet each of their pairs in exactly one point. Thus \(Y\) is empty or has size four and contains \(R\setminus X\). In the latter case \(X\subseteq R\) would force \(Y\) also to contain \(X\), by using \(p=X\). That would require at least five symbols. Hence \(X\) has exactly one symbol in \(R\), \(r=5\), and the second form of (2) follows.

In a triple of labels from (2) summing to zero, exceptional labels occur in pairs of the same block order and index \(i\). Two pure labels cannot sum to an exceptional one, because a sum supported in both blocks then has two edges. Two exceptional labels in the same order but with different indices have an edge on the second block and on the first either an edge between the two indices or a four-set containing two outside symbols. Neither result belongs to (2). With the same index the second block cancels and the sum can only be pure or zero. Two exceptional labels in opposite orders have both block sizes at least four, again impossible in (2).

Fix a block order and index \(i\) of the exceptional type. Put a bit on each physical row other than \(z\) according as its label is of this type or not. Every remaining cubic column has three labels summing to zero, so the dot product with its incidence vector is zero. The bits consequently define a linear functional on \(W\). Each high-column incidence maps to a pure label by definition of \(\phi\), so this functional vanishes on a spanning set. It is zero. This excludes all exceptional physical rows.

Each \(s_i\) is the sum of two physical row labels and thus cannot be exceptional either. All \(s_i\) are pure. Two must be supported in the same block, contradicting (1). This proves the second case.

## Status

The degree bound is independent of any computed graph classification. It leaves the profiles with one or two degree-four vertices per side, among others. The argument uses the tight bipartite subgraph assumption, which has not been deduced for an arbitrary least graph.
