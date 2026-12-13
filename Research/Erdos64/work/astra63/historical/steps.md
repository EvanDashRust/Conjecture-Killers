# Two path lengths at distance two, with no connectivity cutoff

**Written reduction to the 3-connected case.** Let \(J\) be a finite
simple 2-connected cubic graph.

1. For an edge \(xy\), if \(K=J-xy\) has no square or octagon, there are
   simple \(x\)-to-\(y\) paths in \(K\) whose lengths differ by **two**.
2. For a vertex \(z\), if \(J-z\) has no square or octagon and
   \(J\ne K_4\), at least one fixed pair of its neighbors has simple
   paths in \(J-z\) whose lengths differ by **two**.

Equivalently the corresponding cycles in \(J\) both contain the edge,
or both use the same two prescribed-by-the-conclusion incidences at
\(z\). They need not otherwise be disjoint. The conclusion supplies no
absolute length or parity. The [terminal argument](terminal_comparison.md)
proves the two assertions for 3-connected graphs and gives an
arbitrarily large lower bound on how far a path search may need to go.

## Cutting at two edges

A connected cubic graph without a bridge has no cut vertex, since
some component at a cut vertex would attach by only one edge. A
3-edge-connected cubic graph is 3-connected. Indeed, a separating
pair would leave at least two components requiring three edges each.
Thus exactly two components occur, the pair is nonadjacent, and one
vertex of the pair has two neighbors on one side and one on the
other. Putting it on the first side gives an edge cut of size two.
The cases with all three neighbors on one side would already violate
connectedness. It remains to handle a cut of size two. Each shore
of any such cut is connected, and each has distinct endpoints of
the cut on its side. Otherwise a component attaches by one edge,
or the third edge at a shared endpoint is a bridge.

In the edge case, first suppose some two-edge cut contains \(xy\).
After removing the cut let its other edge be \(uv\), with \(x,u\)
on one side and \(y,v\) on the other. In the first side the only
degree-two vertices are \(x,u\), and adding \(xu\) if necessary
makes it 2-connected. In fact after deleting a vertex of that side
any excursion into the opposite side in \(J\) can be replaced by the
edge or omitted, since the only possible entrances are \(x,u\).
The same holds on the other side. Neither side has order below four
by simplicity and the degree sequence. By
[Chiba, Ota and Yamashita, Theorem 3](https://arxiv.org/html/2008.09783v1#S2.SS1),
applied with \(k=2\) and no extra exceptional vertex, each side
has a pair of paths between its two specified vertices differing by
one or two. If either difference is two, fix a path on the other
side. Otherwise choose both shorter paths or both longer paths.
Joining by \(uv\) gives the claim in \(K\). The two sides are
disjoint, so these concatenations are simple.

In all remaining cases take a smallest shore \(A\) of a two-edge
cut disjoint from the specified edge's **endpoints**, or from the
specified vertex \(z\), respectively. Such a shore exists since the
specified edge itself is in no two-edge cut in the remaining edge
case. Write \(a,b\) for the two endpoints in \(A\). They cannot be
adjacent. Otherwise removing \(a,b\) from \(A\) leaves a nonempty
smaller shore with just two outgoing edges.

Add \(ab\) to \(J[A]\) to form a simple cubic graph \(L\). It is
2-connected by the same replacement of exterior excursions. No
two-edge cut can exist in \(L\). If it misses \(ab\), its shore
avoiding \(a,b\) would be a smaller eligible shore in \(J\).
If it contains \(ab\), each shore has a single original boundary
edge inside \(A\) and a single original edge leaving \(A\).
So again either shore contradicts the choice of \(A\). Thus \(L\)
is 3-connected. Its edge-deleted graph \(L-ab=J[A]\) avoids both
forbidden cycles. The first 3-connected assertion gives two
\(a\)-to-\(b\) paths differing by two.

Finally in \(J\) choose a simple cycle through the specified edge
and one of the cut edges, or through an edge at \(z\) and a cut
edge distinct from that edge. The latter choice can use an edge
at \(z\) off the cut, since there is at most one cut edge there.
Such cycles exist since any two distinct edges in a 2-connected
graph belong to a common cycle (subdivide both and apply Menger).
The cycle uses both cut edges, so replace its single segment in
\(A\) by either of the two paths just obtained. The exterior is
unchanged including both incidences at \(z\) in the vertex case.
Deleting the specified edge or vertex gives the claimed paths.

## Relation to the original problem

In the [minimum one-defect comparison](terminal_comparison.md)
the full cubic case satisfies the vertex assertion at every vertex.
In the genuine defect case with nonadjacent neighbors \(s,t\), if
every other vertex is cubic, adding \(st\) after deleting the defect
is a 2-connected simple cubic completion. This follows by replacing
the route through the defect by the single edge, including after any
one vertex deletion. The first assertion now gives a pair at distance
two in the terminal spectrum. If the neighbors of the defect are
adjacent, remove their triangle with the defect. The two remaining
outside neighbors are distinct and nonadjacent by square exclusion.
When all remaining vertices were cubic, the same argument applies to
the resulting two-terminal graph, completed by an edge between the
outside neighbors. The two paths extend by the two fixed end edges.

Even in these cases the existence of a pair differing by two and
a separately obtained path of dyadic length does not put a dyadic at
the upper end of such a pair. Graphs with higher degrees on the genuine
defect branch also remain in the original reduction.

## An extension allowing arbitrary degrees away from the two roots

**Edge theorem with high degrees.** Let \(J\) be finite simple,
triangle-free and 3-connected, and let \(xy\) be an edge with
\(x,y\) both cubic. If \(K=J-xy\) has no square or octagon, then
two simple \(x\)-to-\(y\) paths in \(K\) have lengths differing by
two. The other vertices may have arbitrary degrees.

Use the [fragment reduction](fragment.md) first. Henceforth suppose
there is no set \(W\) of at least two vertices avoiding the roots, with
exactly three neighbors outside it, at least two vertices outside
\(W\cup N(W)\) (here \(N(W)\) is the external neighborhood), and
at most one edge to \(W\) from each of \(x,y\).

We give details because the cycle sites now need not have unique
exterior neighbors. An even cycle exists off \(x,y\). Indeed deleting
them leaves a connected graph of minimum degree at least two with at
most four bivalent sites. If there is no even cycle, no theta can occur
by parity. Each nonbridge block is then an odd cycle, since any
further ear would give a theta. Two end blocks require at least eight
bivalent sites by triangle exclusion, and a single cycle needs at
least five. These exhaust the possibilities.

Choose such an even cycle \(C\), preferring an exterior \(x\)-to-\(y\)
path in \(K-V(C)\) if possible. Next maximize the size of the
component \(Y\) of \(y\) in \(K-V(C)\), allowing an exchange of root names, then minimize \(|C|=2h\).
There is at most one chord. Any chord has even separation or gives a
shorter even cycle. Two sharing an end give a shorter even cycle by
joining their other ends along the arc avoiding that common end.
Two noncrossing independent chords shortcut two disjoint even arcs.
For crossing chords the two cycles using the chords and opposite
arcs are even, and their lengths sum to \(2h+4\), so one is shorter.
All such shortenings preserve or enlarge \(Y\) and preserve the
preferred path if present.

A cycle site with any exterior contact is available. The unavailable
sites are a subset of the two possible chord ends. On available sites
join indices at separation \(h-1\) modulo \(2h\), calling the resulting
graph \(D\). It has at most three components, since before removing
sites the step has gcd one with \(2h\) for even \(h\), and gcd two
for odd \(h\), with chord ends in one parity class. **There are no
isolates.** The two neighbors of an isolate would both be unavailable
and therefore joined by the chord, at cyclic separation two,
contradicting triangle exclusion. Assume the desired two paths do
not exist. At any adjacent pair of \(D\) there cannot be disjoint
exterior tails from \(x,y\) to these sites, or the two arcs give
the two paths.

Here is the component argument used below. If a component \(W\)
outside \(C\) and disjoint from \(x,y\) has three distinct attachments
on \(C\), span the three contact edges by a tree in \(W\) with these
three sites as leaves. Some two sites have the same relative parity
on the tree and the cycle, by comparing the two binary colorings.
If there is a site of \(C\) attached to \(Y\) different from that
pair, close the tree path by the arc omitting that site. The new
even cycle preserves \(Y\) and increases its size, a contradiction.
This argument also applies to components separated from \(C\)
and \(Y\) by first removing \(x\), when \(x\notin Y\).

In the preferred case \(Y\) meets at least three distinct cycle
sites by 3-connectivity. The component argument excludes every other
component since it too would need three sites. In \(J-V(C)\) let
\(L\) be the 2-connected block through \(xy\). Each link from \(C\)
projects to its end in \(L\) or the unique attachment to \(L\)
of the component containing that end. Two distinct projections for
adjacent sites of \(D\) give the forbidden disjoint tails. Subdivide
\(xy\), take a two-fan from the new vertex to the two projections and
remove the new vertex. Then extend in disjoint attached components
where needed. Since every site in \(D\) has a neighbor, **all** links
at one site have the same projection, and this projection is constant
on each component of \(D\). Every vertex of \(L\) with an edge leaving
\(L\) occurs as a projection, since an attached component missing
\(C\) would give a cut vertex in \(J\). Thus there are at most three
such vertices. If \(|L|\ge5\), take \(W\) to be all sites outside
\(L\), including \(C\). It has exactly three neighbors in \(L\) by
3-connectivity, leaving at least two further vertices. The roots
each have at least two neighbors in \(L\) and hence at most one
outside. This is a forbidden fragment. Otherwise
\(L\) is a four-cycle without a chord by triangle exclusion and all
four vertices require exits, also impossible.

In the remaining case let \(X\) be the component of \(x\) in
\(K-V(C)\). Both \(X\) and \(Y\) touch at least two distinct sites
on \(C\) by 3-connectivity. First exclude any additional component
\(W\). It would have at least three distinct attachments on \(C\), so
the component argument applies unless \(Y\) has just two and the
chosen pair uses both. In that event \(W\) has only three
distinct attachments. If it had four we could pick three avoiding
one of the two neighbors of \(Y\), then apply the component argument.
So \(W\) must be a singleton by the fragment assumption, since both
roots are outside its closed neighborhood. Two of its contacts on
\(C\) have the same parity. Taking the two-edge path via \(W\) and
the shorter arc between them gives an even cycle of length at most
\(h+2<2h\), disjoint from \(Y\). This either enlarges \(Y\) or
contradicts minimization of the cycle length.

Now the attachment sets of \(X,Y\) must be disjoint and constant in
side on each component of \(D\). In fact any adjacent pair in \(D\)
with links to opposite components gives the two paths, and no site
is isolated in \(D\). Each component of \(X-x\) has at most two
distinct contacts on \(C\) by the component argument, since they
miss the links to \(Y\). Together with \(x\) these contacts form a
separator. There must be exactly two contacts by 3-connectivity.

If a component \(W\) of \(X-x\) uses both remaining edges of \(x\),
denote its two neighbors on \(C\) by \(a,b\). The graph \(T\) induced
on \(W\cup\{a,b\}\) cannot contain an even cycle. Such a cycle misses
\(Y\) and every attachment of \(Y\) on \(C\), allowing \(Y\) to grow.
Thus \(T\) is a connected graph whose blocks are bridges or odd cycles
of length at least five. Let \(n,k,\ell\) be its order, number of
cycles and number of leaves. Only \(a,b\) are possible leaves.
Apart from these sites and the two neighbors of \(x\) in \(W\), all
degrees are at least three. The degree sum gives
\[
                 n-4\le 2k-2+\ell.
\]
If \(k\ge1\), building along the block tree gives
\(n\ge1+4k+\ell\), since every cycle adds at least four vertices
and every leaf has its own bridge. The two inequalities contradict
each other. If \(k=0\), the tree is a path with ends \(a,b\). Its
only internal vertices can be the two neighbors of \(x\), which are
then adjacent, a triangle. Thus no component uses both edges.

Each component now meets \(x\) by one edge and avoids \(y\). It
must be a singleton by the fragment assumption, with two links to
\(C\) of opposite parities (otherwise the two-edge path through it
improves \(Y\)). Different links from the \(X\) side have distinct cycle ends
by exclusion of triangles and squares. As \(x\) is cubic, its side
has two, three or four available sites according as it has zero,
one or two singleton neighbors outside the cycle in \(K\).

If at most one site is unavailable, even \(h\) is impossible since
\(D\) is connected. For odd \(h\) the two parity classes, possibly
with one site removed, belong to opposite sides. Thus no singleton
neighbor of \(x\) is possible, and exactly two sites must represent
its side. This would require \(h=3\) and a chord, impossible since
a chord of even separation on a hexagon creates a triangle.

For two unavailable sites, the chord has both ends even after
renumbering. The rest of the argument uses only the index classes
and the shape of \(X\). If \(h\) is odd then \(h\ge5\) and all odd
sites are on the \(Y\) side. Thus \(x\) has two direct links to
even sites. On the arc of length divisible by four between these
sites choose an odd site one step from the midpoint. Its two routes
on that arc to \(x\) differ by two and extend by the same tail in
\(Y\). For even \(h\), multiplication by \(h-1\) is self-inverse
modulo \(2h\), negates even indices, and makes \(D\) an ordinary
cycle order with the chord ends removed. Both component sizes are
odd, so \(X\) has three sites. The chord ends can be numbered
\(0,2h-4\). The sites of \(X\) are \(h-1,h-3,2h-2\). The single
neighbor \(w\) of \(x\) off \(C\) in \(K\) links \(2h-2\) and, up
to reflection, \(h-3\). Since \(h\ge6\), the site \(j=h/2-2\)
lies strictly between \(0\) and \(h-3\) and is on the \(Y\) side.
Take \(x,w,h-3\) and descend to \(j\), or take \(x,w,2h-2\),
descend to \(2h-4\), cross the chord and ascend from \(0\) to \(j\).
The lengths are \(h-1-j\) and \(5+j\), differing by two. Extend
by the same tail through \(Y\). This proves the extension.
