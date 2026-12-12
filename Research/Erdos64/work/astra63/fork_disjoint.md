# A first disjoint interval with two bare arms

Use either a block of excess one from [the serial fork](fork_blocks.md)
or the [single-block case](repeat_gap.md), or the same local setting.
Suppose a disjoint interval \(E\) is the first step, with bare
edges from \(s\) to its two input marks \(c,d\). Include no
pair resources at either end of \(E\). Use the half-weights
of [transport with missing lengths](gap_transport.md) on the
prefix consisting of these two edges and \(E\). Write a hat
for \(M_{1/2}\), and use unhatted letters for actual lengths.

**Claim.** We have \(\widehat\Phi>4\).

Here are the local hypotheses. We use the
[disjoint interval properties](disjoint_core.md#the-intervals),
so \(E\) is connected, no separator of order at most two
between sides exists other than whole sides, and every
component after one deletion meets both surviving sides.
Every vertex off the ports has degree at least three
in \(E\), and \(c,d\) have degree at least two in \(E\)
since no input rung is present. There is no edge \(cd\).
Use simplicity and absence of squares and octagons in the
prefix. For any private two-contact graph used below, with
nonempty interior, minimum degree three there, and 2-connected
completion by the contact edge, use spread at least nine
and maximum at least twice minimum minus one. These follow
by the [block comparison](fork_blocks.md#inside-any-block-of-excess-one)
with the margin and spread nine. They use only the degree
and completion assumptions and the order limit, not the
specific surplus of the enclosing graph.

## The small clean range

Suppose the claim fails. Let \(x\) minimize the adjusted clean
maximum, with \(w\) the other exit. Set
\[
 f=f_x,\quad p=f_w,\quad j=F_x-f,\quad
 g=\widehat F_x-f,\quad W=\max(\widehat U_x,\widehat U_w).
\]
A clean path to one exit avoids the other. We have
\[
                   W\le f+2p+4-g.                          \tag{1}
\]
Name the inputs so that [charts](chart_ports.md) give
both traversal orders \(x,d,w,c\) and \(w,c,x,d\).
The first costs at least \(f+2p-3\) in \(E\), the
second at least \(2f+p-3\). Append one arm in each.
Thus \(g\le6\) and \(f\le p+6-g\).

The clean length set at \(x\) has the following possibilities
by the half-penalty rule, with both extremes present.

| \(j\) | Lengths contained in | \(g\) |
|---|---|---|
| 0 | \(\{f\}\) | 0 |
| 1 or 2 | \([f,f+j]\) | \(j+7/2\) |
| 3 | \(\{f,f+3\}\) | 5 |
| 4 | \(\{f,f+4\}\) | 4 |
| 4 | \(\{f,f+1,f+4\}\), all present | 6 |

Indeed a deficit one or two from the actual maximum
costs \(7/2\), and without those a deficit three, five
or six costs two.

For \(j\ge3\) we also have **\(p\ge4\)**. Otherwise (1)
gives \(W\le3p+10-2g\le11\). The prefix is 2-connected
by the deletion property of \(E\), and both exits have
degree at least two by the charts. The [spare theorem](spare.md)
applies to \(s,x\) with spare \(w\). Its triangle is too
small. Hence \(U_x\in\{6,7\}\) and has a predecessor, so
\(W\ge9.5\). At \(g\ge5\) the displayed upper bound is at
most nine. At \(g=4\), \(f+4\le U_x\le7\), so (1)
again gives at most nine.

## Contacts and exact traversals

Use [the trimmed graph](weighted_first.md#branches-after-removing-the-other-exit)
\(H\) inside \(E-w\) supporting \(x,c,d\). After any
deletion every component contains a surviving one of
these three sites. Any contact from a site of \(H\)
to \(w\) is an edge or a passage through a discarded
component. Its minimum \(k\) and maximum \(T\) satisfy
\(T\ge2k-1\), with spread at least nine in the nonedge
case. Contacts from distinct sites have disjoint interiors.
An internal bivalent of \(H\) off the three sites needs
a contact to \(w\).

Consider any simple traversal of order \(x,d,w,c\)
or \(x,c,w,d\). Its excess above \(f+2p-3\)
is at most \(6-g\) by (1), so both contacts are
direct. Otherwise independently replacing a nonedge
contact by its extreme choices gives two traversals
differing by at least nine.

For \(j>0\) **all these traversals have the same excess**.
To see this, let a traversal's excess be \(r\). For \(g=6\)
we are done. At \(g=5\) or \(9/2\) we first have
\(r\le1\). At \(g=11/2\) we have \(r=0\).
At \(g=4\) we have \(r\le2\). If two traversal
lengths differ by one or two, their two-element
family, extended by the bare edge, has adjusted
maximum at least \(f+2p-2+1+7/2\), violating
(1) for \(g\ge4\). So all traversals have the
same length.

## Two leaves away from \(x\)

Suppose two leaf blocks have interiors missing \(x\).
Each has one mark off its junction. Call them \(C,D\),
with marks \(c,d\) and junctions \(u,v\). By the
[two-leaf construction](weighted_first.md#two-leaf-blocks-away-from-the-chosen-exit)
we have traversals in both orders. In fact each
contact in either leaf interior can be used. For
instance to start \(x,d,w,c\), reach \(v\) and use
a path in \(D\) from \(v\) through \(d\) to a
contact site, allowing the site \(d\) itself.
Take this contact to \(w\), then any contact back
to \(C-u\) and reach \(c\) there. Thus every such
contact is direct.

If \(j=0\), the mark-to-junction lengths in each
leaf are rigid by taking a fixed prefix. Both leaves
are bridges by [the common-neighbor lemma](rigid_routes.md),
since all internal bivalents off the two specified
ends see \(w\) directly. Thus \(c,d\) both see \(w\),
giving a square with \(s\).

Now \(j>0\). We show that \(C\) is a bridge or
a triangle. Keep \(C-u\) with \(w\) and all
its edges to \(w\), calling the result \(J\).
It is connected and all \(c,w\) paths in \(J\)
have the same length by the freedom in the last
part of the traversal. There are no components hanging
off the block chain between \(c,w\) in \(J\). Indeed
such a component attaches at one site \(a\ne w\),
since \(J-w\) is connected. It must also see \(u\)
in \(C\) by the leaf-block property. Its only outside
contacts are \(a,u\) since any contact to \(w\)
would have been an edge included in \(J\).
The piece with these two contacts has 2-connected
completion by \(au\) by 2-connectivity of \(C\).
Its spread of at least nine lifts to \(u,c\)
lengths by following a fixed \(a,c\) route in
\(C-u\) outside the component. This contradicts
\(j\le4\) by starting with a fixed \(x,u\) route.
Here the claim is immediate if \(C\) is a bridge.

Any nonbridge block of \(J\) has rigid paths
between its chain ends. Its internal bivalents
must all see \(u\) directly. This is impossible
by the common-neighbor lemma. Thus \(J\) is a path.
Its sites other than \(w\) all see \(u\),
which follows at \(c\) by degree two or more in a nonbridge
\(C\), and at every internal site by degree three.
Three consecutive such sites would give a square.
This leaves exactly a bridge or a triangle, as claimed,
and similarly for \(D\).

If both are bridges, \(c,w,d,s\) form a square.
Otherwise a shared junction gives a square through
the two sites seeing \(w\). For distinct junctions,
take the first junction reached from \(x\), avoiding
the other. The traversal using this first leaf then
the second can be lengthened by one if the second
is a triangle, by using its junction on the last leg.
If just one leaf is a triangle, both junctions can be
reached first since in either order the traversal
from \(x\) to the corresponding junction followed
by the short mark edge, the two contacts and the
last leg has length equal to that initial distance
plus four. Equality of traversal lengths forces equal
junction distances. This finishes the two-leaf case.

## Paths through both marks

The remaining \(H\) is one block, or a chain with \(x\)
and one mark in the same leaf interior. Indeed a leaf
interior containing \(x\) needs a mark, since otherwise
its junction and \(w\) separate the two sides of the
interval. Thus there is an \(x\)-to-mark path through
the other mark by a fan, using the chain in the latter
case. In this section name the marks in the order
\(x,c,d\) on such a path. Its last leg from \(c\)
to \(d\) can cost neither one nor two, since there is
no edge \(cd\) and length two closes a square at \(s\).
Both the prefix and the whole path give clean lengths
on adding one. Consequently \(j\ge3\) and the last
leg costs three or four.

**A four-edge leg is impossible.** In this case the
prefix to \(c\) costs \(f-1\) and the leg is
\(c,y,v,z,d\). Any replacement of a part of the leg
by a path internally disjoint from the whole chosen
path must have the same length as the replaced part.
Indeed for a new last leg at least three, length three
would give clean length \(f+3\), absent when \(j=4\).
Also, no path from \(y\) or \(z\) otherwise disjoint
from the chosen path can reach its prefix strictly
before \(c\). Following that prefix and then this path,
the two directions to the marks give clean lengths
differing by two, impossible.

Thus an extra edge of \(H\) at \(y\) must lead to
an alternative \(y,v',z',d\), internally disjoint
from the chosen path. To see this, follow it to first
return, possible since no component after deleting
\(y\) lacks all three sites \(x,c,d\). There is no
parallel edge, and a replacement of a two-edge segment
would give a square. The same applies at \(z\), with
the order on the leg reversed.

In the presence of this alternative at \(y\), both
\(v,v'\) are bivalent in \(H\). Indeed follow any
further incidence at \(v\) to first return to the
union. A return to the prefix strictly before \(c\)
is impossible by using \(v,z,d\) and \(v,y,v',z',d\),
differing by two. Return to the original leg cannot
replace a segment of length one or two. Return at
\(v'\) would lengthen the four-edge leg via
\(y,v,\ldots,v',z',d\), and at \(z'\) it would
either lengthen the leg or give the square
\(y,v,z',v',y\). The same proof applies to \(v'\).
In the reflected case the argument is identical,
using the mark \(c\) for the two lengths differing
by two. Hence either \(y,z\) are both bivalent
or two alternative middle sites are bivalent.

Take contacts at the resulting two sites, with
minima \(k_1,k_2\) and maxima \(T_1,T_2\).
For \(y,z\), go from \(x\) to \(c\) on the prefix
and then \(c,y,\ldots,w,\ldots,z,d\). This gives
\[
 U_x\ge f+2+T_1+T_2,\qquad p\le2+\min k_i .
\]
For alternative middle sites use one to enter \(w\)
and the other to leave, retaining two edges of the
leg on each side. Thus now \(U_x\ge f+4+T_1+T_2\)
and \(p\le3+\min k_i\). All these are physical paths.
In both cases (1) and \(g\ge4\) give
\(T_1+T_2\le 2\min k_i+2\). This is impossible for
a nonedge contact by spread nine and \(T_i\ge k_i\).
Two direct contacts close a square through the
common neighbor.

**A three-edge leg when \(j=3\).** Write the leg
\(c,y,z,d\). Both \(y,z\) are bivalent in \(H\).
A return from either to the prefix before \(c\)
would give two clean lengths differing by one,
whereas the clean lengths are just \(f,f+3\).
A return within the leg would have to replace a
one- or two-edge segment by one of equal length,
impossible. Using the two contacts now gives
\(U_x\ge f+2+T_1+T_2\), \(p\le2+\min k_i\),
so again both contacts must be edges. The detour
through \(w\) gives \(f+4\), one longer than
the original \(f+3\). The adjusted maximum is
therefore at least \(f+4+7/2\), violating (1)
with \(p\le3\) and \(g=5\).

## A three-edge leg when \(j=4\)

Here the clean lengths are \(f,f+1,f+4\),
\(g=6\), and every traversal has zero excess.
The preceding argument excluded every four-edge leg
in either input order. Here \(p\ge4\).

First suppose \(H\) has two leaves with \(x\) in
one leaf interior, say with \(c\), and \(d\) in
the other. Every \(x,c,d\) path has last leg
of length three. In particular the far leaf from
its junction to \(d\) has only one length, at most
two, by fixing the approach through \(c\).
It is a bridge, since two independent routes of
length two would give a square. Thus \(d\) is
a leaf of \(H\). Every contact there is direct:
in the chart starting at \(x\) through \(w\)
between the marks the \(d,w\) channel can be made
to use any such contact. In fact a traversal starting via \(d\)
would need to use that contact after reaching \(d\),
and one ending at \(d\) reaches it either by the
contact or through its junction. In the latter case
replace the whole final channel by the contact at
\(d\), freely varying its length. This is possible
since its private interior cannot have been used
elsewhere in the traversal. Thus \(p\le2\), impossible.

Now \(H\) is a single nonbridge. Name the marks so a
chart starts in order \(x,d,w,c\). A fan supplies
a path \(x,\ldots,c,y,z,d\) in \(H\), since the
last leg through both marks must have length three.
Its prefix to \(c\) costs \(f\), since extending
by three takes a clean length from \(f+1\)
to \(f+4\).

The first chart leg \(P\) has length \(f-1\).
It must end via \(z\) and avoid \(y\). Indeed if
it missed both sites, extending by \(d,z,y,c\)
would give forbidden clean length \(f+3\).
It cannot use \(c\) by minimality, and meeting \(y\)
would give a shorter route to \(c\) via \(yc\), since
\(yd\) is absent by the square test through \(c,s\).
On reaching \(z\) it must immediately end at \(d\).

Write the two further legs of the chart as
\(Q\) from \(d\) to \(w\) and \(R\) from \(w\)
to \(c\). Both cost \(p-1\). The site \(y\)
cannot be on \(Q\), since \(y,c\) is an edge
and the suffix of \(Q\) from \(y\) would need
at least \(p-2\) edges. This would require
\(dy\), giving a square with \(s,c\).
If \(y\) were also absent from \(R\), one could
follow \(P\) to \(z\), go to \(y,c\), then take
\(R,Q\) backwards, increasing traversal length
by one. Thus \(y\) is on \(R\), immediately before
\(c\) by shortest length.

### The component at the last mark

Number \(P\) from \(u_0=x\) through \(u_{f-2}=z\)
to \(u_{f-1}=d\). Let \(A\) be the component
containing \(c\) after deleting \(P,y,w\) from
\(E\). At least one \(u_i\) with \(i<f-2\)
sees \(A\), by last contact with \(P\) on the
prefix of \(x,\ldots,c,y,z,d\).
For every such \(i\), **all** \(u_i,c\) paths
through \(A\) have length \(f-i\). Indeed
prefixing them by \(P\) to \(u_i\) gives an
\(x,c\) path extendible by three to \(d\).

The site \(d\) cannot see \(A\), since one could
follow \(P\) and continue to \(c\) through \(A\).
This would give a path through both marks with
last leg four, already excluded. Length one is
excluded by absence of \(cd\), and no other
positive difference from the shortest clean
length is available.

Nor can \(z\) see \(A\). Any \(z,c\) path via
\(A\) would cost one, two or five by prefixing
\(P\) to \(z\). One gives a square through
\(d,s\), two a square through \(y\). If the length
is five, link \(u_i,z\) to \(c\) via \(A\)
with the two paths sharing just a common final
segment of length \(r\), possibly zero. Such
paths are obtained by taking a tree in \(A\)
and one edge from each site. Go from \(x\) to
\(u_i\) and through this tree to \(z\), then
to \(d\). The clean length after adding the
bare edge is \(f+7-2r\). This must be \(f+1\),
so \(r=3\). But then the same approach to \(z\)
avoids \(c\), allowing \(z,y,c\) in place of
\(z,d\), at forbidden clean length \(f+2\).

There is only one earlier site \(u_i\) seeing
\(A\). Otherwise choose \(i<j<f-2\) and use
the same tree construction with common tail
of length \(r\). Switching from \(u_i\) through
the tree to \(u_j\) and following the rest of
\(P\) gives clean length \(f+2(f-j-r)\).
The parenthesis is positive, so the length must
be \(f+4\), giving \(r=f-j-2\ge1\).
Again the approach to \(z\) avoids \(c\), so
extending by \(z,y,c\) is too long.

Finally \(w\) cannot see \(A\). The leg \(Q\)
misses \(A\), since it avoids \(y\), cannot use
another site of \(P\), and \(d\) does not see
\(A\). Thus a last leg from \(w\) to \(c\) via
\(A\) could replace \(R\) and would miss \(y\),
which was impossible.

### A rigid chain

Keep \(A\) with \(u_i\) and its edges to \(A\).
The \(u_i,c\) lengths are rigid at \(f-i\ge3\).
No component can hang off this chain at a site
\(a\). Indeed each such component must see \(y\)
by the deletion property in \(E\), since \(A\)
has no other contacts besides \(u_i,y\).
Take the component and its edges to \(a,y\).
It has 2-connected completion by \(ay\), since
a part stranded by one deletion away from the two
surviving contacts would have no exit in \(E\).
All interior degrees are retained. Its transit
spread at least nine lifts to clean lengths by
following \(P\) to \(u_i\), a prefix of a
\(u_i,c\) chain path to \(a\), the transit to
\(y\), and \(y,z,d\), then adding the bare arm.
This contradicts \(j=4\).

Every nonbridge block on the chain has rigid
paths between its ends. Its other bivalents must
see \(y\) directly, impossible by the
[common-neighbor lemma](rigid_routes.md).
The chain is therefore a path. Its internal
site just before \(c\) must see \(y\). But
taking that edge and continuing by \(y,z,d\)
instead of the last edge to \(c\) gives clean
length \(f+3\), impossible. This finishes the
last case and proves the claim.
