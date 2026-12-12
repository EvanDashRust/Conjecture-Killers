# Closing the diamond by removing one large arm

Work in the setting of [the critical diamond theorem](critical_diamond.md).
Let \(H\) be globally least in order and then size among connected narrow graphs
with terminals of degree at least two and all other degrees at
least three. Here narrow requires no dyadic cycle and terminal
maximum at most twice terminal distance.

**Claim.** The stated critical diamond \(Y\) is impossible.
In particular the globally least \(H\) cannot be 2-connected.

Name the two hubs \(x,y\), with their edge \(xy\), and label
the terminals \(s,t\) so that the larger scale \(E\) occurs at
\(s\) and the smaller \(P\) at \(t\). Thus
\[
                       E\ge4P,\qquad P\ge8 .
\]
Write \(A,B\) for the arms from \(x,y\), respectively, to \(s\).
Write \(C,D\) for the corresponding two arms to \(t\). All
lengths below include the two outer edges of each arm. The
properties we need are

* each length \(a\) in \(A\) satisfies \(E\le a\le2E+2\),
* \(B\) has a path of length \(2E\),
* the lengths \(c,d\) of \(C,D\) satisfy \(c,d\le2P+2\).

Construct a comparison graph by deleting the interior of \(B\)
and the vertex \(s\). Replace the deleted end edge of \(A\)
at \(s\) by an edge from its former neighbor in \(A\) to \(y\).
The modified arm therefore goes from \(x\) to \(y\) and has
exactly the old lengths \(a\). The graph is simple since
the arm interiors were private and the new edge goes from
such an interior to the other hub. Keep the two smaller arms
and the edge \(xy\).

Both hubs have degree three, and all vertices inside the
retained arms keep their original degrees, at least three.
The only remaining bivalent vertex is \(t\). Attach a fresh
triangle at \(t\), using its two new vertices as the terminals.
The graph is connected. Its order is strictly below \(|Y|\)
since the interior of \(B\) alone has at least \(2E-1\)
vertices. The new terminal paths have just lengths one and
two, by simplicity of paths at the attachment \(t\).

Every cycle away from the modified arm is old or the new
triangle. A cycle confined to the arm is old as well. Any
remaining simple cycle traverses the modified arm once from
hub to hub, since its only external incidences are the two
end edges. It returns along the edge \(xy\) or along the
two smaller arms through \(t\). Its length is thus
\[
                         a+1\quad\text{or}\quad a+c+d .
\]
In either case the length is strictly greater than \(E\)
and at most
\[
                   2E+2+4P+4\le3E+6<4E.
\]
The only possible dyadic length is \(2E\). In that event
replace the modified arm by its original route from \(x\)
to \(s\) followed by the length-\(2E\) route in \(B\)
from \(s\) to \(y\). This adds exactly \(2E\) edges.
The original return route avoids both large-arm interiors
and \(s\), so this gives a physical simple cycle of length
\(4E\) in \(Y\), impossible.

The comparison graph is therefore narrow and smaller than
\(H\), contradicting global minimality. No assertion on
one-step shortenings of the raw donors is needed.
