# Both rails need two contacts

Use a hypothetical least-order failure of the step
assertion in [the two-mark reductions](two_mark_boundaries.md).
Thus \(F\) is finite, simple and 3-connected, the two marked
edges are disjoint, and \(W\) obtained by deleting them has
no triangle, square or octagon. In particular a connected
port-free body with just three neighbors is a singleton.
Take any linkage \(P,Q\) of minimum total length, calling
the two paths rails. Number their sites consecutively
starting at zero.

**Claim.** Every component \(B\) left after deleting the
vertices of the rails has at least two distinct neighbors
on **each** rail. There is no degree bound at a rail site.
In particular several incidences there need not give
separate labels in the proof.

Any vertex of \(B\) sees at most one site on each rail.
Indeed a two-edge replacement on that rail either shortens
it, gives a square, or gives a triangle. A singleton
component is therefore impossible. Suppose \(B\) has
at most one neighbor on \(Q\), called \(q\) if present.
There are at least two distinct neighbors on \(P\) by
3-connectivity. Any two simple paths between the same
two distinct sites of \(P\), internally in \(B\), can
be compared for a step, by replacing the rail interval
and fixing the other rail.

## Projecting the contacts onto a block

Suppose \(B\) has a nonbridge block \(X\).
Label a site \(z\) of \(X\) by the set \(I(z)\)
of indices on \(P\) accessible directly by an edge or
through a component of \(B-V(X)\) attached to \(X\)
at \(z\). Each such component has just one attachment
in \(X\), and must reach \(P\) since otherwise its
only exits would be its attachment and possibly \(q\).
Approaches at distinct sites of \(X\) have disjoint
interiors, and for distinct labels are disjoint even
at their rail ends.

There are at least two distinct sites with labels.
Otherwise removing the only such site and \(q\) if
present would separate the remaining block from \(P\).
The label union has size at least two. Call a bivalent
of \(X\) with no label blank. Every blank is adjacent
to \(q\) by its degree in \(F\), so two blanks have
distance at least three in \(X\).

At a site with singleton label \(j\), fix a shortest
approach to \(P_j\). Its length is one or two. Indeed
any component off \(X\) attached there has neighbors
only among this site, \(q\) and \(P_j\), hence must be
a singleton touching all three by the three-neighbor
reduction. An approach of length two thus has its
internal vertex adjacent to \(q\). For a given \(j\)
at most one site can need a length-two approach, since
two such internal vertices give a square via \(P_j,q\).

## A rim with repeated labels

For a cycle \(D\subseteq X\) of length \(n\), let
\(h=(n-1)/2\) when \(n\) is odd and \(h=n/2-1\)
otherwise. Two arcs at cyclic separation \(h\) differ
by one or two. Two positions at that separation from
one given position are one or two edges apart from
each other along the cycle.

We use the following test. On \(D\), a position is
either blank, has its actual labels from \(I\), or
has an additional approach of label \(i\) from a site
outside \(D\). More precisely in the applications each
vertex of degree at least three in \(X\) on the rim
can be reached from **one fixed labelled site outside
the rim** by a path of \(X\) meeting the rim only at
that vertex. Choose any label \(i\) of that exterior
site and prepend its approach from \(P_i\). These
additional approaches are used one at a time, together
only with actual approaches based on the rim, whose
interiors are outside \(X\). This version will be
called the exterior case. For \(X\) just a cycle
use actual labels only.

In the exterior case **no site on \(D\) can have
an actual label \(j\ne i\)**. In the cycle-only case
there must be no actual label at all. To prove both
claims, take a position having the prohibited label
\(j\). Each of its two positions at separation \(h\)
cannot have an approach of label different from \(j\),
since otherwise the two arcs give the desired step.
At least one of them is not blank. In the exterior
case this nonblank cannot be a vertex of degree at
least three. Thus it has just the actual label \(j\).
The same two arcs force the first position to have
just \(j\) among its actual labels too. In particular
there are at least two occurrences of \(j\) on \(D\),
and every actual occurrence is a singleton.

Choose two cyclically consecutive occurrences of \(j\).
We may select an interval between occurrences with two
direct approaches if at least three occurrences exist,
since only one approach can have length two. For any
such direct pair the intervening arc has length at
least three by triangle and square exclusion. At either
near-midpoint, meaning an interior site at which the
two lengths along this arc to the ends differ by one
or two, we can try the two routes to \(P_j\). There
are two such sites, one or two edges apart. One is
not blank and hence has a different label available,
either actual or via the exterior. No interior site
of this arc has actual label \(j\). This gives a step.

It remains to have exactly two occurrences with one
approach of length two. Number positions along either
arc of length \(d\) from that end. At an interior site
\(r\) the two lengths to \(P_j\) differ by
\[
                         |2r-d+1|.
\]
If \(d\ge4\), two interior positions at distance one
or two from each other give a difference one or two.
If \(d=2\), the one interior position works, since
it cannot be blank. Otherwise its link to \(q\) and
the indirect approach's link to \(q\) make a square.
Use either arc. The only case left is a six-cycle
with \(d=3\) on both arcs, since \(n\ge5\).
On each arc the neighbor of the direct end gives
difference two, and these two sites cannot both be
blank. This proves the test. In these substitutions
each actual route uses just one approach to \(P_j\).
No joint disjointness of the two alternatives is needed.

## Obtaining the rim

If \(X\) is a cycle the test already contradicts the
labels. Otherwise suppress all its bivalents into
strands. Call unsuppressed vertices original. There
are no loops by 2-connectivity and the resulting
multigraph remains connected after a vertex deletion
by projection. At least two original vertices exist.

First suppose a bivalent \(s\) has a label. Choose
a label \(i\) there so a different site has a different
label, using the two distinct sites and union size above.
Designate the strand through \(s\) virtual. If two
nonvirtual strands are parallel, use their cycle for
the rim test. The exterior \(s\) can reach either
original end privately by connectivity after deleting
the other end. This forces all labels on the cycle
to be \(i\). A site with a different label is now
also exterior and has the same approach property.
Thus no label at all is on this cycle. Its two strands
then have length at most two and cannot both have
length two by blank separation. This violates simplicity
or triangle exclusion.

Drop a possible nonvirtual strand parallel to the virtual
one. The resulting graph is simple with all nonpole
degrees at least three. In particular the case of only
two original sites is impossible since it would require
two nonvirtual parallel strands. Use the
[innermost piece reduction](movable_step.md#the-piece-containing-the-switch)
starting at the virtual edge. It gives a simple
3-connected graph \(R\) with virtual edge \(uv\).
The expanded nonvirtual edges constitute a subgraph
\(H\) of \(X\) not containing \(s\), and only the
poles \(u,v\) can have exterior incidences there.
Every site of \(X\) outside \(H\) can approach either
pole meeting \(H\) only at that pole by connectivity
after deleting the other one.

Take any peripheral cycle of \(R\) avoiding at least
one pole, say \(v\). Expand it into a rim \(D\).
Every original site of this rim can be reached privately
from \(s\). For \(u\) on the rim approach it directly.
Otherwise take the edge from the desired original site
to the connected complement, present by inducedness
and degree, then reach a pole in that complement,
stopping at the first such pole to avoid \(uv\).
Expand and join to the corresponding approach from
\(s\).

The rim test therefore allows only the label \(i\)
on each such rim. Every nonvirtual edge occurs on
one of these cycles by
[peripheral decomposition](movable_step.md#a-cycle-decomposition-with-one-vertex-avoided).
Thus every site of \(H\) with a different label has
been excluded, including original sites. The other
label chosen at the start is exterior. Using it as
the exterior label in the same tests excludes \(i\)
as well. Consequently all suppressed sites in \(H\)
are blank.

Take two disjoint links in \(X\) from the two chosen
sites of different labels to \(u,v\). They stop at first
contact with \(H\), since only the poles are accessible
from outside. On a peripheral cycle through \(u\)
avoiding \(v\), at least one of the two positions at
separation \(h\) from \(u\) is original by blank
separation. That original site has a route to \(v\)
off the rim in \(H\), by the connected complement.
Its two arcs to \(u\) supply a step between the poles.
Append the disjoint links and the chosen approaches
to the distinct rail sites. This is the contradiction.

If no bivalent has a label, choose any two labelled
sites with different labels and instead make the edge
between them virtual in the suppressed graph, adding
it if needed. All strands have length at most two,
and a longer-than-unit pair with a common end would
violate blank separation. Parallel strands are excluded
by simplicity and triangle exclusion. The same innermost
reduction and final peripheral argument now work directly.
For detail, the two chosen sites remain either exterior
or poles of the final piece. Their disjoint links to the
poles in \(X\) can be trivial and again avoid the interior.
Every suppressed site is already blank. This finishes
the exclusion of nonbridge blocks of \(B\).

## The remaining tree

Every leaf of the tree \(B\) must see \(q\) and one
site on \(P\), by degree and the one-neighbor-per-rail
observation. In particular \(q\) exists. Write the
index of the \(P\)-neighbor as a label wherever it
exists on the tree. If sites at tree distance \(t\)
have labels differing by \(d>0\), the change on
replacing that rail interval is
\[
                            t+2-d .
\]
It must be nonnegative by minimality of the linkage,
cannot be one or two, and cannot differ by one or
two from any other such change. No two substitutions
need to be simultaneous. The physical cycle has length
\(t+2+d\), also for \(d=0\). Thus the allowed label
distances for the first four tree distances are
contained in
\[
 \begin{array}{c|cccc}
     t&1&2&3&4\\ \hline
     d&3&1,4&0,1,2,5&0,1,3,6 .
 \end{array}
\]
In particular three successive labelled sites cannot
occur, since two signed jumps of three give distance
zero or six.

The neighbors of \(q\) have pairwise tree distances
different from one, two and six. If the tree is a
path, its two leaves must therefore be at least three
apart. The first three sites from one end all have
labels, since the second and third cannot see \(q\)
and must have an extra incidence. This is impossible.

Call vertices of tree degree at least three forks.
A pendant path from a fork to a leaf without another
fork has length at most two, by the same three-site
argument. When the length is two both sites past
the fork are labelled. At a fork two length-one
pendant paths are impossible by their common contacts
to \(q\). Two length-two pendant paths are impossible
as well. On the path between the leaves let the labels
be \(0,3,*,x,y\) after translation and reflection,
where the fork itself is unrestricted. The table
applied to \(x\) gives \(x=2\) or \(-1\).
If \(x=2\), then \(y=5\) or \(-1\). The first
violates the distance-four column and the second
the distance-three column with label \(3\).
If \(x=-1\), then \(y=2\) or \(-4\), excluded by
those same columns respectively.

Thus there must be at least two forks. Join consecutive
forks in their own tree, suppressing the intervening
degree-two vertices. Every end fork \(A\) has exactly
two pendant paths, of lengths one and two. Name the
one-edge leaf \(x\), and write \(A,w,y\) for the
other path. Normalize the labels of \(y,w\) to
\(0,3\). The label of \(x\) is \(2\) or \(-1\)
by the table.

Let \(v\) be the next site from \(A\) toward the rest
of the tree. It has no label, since \(v,x,w\)
are pairwise at distance two and three integers cannot
have all pairwise distances in \(\{1,4\}\). Nor can
\(v\) see \(q\), since \(x\) does. Hence \(v\) itself
is a fork. For any neighbor of \(v\) other than \(A\)
a possible label has distances governed by the
distance-three column against \(x,w\), and by
the distance-four column against \(y\). This leaves
only \(1\), or \(3\) when \(x\) has label \(2\).
The label \(1\) gives replacement change five with
\(y\), whereas \(x,y\) give three or four. The label
\(3\) gives change three with \(y\) and four with
\(x\). Both violate the step assumption. Consequently
\(v\) has no pendant path, since the first site of
any such path is labelled.

Take \(A\) at one end of a longest path in the tree
of forks. Its next fork \(v\) has no pendant path,
hence at least three neighbors in the fork tree.
A neighbor off this longest path must itself be an
end fork by maximality of the path. As proved for
\(A\), that end fork is also adjacent to \(v\) in
the original tree. The two length-two pendant leaves
of these end forks are now at tree distance six and
both see \(q\), a physical octagon. This last
contradiction proves the claim.
