# Three proper maxima and the largest proper minimum

Use a 2-connected graph \(H\) in the
[least-order narrow class](core_detour.md). Only order
minimality in the *whole* connected class is needed.
Let \(a,z,w\) be three distinct vertices and let \(C\)
be a nonempty connected set outside them. Require all of
the following.

* Every neighbor of \(C\) outside it belongs to
  \(\{a,z,w\}\), and all three contacts occur.
* Every vertex in \(C\) has degree at least three in \(H\).

For each pair of contacts take the lengths of simple paths
with a nonempty interior entirely in \(C\). Call these the
proper routes here. Direct edges between contacts are not
used. Write \(B,P,Q\) for the three maxima, in order
\(az,aw,zw\), and \(D\) for the minimum in the first
family.

**Theorem.** We have all three inequalities.
\[
                 B+P\ge2D,\qquad B+Q\ge2D,
                 \qquad P+Q\ge2D.
\]
By permutation any two maxima sum to at least twice the
largest of the three minima. There is no requirement of
simultaneous disjointness of the two maximizing paths.
All the estimates concern physical paths in the original graph.

If a region contains several components off the contacts, one
such \(C\) suffices. Taking maxima on the entire region can
only increase them, and its proper minima can only decrease,
even if direct edges are admitted too. In particular suppose
the moving part of an overlap is a single 2-connected block
on ends \(a,z\), and some interior site reaches \(w\) by
an edge or a private branch. Every component of the block
minus \(a,z\) sees both of those sites by 2-connectivity.
The component containing that interior contact, with all
attached pieces off the three ports, therefore meets all
three. The neighborhood and degree hypotheses must still
hold. The argument does not apply to a step with no such
three-contact component.

## Two elementary facts

For any nonempty connected set \(R\) of ordinary vertices
within \(C\) having exactly two exterior neighbors \(x,y\),
consider all \(x,y\) paths internally in \(R\), excluding
the direct edge. Their minimum \(r\) and maximum \(T\)
satisfy
\[
                           T\ge 2r-1 .
\]
Indeed keep \(R\) with its two contacts and just the edges
incident to \(R\). Strip the leaf ends, if any, moving
their roles to their neighbors. If two leaves had the same
neighbor, that neighbor would have another neighbor inside
\(R\) by degree, and deleting it would disconnect \(H\).
Thus the new ends are distinct with degrees at least two,
all other degrees remain at least three, and the graph is
connected and dyadic-free. It is smaller than \(H\) since
at least one of the original three contacts is omitted.
With \(j\le2\) edges stripped, leastness gives
\(T-j\ge2(r-j)+1\), proving the bound. A single edge
by itself also satisfies the bound at \(T=r=1\).

In any connected graph the union of all simple paths between
two distinct vertices consists of the blocks along the unique
route between them in the block tree, counting bridges as
blocks. Every component off this union attaches at one
vertex of it. Indeed a path cannot enter an off-route block
and leave again without repeating the junction. Every edge
of a nonbridge block on the route lies on a path between
that block's entry and exit, by 2-connectivity. This also
shows that edges between vertices of the union are retained.
Deleting one end from this union leaves it connected, since
each of its other vertices can still reach the opposite end.

## The inequalities using \(B\)

Form the graph on \(C\) with contacts \(a,w\), using just
edges incident to \(C\). Let \(S\) be the union of its
simple \(a,w\) paths. Every neighbor in \(C\) of \(a\)
or \(w\) belongs to \(S\), since \(C\) is connected.
Consequently each off-route component attaches at one
vertex of \(S\) other than \(a,w\). It must see \(z\),
since otherwise its attachment would separate \(H\).

Choose an approach from \(z\) to \(v\in S-\{a,w\}\),
either by one edge or by one such component with its
incident edges. Such a choice exists since \(z\) sees
\(C\). In the latter case the only outside neighbors of the
component are \(z,v\). Write \(q,T\) for the minimum
and maximum lengths of the approach, so \(T\ge2q-1\).
Its interior misses \(S\). Pick an \(a,w\) path through
\(v\) in \(S\), and call its initial length up to \(v\)
by the name \(k\). Then
\[
               D\le k+q,\qquad B\ge k+T,\qquad P\ge k+1 .
\]
These prove \(B+P\ge2D\). Interchanging \(a,z\) proves
\(B+Q\ge2D\).

## The inequality between the other two maxima

Induct on \(|C|\), with the same ambient graph \(H\)
throughout. Keep the chosen approach and path. Let \(y\)
be the first site after \(a\) on that path. In \(S-a\)
let \(J\) be the union of all simple \(v,w\) paths.

If \(y\in J\), put \(h=\operatorname{dist}_{S-w}(a,v)\).
A \(v,w\) path through \(y\) in \(J\) costs at least
\(h\), because its portion from \(v\) to \(y\) could
be reversed and prefixed by \(ay\), and at least one
edge follows \(y\). This includes \(y=v\). Hence
\[
          P\ge h+1,\qquad Q\ge T+h,\qquad D\le h+q ,
\]
and \(P+Q\ge2D\). This case covers a singleton \(C\).

Otherwise let \(R\) be the component of \((S-a)-V(J)\)
at \(y\), with unique attachment \(u\) in \(J\).
The chosen \(a,w\) path through \(v\) enters \(J\)
at \(u\) on its way to \(v\), so \(u\ne w\).
It then stays in \(J\), since every component outside
\(J\) in \(S-a\) attaches there at just one site.
Allow \(u=v\).

Enlarge \(R\) by all components off \(S\) attached in
\(R\), calling the result \(R^*\). It is connected and
its only possible exterior contacts are \(a,u,z\).
Both \(a,u\) do occur. If \(z\) occurs, apply induction
with these three contacts and ordinary set \(R^*\).
The set is strictly smaller than \(C\) since it omits
\(u\in C\). Its proper \(a,z\) minimum is at least
\(D\). Extend the two maximizing paths to \(u\), one
from \(a\) and one from \(z\), by a simple \(u,w\)
path in \(J\). This continuation meets each path only at
\(u\). Its length is at least one, so in fact
\(P+Q\ge2D+2\).

In the remaining case \(R^*\) has just two exterior
contacts \(a,u\). Let \(r\) be its proper minimum and
use a maximum of at least \(2r-1\). Put
\[
           t=\operatorname{dist}_{J-w}(u,v).
\]
The chosen path contains a \(u,w\) segment through \(v\)
and, by definition of \(J\), some \(v,w\) path in \(J\)
passes through \(u\). Both segments cost at least
\(t+1\), separately. The approach to \(v\) from \(z\)
has interior outside \(S\) attached at \(v\), hence
outside \(R^*\) too. We obtain the three simple paths
giving
\[
 \begin{aligned}
     D&\le r+t+q,\\
     P&\ge (2r-1)+(t+1),\\
     Q&\ge (2q-1)+(t+1).
 \end{aligned}
\]
For the first, use the shortest route through \(R^*\),
a shortest \(u,v\) path in \(J-w\), and the shortest
approach. For the others, use the two long pieces with
the indicated continuations in \(J\). Summing the last
two bounds finishes the induction.

## Strictness with one unrestricted maximum

Use the maxima \(B,P,Q\) and minimum \(D\) over the whole
overlap region now, still requiring proper routes. Allow a
direct moving edge \(az\) in \(B,D\). Discard the two
edges \(aw,zw\) and any pieces hanging only at the
corresponding contact pairs. Let \(M,N\) be the unrestricted
maxima from \(a,z\) respectively to \(w\). Assume there is
at least one component as in the theorem. All components off
the three contacts retain all degrees at their interior sites,
which are at least three.

Assume also that the moving part contains a 2-connected
subgraph through \(a,z\) with an internal site linked to
\(w\) by a path meeting the subgraph only at that site.
This holds in particular for a single 2-connected moving
block with an internal contact. Then
\[
           M+Q\ge 2D+1,\qquad N+P\ge 2D+1.
\]
Indeed \(M,N\ge D+2\) by a two-fan in the subgraph.
For \(M\) take the fan from \(z\) to \(a\) and the
internal site, then use the link. For \(N\) interchange
\(a,z\).

Suppose \(M+Q\le2D\). Then \(M=P\) and
\(P+Q=2D\). In every component \(C\) meeting all three
contacts the separate bounds in the theorem must be sharp
for \(P,Q,D\), since the maxima there cannot increase
and the minimum cannot decrease when restricting to \(C\).
For every choice of approach from \(z\) to \(v\) and
every chosen \(a,w\) path through \(v\) in that proof,
the case \(y\in J\) would give
\(P=h+1\le h+q=D\), impossible. Nor can \(R^*\)
see \(z\) since that case gains two. In the last case
all inequalities in the final display of the induction are
equalities. In particular the original \(u,w\) segment
through \(v\) costs exactly \(t+1\), since it can follow
the maximum through \(R^*\). Thus **every approach site
\(v\) sees \(w\) by an edge**. Moreover the chosen path
up to \(v\) attains length \(P-1\) if its initial
\(a,u\) portion through \(R^*\) is replaced by a longest
one. The new portion cannot meet any other approach site
internally, since \(R^*\) has no link to \(z\), even by
a hanging component.

If \(az\) is an edge, \(D=1\), already impossible.
Take two internally disjoint simple \(a,z\) paths in the
moving subgraph. If either uses a component off the three
ports not seeing \(w\), that component supplies an
\(a,z\) path of length at least \(2D-1\) by the two-contact
bound. Append any proper \(z,w\) route from a component
meeting all three, costing at least two with disjoint
interior. This beats \(M\).

Otherwise, consider each path in its respective three-contact
component. Up to a final approach to \(z\) at some \(v\)
the path lies in \(S\), by the unique attachments of
off-route components. The two approach sites \(v,v'\)
are distinct and the two approaches have disjoint interiors.
Extend the first prefix at \(v\) by the edge \(vw\),
so the preceding equality argument applies with exactly
this prefix. Replace its initial portion as above to reach
\(v\) in \(P-1\) edges. The prefix still avoids \(v'\)
and both approach interiors. Indeed the old prefix did so
by simplicity and disjointness. In the same component the
new portion uses only \(R^*\) internally, which contains
neither approach site nor any part of a component hanging
at either site. In different components disjointness is
automatic for the second approach. Now go from \(v\) to
\(z\), on to \(v'\) by the reversed second approach and
then along \(v'w\). This simple path costs at least \(P+2\),
contrary to \(M=P\). Reflection proves the second bound.
