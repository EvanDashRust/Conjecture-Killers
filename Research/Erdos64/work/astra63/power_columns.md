# A quadratic price for power-length connections

All paths and cycles below are simple and lengths count actual
edges. Write power for a power of two including 1 and 2, and
dyadic for a power at least 4.

The equal-sign injection and the separated two-image count
at shift four times a cost bound come from the archived
[dyadic arm packing](../shore_push/DyadicArmPacking.md).
That argument already gives a quadratic cost for full
paths. Below we count at the touching threshold, sum
over scales and apply a one-sided bound to paired trees.

## Counting with both ends of a distance interval

Let \(I\subseteq\{0,\ldots,n-1\}\), \(n\ge1\).
For each \(i\in I\) take a nonempty finite set \(A_i\)
of powers. Suppose for every \(i<j\) in \(I\) and
\(a\in A_i,b\in A_j\), the integer
\[
                       j-i+a+b
\]
is not a power. Count values with their column multiplicity.
For every power \(K\), writing \(p_{<K},p_K\) for the
counts below and at \(K\),
\[
                    2p_{<K}+p_K\le n+2K-2.                 \tag{1}
\]

Indeed all the integers \(i+a\) are distinct. A collision
with \(i<j\) gives \(j-i+a+b=2a\). Likewise all the
\(i-a\) are distinct. For all entries \(a\le K\), put
both
\[
                         i+a,\quad i-a+2K
\]
in the integer interval \([1,n+2K-2]\). If the first
for \(j,b\) equals the second for \(i,a\), then
\(j-i=2K-a-b\ge0\), and strict inequality gives the
forbidden power \(2K\). The only duplication is the
entry \(a=K\) counted twice with itself, proving (1).

Consequently if **every** column is present and we take
any one cost \(c_i\) per column, then
\[
                 \sum_i c_i\ \ge\ n^2/9 .                   \tag{2}
\]
Indeed \(2p_{>K}+p_K\ge n-2K+2\). Multiply by \(K\)
and sum over powers up to the largest \(Q\le n/2\),
assuming \(n\ge2\). Each entry contributes at most
\(2(c_i-1)+c_i\). Thus
\[
 3\sum_i c_i\ \ge\
 2n+(n+2)(2Q-1)-2(4Q^2-1)/3
 >2nQ-8Q^2/3\ \ge\ n^2/3.
\]
For the last inequality use concavity on \(n/4\le Q\le n/2\).
The one-column case is immediate. In particular bounded
mean cost is impossible along growing full arrays.

There is also a useful height bound. If every column
is present and \(c_i\le i+B\), all \(i-c_i\) are
distinct integers at least \(-B\). Their sum is at
least \(\binom n2-nB\), so
\[
                          n\le9B.                           \tag{3}
\]
Neither a bound on the individual costs independent of
\(i\) nor a pre-existing mean bound is needed here.

## Two realizations

* In a graph with two disjoint unit rails on \(n\) vertices
  each, suppose column \(i\) offers private crossings of
  lengths \(2a,\ a\in A_i\). Crossings have endpoints at
  the two sites of their own column, with interiors off
  both rails and disjoint between distinct columns.
  The two crossings at \(i<j\) and the rail segments
  make a cycle of length \(2(j-i+a+b)\). Thus in a
  dyadic-free graph (1) holds. With all columns present
  even choosing the shortest power crossing at each one
  gives at least \(2n^2/9-n\) interior vertices in total.
* On one unit path with \(n\) vertices suppose sites \(i\)
  have private arms of lengths \(a\in A_i\) to a common
  apex outside the path. Require the same disjointness
  apart from the common apex and arms at the same site.
  The length is now \(j-i+a+b\), at least three, so again
  (1) holds. In particular on any path in a marked
  [unique block](unique_block.md), at most \(n/2+2K-1\)
  sites have private power arms of cost at most \(K\)
  in their own groups. Apply (1) with \(2K\).
  The same bound counts the distinct power options there.

The power assumption matters. Merely seeing many vertices
of degree two on a path does not supply private arms.
Likewise a vertex in two different proposed crossing interiors
could make the alleged cycle a closed walk.

## Two copies of an arbitrary branching tree

Take two disjoint copies of a finite rooted tree, in
which every internal vertex has at least two children.
Keep the edges as **unit edges**. At every pair of
corresponding leaves place a finite connected graph
between those leaves, otherwise disjoint from the
trees and from the other inserted graphs. Assume
degree at least two at its two terminals within each
inserted graph, and degree at least three elsewhere.
Write \(B\) for the maximum terminal path length in
any inserted graph.

**Claim.** In a dyadic-free graph the height \(h\)
of such a configuration, in edges, satisfies
\[
                          h\le 9(1+B/2)
\]
provided its total order is at most the
[one-defect minimum](vertex_rank.md) \(N\).
The same holds without an order bound if the particular
local comparisons below are available. This treats
unequal branch depths, arbitrary arity and different
insertions at the leaves.

Choose a deepest leaf and follow its ancestral path in
both copies. Use all \(h\) pairs of ancestors as columns,
indexing the parent pair at zero. At each
ancestor take a child off this path. The two copies of
its descendant subtree together with their inserted
graphs form a connected piece \(X\) with degree at least
two at the two child roots and degree at least three
elsewhere. Join those two roots to one new vertex of
degree two. This has order at most \(N-1\) when \(N\)
is finite, since both ancestor sites are outside \(X\).
Alternatively this is exactly a family 3 comparison
using the two exterior incidences to the ancestors.
It must have a dyadic cycle, necessarily using the
new vertex. Reopen it at that vertex, replacing the
new edges by the actual edges to the two ancestors.
We get a private crossing of length \(2c_i\) for a power
\(c_i\). Distinct columns use disjoint off-path branches.

A simple passage between corresponding roots of the
two copies of any subtree uses exactly one leaf graph.
Indeed it must use a single child branch since changing
branches uses one of the two roots again, and the same
argument applies recursively. Our crossings thus have
length at most \(2(i+1)+B\) by maximal depth. Apply
(3).

More precisely, choose a leaf maximizing twice its depth
plus its own longest terminal length \(b\). Following
that particular leaf, the crossing bound is
\(2(i+1)+b\), by comparison with the maximizing score.
Its depth is at most \(9(1+b/2)\). With bounded
insertions, this precludes unbounded height even in the
unbalanced case. The [aligned canopy control](../shore_push/AlignedCanopyContactControl.md)
has long subdivisions and lacks the internal degree
hypothesis needed for the comparisons. Nothing here
forces a general finite graph to have two aligned trees.
