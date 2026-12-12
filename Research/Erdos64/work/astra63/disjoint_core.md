# Disjoint separators after pruning the terminal arms

Work in the 2-connected, disjoint-mark core \(K\) of the
[least narrow graph](core_detour.md). Terminal arms may be of
different lengths and are never replaced by unit edges in a
length calculation. Assume there is a maximal chain of interior
two-site separators between \(L,R\) such that, including the
two mark sets as boundaries, consecutive sets are disjoint.
A separator can use marks and is interior if different from
both whole sides.

**Theorem.** Write \(k\) for the number of intervals and \(h\)
for the number of mark sets having more than two sites. Then
\[
               2\le k\le 4+h .
\]
Every interval bounded by two pairs has a **3-connected** cap, even when \(H+st\) has other
two-site cuts. There is an additional budget for weighted arms
and variations in the intervals below. In particular for two
marks at each end, there are at most four intervals, despite
the arbitrary multiplicities and lengths of the terminal arms.

## A strict spread threshold

We strengthen [nested spread](nested_spread.md) to **nine**
under precisely its hypotheses. Its induction preserves any
gap in the base case. For that case, let \(b,d\) be the
maximum and minimum lengths with the end edge absent. The
[cap theorem](cap_detour.md) gives \(b\ge2d+1\), and the
[short bound](short_paths.md) gives \(b\ge11\). If
\(b-d\le8\), necessarily \(11\le b\le15\) and \(d\ge b-8\).

The five rows in [the additional replay](spread_replay.txt)
are exactly those possibilities. Run `bash spread_replay.sh`
with GNU C++20. The script uses the original
[tripod code](short_independent.cpp) up to its driver and
checks the optimized length tests against direct physical
insertion on **every** queried pair. There are no changes
to the [coverage proof](short_paths.md), which is for general
lower and upper length parameters. The row for maximum 15
has the largest intermediate order, 36, below the storage
guard of 64. Every row closed. No graph order bound was
assumed. This particular gap is useful because it exceeds
the total budget eight below.

## The intervals

For ordering only, put back single edges from a new \(s\)
to \(L\) and from a new \(t\) to \(R\). This auxiliary
graph is 2-connected by 2-connectivity of \(K\) and the
side sizes. Use the [open-side ordering](overlap_inner.md#the-separating-pairs-in-a-2-connected-graph)
in it. The boundary of an end of size two is its extreme
pair. Between successive pairs take the interval of that
proof, deleting edges within pairs. Extra components meeting
just a separating pair are not used. Nonconsecutive intervals
are disjoint by the interval property. Separating two interfaces
in size at most two except by a whole interface would strictly
refine the chain.

Here are details for an end of size at least three. At the nearest
interior pair \(X=\{x,w\}\), take the components of
\(K-X\) meeting \(L\), with \(X\), discarding \(xw\).
Call this graph \(E\). The disjointness assumption puts all
of \(L\) in it. Each component sees both exits by
2-connectivity, so \(E\) is connected. The only separators
of size at most two between \(L,X\) are whole sides. A
different one would separate the terminals earlier since
each surviving exit reaches the opposite terminal on the far
side, and the new open side would be strictly smaller.
Every component of \(E\) after one deletion meets a surviving
exit, by 2-connectivity of \(K\). If a component misses
all marks of \(L\), it cannot contain both exits, and the
deletion together with the other exit separates \(L,X\).
This cannot occur for a deletion of an exit either, since
the other exit then reaches all remaining components.
Hence [fixed selection](fixed_chart.md) gives a pair of
marks at this end with the four-port separator condition.
Use the reflected construction at the other end. Keep all sites of a larger side, allowing unselected marks internally.

For an interval bounded by pairs, the cap adds an edge on
each pair. It is 2-connected. After at most one deletion,
each component sees a surviving interface by 2-connectivity
of the auxiliary graph, the two interfaces are cliques, and
they cannot be separated. Deleting one entire pair leaves
a connected cap. Indeed each interior site reaches the other
pair in the appropriate open component, stopping at first
contact with that pair. All interior degrees in the physical
interval are at least three. Each port has at least two
physical neighbors since it can be doubled in a chart.

## The two comparisons

For each interval take the four selected ports. Use the
[usual quantities](cell_two.md). A proper route has no other
selected port internally. Let \(A_i\) be the smaller matching
sum of proper minimum lengths, \(B_i\) the larger matching
sum of proper maximum lengths, and \(G_i\) the larger
matching sum of unrestricted maximum lengths. All four proper
types occur by deleting the unused ports. By the
[complementary charts](chart_ports.md), \(G_i\ge3A_i\),
and clearly \(B_i\ge A_i\). Put \(e_i=G_i+B_i-4A_i\ge0\).

Let \(T\) be the sum of the four selected arm minima,
and \(\Sigma\) the sum of their four surpluses. With \(d,B\)
now denoting the terminal distance and maximum in \(H\), put
\[
                \theta=T+\sum_i A_i-2d .
\]
Then \(\theta\ge0\) by following minimum matchings across the
actual interfaces and using the four shortest arm paths in two
separate comparisons. For the long comparisons allow
unrestricted routes on the odd intervals, then on the even
intervals. A proper neighbor meets the unrestricted route
only at the required site of the interface. No other contacts
are possible, and each terminal arm has its own interior.
Thus each concatenation is a simple path. We only sum
lengths of two paths at a time and do not require those
paths to be disjoint. The four longest arm choices total
\(2T-4+\Sigma\) per comparison. Adding gives
\[
   8d\ge4B\ge4T-8+2\Sigma+\sum_i(G_i+B_i),
   \qquad
   \boxed{\quad 4\theta+2\Sigma+\sum_i e_i\le8.\quad}
\]

## The cap of every interval bounded by pairs is 3-connected

Otherwise let \(\{v,y\}\) be a two-site cut
of the local cap. The cut cannot be an entire interface as
checked above. The surviving interfaces are together by
the separator condition and the cap edges. Hence some
nonempty component \(W\) misses all ports. It sees both
contacts by 2-connectivity. Its vertices have degree at
least three, retained upon passing to \(W\) with the two
contacts and the edges incident with \(W\). This smaller
graph has 2-connected completion by the contact edge,
by the one-deletion test in the cap. It contains no cap
edge of the original interval.

Every physical edge incident with \(W\) lies on a proper
crossing. To see this, contract each of the two added
interface edges to a site, retaining physical edges with
their original endpoints recorded. Deleting either new site
leaves a connected graph by the whole-interface deletion
check above. Any single internal deletion also leaves the
contraction connected. There are at least three sites since
\(W\) is nonempty. After simplifying parallel edges, this
is a 2-connected graph. Any edge incident with \(W\)
is on a path between the two new sites, by adding the edge
between those sites and taking a cycle through the two edges.
Lift the path by choosing the desired representative of the
specified edge and any physical representatives elsewhere.
The two contracted sites occur only as the ends, so the
lift is a proper simple crossing.

The crossing traverses \(W\) exactly once, between \(v,y\).
Replace this segment by either of the two physical paths
in the spread estimate, obtaining proper paths of the same
cross type differing by at least nine.

The matching containing that type has maximum sum at least
\(A_i+9\). Thus \(e_i\ge9\), impossible. This proves
3-connectivity. The [two-unit estimate](cell_two.md) applies to
each such interval directly.
There are \(k-h\) such intervals. In particular
\[
                   k-h+2\theta+\Sigma\le4 .
\]
The core theorem gives at least one interior pair in this case.
This proves the stated bound. The argument does not limit the
number of overlaps in a general chain.

## The arms at a two-mark end

There is a further consequence. **At either end having
exactly two marks, both arm surpluses vanish.**
In particular every expanded arm at such an end has two
compulsory end edges, by the trimming comparison.

Use the [transport notation](full_transport.md) with
\(O=\min(\max U+\min F,U_1+U_2-1)-2Z\) at the inner
pair of the end interval. For an end with more than two
marks, \(O\ge0\) by the [weighted end estimate](weighted_first.md).
For two marks, write \(T_0\) for their summed arm minima,
\(\Sigma_0\) for their summed surpluses. Retain only the end
interval defined above, so any extra resources across the
mark pair can be omitted. Its four-port cap is 3-connected.

Apply the [prescribed input estimate](input_plus_two.md)
with the roles of the two sides reversed. Prescribe the
exit \(x\) minimizing \(F\). We get a path from one entry
to \(x\) avoiding the other exit and an unrestricted crossing
from the other entry to some exit. Their lengths sum to at
least \(2A+2\), with the local notation above. After adding
the two maximum arms we obtain
\[
       \min F+\max U\ge 2(T_0+A)+\Sigma_0\ge2Z+\Sigma_0 .
\]
The two longest unrestricted matched crossings likewise give
\(U_1+U_2\ge2T_0-2+\Sigma_0+G\ge2Z+2+\Sigma_0\)
by the [four-unit bound](overlap_ports.md#extra-gain-when-a-disjoint-cell-can-use-unrestricted-paths).
Hence \(O\ge\Sigma_0\). All intervening intervals are
bounded by pairs, so the disjoint transport and joining
inequalities give \(0\ge2(B-2d)\ge O_L+O_R\).
This proves the assertion. At **each** end \(O=0\) is
necessary. The arithmetic equality example of the weighted
end estimate explains why that condition alone does not
settle the case.
