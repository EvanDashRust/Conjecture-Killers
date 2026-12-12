# A step through two disjoint marked edges

**Written theorem.** Let \(F\) be a finite simple 3-connected
graph with two disjoint marked edges. Suppose deleting just
those two edges leaves a graph \(W\) with no simple cycle
of length four or eight. Then there are two simple cycles
using both marked edges whose lengths differ by one or two.

The statement strengthens the [gcd conclusion](../shore_push/GeneralTwoMarkedEdges.md).
It is a local step assertion. A single such pair of cycles
need not meet a power of two.

## Set-up and dependencies

Suppose there is a failure of least order and then least
edge count. Use the [boundary reductions](two_mark_boundaries.md),
in particular triangle exclusion in \(W\). Work with a minimum
total length linkage of disjoint rails \(P,Q\) in \(W\),
one from each end of the first mark to a different end of
the second. Every linkage extends to a simple cycle with
the two marks, adding two to its total.

* By [the tree result](two_mark_trees.md) there is such a
  minimum linkage with a cyclic component \(B\) after deleting
  both rails. Fix it.
* By [the block reduction](two_mark_cycle_block.md), \(B\)
  has exactly one nonbridge block \(X\), and \(X\) is
  not a cycle. Each branch attached to \(X\) is a tree
  attached by a single edge, and sees both rails.
* By [the contact bound](two_mark_contacts.md), \(B\)
  sees at least two distinct sites on each rail. By
  [the four-foot result](two_mark_four_feet.md), it sees
  at least three distinct sites on one rail, say \(P\).

A label at a site of \(X\) refers to a rail site reachable
by a direct edge or through an attached tree there. For
each rail the projected labels are present at two or more
sites of \(X\). Indeed, were all at a single site \(a\),
the component of \(B-a\) containing \(X-a\) would miss
that rail, contrary to the
[single-site branch observation](two_mark_cycle_block.md).
Approaches at distinct sites of \(X\) are disjoint except
possibly at a common rail label. They have interiors off
\(X\) and off the rails.

Call a bivalent of \(X\) **blank** if it has no projected
\(Q\) label. It has a direct \(P\) contact and no attached
tree. We will use the single-rail rim method with \(Q\)
as the labelled rail. Two facts need proof, since blanks
can now see many different \(P\) sites and several indirect
approaches can have a common \(Q\) label.

## The shape of hanging trees

We recall the [tree comparisons](two_mark_trees.md), which
test simple paths off the rails and do not require the whole
component to be a tree. View a tree at \(a\in X\) as growing
outward, counting its edge to \(a\) in distances from \(a\).
Each leaf is paired, with one label on each rail.

A tree with no branching has length at most three. Indeed
four consecutive sites from a paired leaf, each with a
contact, are impossible by those comparisons. On a branch
of length three the three contacts from the leaf inward
include
\[
                         (0,0),\quad P_3,\quad Q_1
\]
up to exchange, translation and simultaneous reflection.
In particular there are at least two different labels
on each rail.

If there is branching, choose a deepest fork \(U\), so
all its children continue as pendant arms. By
[the two-arm classification](two_mark_trees.md#two-pendant-arms)
and the [next-neighbor table](two_mark_trees.md#the-tree-of-forks),
there are exactly two such arms. Their contacts outward
include, up to the same symmetries,
\[
 \begin{array}{c|c|c}
 A &(0,0)&(1,1)\\
 B &(0,0)&P_1,\ (-2,0).
 \end{array}
\]
Here the type letter \(B\) is local to the table. The
parent of \(U\) has no contact. If that parent is still
inside the tree, it too is a fork by degree, with another
child. As in the next-neighbor table a pendant arm there
is impossible, and a branching child must itself be a
deepest fork. Its paired leaf is three steps from \(U\),
again contrary to that table. Thus \(U\) is directly
adjacent to \(a\), and this describes the entire tree.

It follows that each attached tree has a paired leaf
within distance three of its attachment.

## Blank separation

Two blanks \(v,w\) cannot be at distance one or two in
\(X\). Let \(i,j\) be their direct \(P\) indices. At
distance one they differ by three, at distance two by one,
by the [physical table](two_mark_trees.md#rules-used-below).
Choose a third \(P\) label \(k\), different from both,
based at a site \(s\) of \(X\) distinct from \(v,w\).

For adjacent blanks, approach \(v\) from \(s\) in \(X-w\),
using first the access from \(P_k\) to \(s\). Compare
ending immediately at \(P_i\) with appending \(vw\)
and ending at \(P_j\). These are two separate substitutions
of rail intervals, keeping \(Q\) fixed. Their changes
differ, with sign, by
\[
                    1+|k-i|-|k-j|.
\]
The other order is also available by 2-connectivity.
Since the two absolute gaps differ in magnitude by one
or three, one order gives a step.

Now let \(v,u,w\) be a two-edge path. A change three
is known from \(v,w\). There is no direct \(P\) label
at \(u\), since it would need index gap three to two
consecutive indices. Nor is there a tree attached at
\(u\). A paired leaf within distance three of \(u\)
would have its \(P\) index at allowed gaps to both \(i,j\)
at path distance two, three or four. In each of those rows
the last column of the physical table contains no consecutive
gaps. Hence \(s\ne u\). In the connected \(X-u\),
the sites \(v,w\) are leaves. Therefore either can be
reached from \(s\) avoiding the other. Repeat the two
comparisons, appending the two-edge path instead of a
single edge. The signed differences are
\(2\pm(|k-i|-|k-j|)\), one of which is one. This proves
blank separation.

## Short approaches to singleton labels

At a site \(a\) with exactly one projected \(Q\) label
choose a shortest approach to it, of length \(c(a)\).
Then
\[
  1\le c(a)\le3,\qquad
  c(a)=3\ \Longrightarrow\
  a\text{ has at most one blank neighbor in }X .
\]

The second assertion actually holds at every site by blank
separation. If there is no direct approach, take any attached
tree. An unbranched tree can have length at most two by
the three-contact description above, so reaching its paired
leaf and then the rail takes at most three edges. A branched
tree has a paired leaf immediately past its fork, again
giving an approach of length three.

## An exterior rim with repeated labels

We give the revised rim test explicitly. Take a cycle
\(D\) in \(X\) with at least two original sites, meaning
sites of degree at least three in \(X\). Suppose a
fixed site \(s\notin V(D)\) carrying a projected \(Q\)
label \(i\) has an approach within \(X\) to every
original site of \(D\), meeting \(D\) only there.
Prepend the access from \(Q_i\) to \(s\) to such an
approach when needed. We claim that **every actual
projected \(Q\) label on \(D\) equals \(i\)**.

Put \(h=(n-1)/2\) for odd rim length \(n\), and
\(h=n/2-1\) otherwise. If a position has an actual
label \(j\ne i\), neither of the two positions at
separation \(h\) can be original or have any actual
label different from \(j\). Indeed the two arcs with
the given approaches would give a step. The two positions
are one or two edges apart, so at least one is not blank.
It has just the actual label \(j\). Testing the arcs in
reverse shows that the initial position too has only
\(j\), and is not original. This applies at every
occurrence of \(j\), and there are at least two.

Between cyclically consecutive occurrences of \(j\),
let an arc have length \(d\). Orient it from shorter
approach to longer approach, allowing ties. Denote the
approach length difference by \(b\in\{0,1,2\}\).
An interior position at distance \(r\) from the start
offers routes to \(Q_j\) whose lengths differ by
\[
                             |d+b-2r|.
\]
If this is one or two, the position must be blank. Indeed
otherwise it has a different actual label by consecutiveness,
or is original and can use the exterior \(i\). Both
alternatives extend to simple substitutions for the same
rail interval. The approaches to \(Q_j\) are used separately.

We also have an endpoint test. If the displayed difference
is one or two at \(r=0\) or \(r=d\), **every original
site must be strictly inside the arc**. Otherwise use an
original on the complementary arc to reach that endpoint
via the complementary arc. From there compare the immediate
approach to \(Q_j\) and traversing the entire chosen
arc before the other approach. Neither endpoint is original,
as already proved. These are again simple substitutions
with a common access from \(Q_i\).

For clarity, the positions at which the displayed difference
is one or two for the small arc lengths are
\[
\begin{array}{c|ccc}
 d\backslash b&0&1&2\\\hline
 1&0,1&0&1\\
 2&0,2&1,2&1\\
 3&1,2&1,3&2,3\\
 4&1,3&2,3&2,4 .
\end{array}
\]
For \(d\ge5\) two interior positions at distance one
or two always work, violating blank separation. This also
excludes any entry of the table with two interior positions.
An endpoint entry is impossible at \(d\le2\) since at
least two originals are needed. At \(d=3,4\) the remaining
endpoint entries require all originals strictly inside
the arc and a blank at the listed interior position.
There can be at most one such arc.

All other surviving arcs have \(d=2,b=2\), with a blank
midpoint and approach lengths one and three. Two such
arcs cannot meet at an end of approach length three by
the blank-neighbor bound. Consequently there has to be
one arc of the endpoint kind. The remaining arcs form
a chain of length at most two. If two, they meet at
an end of approach length one, leaving the endpoint
arc with two length-three approaches, impossible for
\(b=0\). If one, the endpoint arc has \(b=2\) also.
At \(d=4\) its two approaches close it to a physical
octagon. At \(d=3\) its interior position \(r=2\)
is blank, giving the longer end a second blank neighbor
besides the other arc's midpoint. This final contradiction
proves the rim test.

## Obtaining a step

Apply the [nonbridge-block argument](two_mark_contacts.md#obtaining-the-rim)
with \(Q\) as the labelled rail and the revised rim test just
proved. We spell out the transfer.

Suppress bivalents of \(X\). If some bivalent \(s\)
has a projected \(Q\) label, take one such label \(i\)
with a different label at another site. Such a choice
exists since there are at least two labelled sites and
at least two distinct labels. Use the strand through
\(s\) as virtual. Parallel nonvirtual strands give a
rim with two original sites, both privately accessible
from \(s\) by connectivity after deleting the other.
The rim test allows only \(i\) on the rim, so a site
of a different label is also exterior. Repeating the
test from there leaves all subdivision sites on the
rim blank. By blank separation this is impossible, since
the strands then have length at most two, cannot both have
length two, and cannot give a triangle or parallel edges
in \(X\).

Use the [piece reduction](movable_step.md#the-piece-containing-the-switch)
after dropping any nonvirtual strand parallel to the virtual one.
In the final simple 3-connected graph \(R\) with virtual
edge \(uv\), expand every other edge into its strand to
give \(H\subset X\). The original \(s\) lies outside
\(H\), and only the poles \(u,v\) are accessible from
outside. On any peripheral cycle avoiding at least one
pole, every original site of the expanded rim is privately
accessible from \(s\), as in the cited nonbridge-block
argument. The rim test allows only \(i\) there. Every
nonvirtual edge lies on such a cycle by peripheral
decomposition. Hence a site with the other label is
outside \(H\) too, and repeating the test excludes
all labels on \(H\). All subdivision sites in \(H\)
are blank.

If no bivalent has a projected \(Q\) label, begin instead
at a virtual edge between sites with distinct \(Q\)
labels, adding this edge if absent. Every suppressed
site is already blank, so parallel strands are excluded
as above. Use the same piece reduction. The two chosen
sites now lie either outside \(H\) or at its poles.

In either case take disjoint links in \(X\) from the
two differently labelled sites to \(u,v\) by 2-connectivity.
These meet \(H\) only at their respective poles. Take
a peripheral cycle through \(u\) avoiding \(v\) in \(R\).
On its expanded rim at least one of the positions at
separation \(h\) from \(u\) is original by blank separation.
It has a private route to \(v\) in \(H\) off the rim,
by inducedness, minimum degree and connectedness of
the complement. With this route the two arcs give two
\(u,v\) paths differing by one or two. Append the
disjoint links and the two distinct rail approaches.
These give physical substitutions for the same \(Q\)
interval while keeping \(P\) fixed. This contradicts the
assumed failure and proves the theorem.
