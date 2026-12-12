# Tree bodies off two shortest rails

Keep the setting and the [local comparisons](two_mark_runs.md)
for a least-order failure of the step assertion with two marked edges.
In particular, fix any minimum-total linkage of rails \(P,Q\).
We show that **every tree component outside these rails is
a single edge**. This forces a nonbridge block outside some
minimum linkage.

## Rules used below

Record a rail contact as \(P_i\) or \(Q_j\) at a vertex
off the rails, writing \((i,j)\) when it has both. Call this
last case a paired vertex. Index origins can be translated
independently, and the directions can be reversed simultaneously.
A leaf of a tree component is paired, and a site of tree
degree two has at least one contact.

At tree distance \(t\), equal-rail index gaps \(d\) obey the
following table, from physical cycles of length \(t+2+d\)
and linkage changes \(t+2-d\) when \(d>0\). Changes are
nonnegative and no two, including zero, differ by one or two.
The last column includes the additional restriction when a
change three is already known.

\[
\begin{array}{c|l|l}
 t & d & d\text{ with change three}\\\hline
 1&3&3\\
 2&1&1\\
 3&0,1,2,5&0,2,5\\
 4&0,1,3,6&0,3,6\\
 5&0,2,3,4,7&0,4,7
\end{array}
\]

As in the local comparisons, two tree passages from one rail to
the other with disjoint off-rail vertices, total length \(h\)
including their incidence edges, and rail gaps \(p,q\) give
a physical cycle of length \(h+p+q\). A strict inversion gives
a linkage change \(h-p-q\). In particular two paired vertices
cannot be strictly inverted. Their \(h=4\) forces \(p+q=4\)
by nonnegativity and step exclusion, and this is an octagon.

## At most three steps to a fork

From a leaf there are no four consecutive sites with rail
contacts. Indeed normalize the first two to \((0,0),P_3\),
choosing one contact after the leaf. The third must have
a \(Q\) contact since three successive \(P\)'s are impossible.
This gives change three, and its label must be \(Q_1\), since
\(Q_{-1}\) against the initial paired vertex gives an inversion
with \(h=5\), change one. The fourth cannot have a \(P\)
contact, by the alternating four-site octagon starting with
\(Q_0\). Its \(Q\) label is then \(Q_{-2}\) by distances one
and three. But this gives an inversion against the initial
paired vertex via \(P_3,Q_{-2}\), with \(h=6\), change one.

If the tree is a path, it has just two vertices. A singleton
has too low degree, and on three vertices the two paired leaves
and the middle force a monochromatic triple. Otherwise call
vertices of tree degree at least three forks. A pendant arm
from a fork to a leaf with no other fork has length at most
three by the preceding paragraph.

## Two pendant arms

At a fork with at least two pendant arms, no arm has length
three. Otherwise write a path through this fork \(U\) starting
with the length-three arm as
\[
                        (0,0), P_3, Q_1, U, v, \ldots
\]
with \(v\) on the other arm. Denote the first three sites by
\(x,y,z\). The last table column gives only \(P_3\) or \(Q_0\)
at \(v\). A contact \(P_3\) makes an octagon via \(x,y\) and
\(z,U,v\), with \(h=7,p=0,q=1\). Thus \(v\) is not paired,
and there must be a next site \(w\). Against \(x,y,z\) the
last column gives only \(P_0\) or \(Q_{-4}\) at \(w\).
The first gives inversion change four via \(x,y\) and
\(z,U,v,w\), with \(h=8,p=3,q=1\), conflicting with
three. The second gives inversion change one via paired
\(x\) and \(y,z,U,v,w\), with \(h=8,p=3,q=4\). This
excludes the arm.

Now suppose there is a length-two arm, and start the path
\[
                           (0,0), P_3, U, v, \ldots
\]
calling the first two sites \(x,y\). If \(v\) is a leaf,
its \(P\) label must be \(P_2\) by the table, so there is a
change three. Its \(Q\) label is nonnegative by paired order,
and has index \(0,2\) or \(5\). The passages via \(x,y\)
and paired \(v\) have \(h=5,p=1\). Index two gives an
octagon and five gives a shortening inversion. Hence \(v\)
has labels \((2,0)\).

If the other arm has length two with leaf \(w\) after \(v\),
the table against \(x,y\) allows only \(P_1,P_3\) at \(w\).
Index one gives both changes five and three, so the label is
\(P_3\). At \(v\) the only possible \(P\) index against
\(x,y\) is two, incompatible with \(w\), hence \(v\) sees
\(Q\). Paired order with \(x\) puts the \(Q\) index of \(w\)
in \(0,1,3,6\). The \(Q\) index at \(v\) differs by three
and has absolute value \(0,1,2\) or \(5\). This leaves
only \((-2,1)\) or \((0,3)\) at \(v,w\) respectively.
The former gives changes three and five against \(x\).
The latter gives an octagon via paired \(x\) and \(v,w\),
with \(h=5,p=3,q=0\).

Consequently two pendant arms have one of the following
descriptions, after renumbering. The first uses the distance-two
table and paired order. The second translates the indices
of the preceding length-two and length-one case.
\[
 \begin{array}{c|c|c}
      &\text{first arm outward}&\text{second arm outward}\\\hline
      A &(0,0)&(1,1)\\
      B &(0,0)&P_1,\ (-2,0)
 \end{array}
\]
In case \(B\) we only need the indicated contacts.
Both cases give change three.

## The tree of forks

For any further direction from \(U\), at distance \(r\)
in that direction, the last table column against these two arms
allows at most the following contacts.
\[
 \begin{array}{c|ccc}
 r&1&2&3\\\hline
 A&\varnothing&\varnothing&\varnothing\\
 B&\varnothing&Q_0&Q_0
 \end{array}
\]
Indeed in each rail with two consecutive indices at distance
\(r+1\) from the new vertex, the allowed absolute gaps in
that row contain no two consecutive values. In the remaining
rail of case \(B\), intersect the allowed gaps for distances
\(r+1,r+2\) against the common index zero.

Thus there is no third pendant arm. Join consecutive forks
in their tree, suppressing degree-two sites between them.
There must be at least two forks. Each end fork \(U\) has
exactly two pendant arms and its next neighbor \(V\) in the
original tree is itself a fork by the empty first column.
Moreover \(V\) has no pendant arm. Its first site could have
only \(Q_0\), so would need a second site, again allowed only
\(Q_0\), impossible for adjacent contacts.

Take \(U\) at one end of a longest path in the fork tree.
The next fork \(V\) has at least three neighbors in that tree.
A neighbor away from the chosen path must be an end fork
by maximality. It too is adjacent to \(V\) in the original
tree, and it has a length-one pendant arm. The paired leaf
of that arm is at distance three from \(U\), contrary to the
last column. This proves the claim.

## A nonbridge block is necessary

Suppose that for every minimum linkage the off-rail components
are trees. They are single edges with paired ends, both rail
gaps three and in the same direction. The
[octagon after changing a rail](../shore_push/ShortestLinkageRigidity.md#the-actual-octagon-after-changing-a-rail)
applies verbatim with the following replacements. The direction
rule follows from paired order above. The two tested changes
\(3-(1-k)\) for \(k<0\) and \(3-(1+k)\) for \(k>0\)
must be zero since they are nonnegative and cannot be one
or two. Thus the same physical squares and octagons result.
If the rails span, the final direct-edge inversion argument
there needs only degree at least two at each source in the
unmarked graph, which holds here. This proves necessity.
