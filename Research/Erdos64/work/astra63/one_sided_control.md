# A fixed-cutoff obstruction to a one-sided crossing estimate

Use the four-port notation of the [cell estimate](cell_two.md).
Write \(S_{ac},S_{bc}\) for the longest simple lengths to
\(c\) from \(a,b\) in \(X-d\), allowing the other left
port internally. As before \(A\) is the smaller of the two
matching sums of shortest proper lengths.

**Control.** For every integer \(R\ge4\) and every integer \(t\)
there is a finite simple cell with
\[
          \max(S_{ac},S_{bc})-A=t .
\]
The cap \(J=X+ab+cd\) is 3-connected and has girth greater
than \(R\). Every site except \(c,d\) is cubic in the cap.
The graph \(X-\{c,d\}\) is connected, and both \(X-c\)
and \(X-d\) are 2-connected. Equality occurs with arbitrarily
large \(A\), as does any prescribed negative difference.
Exchanging sides gives the analogous example allowing the other
exit instead of the other entrance.

This uses the tree construction underlying the
[small-spread example](port_variation.md#small-positive-variation-with-only-square-exclusion).
The deep trees below do contain physical dyadic cycles above the
cutoff, as verified at the end.

## The graph

Fix a finite cubic 3-connected graph \(Q\) of girth greater
than \(R\). For example take the
[finite permutation construction](arbitrary_transition.md#why-a-unique-attachment-cannot-be-discarded)
using word length \(\max(16,R)\).
Remove one vertex \(o\), leaving a 2-connected graph \(D\)
with the three former neighbors \(x,y,z\) as distinguished
sites. In \(D\) let \(k_c,k_d\) be the distances from \(x\)
to \(y,z\) respectively, and \(K_c\) the longest simple
\(x,y\) length. Any two distinguished sites are at distance
at least \(R-1\), by returning through \(o\).

Take a simple path of length \(L\ge R\) with ends \(a,b\).
At every vertex of this path attach one rooted binary tree by a
single edge to its root. Choose the trees so that all leaves
are at distance exactly \(h\ge2\) from the path, with every
nonleaf of every attached tree having two children. Add two
vertices \(c,d\), each joined to every leaf. Replace each leaf
by a fresh copy of \(D\), joining \(x\) to the former parent
and \(y,z\) to \(c,d\) respectively. This gives \(X\).
The cap alone includes edges \(ab,cd\).

## Connectivity and girth

Before replacing the leaves, the cap is 3-connected. If both
\(c,d\) are removed the remaining graph is connected.
Otherwise the surviving exits are linked, and every component
of the damaged tree with the edge \(ab\) still has a leaf.
To check this, the graph before damage is unicyclic with cycle
of length \(L+1\), and all nonleaves have degree three.
A connected set of \(n\) nonleaves inducing a tree has
\(n+2\) edges leaving it. At most one external neighbor
can occur twice and none three times by unicyclicity. This
gives at least three external neighbors for \(n\ge2\),
and for one site it follows by simplicity. A connected set
containing the cycle has \(n\) edges leaving it with distinct
external ends, and \(n\ge3\). Two deletions cannot isolate
such a set.

Replacing a degree-three vertex in a simple 3-connected graph
by \(D\), joining its former neighbors to distinct distinguished
sites, preserves 3-connectivity. With at most one deletion in
each part the two remaining parts are connected and at least
one link survives. With both deletions in the exterior, each
remaining exterior component sees a surviving neighbor of the
old vertex by the old 3-connectivity. With both in \(D\)
use the same argument in \(Q\). Thus the final cap is
3-connected.

In the physical graph without one exit, before replacement one
has a tree with all leaves joined to the remaining exit. It is
2-connected, since after deleting one tree site every component
contains an original leaf. Replacement of a degree-two leaf site
there preserves 2-connectivity by the same argument, as \(D\)
is 2-connected and the two links have distinct ends in each
part. Even deleting both exits leaves the tree with each leaf
replaced by a connected graph joined to its parent.

A cycle within a copy of \(D\) has length greater than \(R\).
A cycle using one of its three links uses exactly two of them,
so has length at least \((R-1)+2\). The only remaining cycle
in the cap is the one of length \(L+1\). This checks girth
in the stronger graph.

## Exact physical lengths

A simple path from \(a\) or \(b\) to \(c\) avoiding \(d\)
must enter exactly one copy of \(D\), along its parent edge,
and leave it at the edge into \(c\). A copy has no other
links available, so an earlier visit to any copy is impossible.
Outside it the path is the unique tree path from the chosen
endpoint. Thus
\[
\begin{aligned}
 d_{ac}=d_{bc}&=h+k_c+1,\\
 d_{ad}=d_{bd}&=h+k_d+1,\\
 A&=2h+k_c+k_d+2,\\
 S_{ac}=S_{bc}&=L+h+K_c+1.
\end{aligned}
\]
For the shortest routes use a tree attached directly at the
start, avoiding the other entrance. For the longest, use a tree
at the **opposite** end of the path of length \(L\), visiting
the other entrance. Therefore the required difference is
\(L+K_c-k_c-k_d-1-h\). Choose \(L\) arbitrarily large
and set \(h=L+K_c-k_c-k_d-1-t\).

Alternatively for a fully specified negative example with no
need to know \(K_c\), take \(L=\max(16,R)\) and
\(h=L+|V(Q)|+2\). Then \(K_c<|V(Q)|\) gives strict
failure. For fixed \(L,Q\) the ratio \(\max S/A\) tends
to \(1/2\) as \(h\) grows. This is an optimal limiting ratio.

## A universal lower bound

For an arbitrary cell with 3-connected cap and no physical
square write \(S=\max(S_{ac},S_{bc})\). Then \(2S>A\).
Certainly \(d_{ac},d_{bc}\le S\). If \(S=1\), the only
vertices of \(X-d\) are \(a,b,c\). Indeed every other site
\(w\) lies on a physical simple path from \(c\) to a left
port in \(X-d\). Take a two-fan from \(w\) to \(c,a\)
in the 2-connected graph \(X-d+ab\). The arm ending at
\(c\) cannot use \(ab\) since it misses \(a\). Truncate
the other arm at its first left port, ensuring it too is
physical. Thus \(S=1\) would require a cell on just the
four ports, forcing every cross edge by cap degree and hence
a square.

For \(S\ge2\) a direct edge from \(d\) to a left port
immediately gives \(A\le1+S<2S\). Otherwise choose a
neighbor \(w\) of \(d\) not adjacent to \(c\), possible
since there are at least two neighbors and a square is forbidden.
Use the same fan argument. Its arm to \(c\) has length at
least two. Its arm to the first left port \(i\) has length at
most \(S-2\), and prepending \(dw\) gives a proper path
of length at most \(S-1\). Pair this with the other left
port's proper route to \(c\), proving the bound.

## An actual power above the cutoff

Choose \(h\ge k_c+2\), possible also in the prescribed
difference construction. Within one attached tree select two
leaves with common ancestor at distance \(j\) from each,
where \(1\le j\le h-1\). Use both branches from that
ancestor and the two shortest passages to \(c\) through the
two different copies of \(D\). This gives a physical simple
cycle of length \(2(j+k_c+1)\). The least power of two
strictly greater than \(k_c+1\) is at most \(2(k_c+1)\),
so one may choose \(j\) to make the displayed length dyadic.
The preceding girth proof forces it above \(R\). The family
therefore refutes a fixed-cutoff crossing estimate and leaves
the all-scale question open.
