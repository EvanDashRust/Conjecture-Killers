# A common cut for all shortcuts to a shortest path of one parity

Let P be a shortest simple s–t path **of its parity**, of length m,
in a finite simple graph. Give the successive sites indices 0,…,m.
An ear meets P only at its two distinct ends, and a shortcut is
an ear strictly shorter than the difference of its end indices.

**Lemma.** The closed index intervals of all shortcuts have a common
index q. On deleting q, the two remaining rails of P, oriented
from s and t toward q, are each geodesic on deleting the other.
Either may be empty. These are statements in the original graph
with the indicated deletions. They do not assert isometry when the
opposite rail is retained.

Indeed every shortcut changes the parity. Consider two with disjoint
closed intervals [a,b] and [c,d], where a<b<c<d. If the two paths
are disjoint, using both shortens P in its parity. Otherwise in the
union of just the two paths take shortest a–b and c–d paths. Break
ties consistently on every subpath, for example by adding tiny
positive edge weights with distinct subset sums, total below one.
The four tips are leaves in this union. The new paths are still
shortcuts with the same tips. If they do not meet, we are done.
If they do, their common sites form one path, possibly a single
site, by uniqueness of the tie-broken subpaths. Their union is
a tree.

Color its four tips by their index plus their tree bipartition
bit modulo two. The two original pairs each have opposite colors.
Pairing by equal colors gives two cross pairs. Their index spans
sum to (b−a)+(d−c)+2(c−b). Their two tree paths have total length
at most the sum of the chosen shortcut lengths. To see this,
bound each tree distance by going via one fixed common vertex of
the two shortcuts. Thus one same-color pair has a shortcut, which
preserves parity, impossible. This proves pairwise intersection
and therefore a common q. For m≥2 we can choose q internal, since every shortcut spans
at least two edges. If no shortcuts exist use any internal index.

In either rail alone, any shorter path after deleting the other
rail would have a shortcut between successive visits to this
rail. Otherwise summing the spans of these visits bounds the
path length below by the full rail length. This proves the
geodesic assertion.

## Order of short connections between the rails

Use coordinates increasing from the two outer starts, writing
x on A for index x and y on B for original index m−y. Consider
cross ears of length <r with r a positive integer. It is impossible
to have two with respective coordinate pairs

    (x,y), (x',y'),     x'−x>2r,    y−y'>2r.                (1)

Both ears would be shortcuts, since each original span includes
one of the displayed gaps. If they meet, the first A tips can be
joined off B and q with length <2r, contradicting geodesicity
on that side. If they are disjoint the original index order is

    x < x' < m−y < m−y'.

Use the two ears and reverse the middle portion, giving a single
simple path whose saving is (x'−x)+(y−y') minus the sum of the
prices. It is positive and even, since each shortcut has odd
saving. This proves the order claim. It remains valid on taking
subintervals and restricting the set of allowable ears.

## Synchronized cuts

In subintervals of the two rails reset their coordinates to start
at zero. For lengths a,b>0, take the monotone staircase in the
rectangle [0,a]×[0,b] from (0,0) to (a,b) given by the running
maximum of y over contact pairs (x,y) with x at most the current
coordinate. Use 0 for the empty maximum, vertical segments at
jumps, including at 0, and a final vertical segment up to b.
Use all short cross ears within the current subgraph, internally
off the two intervals and meeting no other sites of the original P.

At every point (u,v) of this staircase a pair with x<u−3r has
y≤v. A pair with x>u+3r must have y≥v−2r. For the latter, when
v>0 and u<a a pair with first coordinate at most u and second
at least v witnesses the running maximum. Apply (1). The final
vertical at u=a has no points to its right.

Take k−1 cuts where the coordinate sum is j(a+b)/k, 1≤j<k.
At each cut discard all sites within 3r of each cut coordinate
on the corresponding rail. The remaining sites are grouped by
the k successive portions. Each group contains at most one
interval on each rail, with sum of their lengths ≤(a+b)/k.
Each short cross ear with retained ends stays in one group.
Intervals on the same rail in different groups are separated
by more than r. One can discard singleton intervals too.
In total O(kr) rail edges are lost including all joins between
portions. For just one interval use ordinary equally spaced cuts
with gaps as above.

These are combinatorial cuts. Separating the actual graph while
controlling lost incidences needs the [two-rail estimate](paired_rails.md).
