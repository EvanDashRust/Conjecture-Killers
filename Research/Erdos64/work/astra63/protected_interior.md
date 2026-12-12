# Interior steps when other two-site cuts are present

Use the hypotheses of the [matching alternative](transition.md)
except that the cap \(J=X+ab+cd\) need only be 2-connected
with minimum degree three, and \(J-z\) 2-connected for each
port \(z\). Require that in \(X\) the only sets of size at
most two meeting all left-to-right paths are the two sides.
The completion can have two-site cuts disjoint from the ports.
The inequalities for the disjoint step in
[the transport proof](full_transport.md) still hold.

The chart lemma uses only the stated separator condition. Proper
crossings exist separately since deleting the two unused ports
leaves a connected graph. The [clean gain](clean_gain.md)
and [one prescribed input](input_transition.md) use only
2-connectivity after deleting a port, connectivity after
deleting a port with one other site, and vertex degrees.
The same applies to the single remaining component in
[the matching alternative](transition.md). Its rigid-block
argument only needs degrees because all attachments there
are at \(v\), and its fan deletes port \(d\) and one site.
For the case \(\max F=\max U\), the required
\(\Psi'\ge\Phi+2\) follows from the unrestricted matching
since \(G\ge3A\ge2A+2\) by the charts.

It remains to check the [cut analysis](arbitrary_transition.md).
Its argument up to the section on the last unit uses only these
weaker hypotheses. When a component attaches at \(v\) in \(T\),
the requirement that it see both \(b,d\) follows by deleting
\(v\) with a port. In the section on the residual cut the
deletions also involve a port. The delicate point is the
last unit in the case of **at least two components**. A
component could have parts hanging off its \(b,d\) paths,
attached to the rest through \(v\). We give a replacement.

## Equality with at least two components

Assume \(M+\ell<2A\). Use the same letters as in the
cut analysis. It gives
\[
 u=\ell,\quad A=u+q,\quad p,r\ge u+1,\quad
 M\le u+2q-1 .
\]
All \(b,d\) paths internally in any given component \(W\)
outside \(T\) have length \(q\ge3\). If its attachment
\(v\) in \(T\) is different from \(c\), we also have
\(r=u+1\), and equality holds in the fan comparison for
**every** \(v,b\) path through a neighbor \(y\) of \(d\)
internally in \(W\). Indeed prepend any \(a,v\) segment
in \(T\) avoiding \(c\), and append a \(b,d\) path through
a second component. The prefix up to \(y\) costs at least
\(r-1\), the segment from \(y\) to \(b\) at least \(q-1\),
and the final route costs \(q\). This exhausts \(M\).
The reflected assertion holds for \(v\ne a\).

Globally both kinds of attachment occur. An internal attachment
supplies both kinds. If none is internal, then the rigid chain
\(T\) has no nonbridge block by the rigid-block lemma, since
all non-junction internal vertices have full degree there. It
must be a single edge by degree at internal sites. Each end
must then support a component by degree at the ports. Hence
\(p=r=u+1\) and \(q=u+2\). Indeed
\(M\ge u+q+\max(p,r)\) by the two charts, giving
\(q\ge u+2\), and \(A\le p+r\) gives the opposite inequality.

## Rigidity at the last neighbor

Fix \(W\) and assume \(v\ne c\). Let \(K\) be the union of
all \(b,d\) paths internally in \(W\). It is a chain of
blocks. Every edge of \(K\) joins successive distances from
\(b\) inside \(K\), and every path used in this union is
shortest. Every component in \(W\) off \(K\) attaches at
one site \(z\) in \(K\) and must see \(v\), or it would
be separated by \(z\) alone. None of these components
attaches at \(b\) or \(d\), since a neighbor of either in
\(W\) lies on a path in the union by connectivity of \(W\).
Such a component with its two contacts \(z,v\) satisfies
the [spread lemma](nested_spread.md). The completion is
2-connected by projecting from the cap, and all interior
degrees are retained. In particular the route from \(v\)
to \(z\) through it has variable length.

Take any \(y\) in \(W\) adjacent to \(d\).
The union \(C\) of \(b,y\) paths in \(K-d\) is rigid,
since appending \(yd\) gives a path of length \(q\).
Consider the last block in \(C\) at \(y\), with entrance
\(j\). Suppose this block is a nonbridge.

No internal site of the block has an incident edge of \(K\)
outside the block. Indeed from an internal site \(z\)
any such edge would lead off \(C\) into a branch with that
unique attachment, or directly to \(d\). Because the edge
is in \(K\), it gives a continuation from \(z\) to \(d\)
avoiding the rest of \(C\). But a \(b,z\) path in
\(C\) through \(y\) exists by a two-fan at \(y\) to
\(j,z\) in the block. Concatenation contradicts rigidity
since reaching \(y\) already costs \(q-1\).

Nor can a component off \(K\) attach at any such \(z\).
In a rigid nonbridge block the two ends separate at least two
interior components, by the connector argument in
[the rigidity observation](clean_gain.md). Use a \(j,y\)
path through \(z\) and a second one internally in a
different component. Follow the variable route \(v\) to
\(z\), the first path from \(z\) to \(y\), the second
back to \(j\), and the earlier chain from \(j\) to \(b\).
This contradicts equality in the fan comparison. Hence all
bivalent internal sites of this last block see \(v\) directly,
contradicting the [rigid case](apex_width_one.md).

Thus the final block is a bridge. In \(K\) every neighbor
of \(y\) other than \(d\) occurs immediately before \(y\)
on some \(b,d\) path, by the distance levels. So \(y\)
has degree two in \(K\). A component off \(K\) at \(y\)
would again give a variable \(v,y\) route, which can
precede a path from \(y\) back to \(b\) in \(C\).
Hence \(vy\) is an edge by degree. This holds for every
such \(y\), so there is just one by square exclusion.
In the fan comparison use this edge first. The distance
along any \(a,c\) path through \(v\) from \(a\) to \(v\)
is therefore \(r-2=u-1\).

If \(v\) is internal in \(T\), reverse the argument as well.
Both segments to \(v\) have length \(u-1\), so \(u=2\)
and \(q=4\). The first and last internal sites of a \(b,d\)
path of length four in this branch both see \(v\), giving a
square at its middle vertex.

Only attachments at \(a,c\) remain. As above, \(T\) is
the single edge \(ac\), with \(u=1,\ q=3,\ M\le6\). Choose
\(W\) at \(a\). Its core \(K\) is just the path \(b,z,y,d\)
since \(y\) and its predecessor are unique. We know \(ay\)
is present. If an off-core component attaches at \(z\),
go through it from \(a\) to \(z\), then directly to \(b\)
and through another component to \(d\). Even the six units
of spread exceed the available budget. Hence \(az\) is
present by degree. We obtain the four-edge route \(b,z,a,y,d\).
The reflected route through an attachment at \(c\) completes
an octagon. This proves the missing local alternative.

For the very last cell analysis in [the triangle closure](cap_detour.md),
the rigid-port lemma uses connectivity after deleting a port
and one additional site, plus vertex degrees. The component
\(W\) found there must see \(b,d\) because otherwise
deleting \(v\) with a port isolates it. The subsequent fan
also deletes a port and one other site. Thus that analysis
applies unchanged.
