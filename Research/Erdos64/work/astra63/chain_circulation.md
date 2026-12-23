# A cycle-space bound for adjustable two-contact pieces

All graphs are finite. An integer interval is inclusive. A dyadic
is \(2^k,\ k\ge2\), and the graph excludes **simple physical
cycles** at every dyadic length. No order test, restriction on
degree, or asymptotic comparison is needed in this note.

## The finite estimate

Let G be a simple dyadic-free graph. Mark a set P of vertices.
Suppose we have q pieces, each with two distinct terminals in P,
with all interiors disjoint, and no terminal in any interior.
Each piece consists of its interior, the two terminals and
designated edges between these vertices. Require all edges at
an interior site to belong to that piece. Designated edge sets
are disjoint. The pieces may share terminals. In each piece i
all lengths in some interval
\[
                     [a_i,b_i]_{\mathbb Z},\qquad a_i\ge4
\]
occur on simple paths between its terminals using only its
designated edges. For each i assume an
exterior terminal path exists avoiding that piece's edges
and interior. Write p for the total number of sites of P
outside the union of the interiors. Let
\(f_G(j;P)\) be the greatest number of vertices covered by
at most j disjoint paths in \(G-P\), allowing isolated vertices
as paths. Then
\[
            \sum_{i=1}^q(b_i-2a_i)
                      \ \le\  2 f_G(7q+p;P)+4q+2p.           \tag{1}
\]

Delete every interior and all designated edges, replacing each
piece by a single distinguished edge joining its two terminals.
Use the resulting multigraph R with possible parallel edges.
Its other edges are ordinary. Each distinguished edge is in
a cycle of R, since one can compress every passage of its
exterior terminal path through a different piece. Indeed such
a passage must enter and leave at different terminals. It
does not visit a terminal twice.

If a cycle of R uses any distinguished edges, it lifts to a
simple cycle for every independent choice of paths through
the corresponding pieces. This includes a cycle of two
parallel edges, since a distinguished edge lifts to at least
four edges. Intersections among the paths occur only at the
required successive ends. If c ordinary edges occur and I
indexes the distinguished edges of the cycle, the full interval
\[
                     [c+\sum_I a_i,\ c+\sum_I b_i]
\]
is available. Its upper endpoint must be less than twice the
lower endpoint. Consequently
\[
                        \sum_I (b_i-2a_i) < c.                \tag{2}
\]
For a cycle using no distinguished edges we only need \(0\le c\).

Choose a uniformly random even edge set of R, including the
empty option. An edge on a cycle has inclusion probability
one half by toggling that cycle. Keep the chosen distinguished
edges. Replace the ordinary part by a forest with the same
odd vertices, by deleting cycles until acyclic. The number of
odd vertices is at most \(2q\), since it equals the number of
odd sites of the chosen distinguished edges. A finite even
edge set decomposes into edge-disjoint simple cycles (including
digons in R). Applying (2) on these cycles separately shows
that the sum of the selected \(b_i-2a_i\) is at most the number
of edges of the forest. The entire even set need never be a
single cycle.

Omit isolated vertices of the forest. It has at most \(2q\)
leaves. Thus it has at most \(2q\) vertices of degree at least
three and their degree sum is at most \(6q\), by summing
degree minus two. Removing those vertices leaves at most
\(7q\) paths, since there were at most q components.
At most p further vertices of P remain, as all interiors
are absent. Remove them too, giving at most \(7q+p\) disjoint
paths off P. The forest edge count is bounded by its vertex
count, hence by \(f_G(7q+p;P)+2q+p\). Taking expectations
proves (1).

This estimate can also be used without the p term on the
path count if P outside the interiors is already known to
consist of designated endpoints of bounded total number.
The useful feature is that \(f_G\) measures paths **outside**
the original packing. An upper bound on the total number of
ordinary vertices would be weaker.
