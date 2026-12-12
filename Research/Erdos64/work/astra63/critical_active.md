# The rigid case remaining at an active overlap

Use the [smallest critical graph](smallest_critical.md)
in its disjoint-mark case. Take a single active interval
of a maximal chain as in the
[overlap geometry](overlap_run.md#geometry-of-an-overlap),
with input pair \(a,w\), output pair \(z,w\), and
stationary site \(w\). Use \(B,P,Q,D,M,N\) from
[the active comparison](active_overlap.md). Thus the
proper maxima are for \(az,aw,zw\) respectively,
\(D\) is the proper minimum for \(az\), and \(M,N\)
are the unrestricted maxima for \(aw,zw\).
Omit pair edges and pieces attached just at a pair from
the interval. Write \(G\) for the 2-connected moving block
in the interval minus \(w\). Outside it the interval
has only links from internal sites of \(G\) to \(w\),
either edges or two-contact pieces.

**Reduction.** Suppose both incoming \(I\) values are at
least one, using disjoint prefixes from the two ends and
not using this interval. Then
\[
                         B=D,\qquad P,Q\ge D+1 .
\]
In particular every simple \(a,z\) path in \(G\) has
the same length. At least one internal site has a nonedge
link to \(w\). Each incoming unrestricted maximum is attained
at the moving site alone. The common normalized maximum \(h\)
obeys
\[
                 2h\ge 1+\max(P,Q).
\]
Further restrictions on the prefix sizes are given below.
The rigid case with nonedge links is not excluded here.

## Both incoming comparisons

Use \(f_i,F_i,U_i,Z,I,O\) as in
[full transport](full_transport.md), and normalize each
long prefix length by subtracting its own short sum,
\(Z_L\) or \(Z_R\). For the two respective normalized
unrestricted maxima use \(h,k\). The two clean maxima
on either side have normalized sum at most \(-2\).
Indeed the [strict active estimate](strict_active.md)
gives an outgoing \(O\) at least this sum plus three.
Joining to the opposite incoming \(I\ge1\) gives a
total at most two by the terminal maximum \(2d+1\) at
distance \(d\). Since \(I\) is the larger of \(\Phi\)
and that clean sum plus one, both incoming \(\Phi\)'s
are at least one. Thus each normalized clean maximum
on the left is at least \(1-h\), and on the right at
least \(1-k\). In particular \(h,k\ge2\).

Joining the two short clean paths at \(w\), and separately
joining at \(a,z\) using a proper route of length \(D\),
gives \(2d\le Z_L+Z_R+D\). Hence every compatible
combination of two normalized long prefixes and a crossing
has cost at most \(D+1\). Use an unrestricted maximizing
prefix on the left and a clean prefix at \(z\) on the
right. A proper route to \(z\) from the chosen input
costs \(B\) or \(Q\) at its maximum. Reflection gives
the second inequality below:
\[
          \min(B,Q)\le D+k-h,\qquad
          \min(B,P)\le D+h-k .                              \tag{1}
\]
By [three port sums](three_port_sums.md) their left sides
sum to at least \(2D\). There is equality throughout.
In particular both short joins are geodesics, and the
normalized clean maxima at \(a,z\) are exactly
\(1-h,1-k\). The use of clean prefixes on one side
and proper crossings ensures simplicity even when the
opposite prefix has already visited its other site.

## Three structural equalities

Here every two-contact nonedge piece has maximum at least
twice its minimum by the choice of the smallest critical
graph. Consequently
\[
                        B+P>2D,\qquad B+Q>2D .
\]
For the first inequality suppose equality. The case
\(D=1\) is immediate since \(P\ge2\). Every component
off the three contacts that supplies an \(a,z\) route
must meet \(w\), as otherwise \(B\ge2D\). In each
three-contact component use the proof of
[the inequality with the moving maximum](three_port_sums.md#the-inequalities-using-b).
Equality holds locally since restriction cannot raise a
maximum or lower the minimum. Every approach from \(z\)
to the union of \(a,w\) paths is direct, since a nonedge
approach would give an extra unit. From its attachment
\(v\) the continuation to \(w\) must also be an edge.
This applies to every neighbor of \(z\) in the component,
since a neighbor off the union would give a nonedge
approach. Thus all the neighbors of \(z\) in \(G\)
see \(w\), a square since \(G\) is 2-connected and
\(az\) absent. Reflect for the second inequality.

Suppose now \(P+Q=2D\). Again \(D\ge2\) and equality
holds locally in each three-contact component. In
[the other inequality](three_port_sums.md#the-inequality-between-the-other-two-maxima)
the case of three contacts at \(R^*\) gains two, and
the two-contact case gains at least one since \(R^*\)
is nonempty. Thus only \(y\in J\) is possible. Its
inequalities force every final approach direct,
\(P=Q=D\), and the same edge \(vw\) at each
approach site. So at most one neighbor of \(z\) in
\(G\) belongs to any three-contact component. There
must be a two-contact component between \(a,z\), and
it gives \(B\ge2D\).

Now (1) gives \(h=k\), and the unrestricted maxima on
both sides must occur at \(w\) since \(B>D\). Joining
there gives \(2h\le D+1\). A clean prefix on each
side with an unrestricted \(a,w\) route gives
\(M\le D+2h-1\le2D\). Yet the long two-contact
route from \(a\) to \(z\) followed by a proper \(z,w\)
path in a different component gives \(M\ge2D+2\).
This proves \(P+Q>2D\).

## What survives

Thus equality in the sum in (1) can only come from
\(2B=2D\). The two strict inequalities with \(B\)
give \(P,Q\ge D+1\), so \(h=k\), and only the
moving input on each side can maximize its unrestricted
length. All moving paths have the same length \(D\).
Every bivalent internal site of \(G\) has a link to \(w\)
by degree. If all such links were edges, rigidity would
contradict the [punctured graph lemma](apex_width_one.md#rigid-parts).
Thus some such link is a nonedge.

There are at least two components of \(G-\{a,z\}\).
Indeed otherwise two internally disjoint \(a,z\) paths
would have a connector between their interiors disjoint
from both except at its ends. Switching the paths at
that connector on separate occasions increases the total
length by twice its positive length. A direct edge \(az\)
is also impossible by rigidity. Each component sees both
ends. A proper \(z,w\) path uses just one of them on
the way to its link. Prepend an \(a,z\) path from
another, and reflect for the other bound:
\[
                  M\ge D+Q,\qquad N\ge D+P .
\]
Clean prefixes at the ends of these two unrestricted
routes give \(M,N\le D+2h-1\), proving the asserted
bound on \(h\).

## Further necessary sizes with full prefixes

Include each boundary resource in the prefix on its own
side, leaving the active interval unchanged. This preserves
the incoming bounds since adding available paths cannot
lower \(I\). Use the resulting data throughout. Denote
the left short clean lengths by \(f_a,f_w\) and the
right ones by \(g_z,g_w\). Put
\[
             \alpha=f_w-f_a,\qquad \beta=g_w-g_z .
\]
Both short joins are geodesics, so \(\alpha+\beta=D\).
In fact
\[
             h\ge 2+\max(\alpha,\beta).
\]

Take the whole left part and the interval, with terminals
the original left terminal and \(z\). The interior degrees
are retained, except that \(w\) loses its right-side
incidences. It still has degree at least three. Each of
the distinct components of \(G-\{a,z\}\) has a link to
\(w\), since otherwise that component would supply a
moving path of length at least \(2D\). The left part
itself reaches \(w\) from outside the interval. Also
\(z\) has at least two neighbors in \(G\).
This connected proper smaller subgraph therefore has
maximum terminal length at least twice its minimum plus
two. Its distance is exactly \(f_a+D\), since a shorter
path could precede the right clean tail at \(z\) and
violate geodesicity. Its maximum is exactly \(Z_L+h+D\).
Indeed the maximizing unrestricted left prefix at \(a\)
extends by \(D\) edges, and the opposite clean maximum
at \(z\) is \(Z_R+1-h\), so the global bound excludes
anything longer. Thus
\[
                    Z_L+h+D\ge2(f_a+D)+2 ,
\]
or \(h\ge\beta+2\). Reflection proves the other half.
In particular each incoming moving clean maximum is at
most twice its own minimum minus one.
