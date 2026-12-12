# Eliminating the two terminal triangles

**Theorem.** Let \(H\) be any finite simple graph without
squares or octagons and let \(s,t\) be distinct nonadjacent
vertices such that \(H+st\) is 3-connected. Then a simple
\(s,t\) path in \(H\) has **more than twice** the length
of a shortest one.

This is a computer-assisted theorem, owing to the [short
replays](short_paths.md). The remaining proof is by
inequalities and structure. In particular the conclusion does
not rely on any bound on the order, on excluding triangles,
on excluding 16-cycles, or on cubicity.

Assume \(b\le2d\) in the notation of the [transport theorem](full_transport.md).
This forces \(d\ge10\), two weak ends, and only elementary
overlaps. At either end take the prefix through its first
disjoint cell. We have \(c_i\ge0,\ \Psi\ge2\) there.
Formula (1) of that theorem gives \(O=0\) on both sides,
thus \(\Phi=0\) as well. At a site minimizing \(F\)
the charge has to vanish, and that site's \(U\) is maximum.

## The first pair after the disjoint cell

Name this site \(x\), its mate \(w\). Write \(s,u,b_0\)
for the initial triangle with edge \(ua\) to the other
entry of the first disjoint cell \(X\), so the inputs
are \(a,b_0\) and outputs \(x,w\). We use
[the individual zero lemma](weak_zero.md) to obtain
\[
            f_w=3,\qquad U_x=Z+1,\qquad F_x=Z-1 .
\]
As \(\Psi\ge2\) this forces \(U_w=Z+1\) too.
Before this cell the short sum is three, and both entries
have clean approaches of length two. Therefore with \(G,A\)
as in the [cell estimate](cell_two.md)
\[
             2Z+2\ge4+G,\quad Z\le3+A,\quad G\ge2A+4 .
\]
All are equalities. Also \(G\ge3A\), so \(f_x=A\le4\).
Each unrestricted cross maximum is at most \(Z-1=A+2\)
by prefixing the length-two approach to its input.

If \(f_x=2\), the edge \(b_0x\) is present and \(ax\)
is forbidden by the square through \(u\). A proper path
from \(a\) to \(x\) has length at least two. Precede it
by \(s,b_0,u,a\), exceeding \(F_x=4\).

For \(A=4\), the [complementary charts](chart_ports.md)
force both matching sums to be four and all six channels to
be shortest for their types. Indeed the two long traversals
already total at least three times four. Each output is
doubled in one of the charts and thus yields a physical
\(a,b_0\) path of length the sum of the two minima in its
column. Such a path cannot have length two, five or six,
by the exterior paths of lengths two and three. Since the
column sums total eight, they are both four. But for \(f_x=4\)
the column of \(x\) requires at least \(2+3=5\).

Thus \(f_x=f_w=3,\ Z=6,\ A=3\). There is a **two-edge**
path between \(x,w\) in the cell. Indeed the two proper
minima from \(b_0\) are at least two. One matching sum is
three, and the other at most four since the two chart
traversals total at most ten. If \(a\) sees both outputs
we are done. Otherwise the row from \(a\) consists of
one and two, and both minima from \(b_0\) equal two.
Take these four shortest paths. A common interior between
the two rows would give a square via \(a,u,b_0\),
and one within the \(b_0\) row would give the required
two-edge path. With distinct interiors they form a simple
seven-cycle. The complementary path to the unit edge would
have length six, exceeding the unrestricted bound five.

In particular, measured relative to \(Z\), at **each** output
we have \(U_i-Z=1,\ F_i-Z\ge-1\). The two-edge path
between the outputs rules out any other such path on the
remaining side.

## Before the next disjoint cell

There are at least two disjoint cells by the end reduction.
If there are just two, the elementary ladder between their
inner pairs has at most five moving edges by the
[rung count](overlap_ports.md). Hence \(2d\le6+6+5\),
impossible. Take the second cell from the left, distinct
from the one used at the right end.

Consider the elementary steps before that second cell. If one
rail moves, there is no rung just after its first move since
that would give a second two-edge path across the starting
pair. The next move, if present, therefore has to be on
the other rail. At that point both unrestricted prefixes
from the starting pair can be extended cleanly on their own
rails, since both output sites are fresh. They have gained
one each, while the short sum increased by at most two.
Thus both new clean maxima are at least the new short sum.
This gives \(I\ge1\) if the disjoint cell is next. If
a further elementary move follows, the site it removes needs
a rung at the current pair by degree three. Using this rung
gives both unrestricted maxima at least one above the short
sum, so \(O\ge1\). In either case the [transport and join](full_transport.md)
gives strict detour against the right end with \(O\ge0\).

Only zero or one elementary step can therefore precede the
second cell. Normalize the incoming lengths by subtracting the
current short sum. We obtain the following lower bounds on the pairs
\((F_i-Z,U_i-Z)\):
\[
         (-1,1),\ (-1,1)
         \qquad\hbox{or}\qquad
         (-1,1),\ (0,0).
\]
In the latter case we followed the moving edge, and the
stationary unrestricted prefix is now clean. In the former
case both incoming shortest lengths are three, and an
exterior two-edge path between inputs exists.

## Equality at the second cell

Use only the stated lower bounds for the long prefixes.
Call the two input sites \(a,b\) locally, assigning
\((-h,h),(-k,k)\), respectively. Here \(h,k\in\{0,1\}\)
and \(h+k\ge1\). Let the two outputs be \(c,d\), with
\(c\) minimizing the outgoing clean maximum. Name the
inputs so that the [complementary omissions](chart_ports.md)
are \(ac,bd\), and write
\[
 u=d_{ac},\quad p=d_{bc},\quad r=d_{ad},\quad q=d_{bd}
\]
for the proper minima of this second cell.

The outgoing \(O'\) must be at most zero by (1) applied
to the remaining steps. But \(\Psi'\ge 4-h-k\ge2\)
by \(G-2A\ge4\), so \(\Phi'\le0\). At \(c\),
\[
           F'_c\ge Z+h+L_{ac},\qquad
           U'_c\ge Z-h+M_{ac},\qquad M_{ac}\ge p+r+q .
\]
Thus
\[
  0\ge\Phi'\ge c'_c\ge L_{ac}+M_{ac}-2A
                       \ge u+p+r+q-2A\ge0 .
\]
All these comparisons are equalities. In particular
\[
 u+q=p+r=A,\quad L_{ac}=u,\quad Z'=Z+A,\quad
 F'_c=Z+h+u,\quad \max U'=U'_c=Z'+q-h .
\]
With \(S_{ij}\) denoting maximum lengths avoiding the other
output only, we also obtain
\[
        L_{bc}\le u+h-k,\quad S_{ac}\le u+2h,\quad
        S_{bc}\le u+h+k,\quad q\ge u+h-k .
\]
Use the proper extension from \(b\), the two clean input
prefixes, and \(U'_d\ge Z-k+M_{bd}\ge Z-k+p+u+r\),
respectively.

**No intervening step.** Here \(h=k=1\). With equal
incoming short lengths the equality \(Z'=Z+A\) forces
\(p=u,\ r=q\), since choosing the cheaper entry in
each column cannot beat either matching sum. Both types
at \(c\) are rigid, so the [rigid-port lemma](cell_two.md#a-rigid-port-with-equal-matching-sums)
with sides exchanged gives \(ac,bc\) as edges. This
contradicts the exterior two-edge path.

**The stationary input is \(a\).** Here \(h=0,k=1\).
We have \(S_{ac}=u,\ p\le u-1,\ q\ge u-1,\ r\ge u\).
A path from \(a\) to \(c\) avoiding \(d\) cannot visit
\(b\). Indeed such a path would imply \(p\le u-2\)
since \(ab\) is absent, giving \(r\ge u+1\). No neighbor
of \(d\) could occur on **any** such \(a,c\) path.
A neighbor before visiting \(b\), or without visiting it,
gives \(r\le u\) by appending the edge to \(d\).
One at or after \(b\) gives \(q\le u-2\) by taking
the segment from \(b\) and appending that edge, since
\(cd\) is absent. Yet a path via \(b\) places \(c\)
in the last block off the junction in the block chain
from \(a\) to \(b\) after deleting \(d\). Every site
would lie on some \(a,c\) path there, including a neighbor
of \(d\). This proves avoidance. The [rigidity observation](clean_gain.md#a-rigidity-observation)
now gives \(r=1\), impossible since \(r\ge u\ge2\).

**The stationary input is \(b\).** Here \(h=1,k=0\).
We have \(q\ge u+1,\ p\le S_{bc}\le u+1\).
If \(p=u+1\), no path counted by \(S_{bc}\) goes via
\(a\), since that would cost at least \(2+u\).
Rigidity gives \(q=1\), impossible. Hence
\(p\le u,\ r\ge q\ge u+1\).

Let \(T\) be the union of all proper \(a,c\) paths,
the block chain between them in the cell minus \(b,d\).
No site of \(T\) sees \(d\), since following a proper
path through such a site and turning to \(d\) gives
\(r\le L_{ac}=u\). Take a proper \(a,d\) path.
Its last site \(v\) in \(T\) differs from \(c\).
The component \(W\) outside \(T\) in the cell minus
\(b,d\) used immediately thereafter attaches only at
\(v\). It sees both \(b,d\) by 3-connectivity of the cap.

Take a neighbor \(y\) of \(d\) in \(W\). As in the
[matching alternative](transition.md), obtain a \(v,b\)
path through \(y\) internally in \(W\), by deleting
\(d\) and using the two-fan argument there. The part to
\(y\) costs at least one, and the part from \(y\) to \(b\)
costs at least \(q-1\) by prepending \(dy\). Prepend a
\(c,v\) path in \(T\), costing at least one. This gives
\(S_{bc}\ge q+1>u+1\), the last contradiction.

This excludes both terminal triangles and completes the proof
under the stated completion hypothesis.
