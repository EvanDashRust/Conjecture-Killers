# A larger end separated from both exits costs two

Use the disjoint-mark case of the [smallest critical graph](smallest_critical.md).
At a terminal \(s\) with at least three marks take the
[larger end](weighted_first.md) at the nearest separating
pair \(x,w\), with neither exit marked on this side.
Omit the pair resources. With the usual notation
\(f_i,F_i,U_i\) for short clean, long clean and long
unrestricted lengths and \(Z=f_x+f_w\), we have
\[
             \Psi=U_x+U_w-2Z\ge3,\qquad
             \Phi=\max U+\min F-2Z\ge2 .
\]
Thus \(O\ge2\). An important extra hypothesis here compared
with a general weighted first interval is that **every mark
has degree two in the core** by size minimality. This limits
its neighbors even inside a single block.

## The unrestricted sum

Use the [two traversals and reservation](weighted_strict.md#two-unrestricted-lengths)
of orders \(x,d,w,c\) and \(w,c,x,d\). If \(\Psi\le2\)
then the two arm surpluses, two reserved lengths and total
excess on the other four channels sum to at most four.
In particular the surpluses sum to at most two. A nonbare
arm has minimum at least eight by the nine-edge spread.
If only one is bare, the reserved channel to it costs at
most two, so the corresponding short exit length is at
most three. The other mark's channel to this exit, among
the four unreserved channels (one of each type), therefore
has excess at least six. If both are nonbare, the reserved
channels are edges and the other four channels tight, giving
a square as in the cited calculation.

For two bare marks put \(z=f_x-1,p=f_w-1\). Both are positive.
Counting all six channels with multiplicities gives
\[
           2\ge\Psi\ge z+p-2+[z=1]+[p=1]
\]
since two bare marks cannot both see one exit. Hence
\(z,p\in\{1,2\}\), with equality throughout. The repeated
channels \(xd,wc\) have lengths \(z,p\) and the other
two channels \(xc,wd\) have length two. Each length-two
channel is unique by square exclusion. The two charts
therefore make a cycle of length \(4+z+p\). The only
possible collision not already ruled out within a chart
is between the interiors on \(xc,wd\), a common neighbor
of the two bare marks. This too gives a square.
Both values two give an octagon. Otherwise say \(z=1\).
Going around the cycle to avoid \(xd\), then adding the
bare arm at \(d\), gives length \(5+p\) to \(x\),
above its tight value \(1+z+2+p\). This proves the
unrestricted bound.

## When the shorter clean maximum is small

Assume \(\Phi\le1\), naming \(x\) to minimize \(F\).
Use the notation and inequalities (2),(3) of
[the first-exit comparisons](critical_first_bias.md#crossings-with-one-incoming-clean-path).
In particular
\[
 B=F_x-f_x+1,\quad r_i=B-a_i\ge\sigma_i,\quad
 z_i=f_x-a_i,\quad p_i=f_w-a_i ,
\]
where arm \(i\) has minimum \(a_i\) and surplus \(\sigma_i\).
Every nonbare arm requires \(B\ge a_i+\sigma_i\ge10\).
Write \(S_i\) for the longest path from \(x\) to mark \(i\)
avoiding \(w\) in the region before adding arms. Then
\(S_i\le z_i+r_i-\sigma_i\). Any traversal \(x,d,w,c\)
with excess \(e\) over \(z_d+p_d+p_c\) gives
\[
    2r_d-r_c+\sigma_c+e\le3,\qquad
    S_d\le z_c+3-\sigma_c-\sigma_d-e .                     \tag{1}
\]
Let \(J\) be the connected trimmed graph after removing \(w\),
retaining \(x\) and all marks, as in
[the branch construction](weighted_first.md#branches-after-removing-the-other-exit).
Contacts to \(w\) outside \(J\) are edges or two-contact
pieces with spread at least nine and maximum at least eleven.

### A single block

If \(J\) is 2-connected, take the selected chart marks
\(c,d\). They cannot be adjacent. Each is doubled in a
chart, so already needs two distinct neighbors other than
the other mark. A two-fan gives an \(x,d\) path through
\(c\) of length at least \(z_c+2\). Hence (1) gives
\(\sigma_c+\sigma_d\le1\). At least one arm is bare.
For clarity the [single-block bounds](critical_first_bias.md#direct-contacts-for-the-remaining-cases)
give \(r_c\le r_d+1-\sigma_d\) and
\(r_d\le4-\sigma_c-\sigma_d\). Thus \(B\le6\) and
all arms are bare. Now \(r_i=B-1=r\le3\) by (1).
Every \(x\)-to-mark length is in \([z,z+3]\) with
\(z=f_x-1\).

Each mark \(c\) has a nonadjacent mate \(d\), since it
cannot have two marked neighbors by square exclusion.
Any \(x,d\) path through \(c\) costs exactly \(z\) up
to \(c\), then three, as a two-edge passage would also
give a square through \(s\). The two neighbors of \(c\)
on this path cannot be marked. The predecessor is reached
too soon, and the successor would be two edges from \(d\).
Hence **no two marks are adjacent**. Applying this argument
to every pair gives paths of length three between all pairs.

For any three marks, fix one such path per pair. At each
mark the two paths leave by the same neighbor. Indeed if
the first neighbors differ, the interiors cannot intersect.
A first neighbor of one cannot also be the penultimate
vertex of the other by the two-edge prohibition, and equal
penultimate vertices would likewise join the other two marks
in two edges. No intermediate vertex is marked. The resulting
six-edge path closes through \(s\) to an octagon. Thus
the three neighbor sites form a triangle, since each
three-edge path joins two of them by an edge.

Take the original \(x,d\) path via \(c\) as the chosen
\(c,d\) passage, and choose a third mark. Its neighbor
in this triangle is absent from the initial \(z\)-edge
path to \(c\), since it is distinct from the predecessor
of \(c\) (two-edge prohibition) and at distance at least
\(z-1\) from \(x\). Using the two-edge detour on the
triangle now gives length \(z+4\), impossible.

### Multiple blocks with the exit in a leaf

First suppose there is just one leaf whose interior misses
\(x\), so \(J\) has two leaves. Let \(C\) be the one
away from \(x\). Use the [exit-leaf calculation](critical_first_bias.md#direct-contacts-for-the-remaining-cases)
with a traversal \(x,d,w,c\) from marks in the two
leaf interiors, \(c\) in \(C\). It gives
\[
                      r_d-r_c\ge -1+\sigma_c+\sigma_d .
\]
If both are nonbare then \(r_d\ge r_c+1\), violating (1)
since \(r_c\ge1\). A bare \(c\) and nonbare \(d\)
force \(r_d\ge r_c\), hence by (1)
\(B=r_c+1\le4\), contrary to \(B\ge10\). If \(d\) is bare then
\(r_d\ge r_c\) and (1) gives \(B\le4\). Thus all
arms are bare and \(r=B-1\le3\).

All contacts in the interior of \(C\) are direct.
Indeed the same exit-leaf calculation permits any such
contact in a traversal \(w,c,x,d\). Its total excess
over \(p_c+z_c+z_d\) is at most \(3+f_w-f_x-r\le6\)
by (3) and the short bias bound there. A nonedge contact
could be varied by nine.

### Two or more leaves away from the exit

For any two marks \(c,d\) in distinct such leaf interiors,
(1) applies in both orders with arbitrary contacts in those
interiors by [the leaf argument](weighted_first.md#two-leaf-blocks-away-from-the-chosen-exit).
Thus both \(r_i\le3\), every such traversal has excess
at most six, and all these contacts are direct. If any such
mark is bare then \(B\le4\) and all marks are bare.

Otherwise \(r_c,r_d\ge1\) and
\(2r_d-r_c,2r_c-r_d\le2\), so both equal the same
\(r\) of one or two. This holds across all those leaves.
All these surpluses equal one by (1) and \(\sigma_i\le r\).
Their minima coincide and the spread of the clean
\(x\)-to-mark lengths is at most one. Each such leaf
interior contains a single mark. For \(r=1\) a second
mark would violate rigidity by a two-fan from the junction
through one mark to the other. For \(r=2\) every traversal
in (1) is tight. Yet one could use, as final channel, a
path from \(w\) to one mark through the other staying
in that leaf interior after the contact, and also stop at
the first mark, contradicting tightness. To see the latter
choice explicitly, the same fan gives adjacency between
the two marks by spread one. Reach either first in the
connected leaf interior and then take their edge.

Every internal bivalent of a leaf block off the mark
and junction sees \(w\). Thus by [width one](apex_width_one.md)
the leaf is a bridge or a triangle, with only bridges at
\(r=1\). Two bridges give equal surplus-one siblings with
a two-edge route via \(w\), [impossible](weighted_strict.md).
At \(r=2\) a bridge and a triangle require different tight
\(p_i\), one and two, since the mark of a triangle already
has two core neighbors. So take two triangles with marks
\(c,d\), junctions \(v,u\) and third sites \(h,j\).
The edges \(hw,jw\) prohibit \(v=u\). Every \(x,u\)
and \(x,v\) path costs exactly \(z_c-1\), by the two
possible continuations in the respective triangle and
the bound of one on spread. Thus an \(x,u\) path avoids
\(v\). Continue it by \(u,d,j,w,h,v,c\) to violate
tightness on the last channel. This excludes the nonbare
alternative.

## Reattaching the terminal

In the remaining multiple-block cases all arms are bare
and \(r=F_x-f_x\le3\). The leaf \(C\) away from \(x\)
has only direct contacts in its interior. We first bound
\(f_w\). A bridge gives \(f_w=2\). For a nonbridge let
\(v\) be its junction. With a single mark \(c\) in
its interior take \(C\) with ends \(v,c\). With multiple
marks add \(s\) and its edges to just these interior
marks, taking ends \(v,s\). Both choices are 2-connected
and their terminal path spreads are at most \(r\) by
prepending a fixed \(x,v\) path and, if required, appending
\(cs\). Each internal bivalent sees \(w\) by the degree
condition and the direct contacts.

By [width three](apex_width_three.md) in each listed graph
either end can reach a required contact within two edges
avoiding the other end. For T or A one edge suffices, and
for B, C, D the spread is at least two. Thus
\(f_w\le4\), with \(r\ge2\) if \(f_w=4\).
The traversal \(w,c,x,d\) from the fixed charts gives
\[
       f_w+2f_x-2\le U_w\le f_x+2f_w+1-r .
\]
Hence \(U_x\le3f_w+4-2r\le13\).

Now join \(s\) to all marks in \(J\) to obtain \(Q\).
This is 2-connected. After deleting a site of \(J\)
each remaining component meets a mark, since otherwise
it must contain \(x\) by trimming, and the deleted site
together with \(w\) would separate the marks from both
exits. This argument also covers a deletion of \(x\),
since the exceptional component then cannot occur.
Deleting \(s\) leaves \(J\) connected.

If any bivalent \(h\) of \(Q\) off \(s,x\) lacks the
edge to \(w\), it has a nonedge contact there. There is
a different contact site off \(s,x\) by the two channels
at \(w\) in its doubled chart. Indeed their last segments
outside \(J\) must leave it at distinct sites since the
channels are internally disjoint with distinct starting
marks and avoid \(x\). Use these contacts as an ear
through \(w\), with the first transit at its maximum.
In the resulting 2-connected graph some simple \(s,x\)
path uses this ear. Its cost is at least
\(1+11+1+1=14\), impossible.

Thus the width-three classification applies to \(Q\)
itself, since its \(s,x\) lengths are the clean lengths
at \(x\). Every listed graph has degree two at both
ends, whereas \(s\) has at least three marks. This final
contradiction proves the two-unit estimate.
