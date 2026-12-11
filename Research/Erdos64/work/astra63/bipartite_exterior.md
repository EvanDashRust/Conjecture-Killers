# A four-pole from a bipartite exterior with two high vertices

**Scope, 2026-12-11.** Use the minimum one-defect graph \(H\) and the
bipartite exterior \(X\) of [the terminal comparison](terminal_comparison.md).
Here the exceptional vertex \(q\) has two nonadjacent neighbors \(s,t\).
The red sockets \(a,c\) attach to \(s,t\) respectively, as do the blue
sockets \(b,d\). Assume **total degree excess one on each side** of \(X\).
Thus \(X\) has \(n\) vertices of each color, four bivalent sockets, a red
vertex \(h\) and blue vertex \(z\) of degree four, and all others cubic.
The two high vertices are nonadjacent and their neighbors are cubic.

The written argument below extracts a smaller graph with four bivalent
sockets and all other degrees three whenever one of the two errors has
weight zero or three. A finite calculation on binary labels shows this
always happens in the stated case. These are necessary conditions only.
The resulting four-pole has not been excluded.

## Four choices of an omitted incidence

Work over \(\mathbb F_2\) with blue rows and red columns. Denote the
neighbors of \(h\) by \(P_0,\ldots,P_3\) and of \(z\) by \(I_0,\ldots,I_3\).
Let \(O\) be the \(n-3\) ordinary cubic columns, including the \(I_i\).
For trim \(i\) omit the edge \(zI_i\).

The matrix \(B\) of incidences between rows outside \(P\) and columns
in \(O\) is independent of the trim **when taken before omission**.
Deleting any column \(I_i\) gives an invertible square minor. Indeed
use the equality count from the terminal comparison with free column
\(h\). Every row claims one edge and every column except \(h\) claims
two, with all edges claimed exactly once. The four \(P\)-rows must
claim their edges to \(h\). None of the remaining rows can claim at
\(a,c,I_i\), which have trimmed degree two. Each remaining ordinary
column must receive one row claim. The odd count is the determinant
of the indicated minor modulo two.

In particular \(\ker B\) has one generator \(v\), with coordinate one
at all four \(I_i\). Define \(L\) as the four-bit vector of parities
at \(P\) in the full selection \(v\). This definition does not depend
on the trim. Write \(K\) for the reversed-color version.

## Direct extraction at weight zero or three

Suppose \(L=0\) or \(|L|=3\), with bars denoting Hamming weight.
Keep the ordinary columns selected by \(v\). At weight three also
select \(h\), using exactly its three incidences indicated by \(L\).
Each selected column now supplies three edges. Every row has an even
number of selected incidences. Only \(z\) sees four, precisely
\(I_0,\ldots,I_3\), since \(h\) and \(z\) are nonadjacent. On the selected columns form \(Q\)
by joining the two selected neighbors of each twice-hit row. No row
is reused and no parallel pair occurs, since it would lift to a square.
Every cycle of \(Q\) doubles to a simple cycle of \(H\). Thus \(Q\)
is dyadic-free, with just the four \(I_i\) bivalent and all other
vertices cubic. For **any** simple path of length \(\ell\) in \(Q\)
between two of these sockets, doubling it and using \(z\) gives a
simple cycle of length \(2(\ell+1)\) in \(H\). Consequently the
sockets are pairwise nonadjacent and no socket path has length
\(D-1\) for a dyadic \(D\ge4\).

Three further comparisons use the fact that \(|Q|\le n-2<|H|\).
In fact \(3|Q|\le2n+2\), by counting selected incidences at the rows.

1. For any pair of sockets and any third, join that third socket to
   both members of the pair. At most the fourth is defective. A forced
   dyadic must use both new edges by the preceding exclusion. Thus
   every pair admits a path of length \(D-2\) avoiding either remaining
   socket individually. This also shows \(Q\) is connected, since a
   component without sockets is already excluded by minimality.
2. Add any perfect matching on the sockets. Again a forced dyadic
   uses both additions. Removing them gives two vertex-disjoint paths
   with total length \(D-2\) and a pairing different from the one added.
   Thus at least two distinct pairing types occur. In particular no
   bridge in \(Q\) can separate the sockets two against two, since both
   cross pairings would then require using that bridge twice.
3. For a pair without a common neighbor, identify its members and
   join the merged vertex to a third socket. This is simple and only
   the fourth socket is bivalent. A forced dyadic cannot use the new
   edge, as its complementary path would lift to a socket path of
   length \(D-1\). It must switch between the two sides of the merger,
   giving a path of dyadic length between the original pair.

These comparisons do not assert that different witnesses use the
same dyadic.

## Binary labels and single-trim exclusions

For trim \(i\), normalize the row labels \(y_w\in\mathbb F_2^4\) by
\(y_{P_j}=e_j\), and require their sum at every column of
\(O\setminus\{I_i\}\) to vanish. The invertible minor gives a unique
assignment. The map sending a syndrome (a vector on rows) to its sum
of row labels is onto and its kernel is exactly the span of those
\(n-4\) columns, by independence. The label sum on the **untrimmed**
\(I_i\) is \(L\), by summing the columns selected by \(v\). Hence the
trimmed sum there is \(T=L+y_z\). Write \(A,C\) for the sums at \(a,c\).
Changing the trim can change any row label or either sum \(A,C\) only
by \(L\). Indeed modulo its span the label sums vanish at all of \(O\),
and the same normalization and minor give uniqueness.

Call a four-bit vector an edge if it has weight one or two. These are
the ten edges of \(K_5\), with the fifth coordinate suppressed from
the even-weight five-bit incidence vector. Every \(y_w\), and each of
\(A,C,A+C,T\), is an edge. Here is the routing argument.

* If \(y_w\) is zero or has weight at least three, use the indicated
  incidences of \(h\) to \(P\) and a selection of the \(n-4\) cubic
  columns to achieve syndrome one at \(w\) and zero elsewhere. This is
  possible by the kernel description. Drop one selected incidence at
  \(w\). Every other positive row count is two, and the remaining
  count there is zero or two. Pair through these private rows. The
  nonempty graph has at most one degree-two vertex, all other degrees
  at least three, and is smaller than \(H\), impossible. A singleton
  selected column cannot be the only column, since it had at least
  three selected incidences before the drop.
* For \(A,C,T\), select the respective trimmed bivalent column. For
  \(A+C\) select both \(a,c\). If the specified sum is zero or has
  weight at least three, use the corresponding incidences of \(h\)
  and some cubic columns to make the syndrome zero. A single low column
  leaves just one defect. For both sockets add \(q\) as a branch
  and the two links represented by \(a,s,q\) and \(c,t,q\), making
  only \(q\) defective. Again every edge has its own middle and every
  cycle doubles, a contradiction.

The tuple for trim \(i\) is \((A,C,y_b,y_d,y_z,L)\).
For a vector \(p\) of weight one, two or three, select the blue rows
with \(p\cdot y_w=1\) as branches. At ordinary columns other than
\(I_i\) the counts are zero or two. At \(h\) the count is \(|p|\),
so discard one incidence when odd. The number of additional losses
at the three low columns is
\[
 u=(p\cdot A)+(p\cdot C)+(p\cdot T)(1-p\cdot y_z)
\]
in ordinary integers with binary dot products. Indeed an odd trimmed
count at \(I_i\) becomes two by restoring \(zI_i\) if \(z\) was selected.
No loss is needed at \(z\) for an unused incidence because its trimmed
degree is three. Reject the tuple if
\[
 u+(p\cdot y_b)+(p\cdot y_d)+(|p|\bmod 2)\le1
 \quad\text{or}\quad |p|=2,\ u=0.
\]
The first case gives a smaller one-defect graph by pairing. For the
second, if both \(b,d\) are selected, use \(q\) with the private links
through \(s,t\) as before. All these comparisons involve a nonempty
selection by the unit labels at \(P\).

## Coupling the two colors

Write the reversed tuple at trim \(k\) as \((B',D',x_a,x_c,x_h,K)\),
where the \(x\)'s are labels on red vertices normalized to \(e_j\)
at \(I_j\). Put \(J=(1,1,1,1)\). Summing \(y_w\otimes x_u\) over all
**original** edges \(wu\) of \(X\), by columns and by rows, gives
\[
 A\otimes x_a+C\otimes x_c+J\otimes x_h+L\otimes e_i
 =
 y_b\otimes B'+y_d\otimes D'+y_z\otimes J+e_k\otimes K .
\]
This holds for all sixteen pairs of trims.

One more test applies when \(L\) is an edge. Let \(p=L\) for weight
two and \(p=L+J\) for weight one. For any edge label \(e\), the bit
\(p\cdot e\) records whether the corresponding edge of \(K_5\) crosses
the cut between the two ends of \(L\) and the other three vertices.
This bit is unchanged by adding \(L\). Only crossing edges can change
between trims, since \(e\) and \(e+L\) must both be edges.
Let \(W\) be the crossing rows. For every label or sum in the first
five tuple entries define its three-bit signature as the indicators
of change at trims \(1,2,3\) relative to trim zero. Write \(f_j\)
for these signatures, indexing entries from zero. Define the same
signature for every blue row.

Each ordinary column outside the \(I_i\) hits zero or two rows in
\(W\), and in the second case their signatures coincide because the
sum is fixed and noncrossing labels cannot change. For \(a,c\), two
crossing rows also have equal signatures since their sum is a
noncrossing edge. A sole crossing row has the signature of the sum.
At each \(I_j\), the vertex \(z\) is crossing since \(T\) and \(y_z\)
differ by \(L\). Exactly one other row there is crossing. Its signature
is \(f_4+\tau_j\), where
\((\tau_0,\tau_1,\tau_2,\tau_3)=(111,001,010,100)\) in binary.
Indeed the full sum at this column is \(L\) precisely in trim \(j\).

For every nonzero signature \(g\), sum the opposite labels \(x_u\)
over incidences of the blue rows in \(W\) with signature \(g\).
No \(P_j\) contributes since their signatures are zero. The possible
contribution of \(z\) is \(J\) on both sides of the count and cancels.
The preceding column rules therefore give, writing
\(u=(A,C,y_b,y_d)\) at trim zero and \(v'=(x_a,x_c,B',D')\),
\[
 \bigoplus_{\substack{0\le j<4\\ f_j=g,\ p\cdot u_j=1}} v'_j
     = \bigoplus_{j:\ f_4+\tau_j=g} e_j .
\]
Use this for every opposite trim, and also with the colors exchanged
when \(K\) is an edge.

## Finite replay

From this directory run

~~~sh
g++ -O3 -std=c++17 four_trims.cpp -o /tmp/erdos64-four-trims
/tmp/erdos64-four-trims
~~~

The [checker](four_trims.cpp) enumerates the six edges
\(A,C,y_b,y_d,y_z,T\) and sets \(L=T+y_z\). It uses the single-trim
tests above. For the first orientation at trim zero it retains one
representative under permutations of the last three coordinates and
independent exchanges of the two socket names within each color.
These preserve all tests when applied consistently to the opposite
orientation and its trim indices. The opposite tuple is unrestricted.
For each coupled initial pair it tries all \(2^5\) possible independent
changes by the error at each further trim (one choice for zero error).
It checks coupling against the opposite initial tuple before forming
complete families, then checks the group sums and the other nine
couplings. It stops on the first extension of each initial pair,
since only existence is counted. There is no cutoff.

The first line counts reduced and unrestricted single tuples, coupled
initial pairs, and initial pairs with an extension. The array counts
the last set by weights of \(L\) (rows) and \(K\) (columns), from zero
through four.

~~~text
5438 124200 49398 11208
3312 0 0 0 2256
0 0 0 0 0
0 0 0 0 0
0 0 0 3360 0
2280 0 0 0 0
~~~

Every nonzero entry in the table has a zero or a three as one of
its indices. Thus the extraction applies after possibly exchanging
colors. This is an exhaustive calculation on necessary label data.
The surviving tuples need not be realizable. No Lean certification
is claimed.

An additional replay omitting **all** label and name symmetry checks
is available by invoking the same executable with argument `all`.
This was run to test the permutation reduction. The full array again
has no nonzero cell with both indices outside \(\{0,3\}\).

~~~text
124200 124200 1119096 248256
72576 0 0 0 48384
0 0 0 0 0
0 0 0 0 0
0 0 0 78912 0
48384 0 0 0 0
~~~
