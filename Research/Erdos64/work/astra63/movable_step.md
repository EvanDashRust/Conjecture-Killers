# A difference of one or two with one movable bivalent

**Theorem.** Let \(X\) be a finite simple 2-connected graph with
at least two vertices of degree two. Fix *any* such vertex \(s\).
There is another vertex \(w\) of degree two such that two simple
\(s,w\) paths differ in length by one or two.

In particular the gcd in the [movable-end lemma](movable_gcd.md)
divides two. Square exclusion and minimality are unnecessary.
The proof below is elementary. The second endpoint genuinely
needs some freedom. In an even cycle a prescribed antipodal pair
has just one path length.

## A cycle decomposition with one vertex avoided

Call a cycle of a simple 3-connected graph \(R\) peripheral
if it is induced and its vertex deletion leaves a nonempty
connected graph. For any \(v\in V(R)\), every cycle \(D\)
avoiding \(v\) is a symmetric difference of peripheral cycles
avoiding \(v\).

To prove this let \(B\) be the component of \(R-V(D)\)
containing \(v\). Induct with larger \(|B|\) first, breaking
ties with shorter cycles first. Split along any chord. Both
cycles avoid \(v\), retain \(B\) in the new component of \(v\)
and are shorter. Thus assume \(D\) is induced. If \(B\) is the
whole complement we are done.

Take another component \(A\) of the complement. Its contacts
on \(D\) are its neighbors there, and similarly for \(B\).
Each has at least three contacts by 3-connectivity. In \(A\)
with its incident edges to \(D\), take a tree with leaves
exactly its contacts. For instance, start with a spanning tree
of \(A\), attach each contact by one edge, then prune unwanted
leaves. For each interval of \(D\) between consecutive contacts
of \(A\), close it by the tree path between its ends. The
resulting cycles sum modulo two to \(D\). Each tree edge is used
an even number of times since the cyclic list of contacts
crosses its cut evenly. If each closed interval omits a contact
of \(B\), every new component of \(v\) has grown by at least
one vertex, as required.

Otherwise some such closed interval contains all contacts of
\(B\). Taking the last and first of those contacts in interval
order gives a closed gap \([p,q]\) between consecutive
\(B\)-contacts in cyclic order containing all contacts of \(A\).
The open gap is nonempty, as is the portion of \(D\) outside
the closed gap. Since \(R-\{p,q\}\) is connected and \(D\)
has no chord, there is a path with one end in the open gap,
the other outside the closed gap, and interior in one component
off \(D\). This component cannot be \(B\). Splitting along
the path gives two cycles, each retaining \(B\) in the
complement and missing at least one of \(p,q\). Both new
components of \(v\) have grown. This proves the decomposition.

We use two consequences.

* Every edge of \(R-v\) is on a peripheral cycle avoiding \(v\),
  since \(R-v\) is 2-connected and the decomposition preserves
  every edge modulo two.
* Fix an edge \(uv\) in \(R\) and color the other edges.
  If every peripheral cycle avoiding at least one of \(u,v\)
  is monochromatic then all edges except \(uv\) have the same
  color. Indeed in any cycle of \(R-v\) each color has even
  degree at each vertex by the decomposition. A simple cycle
  with that property is monochromatic. Any two edges of a
  2-connected graph lie on a common cycle, so all edges of
  \(R-v\) have the same color. Repeat for \(R-u\). The two graphs
  have a common edge since \(R-\{u,v\}\) is connected of order
  at least two.

## The piece containing the switch

For \(X\) itself a cycle, choose the arcs from \(s\) to \(w\)
to differ by one for odd length and two for even length.
Otherwise suppress all the bivalents. The vertices retained
have degree at least three, and each edge represents a strand
whose length is its number of physical edges. Strand interiors
are disjoint, and a loop is impossible by 2-connectivity.
The suppressed graph is connected and deletion of any one
of its vertices leaves it connected, by projection in \(X\).
Designate the edge representing the strand through \(s\) as
virtual, with ends \(u,v\). We will route outside that strand
except for approaches.

If there are two parallel nonvirtual edges between \(x,y\),
write their lengths as \(A\ge B\), so \(A\ge2\). Reach \(x\)
from \(s\) avoiding \(y\) by 2-connectivity, stopping at the
first visit to \(x\). This approach misses the interiors of
both strands. On the longer one choose \(w\) at distance
\(i\in[1,A-1]\) from \(x\) such that
\[
                          |A+B-2i|\in\{1,2\}.
\]
Take \(i=\lfloor(A+B-1)/2\rfloor\). Going directly to \(w\)
from \(x\), or via the other strand and \(y\), now proves the
theorem. This includes the case with only two vertices retained
after suppression, since both have degree at least three.

Otherwise forget a possible nonvirtual edge parallel to \(uv\).
We have a simple 2-connected graph with virtual edge \(uv\),
in which all vertices except possibly \(u,v\) have degree at
least three. In particular the order is at least four.
While there is a separating pair \(x,y\), take a component of
its deletion containing neither \(u\) nor \(v\). There is such
a component since the surviving poles, if both present, are
adjacent. Keep just this component with its incidences to \(x,y\)
and the new virtual edge \(xy\). This graph is simple and
2-connected. After any one deletion every surviving component
must reach a surviving pole by the preceding 2-connectivity,
and the poles are joined when both survive. All nonpole degrees
are preserved. The order decreases and remains at least four,
so this ends in a simple 3-connected graph \(R\). Again denote
its virtual edge by \(uv\).

Expand the nonvirtual edges of \(R\) to their physical strands,
obtaining \(H\subseteq X\). Throughout the reduction \(s\)
stays outside \(H\), and among vertices of \(H\) only \(u,v\) can be incident
with edges of \(X\) outside \(H\). Indeed only the poles lose edges,
and each reduction keeps the preceding poles out of the new
interior. Thus in \(X\) the vertex \(s\) can reach either pole
by an approach meeting \(H\) only at that pole. Use connectivity
after deletion of the other pole.

## Peripheral cycles force uniform strand lengths

Suppose the theorem fails for \(s\). Take any peripheral cycle
\(C\) of \(R\) avoiding \(v\), and write \(C^*\) for its physical
expansion. Every original vertex \(z\) of \(C\) can be reached
from \(s\) by a path meeting \(C^*\) only at \(z\). For \(z=u\)
this was just proved. For other \(z\), since \(C\) is induced
and the degree of \(z\) is at least three, there is an edge
from \(z\) to a vertex outside \(C\). In the connected
\(R-V(C)\), that vertex is reachable from \(v\). If a chosen
path uses \(uv\), start with the suffix from \(u\) instead.
Approach its starting pole from \(s\), expand the path and
append the strand ending at \(z\).

Write \(n=|C^*|\). If \(w\) is a bivalent on \(C^*\), both
vertices at cyclic distance
\[
              h=\begin{cases}
              (n-1)/2 & n\text{ odd},\\
              n/2-1 & n\text{ even}
              \end{cases}
\]
from \(w\) must also be bivalent. Otherwise reach that original
vertex privately as above and take the two arcs to \(w\),
differing by one or two. Thus the bivalent positions are
invariant under translation by \(h\) modulo \(n\).
For odd \(n\) or \(4\mid n\), \(\gcd(n,h)=1\), so there
can be no bivalents. For \(n\equiv2\pmod4\) the gcd is two,
so any nonempty set of bivalent positions consists of one
whole parity class, since the cycle contains original vertices.
Consequently the edges of \(C\) have either all length one
or all length two. In the latter case \(|C|\) is odd.

The same holds exchanging \(u,v\). Coloring by strand length
and applying the second consequence of the decomposition shows
that **all** nonvirtual edges in \(R\) have the same length,
either one or two.

## Both uniform cases give a switch

By the first consequence, there is a peripheral cycle \(C\)
through \(u\) avoiding \(v\). Use any edge incident with \(u\)
in \(R-v\).

If the common length is two, \(C^*\) has length \(n\equiv2\pmod4\).
Choose \(z\) at distance \(n/2-1\) from \(u\) around \(C^*\).
It is a different original vertex since this distance is even
and positive. There is an edge from \(z\) to a vertex outside
\(C\), and its strand has a bivalent midpoint \(w\). Approach
\(u\) from \(s\) outside \(H\), take either arc to \(z\) and
append the step to \(w\). These simple paths differ by two.

If the common length is one, choose \(z\) at cyclic distance
\(h\) from \(u\) as above. In \(H\), reach \(z\) privately
from \(v\) using \(R-V(C)\) and an edge to \(z\). This avoids
\(uv\) since \(u\in C\). The two arcs of \(C\) now give two
simple \(u,v\) paths in \(H\) differing by one or two.
Take any bivalent \(w\ne s\) of \(X\). It lies outside \(H\)
since no strand has an interior and the retained vertices all
have degree at least three in \(X\). By 2-connectivity there
are disjoint links from \(\{s,w\}\) to \(\{u,v\}\) in some
order. These links cannot enter \(H\) before reaching their
ends. Append them to either \(u,v\) path. This again proves
the theorem, completing the contradiction.
