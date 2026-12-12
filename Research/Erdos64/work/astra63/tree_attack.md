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
