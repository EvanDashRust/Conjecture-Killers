# A bounded-degree finish for pieces meeting at vertices

A dyadic cycle means a simple physical cycle of edge length
a power of two at least four. Use the written
[physical expander theorem](../shore_push/PeripheralExpanderAdjustment.md)
with its absolute tolerance \(\epsilon>0\) for the proportion
of bivalent vertices. No hub reduction or terminal estimate
is needed here.

**Lemma.** Fix a positive integer \(b\) and \(\rho>0\).
There exists \(\delta>0\) depending only on \(b,\rho\)
such that for every maximum degree bound \(D\) one can
choose \(g=g(D,b,\rho)\) as follows.

Let \(G\) be a nonempty finite simple undirected graph on
\(n\) physical vertices, of maximum degree at most \(D\).
Partition its edges into individual ordinary edges and
2-connected pieces of orders between three and \(b\).
Pieces may share vertices. Form a simple incidence graph
\(I\) by keeping the ordinary edges and replacing each
piece by a star from a new center to all its physical
vertices, called its corners. Delete from this representation
each physical vertex belonging to just one piece with no
ordinary edge there. These are the private corners. The
remaining neighbors of a center are its contacts. Keep the
centers, even those with no contacts. Suppose

* \(I\) has girth at least \(g\) and at least \(\rho n\)
  vertices of degree at least three, counting both centers
  and physical vertices,
* at most \(\delta n\) vertices of \(G\) have physical
  degree below three,
* at most \(\delta n\) pieces have fewer than two contacts.

Then \(G\) contains a dyadic cycle.

## An expanding core

The following argument will also be used first on ordinary
graphs without pieces. Put \(D_*=\max(D,b,3)\). The maximum
degree of \(I\) is at most \(D_*\), since the incident pieces
at a physical vertex use distinct physical edges there.

Take \(0<\gamma<1/4\) so that \(6\gamma\le
\epsilon(1-2\gamma)\), and let \(\delta=\rho\gamma/8\).
For the moment assume \(|V(I)|\le3n\). We prove that
\(G\) contains a dyadic cycle if a core \(R\) constructed
below satisfies
\[
      |V(R)|\le 3 |V(J)|,                                  \tag{1}
\]
where \(J\) is its physical expansion defined below. We will
justify both size bounds independently of \(D\).

Start with \(I\). Split recursively along any cut into two
nonempty sides of the current part with fewer than
\(a s/\log^2(2s)\) crossing edges for smaller side \(s\),
including cuts with no crossing edges. Delete all crossing
edges, and whenever a star is touched by the cut delete
**all** its remaining edges, even those not crossing.
Keep the vertices on their respective sides and continue
on both sides with the remaining edges only. Every center
in a nonsingleton connected final part has thus kept its
whole star of contacts.

The number of edges deleted per split is at most \(b\)
times the number crossing. Charge them uniformly to
the smaller side. At each vertex the sizes \(s\) that
charge it at least halve at each new charge. Thus at most
one charge occurs in each \([2^i,2^{i+1})\), \(i\ge0\).
The total charge per vertex is at most
\[
               \frac{ba}{\log^2 2}\sum_{j\ge1}j^{-2}.
\]
Choose \(a>0\) small enough that the total number of
deleted edges is at most \(\delta n\), using the assumed
size bound. The connected final parts have cut profile
at least \(a s/\log^2(2s)\).

Give one damage unit for each initially deficient physical
vertex, at that vertex if it belongs to \(I\), otherwise
at its unique center. Give one unit to each center with
fewer than two contacts. Also give a unit at each end of
each edge deleted during splitting. The total is at most
\(4\delta n\). A vertex with no damage in its final part
has degree at least two. Indeed a physical vertex incident
with just one star and no ordinary edges was removed
initially, and an ordinary vertex of degree below two was
already deficient if incident with no star.

For each final part count its damage \(q\) and the number
\(h\) of its vertices of original incidence degree at
least three. Since \(\sum h\ge \rho n\), some part \(W\)
has \(q<\gamma h\). In \(W\),
\[
                \sum_{x\in W}(\deg_W(x)-2)\ge h-3q>0.
\]
Thus \(W\) has a nonempty connected 2-core \(R\).
Each component outside the core is a hanging tree with one
edge to \(R\). The sum of \(\deg_W(x)-2\) in that tree
is minus one. Each damaged vertex contributes at least
minus one by connectivity, so the tree contains damage
and strictly fewer undamaged original branch vertices
than damaged vertices. Consequently
\[
 \#\{\text{hanging trees}\}\le q,\qquad |V(R)|\ge h-2q.
\]

The core inherits a cut profile \(a' s/\log^2(2s)\) for
some \(a'>0\). Extend each cut by putting each hanging
tree on the side of its attachment. Crossing counts stay
the same and neither side shrinks. For \(s\ge1\),
\(\inf_{t\ge s}t/\log^2(2t)\ge c_0s/\log^2(2s)\) for
an absolute \(c_0>0\), since the function is positive,
continuous and eventually increasing.

For sufficiently large \(g\), the core is 2-connected.
If \(x\) is a cut vertex, a smallest component of \(R-x\)
has at most half the vertices of \(R\) and at most \(D_*\)
boundary edges. The cut profile bounds its order in terms
of \(a',D_*\). With \(x\) restored it contains a cycle,
since only \(x\) could have degree below two there.
This contradicts sufficiently large girth. Also
\(|V(R)|\ge g\), since \(R\) contains a cycle.

## Expanding the core physically

Keep each physical vertex of \(R\), called active, and
every ordinary edge of \(R\). For each center in \(R\)
restore its **whole original piece**, all corners and all
its physical edges. This defines \(J\subseteq G\), without
the formal centers or their incidence edges.

A restored corner that is not active is either a private
corner deleted initially, or belongs to a hanging tree of
\(W\). Indeed, every center in \(R\) retained all contact
edges through the splitting stage. A contact outside \(R\)
of such a center uses the unique attachment edge of its
tree. Hence each inactive corner is in exactly one restored
piece. An active corner of a restored piece is incident
with its center in \(R\), since trimming to the 2-core
retains every edge between surviving vertices.

Every retained center has at least two active contacts.
It follows that \(J\) is connected and remains connected
after deletion of any one vertex. For an inactive vertex
deletion each piece remains connected with all its active
contacts, so all routes in \(R\) still give connections.
For an active vertex \(x\) use \(R-x\), which is connected.
Every incident piece remains connected and still has an
active contact after deletion of \(x\). This accounts for
every surviving vertex. With (1) and large \(g\) the order
is at least three, proving 2-connectivity.

There are at most \(2q\) physical vertices of degree below
three in \(J\). For an active vertex, either its degree
in \(G\) was deficient, or a loss of physical edges
requires a lost ordinary or incidence edge there, during
splitting or trimming. Initial deficiencies and splitting
losses were charged in \(W\). A private corner has its
original degree and any deficiency was charged at its
center. Finally, each restored nonprivate inactive corner
costs one attachment edge from the core to a hanging tree.
This edge has its center in the core, whereas a trimming
loss charged at an active vertex uses an attachment edge
whose core end is physical. Thus all extra charges together
use at most \(q\) attachment edges. Under (1),
\[
              2q\le \epsilon(h-2q)/3\le\epsilon|V(J)|.
\]

For a cut of \(J\) of smaller side \(s\) with \(k\)
crossing edges, at most \(k\) restored pieces are split,
since the pieces are connected and edge-disjoint.
Assign active vertices to their sides of this cut in
\(R\). Assign each unsplit center to the side containing
its piece, and split centers arbitrarily. There are at
most \((1+b)k\) crossing edges in \(R\). If \(k<s/(2b)\),
then on either physical side at most \(bk<s/2\) vertices
are inactive corners of split pieces. All other vertices
count at an active vertex or an unsplit center assigned
to that side, with at most \(b\) vertices counted per
incidence vertex. Each side in \(R\) therefore has size
at least \(s/(2b)\). Its cut profile and the lower envelope
above give \(k\ge a''s/\log^2(2s)\) for some \(a''>0\).
Decreasing \(a''\) handles \(k\ge s/(2b)\) as well.

The physical maximum degree is at most \(D_*\), and (1)
gives physical order at least \(g/3\). Hence for large
enough \(g\) the physical expander theorem gives the
desired cycle. All profile constants and order thresholds
used here can be fixed before increasing \(g\).

## The two size comparisons

In the ordinary case with no pieces, both size comparisons
are automatic, as \(I=G\) and \(R=J\). In particular the
preceding proof with \(b=\rho=1\) gives a number \(g_0(D)\)
such that a nonempty graph with minimum degree at least
three, maximum degree at most \(D\) and girth at least
\(g_0(D)\) has a dyadic cycle.

For the general case impose also \(g\ge2g_0(D)\) and
suppose \(G\) is dyadic-free. For any set \(S\) of physical
vertices of \(I\), there are at most \(2|S|\) pieces all of
whose original corners belong to \(S\). Indeed choose one
physical edge of each such piece. The chosen graph on \(S\)
is simple, has maximum degree at most \(D\) and has girth
at least \(g/2\). Every cycle on chosen edges gives a
simple incidence cycle of twice its length by inserting
the distinct corresponding centers. Thus every nonempty
subgraph of the chosen graph has a vertex of degree at
most two, by the ordinary case. Peeling gives the count.

Apply this first with \(S\) all physical vertices of \(I\).
Each remaining center owns at least one private corner
outside \(S\), different for different centers. Therefore
\(|V(I)|\le3n\). This justifies the splitting step.
Apply it next with \(S\) the active vertices of the resulting
core. Each center in \(R\) whose piece is not contained in
\(S\) owns at least one inactive vertex of \(J\), different
for different such centers by the attachment argument.
Thus
\[
          |V(R)|\le |S|+2|S|+|V(J)|-|S|
                     \le 3|V(J)| .
\]
This proves (1) and completes the bounded-degree finish.
