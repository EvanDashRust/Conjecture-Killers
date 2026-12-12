# Bounded sites including sites with only two links

Use the definitions and dependencies of [bounded sites](bounded_sites.md).
In particular \(N\) is the least order of a nonempty dyadic-free
graph with minimum degree at least two and at most one bivalent,
with infinity allowed. Graphs are finite, simple and undirected.
The sites are nonempty connected induced parts of order at most
\(b\), with at most one edge, called a link, between two sites.

**Theorem.** For each positive integer \(b\) there are \(g,c>0\)
depending only on \(b\), as follows. In a nonempty graph with
quotient girth at least \(g\), let \(v\) count quotient vertices
of degree at least three, called branching sites. Count a site
as defective if any of the following holds.

* Some physical degree there is below three.
* The socket condition fails. This condition requires every
  component left in the site by any one vertex deletion to
  contain an endpoint of a link to another site.
* The site has exactly two links and contains a nonbridge
  block of order greater than \(N+1\).

If at most \(cv\) sites are defective, there is a physical
simple cycle of length a power of two at least four.
In particular **physical minimum degree three suffices with
no quotient degree requirement** when \(b<N\). Then the
socket condition holds automatically in a dyadic-free graph
at physically full sites, by the [lobe test](bounded_sites.md).
The socket condition is also automatic in a 2-connected
host with at least two sites.

We first give a version with positive branching density.
It needs only the first two tests even for arbitrarily large
\(b\), using the same hub packing and written physical expander
theorem as [bounded sites](bounded_sites.md), with no
computer-assisted terminal length bound. To dispense with the
density assumption, we use the computer-assisted
[two-edge margin](detour_margin.md). A third edge of margin
is unnecessary.

## Positive branching density

Fix \(0<\rho\le1\). Suppose \(v\ge\rho u\), where \(u\) is
the number of sites. In this section use only the first
two tests for defects. We claim that at most \(\nu u\)
defective sites suffice, for sufficiently small \(\nu>0\)
and sufficiently large quotient girth depending on \(b,\rho\).
Assume throughout for a contradiction that the graph is
dyadic-free.

A nonsingleton nondefective site has at least two distinct
sockets. Otherwise deletion of the sole socket (or any
vertex if there is no socket) violates the socket condition.
A singleton with at most two links is defective. Thus every
nondefective site has at least two links. With exactly two,
its sockets have internal degree at least two and every
other vertex has degree at least three, so it is cyclic.

### The bounded-degree reduction with marked leaves

For any \(\eta>0\) we can retain all sites with a subset of
the links so that the maximum quotient degree is bounded
in terms of \(b,\eta\). Outside at most \(\eta u\) sites
the socket condition holds, all physical degrees are at least
three and branching sites still branch. Here \(\nu\) is
sufficiently small and the girth sufficiently large in terms of \(b,\eta\).

Apply the [trimming and packing](bounded_sites.md#trimming-and-packing),
first splitting trees. With the new definition there are at
most \(b\nu u\) defective sites after splitting. At every
nondefective site preserve physical degrees at least three
and quotient degree at least the smaller of three and its
initial degree. Also keep an external incidence at each
originally occupied socket there. The same link count,
threshold and packing estimates hold. Write \(X,F,B,K,D\) for the hubs, residual
quotient, excluded sites, distance parameter and degree
threshold there. A residual site is marked if it lost a link
to a hub. An edge going out of a site off \(B\) is blind
if no simple path in \(F-B\) starting on that edge reaches
a mark in one through \(K\) steps.

The [local argument](bounded_sites.md#local-properties-away-from-the-excluded-sites)
that every cyclic site off \(B\) has a blind live edge
still holds. The proof uses the preserved physical
degrees and the retained sockets before deleting \(X\).
A pair of incidences from the movable-end or fixed-pair
lemma cannot both go directly to hubs
or reach them by extensions through marks. For sites with
at least three links before hub removal the same argument
as there gives live degree at least two off \(B\). Sites
with two links are cyclic, so have at least one live edge.
Thus the only new case off \(B\) is a **marked leaf**
whose unique live edge is blind.

Use the [same stationary walk](bounded_sites.md#a-walk-that-tests-all-sockets).
At such a leaf make its sole edge the special group and
reverse there, as at other leaves. Two details justify all
the old estimates.

* Starting from a mark off \(B\), a segment of length at
  most \(K\) avoiding \(B\) cannot reach a leaf at positive
  time. Up to the first such time it is nonbacktracking
  and simple by girth, and its reversal would see the start
  mark from the leaf along the blind edge. Starting by
  leaving a leaf is allowed.
* On departure along any blind edge off \(B\), a segment
  of length at most \(K\) avoiding \(B\) cannot meet a mark
  at positive time. Up to a first mark it cannot reverse,
  since every leaf off \(B\) is marked. Thus a first mark
  would contradict blindness.

The second fact proves the same spacing estimate for marked
cyclic sites. Both facts give the same bound (1) there for
entering a special group after starting at a mark. Indeed
the reversed prefix sees the starting mark, so the group
entered at positive time cannot be a leaf group and a
blind departure has probability at least \(1/(3b+5)\).
Finally the [singleton event](bounded_sites.md#rare-marks-at-singletons)
already forbids the use of any special group, including
the new one, so no possible divergence or endpoint in that
argument is a leaf. The parameter choice and restoration
of split trees therefore prove the reduction as claimed.

### Retaining branching sites in an expanding piece

Write \(\epsilon>0\) for the absolute bivalent tolerance of
the [physical expander theorem](../shore_push/PeripheralExpanderAdjustment.md).
Choose \(0<\gamma<1/4\) with \(2b\gamma\le\epsilon(1-2\gamma)\)
and choose \(0<\eta<\rho\gamma/6\). Apply the reduction
and then [smaller-side splitting](bounded_sites.md#bounded-degree-finish)
losing at most \(\eta u\) further links. Call the exceptional
sites of the reduction and all sites incident with a split
link damaged. For each connected final piece \(W\) let
\(h(W)\) count original branching sites in it and \(q(W)\)
count its damaged sites. We have \(\sum q(W)\le3\eta u\).
Thus some \(W\) satisfies
\[
              h(W)>\tfrac12\rho |W|+q(W)/\gamma .
\]
Write \(h=h(W)\), \(q=q(W)\). Every undamaged site has degree
at least two in \(W\), and at least three if it originally
branched. Therefore \(\sum_{x\in W}(\deg_W(x)-2)\ge h-3q>0\),
so the 2-core \(R\) is nonempty.

Every hanging tree outside \(R\) attaches by one edge.
The sum of \(\deg_W(x)-2\) over that tree is minus one.
A damaged site contributes at least minus one by connectivity.
Hence the tree contains a damaged site and strictly fewer
undamaged branching sites than damaged sites. Over all
these trees we lose at most \(2q\) branching sites and
at most \(q\) incidences at the core. In particular
\[
 |V(R)|\ge h-2q,\qquad
 b\bigl(q+\#\{\text{hanging trees}\}\bigr)
                   \le 2bq\le \epsilon |V(R)|.
\]

Finish exactly as in [bounded sites](bounded_sites.md#bounded-degree-finish).
The core inherits the cut profile, is 2-connected for large
enough girth, and has order at least that girth. Use a
minimal tree through the remaining sockets at each damaged
core site and each core site losing an incidence to a hanging
tree. All other sites are kept whole. The socket test, the
physical cut profile and the bounded physical maximum degree
are unchanged, and the displayed estimate bounds the physical
bivalents. The physical expander theorem proves the claim.

## The density bound on each cycle

Reinstate the third defect test. In a nondefective
two-link site \(Y\) with sockets \(s,t\), write \(d,M\)
for the minimum and maximum simple socket path lengths.
We claim
\[
               M\ge 2d+2,\qquad
               \gcd\{\ell-d:\ell\text{ a socket length}\}=1 .
                                                            \tag{1}
\]

The whole site is a block chain from \(s\) to \(t\), since
any off-chain branch would violate the socket condition at
its attachment. It contains at least one nonbridge block by
the minimum internal degree two. In each nonbridge block
the two chain ends have degree at least two and every other
vertex has degree at least three. Its order is at most \(N+1\).
Hence its own maximum exceeds twice its minimum by at least
two, by the [two-edge margin](detour_margin.md). There are
no end bridges or consecutive bridges since the sockets
have degree at least two and nonsockets at least three.
Thus \(k\ge1\) nonbridge blocks give \(M-2d\ge2k-(k-1)\)
by independent concatenation.

No such nonbridge block can be bipartite. Suppose otherwise,
and write \(m,n\) for the sizes of the parts, both at least
two and therefore both below \(N\). The [bipartite
capacity bound](terminal_comparison.md#a-capacity-bound-for-arbitrary-degrees)
applies with either part as the columns. Its proof requires
only dyadic exclusion and fewer than \(N\) columns. Indeed,
after retaining up to three edges per row, any nonzero
solution of the parity equations there pairs selected
incidences at each used row. The simple graph projected on
the used columns is smaller than \(N\), with all degrees
at least three except possibly one, and all its cycles lift
at twice their length. Pruning a possible leaf gives a
contradiction. Consequently, with \(m\) rows and \(n\)
columns,
\[
        3m-2\le\sum_{\text{rows}}\min(3,\deg)
                      \le m+2(n-1).
\]
It follows that \(m\le n\) and by reflection \(n\le m\).
Equality in both orientations would require two bivalents
on each side, impossible. The
[fixed-pair lemma](three_port_gcd.md) in one nonbridge block,
fixing the other block paths, now proves the gcd assertion.

Only (1) is needed in what follows. Thus one may instead
replace the third defect test by failure of (1) at a two-link
site. With this direct menu hypothesis there is no use of
the computer-assisted bound.

Consider any simple quotient cycle with \(t\) nondefective
two-link sites and \(r\) other sites. At the latter fix
arbitrary simple turns, of length zero at identical sockets.
At each of the former independently vary the socket path.
All choices lift to simple physical cycles, of minimum and
maximum lengths \(A,B\) satisfying
\[
                     B-2A\ \ge\ 2t-(t+r)-(b-1)r=t-br .
\]
Here each varied turn contributes at least two by (1),
and every link costs one in the difference. If \(t\ge
br+4b^3\), apply the [integer interval lemma](menu_switches.md#an-interval-from-independently-varied-turns)
to the \(t\) turn menus shifted by their minima. They
are contained in \([0,b]\), each has gcd one and
\(t\ge2b^2\). The resulting cycle lengths include all
integers of some \([A',B']\subseteq[A,B]\) with
\[
                 (A'-A)+(B-B')\le2b^3 .
\]
Thus \(B'\ge2A'\) and \(A'\ge4\), giving a physical
dyadic. In a dyadic-free graph of quotient girth \(g>4b^3\)
we conclude \(r>0\) and, writing \(L=1+b+4b^3\),
\[
                             t+r\le Lr.                     \tag{2}
\]
The same bound holds when additional sites are counted
among the \(r\) instead of the \(t\).

## Removing bridges and controlling the number of links

Take
\[
   J=2+3(b+1),\qquad \rho=1/(2(1+LJ)).
\]
Fix the constants of the positive-density assertion for
this \(\rho\), including its defect tolerance \(\nu\).
Let \(0<\alpha<\min(1/4,\nu)\), take \(0<c<\alpha/36\),
and take the quotient girth threshold \(g\) large enough
for that assertion with \(g>8L/\alpha\).

Let \(f\le cv\) be the number of defective sites.
Delete all quotient bridges, leaving \(q\) nontrivial connected
components \(Q_i\) and possibly singletons. Each \(Q_i\)
has no bridge and has minimum degree at least two. In \(Q_i\)
exclude sites that are defective or incident with an original
bridge, and let \(e_i\) count them. Call a site a node if
excluded or of degree at least three in \(Q_i\). Let \(m_i\)
count the nodes there. Every other site is a nondefective
two-link site in the original graph. By (2), each \(Q_i\)
has \(m_i\ge g/L\). Put \(m=\sum_i m_i\).

Contract the \(Q_i\) in the original quotient to obtain
a forest. Among its other vertices, those of degree at most
one must be defective and hence number at most \(f\). If
\(w\) of the other vertices have degree at least three, summing
degree minus two in the forest gives
\[
 w+\sum_{i=1}^q \deg_{\rm forest}(Q_i)\le 2q+2f .
\]
All original branching sites in the \(Q_i\) count as nodes,
so
\[
                 v\le m+2q+2f,\qquad \sum_i e_i\le 2q+3f .
\]
Since \(2q\le2Lm/g\) and \(f\le cv\), we have \(m>0\).
Indeed \(m=0\) would force \(v=f=0\), impossible in the
remaining nonempty forest. The same inequalities yield
\(v<2m\) and \(\sum_i e_i<\alpha m\). Choose \(Q_i\)
with \(e_i<\alpha m_i\).

Suppress its nonnodes into chains between nodes, keeping
the number of internal sites on each chain as a weight.
By (2) and \(g>2L\) there are no loops or parallel edges.
The resulting simple graph on \(m_i\) nodes is connected
and bridgeless. Keep the following edges.

* Take a spanning tree and, for each tree edge, one
  nontree edge crossing its fundamental cut. This exists
  by bridgelessness. The union is connected with no bridge,
  since every retained edge is on a fundamental cycle.
* At each nonexcluded node preserve three incident edges
  and enough edges at each physical vertex to maintain
  physical degree at least three and keep an incidence
  at every occupied socket. At most \(3(b+1)\)
  choices per such node suffice, since it lost no bridges
  and is nondefective.

The union remains bridgeless and has at most \(Jm_i\) edges.
On every simple cycle in it, the sum of weights is at most
\(L\) times the number of its edges by (2). This inequality
sums over edge-disjoint simple cycles and hence holds on
every even subgraph. Take a uniform random even subgraph,
including the empty one among the choices. Each edge is
present with probability \(1/2\), by toggling a cycle
containing it. Thus the sum of all retained weights is
at most \(LJm_i\).

Restore just the chains of the retained edges, with their
original linked sites and the whole interiors of all remaining
sites. The new quotient is a subgraph of the original one
and has order \(u'\) between \(m_i\) and \((1+LJ)m_i\).
It has at least \(m_i-e_i\ge\rho u'\) branching sites,
and at most \(e_i<\nu u'\) sites can fail either of the
first two tests. The positive-density assertion now
gives the contradiction, proving the theorem.

## Scope

In particular, if there are initially no defective sites,
deleting at most \(cv/4\) links cannot both give quotient
girth at least \(g\) and leave a dyadic-free graph. The
deletions spoil at most \(cv/2\) sites and
leave at least \(v/2\) branching sites. Hence in a dyadic-free
graph with no defective sites, a maximal
edge-disjoint family of quotient cycles shorter than \(g\)
has more than \(cv/(4g)\) members.

This last normalization counts branching sites. If a
dyadic-free 2-connected gadget of order at most
\(\min(b,N+1)\) with
exactly two bivalents and all other degrees at least three
exists, then arbitrarily long open chains of such gadgets
have only two defective sites, acyclic quotient and no dyadic. A tolerance proportional to all sites would
therefore require more than the two-terminal bound used here.
