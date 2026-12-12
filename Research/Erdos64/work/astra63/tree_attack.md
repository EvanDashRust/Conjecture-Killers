# A hand proof of the treewidth-three bound

Let \(H\) be a nonempty finite simple connected graph of minimum
degree at least two, with at most two bivalent vertices. Complete
it by joining those two vertices if there are two and they are
nonadjacent. If this completion has treewidth at most three, then
\(H\) contains a simple cycle of length **4, 8 or 16**. In
particular these three lengths suffice at minimum degree three.

This is the result of [ThreeTreeFragments](../shore_push/ThreeTreeFragments.md).
The proof here replaces the signature calculation by an induction
on four possible orders of a graph with three distinguished vertices.
It uses no cycle or path in a filled-in bag. All lengths count
original edges.

## The minimum and its separators

Suppose otherwise and minimize first the order and then the number
of edges within this class. Write \(F\) for the completion. We use
the following observation about smaller physical subgraphs. A
nonempty one of total deficiency
\(\sum_v(3-\deg v)_+\le2\) is impossible if its deficient vertices
all touch a connected set in \(F\) outside it. Indeed an isolated
vertex costs three. A leaf is the unique deficient site and can be
deleted and absorbed into the outside set, leaving a nonempty graph
with at most one bivalent. For a pair of bivalents an outside path
supports their completing edge by contraction in \(F\). Take a
component if necessary. Hence the required completion has treewidth
at most three, and only the physical subgraph needs cycle exclusion.

There are exactly two nonadjacent bivalents \(s,t\). With none
delete any edge, which can itself serve as the completing edge.
With one delete it, and with two adjacent delete both, applying
the observation with the deleted set. Thus \(F=H+st\).

If \(F\) has a separator of size at most two, take a smallest one
\(W\). Each component outside \(W\) contacts every vertex of \(W\).
Take one component \(U\) containing neither terminal, possible as
the surviving terminals are together. Keep \(U\), all vertices of
\(W\) with at least two contacts in \(U\), and their edges to
\(U\), omitting edges within \(W\). All these edges are physical.
Each site of \(W\) contributes at most one unit of deficiency, at
itself or at the unique neighbor it loses on omission. An omitted
component together with the discarded sites of \(W\) is a connected
outside set touching every deficiency. This contradicts the
observation. Thus \(F\) is 3-connected.

For a separating triple \(W\), again every component contacts each
site of \(W\). In any component \(U\) containing neither terminal,
each of the three sites has **one or two** contacts. Otherwise the
same argument costs at most two. This bound also holds for a union
of terminal-free components provided at least one component is omitted.

## Pieces and their three marks

Take a smooth tree decomposition of \(F\) of width three, with
four-site bags and neighboring bags sharing three sites, for instance
from a completion to a 3-tree. Consider a component \(U\) behind a
triple \(a,b,c\) together in a bag. Assume \(U\) contains neither
terminal and there is an omitted component. Its piece consists of
\(U\), its three boundary vertices and all its incidences to them,
excluding edges within the boundary. Call a boundary vertex single
or double according to its contact count.

Form its **shell** by deleting each single boundary vertex. Mark
its former neighbor instead. A double boundary vertex is retained
and marked itself. Thus the piece is recovered by adding a pendant
edge at each mark corresponding to a single contact. The marks
have names \(a,b,c\) inherited from the boundary. For a singleton
shell the three marks coincide.

Root the decomposition at a bag containing the triple, inserting
the triple itself as a new root above that bag. The highest bag
meeting \(U\) introduces one vertex \(v\) and contains all three
boundary vertices by running intersection. Indeed the bags meeting
a connected set form a connected subtree. Each component of
\(U-v\) lies in one child branch below this bag. Its neighborhood
is contained in the three-site adhesion and has size at least three
by 3-connectivity, since the fourth bag vertex is outside the
adhesion. It contacts \(v\) by connectedness. Thus each child piece
has boundary \(v\) and two of \(a,b,c\), and is itself an actual
component behind that triple. Multiple children can use the same
triple. The only extra edges to consider are direct edges from
\(v\) to \(a,b,c\).

We prove the following table inductively. The interval in the second
column is present between **every** pair of marks. Paths may visit
the third mark. If that boundary vertex is single, its actual
boundary site lies off these shell paths.

| Shell order | Guaranteed lengths between marks | Shape or extra property |
|---:|:---:|:---|
| 1 | \(0\) | the three marks coincide |
| 3 | \(1,2\) | triangle |
| 7 | \([3,6]\) | at most one pair can lack length two |
| 15 | \([5,14]\) | no further property needed |

Every introduced vertex is cubic within its piece. For the
induction we need only that the three boundary counts are at most
two and positive, the introduced vertex has degree at least three,
and the children satisfy the table with the given piece construction.

## The only compatible pairs

For a path between two actual boundary sites, add one to its shell
length at each single end. Two children share \(v\) and some old
boundary site \(a\). That site must be single in each child, by its
capacity two. Paths from \(a\) to \(v\) through the two children
are disjoint internally. If they share the third boundary site
too, it is single in both and is never used internally.

Write \(n_j\) for shell order \(n\) with \(j\) contacts at \(v\).
The guaranteed \(a,v\) intervals are therefore

| Type | \(1_1\) | \(3_1\) | \(3_2\) | \(7_1\) | \(7_2\) | \(15_1\) | \(15_2\) |
|---|---|---|---|---|---|---|---|
| Lengths | \(2\) | \([3,4]\) | \([2,3]\) | \([5,8]\) | \([4,7]\) | \([7,16]\) | \([6,15]\) |

Adding two entries, including possible repetition, hits 4, 8 or
16 except for
\[
                 (1_1,3_1),\qquad (3_1,3_2),\qquad (7_1,7_2).
\]
For example an interval containing 6 and 14 works against every
entry by choosing a complementary length, and \([7,16]\) can
always reach 16. For the five smaller intervals the three displayed
pairs are exactly the sums lying strictly between successive
forbidden lengths. There is no mutually compatible triple, so there
are at most two children. Also, a direct edge from \(v\) to an old
site met by a child of order at least three is impossible. That old
site is single in the child, and each corresponding interval contains
3, 7 or 15.

If two children occupy the same face, both old sites there are
single in both children. In the latter two pairs displayed above
join those old sites through both pieces. At most one path can
use \(v\) internally since one child has a single contact there.
The guaranteed sums include 8 for two triangles and 16 for two
seven-site shells. Hence only \((1_1,3_1)\) can share a face.

## Verifying the shell induction

With no children the three direct edges are necessary and give
order one. With one child on \(v,a,b\), the direct edge \(vc\)
is necessary. A nonsingleton child permits no further direct edge,
so \(v\) has two contacts in it. The parent shell is unchanged,
with the mark at \(v\) now named \(c\). For a singleton child
exactly one of \(va,vb\) is needed. Both would make a square with
the child's center. The resulting shell is a triangle.

With two children on the same face we just proved they consist of
a singleton and a triangle with singles at all three contacts.
Add the necessary \(vc\). The shell has a central vertex joined
to three marks, each joined to a different vertex of the triangle.
Between any two marks one gets length two through the center,
three and four via the triangle, and five and six by starting
through the center and the third mark before using the triangle.

Now put the two children on \(v,a,b\) and \(v,a,c\). The shared
old site \(a\) is double in the parent. For \((1_1,3_1)\) put
the singleton on the \(b\) side. The only possible extra direct
edge is \(vb\), and it is necessary for degree three at \(v\).
This gives two triangles, the new one on \(v,b\) and the singleton
center. They are joined by a single edge at one pair of vertices
and by a two-edge path through \(a\) at a second pair. The third
vertices of the triangles are the other marks.

For \((3_1,3_2)\) and \((7_1,7_2)\) the two children already
give degree three at \(v\) and no extra direct edge is possible.
In the shells the marks corresponding to \(v\) are joined by a
single edge, since just one piece retained \(v\). The marks
corresponding to \(a\) are joined by a two-edge path through
\(a\). The other marks survive. Thus this is exactly the same
joining operation on two triangles or two seven-site shells.

To check the operation, call the two pairs of joining marks
\(V_i,A_i\) and the free marks \(B_i\), \(i=1,2\). Suppose
each shell supplies \([l,u]\) from \(B_i\) to either joining
mark, and \([r,u]\) from \(A_i\) to \(V_i\). Between \(B_1,B_2\)
use either join to get \([2l+1,2u+2]\). From the middle mark
\(a\) to \(B_i\) use its own side for \([1+l,1+u]\), or take
the other side first and cross the single edge for
\([2+r+l,2+2u]\). Each construction visits a given shell just
once, even when its chosen path uses the remaining mark.

For triangles \(l=r=1,u=2\). Thus the new shell of order seven
has lengths \([3,6]\) for the free pair and \([2,6]\) for the
other pairs. For two seven-site shells **neither** \(A_i,V_i\)
pair can have length two. Such a path with the other shell's
length three and the two joins would give an octagon. Consequently
the other two pairs in each shell have length two by induction.
Use \(l=2,r=3,u=6\). This gives \([5,14]\) for the free pair
and \([3,14]\) for the other two pairs in the shell of order
fifteen. This proves all assertions in the table.

## Finishing at the root

Take a four-site bag \(s,t,a,b\) containing the completing edge.
Every component outside it has neighborhood a triple of these
sites by the adhesion and 3-connectivity. If one such triple
contains \(s,t\), delete that triple, writing \(w\) for its third
site. There are at least two components since the fourth bag
site survives. There are exactly two since \(s,t\) each have
physical degree two. Both components are single at \(s,t\), and
no physical edge of the triple remains possible. Apply the
compatible-pair test above with \(w\) in the role of \(v\).
The same-face argument leaves only \((1_1,3_1)\), giving \(w\)
degree two, impossible.

Otherwise the components are on the two faces \(s,a,b\) and
\(t,a,b\). Group each face's components with its terminal. Each
side contacts both \(a,b\), including when the side is just its
terminal. Each has at most two contacts at either site. Indeed
apply the shell deletion argument to the side with boundary
\(a,b\), omitting \(ab\). The terminal already costs one unit
of deficiency, so a contact count of three or more would leave
at most two units. The opposite side and discarded boundary
sites are connected in \(F\), and the completing edge \(st\)
makes the terminal touch that outside set.

The shell induction now applies to each side by giving its
terminal a **formal pendant edge** to a third, single boundary
site. This makes the terminal the introduced vertex \(v\) with
degree three. Its children are exactly the pieces on the face
of that side. The formal edge is removed in taking the shell
and lies on no path between \(a,b\).

The possible guaranteed \(a,b\) intervals are the seven from
the compatible-pair table, plus \([3,6]\) and \([5,14]\) for
two double contacts in orders seven and fifteen. Two double
contacts in a triangle are impossible since \(ab\) was omitted.
Each extra interval sums with every interval on this extended
list to include a forbidden length. Thus the same three possible
pairings remain. In each pairing at least one of \(a,b\) is
single on both sides, forcing the edge \(ab\) for degree three.
But in each pairing a side supplies length three or seven,
which closes with that edge. This is the final contradiction.

The conclusion at minimum degree three holds even with one prescribed
edge to avoid. Delete the edge, take a component, and use the theorem.
Any required completing edge is the deleted one.

## A width-four bound with triangles excluded

**Lemma.** Let a finite simple graph \(G\) have a tree decomposition
of width at most four with a set \(W\) of at most four sites in a
common bag. Suppose every vertex outside \(W\) has degree at least
three. If there is no cycle of length three, four or eight, then
\(G\) is a forest of order at most six.

For order at most four this is immediate. Otherwise one can work
in a smooth decomposition with bags of size five, still with \(W\)
in a common bag. Indeed first complete \(W\) to a clique for the
width certificate, and then extend to a 4-tree on the same vertices.
Enlarge \(W\) to four vertices in that bag and insert \(W\) as
a new root above it. No added edge is used in \(G\).

We show by induction that every component below four boundary
sites with all its vertices of degree at least three is either

* a singleton adjacent to three or four boundary sites, or
* one edge with each end adjacent to two boundary sites, the two
  pairs disjoint.

As in the width-three argument the highest bag meeting the component
introduces one vertex \(v\). Its other four vertices form a set
\(S\) containing all the component's outside neighbors, since every
one of these neighbors also occurs above the bag. Each component
remaining after deletion of \(v\) lies behind a child adhesion of
size four and meets \(v\) by an edge. The inductive possibilities
for these children are as follows.

1. A singleton \(s\) sees \(v\) and a set of at least two old sites
   in \(S\).
2. An edge \(x_i y_i\) has \(x_i\) adjacent to \(v\) and an old
   site \(a_i\). The other end \(y_i\) sees a pair
   \(B_i\subset S\setminus\{a_i\}\).

The old sites adjacent to the neighbors of \(v\) in different
children are disjoint, by square exclusion. These are the neighbors
of the singleton in \(S\) in case 1 and the labels \(a_i\) in case
2. No such site can be directly adjacent to \(v\), by triangle
exclusion. For an edge child neither site of \(B_i\) can be directly
adjacent to \(v\), by the path of length three through that edge.
Thus any edge child rules out direct edges to at least three old
sites.

With no child we get the first claimed outcome. With one child
at least two direct edges from \(v\) to \(S\) are required. This
forces a singleton with exactly two old neighbors, giving the
second outcome. With precisely two children, two singletons
already exhaust the old sites. An edge and a singleton, or two
edges, might leave one site \(d\) available for a direct edge.
For this to happen both children must use old sites in
\(S\setminus\{d\}\). An edge child uses all three. For an edge
and a singleton the latter would then meet both sites of the
edge child's \(B_i\), a square. For two edge children the two
labels \(a_1,a_2\) are distinct, and the pairs must be
\(\{a_2,c\},\{a_1,c\}\), with \(c\) the third site. This gives
the octagon
\[
             v,x_1,a_1,y_2,c,y_1,a_2,x_2,v .
\]
Thus two children cannot supply degree three at \(v\).

It remains to exclude any three children. Two singletons would
already exhaust the four old sites. With one singleton and two
edges, the singleton sees precisely the two sites other than
\(a_1,a_2\). Each \(B_i\) must contain the other label
\(a_{3-i}\), or else the singleton and \(y_i\) have two common
neighbors. Let \(c_i\) be the other member of \(B_i\).
If \(c_1=c_2\), use the preceding octagon. Otherwise use
\[
              v,x_1,y_1,c_1,s,c_2,y_2,x_2,v .
\]

Finally with three edges, the pairs \(B_i\) are distinct by
square exclusion. Regard them as three edges on the four old
sites. Unless they are a star, one pair \(\{c,d\}=B_k\) has
its two ends in the two other pairs \(B_i,B_j\), respectively.
Indeed the other possibilities are a triangle and a three-edge
path. This gives
\[
             v,x_i,y_i,c,y_k,d,y_j,x_j,v .
\]
For a star its center \(c\) is distinct from all three labels
\(a_i\) because \(a_i\notin B_i\). Its leaves are those three
labels permuted without a fixed point. Relabel so that
\(B_1=\{c,a_2\}, B_2=\{c,a_3\}, B_3=\{c,a_1\}\). Use
\[
             v,x_1,a_1,y_3,c,y_2,a_3,x_3,v .
\]
This proves the induction. Any old sites not actually in the
original boundary have no contacts in the component, so the two
claimed outcomes transfer back to that boundary.

At the root there cannot be two singletons, since they share
at least two neighbors. A singleton and an edge also force a
square, since three out of four sites include a whole pair of
the edge child's partition. Two edge children with the same
partition force a square. For different partitions their four
pairs trace a four-cycle on \(W\), each pair represented by a
two-edge path through a different child vertex. This gives a
physical octagon. Thus at most one component occurs.

If it is an edge, any edge inside \(W\) gives a triangle or
square through the component. If it is a singleton, no two of
its neighbors are adjacent, and a remaining nonneighbor may
touch at most one of them. The result is a forest in either
case, and \(W\) by itself is a forest as well. This proves the
lemma.

**Consequence.** For triangle-free graphs in the two-defect
theorem, width four of the completion suffices to force a
4-cycle or an 8-cycle. The deficient sites occur together in
a bag of the completion and a finite nonempty graph of minimum
degree two cannot be a forest. In particular, at minimum degree
three the cycle can avoid any one prescribed edge. At order
above six it can even avoid all edges among any four vertices
of a common bag, by applying the lemma after removing those edges.

Eight is sharp. In the Petersen graph label the outside pentagon
\(0,\ldots,4\), the spokes \(i,i+5\), and the inner edges by
steps of two on \(5,\ldots,9\). A triangle or square would require
two spokes and a pair consecutive on both pentagons, impossible.
Eliminate \(0,2,6,3,5\) in order. The first three see three
later neighbors each, and the other two each see \(1,4,7,8\)
after fill. Only five vertices remain, proving width at most four.

## Girth at least six and treewidth five

**Theorem.** Let \(G\) be a finite simple graph of girth at least
six, with a set \(W\) of at most five vertices in a common bag
of a width-five decomposition. Suppose all vertices outside \(W\)
have degree at least three. If \(G\) has no octagon, then
\(|V(G)|\le8\).

In particular at girth at least six, the two-defect theorem with
completion of treewidth at most **five** forces an octagon. Indeed
the two deficient vertices lie together in a bag. Some edge has
both endpoints of degree at least three, since there are only two
possible bivalents. Grow two levels out from both ends avoiding
that edge. All these vertices are distinct by girth at least six,
giving at least \(2+4+(8-2)=12\) vertices. This also gives an
octagon avoiding any prescribed edge at minimum degree three.

### Interior components

Use smooth bags of size six with an initial five-site root, as
in the width-four proof. We will show by induction that each
component below a five-site boundary with full internal degrees
is a tree on at most three vertices. Introduce the highest vertex
\(v\) of that component, writing \(S\) for the five old sites in
its bag. Each child component is a tree on \(t_i\le3\) vertices.
A site outside such a tree has at most one neighbor in it by
girth. Thus \(v\) has exactly one neighbor in each child.
The external neighbors of child \(i\) other than \(v\) are a
set \(A_i\subseteq S\) of size at least \(t_i+1\), by summing
its degrees. Each label in \(A_i\) occurs at just one vertex
of that child. Its depth is the distance to that vertex from
\(v\) inside the tree of \(v\) and the child.

A label used by two children has depths summing to at least four,
since the two routes from \(v\) close through the label. A direct
edge from \(v\) to a used label is impossible since all depths
are at most three. If two labels are shared between children
\(i,j\), let \(d_i,d_j\) be the distances between their incident
vertices within each child, possibly zero. The paths between the
labels give a cycle of length \(4+d_i+d_j\), so
\[
                             d_i+d_j\in\{2,3\}.
\]
We use these restrictions to count labels.

Call the possible children singletons, edges and triples. A
triple is a three-vertex path. It is rooted at an end or at its
middle, according to the neighbor of \(v\). A triple uses exactly
four labels. When rooted at an end their depths are \(1,2,3,3\).
When rooted at the middle all four have depth two, two at each
end of the path.

**Pair claim.** Two singletons have disjoint sets of labels.
Every other pair of children together uses all five labels.

* A singleton cannot overlap an edge, and two edges can only
  share labels at their far ends. Two shared labels there would
  give \(d_i+d_j=0\). Thus any of these pairs other than two
  singletons needs five labels.
* A singleton can share at most one label with a triple. All
  shared labels would be at the same far end of the triple,
  again excluding two. An edge and a triple also require five
  labels. Otherwise all edge labels must occur in the triple.
  In particular a depth-one edge label matches depth three
  on an end-rooted triple. The triple's depth-one label cannot
  be shared since neither vertex of the edge is at depth three.
  Consequently the three common labels must occur at depths
  \(2,3,3\) of the triple. The two labels at the far end of
  the edge would need distance two in the triple, impossible
  on these last two vertices.
* If two triples use the same four labels and one is rooted
  at an end, its depth-one label needs depth three in the other.
  Thus both are rooted at ends, with their two depth-one labels
  each at the other's far end. The sum of distances for these
  labels is four, impossible. Two middle-rooted triples cannot
  even share three labels. For each pair of shared labels one
  triple would have to place them at the same end and the
  other at different ends, as the distances are zero or two.
  Among three labels two occupy the same end in the first
  triple. The third occupies the opposite end, so in the
  second triple it would have to share an end with each of
  two separated labels.

With no child or just one, \(v\) needs at least three or two
direct neighbors respectively. In the latter case a child has
at most three labels, so has order at most two. With two children
one direct edge is necessary. The pair claim permits only two
singletons. All these cases give the required order bound.

### Excluding three children

Choose any three. Two singletons use at least four disjoint
depth-one labels, whereas any third child needs at least two
labels of depth at most two, so there cannot be two singletons.
Thus every pair of the chosen children covers all five labels.
In particular each label occurs in at least two children.

If there is no depth-one label, all three are middle-rooted
triples. This contradicts the preceding three-label argument.
Each depth-one label needs a depth-three occurrence in another
child, which must be an end-rooted triple. On the set of these
triples draw an arrow from each to any other containing its
depth-one label. There is at least one outgoing arrow per
triple. Opposite arrows would give distance sum four for the
two depth-one labels. Hence there are three such triples and
the arrows form a directed triangle.

Write the three branches as \(v,x_i,y_i,z_i\) and the label
of \(x_i\) as \(a_i\), indexed modulo three so that \(z_{i+1}\)
sees \(a_i\). None of the \(a_i\) can occur in the third
branch as well, since that would give opposite arrows. The
remaining two labels occur in every branch, one at \(y_i\)
and one at \(z_i\). The latter is the same label \(c\) for
every \(i\). Indeed, in branch \(i+1\) it shares \(z_{i+1}\)
with \(a_i\), so in branch \(i\) it must lie at distance two
from \(x_i\). But now
\[
                v,x_1,a_1,z_2,c,z_3,a_2,x_2,v
\]
is an octagon. This finishes the induction.

### At the five-site root

Each component of order \(t\le3\) uses at least \(t+2\) distinct
sites of the root, by the degree sum again. The distance-sum
condition for common labels still holds. A singleton and an
edge share at least two labels, impossible since their distances
sum to at most one. A singleton and a triple share at least three,
which would have to be pairwise at distance two on the triple.
Two edges share at least three labels, of which two must occur at
one end of the first edge, again giving distance sum at most one.
An edge and a triple share at least four, of which two occur at
the same vertex of the triple, also impossible.

Two triples would use all five labels each, with two labels at
each end and one in the middle. A pair at a common end of one
must split across the ends of the other. Thus the four end labels
are the same in the two triples. Among them there is a pair on
opposite ends in both triples, giving distance sum four.
Finally two singletons can share at most one label. Three
singletons would require at least \(3\cdot3-3=6\) distinct labels.
Consequently there are at most three vertices off the root, as
claimed.

## Hand constructions at widths three and four

The bound 16 is sharp. The analogous bound at width four must
be at least 32. Here are direct tree decompositions by elimination,
including for the 180-vertex [carving-width example](../shore_push/WidthFourWithTriangles.md).
The latter reference gives a different width parameter, so the
treewidth check is included explicitly.

Use a triangle \(T_3\) with three marked vertices. Build \(T_7\)
from two triangles by the two-join operation in the induction. Build
\(T_{15}\) from two copies of \(T_7\), using the two free marks
of each for the joins. These have distance three in \(T_7\):
they lie in opposite triangles, and neither is incident to either
join. The two free marks of \(T_{15}\) have distance five. Indeed
the free mark of either child for this construction is its middle
mark, at distance two from either joining site. Each other mark
pair in \(T_{15}\) has distance at least three. Any cycle crossing
the joins uses both and has length between five and seven in
\(T_7\), between nine and fifteen in \(T_{15}\). In particular
neither graph contains a cycle of length 4, 8 or 16.

Say a marked graph can be eliminated at width \(w\) if each of
its three marks can independently be left exposed or given one
edge to an exterior anchor. The three boundary sites, one exposed
mark or exterior anchor per position, are distinct and stay until
the end. All other vertices must admit an elimination order with
at most \(w\) later neighbors per vertex, filling its surviving
neighbors to a clique at each step. We may freely fill the final
boundary triangle.

Both \(T_7\) and \(T_{15}\) have this property at width three.
It suffices to expose all three marks. After the interior is
eliminated, any mark intended to be replaced by an outside anchor
can itself be eliminated with its two fellow boundary vertices
and that anchor. For \(T_7\), the four unmarked vertices form a
path. Eliminate the two ends first, then the middle two. Each
of the middle two sees the other, its triangle's exposed mark
and the exposed middle mark after the first two eliminations.
For \(T_{15}\) eliminate the first \(T_7\) with boundary its
free mark, the middle mark of \(T_{15}\), and the far end of
the single joining edge. Leave that far end exposed in the
second \(T_7\), together with its free mark, with the middle
mark of \(T_{15}\) as its third anchor. Eliminate the second
interior and then the far end, which now sees only the three
outer marks.

In \(K_4\) replace three vertices with copies of \(T_{15}\),
one mark per incident edge. Leave the fourth vertex \(x\)
unchanged. This is cubic. A cycle using inter-copy edges projects
to a triangle or quadrilateral of \(K_4\), because every visited
copy uses exactly two of its three joining edges. Even a triangle
through \(x\) has length at least \(3+3+3=9\). Thus the first
possible dyadic is 16. For the width, eliminate the copies in
order, keeping exposed in each copy the marks formerly adjacent
to earlier copies. Those going to later copies or \(x\) still
use outside anchors. The resulting graph has just \(x\) and
the three exposed ends of edges between copies, so the width
is at most three. The theorem supplies 16.

Now build \(T_{45}\) from three copies of \(T_{15}\) around a
triangle, using a single edge per side and the two marks at
distance five in each copy. Leave the third mark of each as a
mark of \(T_{45}\). Any new cycle has length at least
\(3+3\cdot5=18\). Length 32 occurs because the three internal
paths independently admit the full interval \([5,14]\).
Two marks of \(T_{45}\) have distance at least seven, from
the two end passages of length at least three and a joining edge.

This piece can be eliminated at width four. Leave all three marks
exposed. Eliminate the three copies in order, again retaining just
those additional ends which led to earlier copies. The remaining
six vertices are the outer marks \(a,b,c\) and three additional
sites \(p,q,r\) from the links between the first and second,
first and third, and second and third copies respectively.
The only needed fill triangles are
\(\{a,p,q\},\{b,p,r\},\{c,q,r\}\).
Each additional site has degree four. Eliminate one, then the
other two with at most four later neighbors. This proves the
claim with arbitrary boundary choices as well.

Replace all four vertices of \(K_4\) by \(T_{45}\). As above,
cycles using the joining edges have length at least
\(3+3\cdot7=24\). The resulting cubic graph has no cycle of
length 4, 8 or 16 and has a 32-cycle. Eliminate the copies in
order with the same convention. The six remaining sites correspond
to the six \(K_4\) edges and are adjacent only for edges with
a common end, so each has at most four neighbors. After one
elimination just five sites remain. This proves treewidth at most
four, hence exactly four by the width-three theorem.

## A sharp width-four subclass with a prescribed vertex

For **Klee graphs**, obtained from \(K_4\) by repeatedly replacing
a cubic vertex by a triangle, the width-four bound 32 also has
a short upper proof. In fact on more than sixteen vertices there
is such a dyadic cycle avoiding any one prescribed vertex. The
180-vertex example belongs to this class.

Start a three-port graph with a singleton, allowing all three
ports at that vertex. An operation puts three such graphs around
a triangle, using one edge per pair, using two different ports
of each child and retaining the third. Every such graph can be
eliminated at width four with the three external anchors kept.
To see this for nontrivial graphs, repeat the argument for
\(T_{45}\) inductively. A singleton child simply stays as its
own exposed mark and all earlier or later incident links use
that site. More explicitly, the six-site pattern with triangles
\(\{a,p,q\},\{b,p,r\},\{c,q,r\}\) identifies the later endpoint
of each inter-child link with the later child's exposed mark
when that child is a singleton. Here \(a,b,c\) are exposed
throughout, and a singleton retains its outgoing links to
later children. The surviving internal sites have at most four
neighbors, and at most five sites remain after the first is
eliminated. A triangle replacement can realize any such graph
at a vertex with three outside incidences, by first replacing
that vertex and then expanding its three children.

For every vertex \(x\) of a Klee graph \(G\), the graph \(G-x\)
is of this form, with ports at the three former neighbors.
Induct over the last triangle replacement. If \(x\) is outside
that triangle, replace the corresponding singleton leaf in the
previous construction. If \(x\) lies in the new triangle, take
the old graph minus the replaced vertex and use it together
with the other two new vertices as the three children.
In particular all these graphs \(G\) have treewidth at most
four. Expose the three marks of \(G-x\), keep \(x\), then
finish on four vertices.

If a three-port graph of this form avoids \(4,8,16,32\), the only
possible orders are \(1,3,7,15\), with the same length intervals
as in the shell table. Inductively a cycle visiting all three
children gets three edges plus the sum of their three intervals.
For clarity, the largest child order gives the following tests.

* With a child of order fifteen, the lower endpoint of this sum
  including the three edges is at most sixteen unless all three
  children have order fifteen. The upper endpoint is at least
  seventeen. In the exceptional triple the interval is \([18,45]\).
* With largest order seven, one such child and two smaller ones
  give an interval containing eight. Three such children give
  \([12,21]\). Two such children and a triangle give \([10,17]\).
  Only two sevens and a singleton remain, and both joins inside
  the sevens must use pairs lacking length two, to avoid eight.
* With largest order three, one triangle and two singletons
  give \([4,5]\), and three triangles give \([6,9]\).
  Two triangles and a singleton are possible. Three singletons
  give the starting triangle.

Thus the new graphs are exactly the triangle and the two-join
constructions already checked in the induction, with all the
claimed intervals. Applying this to \(G-x\) proves the avoidance
assertion for orders above sixteen. At orders \(4,8,16\), if
\(G-x\) itself has no listed cycle, every pair of marks admits
a path of length \(2,6,14\), respectively. Closing with two
chosen edges at \(x\) proves the bound in these cases too.
