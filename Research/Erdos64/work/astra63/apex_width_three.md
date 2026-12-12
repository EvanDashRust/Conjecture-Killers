# Width at most three after deleting a shared site

Here is a finite local extension of [width one](apex_width_one.md).
Let \(D\) be finite, simple and 2-connected with distinct ends \(s,t\).
A vertex \(w\) outside \(D\) sees every vertex of degree two in
\(D\) except possibly \(s,t\). Suppose the resulting graph has no
square or octagon. Consider all simple \(s,t\) paths in \(D\).

**Theorem.** If the largest and smallest lengths differ by at most
three, the following list is exhaustive, allowing exchange of the ends.
Use a triangle on \(0,1,2\) for T. For the other rows start with
the pentagon \(0,1,2,3,4,0\). Each listed addition joins a new vertex
to both ends of the indicated edge, retaining that edge.

| Type | Additions | \(s,t\) | Lengths | Neighbors of \(w\) in \(D\) |
|---|---|---|---|---|
| T | none | \(0,1\) | \(1,2\) | \(2\) |
| A | \(5\) on \(01\) | \(2,4\) | \(2,3,4\) | \(3,5\) |
| B | \(5\) on \(01\) | \(2,5\) | \(2,3,4,5\) | \(3,4\) |
| C | \(5\) on \(01\), \(6\) on \(12\) | \(3,5\) | \(3,4,5\) | \(4,6\) |
| D | \(5\) on \(01\), \(6\) on \(23\) | \(5,6\) | \(3,4,5,6\) | \(4\) |

All five rows occur. The last column is exact. Even one additional
neighbor of \(w\), including either end, would give a square or
octagon. This concerns direct links, with no assertion about a
separate network attached to \(D\) outside the stated graph.

The proof is by induction on order with a small exhaustive check.
Run `python3 check_apex_width_three.py` in this directory with ordinary
Python 3 and assertions enabled. The [replay](check_apex_width_three.py)
uses only the standard library. The reduction below places no
initial bound on the order or distance.

## Pieces off a longest path

Choose a longest \(s,t\) path \(P\), identifying its vertices in
order with \(0,\ldots,m\). Every path replacing a segment of \(P\)
between \(i<k\) and otherwise avoiding \(P\) has length in
\([k-i-3,k-i]\). The same comparison applies to any simple path
from \(i\) to \(k\) contained in that part of the graph using only
sites of \(P\) from \([i,k]\), by keeping the outer prefix and suffix.

A chord has span two or four, since span three gives a square.
Every component \(W\) of \(D-V(P)\) has at least two distinct
attachments in \(P\) by 2-connectivity. Consecutive attachments
are at least three apart. Indeed a path between them through \(W\)
costs at least two, and at gap two it would have length two,
giving a square. A **piece** is either a chord, or one component
with all its edges to its attachments. Its interval is between
its extreme attachments.

Fix extreme attachments \(i,k\) of \(W\), and take any path \(Q\)
between them internally in \(W\). If \(j\) is a middle attachment,
approach \(Q\) from \(j\) by a path internally in \(W\), meeting
\(Q\) first at an internal site \(x\). For approach length \(a\),
the separate replacements from \(i\) to \(j\) and \(j\) to \(k\)
give
\[
 |Q|+2a\le k-i .
\]
Since \(|Q|\ge k-i-3\), every such approach is an edge. In
particular **every neighbor of \(j\) in \(W\) belongs to every
\(Q\)**, by starting with any such neighbor and using connectivity
of \(W\). For two middle attachments \(j_1<j_2\), choose neighbors
\(x_1,x_2\) on \(Q\). Compare the three replacements on the
successive gaps, using the corresponding portions of \(Q\). The
middle one goes from \(j_1\) to \(x_1\), along \(Q\) to \(x_2\)
in either order, then to \(j_2\). The sum costs at least
\(|Q|+4\), even for \(x_1=x_2\). This is impossible.

Thus there are only two or three attachments. With three, the
paths \(Q\) have lengths in \([k-i-3,k-i-2]\). A neighbor of
\(j\) has position along \(Q\) measured from \(i\) in
\[
          [\,|Q|-(k-j)+1,\ j-i-1\,].
\]
This interval has width at most one. There are one or two such
neighbors, and in the latter case they occur consecutively on
every \(Q\).

## A finite list for each piece

Take the subgraph consisting of \(W\), its two extreme attachments
and the edges incident with \(W\) between these vertices. This is
a chain of blocks from \(i\) to \(k\), counting bridges. Indeed
any component outside the union of the \(Q\)'s would attach
there at one vertex. It cannot see the middle attachment, since
every neighbor of that attachment in \(W\) lies on all \(Q\)'s.
This would contradict 2-connectivity of \(D\). In the case of three
attachments the one or two sites linked to \(j\) are mandatory
junctions, and two of them are connected by a bridge, since every
\(Q\) uses that edge.

Spreads add along the chain, since paths in different blocks
concatenate independently. Each nonbridge block has smaller
order than \(D\), because the chain omits at least one intermediate
vertex of \(P\). Every internal bivalent of that block sees
\(w\), since its only possible extra incidences in \(D\) would
be at junctions. By induction each nonbridge is a row of the
table with its ends oriented along the chain. The triangle and
types A and D admit end exchange by reflection. Both orientations
of B and C are used. The initial triangle on three vertices is
immediate.

For two attachments enumerate chains of total spread at most
three. At most three bridges in succession are possible, since
otherwise three consecutive internal vertices see \(w\), giving
a square. Exclude a single edge and a single triangle, as neither
can be a component with its two attachment edges and no edge
between attachments. For three attachments, enumerate nonempty
left and right chains to the marked junction or junctions, with
combined spread at most one. Insert the compulsory bridge in
the case of two junctions. Within each left and right chain
the same bound of three consecutive bridges holds, since the
marked junctions are now ends.

Write \(l,L\) for the minimum and maximum lengths of \(Q\)
from these chains. Enumerate spans \(g\) from \(L\) to \(l+3\)
for two attachments, and from \(L+2\) to \(l+3\) for three.
In the latter case the middle attachment has offset from three
to \(g-3\). Keep only pieces passing the tests below on their
own interval. This gives 54 pieces including the two chords.

## The local checks and interval cover

For a partial collection, include the full underlying segment
of \(P\), of length \(n\) say. Check all of the following.

* No square or octagon is present.
* Among bivalent sites **outside** \(P\), no two have a simple
  joining path of length two or six. Their degrees are final
  and they both see \(w\).
* All simple paths between the ends of the segment have lengths
  in \([n-3,n]\).

These are necessary even when checking a subcollection on a
shorter segment containing its intervals. For the third test
append the remaining parts of \(P\). The tests are implemented
by elementary simple-path and cycle searches. Two copies of the
same nonchord piece in the same position fail these tests in
every case, as checked in the replay. Repeated chords are excluded
by simplicity.

By 2-connectivity every internal vertex of \(P\) is strictly
inside some interval, since otherwise deleting it separates the
ends. Starting at zero choose an interval extending farthest.
While its right end is below \(m\), choose an interval extending
farthest among those starting strictly before this right end.
These choices strictly increase both left and right ends.
Nonconsecutive chosen intervals have disjoint interiors, since
otherwise the later one was already eligible one step earlier.

For each piece write \(e=g-L\), using \(L=1\) for a chord.
If successive chosen intervals overlap in length \(r>0\),
then \(2r\le e_1+e_2\). Indeed use the first outer path of
maximum length, go **backwards** along \(P\) through the overlap,
then use the second outer path of maximum length. This simple
route gains \(2r-e_1-e_2\) over \(P\) there. The outer paths
have no internal vertices on \(P\), even for pieces with a middle
attachment. Also the sum of the losses \(e\) over the odd
positions of the cover is at most three, and likewise over the
even positions, by replacing disjoint intervals simultaneously.
Hence there can be at most six positive losses, and two zero
losses cannot be consecutive. This gives a finite bound before
any enumeration.

The replay grows these possible covers, checking the local
tests after each extension. It treats every prefix as a potential
full cover of its own span. The surviving counts at sizes one,
two and three are \(54,127,39\), with no further extension.

## Filling in other pieces

For each surviving cover, add further pieces arbitrarily inside
its span, checking the same tests. Each placement uses fresh
off-path vertices. A repeated placement has already been ruled
out. The following reduction suffices. Test all current bivalents
except the two ends for a joining path of length two or six.
If a pair conflicts, some missing piece must meet at least one
of these sites on \(P\), since degrees outside \(P\) cannot
change. Try every such placement. With no conflict, record the
graph and still try every additional piece. Trying the next
piece first against each individual earlier piece is valid by
the same local tests. Identical sets of placements need only
be visited once.

The replay visits 557 sets of placements including the covers.
The final graphs match T, A, B, C, D with counts \(1,1,2,2,1\)
respectively by explicitly testing vertex bijections with the
prescribed ends. These are counts of placements relative to a
chosen longest path. This proves completeness. For each listed
graph the replay also checks its lengths, the required links
to \(w\), and the impossibility of even one extra link. Each
is 2-connected since it is obtained from a cycle by adding
vertices adjacent to two distinct old vertices.
