# Shared ports, matching gains and connecting ladders

Use the graph, maximal chain and orientation in
[the separator budget](separator_budget.md). In particular \(s,t\)
are bivalent, the other vertices have degree at least three,
\(H+st\) is 3-connected and \(H\) has no square.
The distance \(d\) is at least three and \(b\) denotes the longest
simple terminal length. Here we also exclude octagons for the
main quantitative result.

A **disjoint cell** lies between consecutive disjoint pairs.
An **overlap** has pairs \(\{a,w\},\{z,w\}\). Call it elementary
if the region has no vertices besides these three. After dropping
edges in the pairs, it is a single edge \(az\), since deleting
\(w\) must still permit passage.

**Theorem.** Suppose all overlaps are elementary and there are
\(k\ge1\) disjoint cells. Between any two successive disjoint
cells require the right pair of the first and the left pair of
the second to be disjoint. Equivalently the intervening string
of overlaps advances both rails as defined below. The initial and
final strings may be empty and may carry a stationary port.
Then
\[
                  2(b-2d)\ \ge\ -4+(k-1)/2.
\]
In particular \(b\le2d\) forces \(k\le9\), with at most five
elementary overlaps per string. This includes unbounded
degrees. Adjacent disjoint cells with **no** intervening
overlap are outside this theorem, as are interiors of
non-elementary overlaps. We also give valid recurrences for those
cases.

## Arbitrary overlaps

Use the prefix lengths \(U,F,f\) of
[the budget argument](separator_budget.md#how-much-freedom-is-left).
They refer to the graph built so far. An edge lying in a separating
pair can be omitted, or processed once on either adjacent side.
In these formulas assign such edges before forming the corresponding
prefix or local region, without duplicating any edge.

Take a whole consecutive run carrying \(w\), with outer pairs
\(\{a,w\},\{z,w\}\), \(a\ne z\), and call its physical graph \(J\).
For a proper route forbid all three ports internally, and use

* \(B\) for the longest proper \(a,z\) length and \(D\) for the
  shortest,
* \(P\) for the longest proper \(a,w\) length,
* \(H_0,S,T\) for longest arbitrary simple lengths on \(a,z\),
  \(a,w\), \(w,z\), respectively.

Omit terms using a nonexistent route. \(J-w\) connects \(a,z\)
by the individual regions. The following simultaneous inequalities
are lower bounds for separate paths.
\[
\begin{aligned}
 F'(z)&\ge F(a)+B,\\
 U'(z)&\ge\max\{U(a)+B,\ F(a)+H_0,\ F(w)+T\},\\
 F'(w)&\ge\max\{U(w),\ F(a)+P\},\\
 U'(w)&\ge\max\{U(w),\ F(a)+S\}.
\end{aligned}
\]
Indeed inside the old prefix only \(a,w\) can be used by a
new segment. A segment using both must start after a prefix
avoiding the other one. Staying at \(w\) needs no edge, and
even \(U(w)\) is now clean at \(w\), since \(z\) has not yet
occurred. Similarly
\[
 f'(z)\le f(a)+D,\quad f'(w)\le f(w),
\]
with optional improvements using proper routes across the other
two pairs. For \(Z=\sum f\) this gives \(Z'-Z\le D\), and
also the sum of the two shortest **proper** \(a,w\) and \(w,z\)
lengths as an upper bound when both exist.

For \(W=\sum (U+F)\) put \(r=F(w)-F(a)\),
\(e=U(a)-F(a)\), \(g=U(w)-F(w)\). Subtracting gives
\[
\begin{split}
 W'-W\ \ge\ &2B+g+\max(0,H_0-B-e,T+r-B-e)\\
             &+(P-r-g)_++(S-r-g)_+ .
\end{split}
\]
This avoids counting a stationary site twice. In particular one
cannot freely put a full chart on each side of a clean \(a,z\)
route. Both charts might use \(w\) internally, repeating it
across the run.

### Fans at the ends of a persistent run

For each non-elementary overlap its cap after adding the two
pair edges is 3-connected by the maximal-chain argument. Deleting
\(w\) therefore leaves a 2-connected block, with at least one
internal site adjacent to \(w\) by the degree of \(w\) in the
cap. Thus \(J-w\) is a series of such blocks and single edges.
Suppose \(D\ge2\). Call an end bare if its first block is a
single edge and it is not itself adjacent to \(w\) within \(J\).
With \(h\) bare ends we have
\[
 S+T\ \ge\ 2D+\operatorname{dist}_J(a,w)
                    +\operatorname{dist}_J(w,z)-2h.
\]

For \(T\) use a path from \(w\) through \(a\) to \(z\).
If \(wa\) is present, continue directly along the chain.
In a nonbridge first block, take a two-fan from \(a\) to its
opposite pole and to an internal neighbor of \(w\), distinct
targets. Such a fan exists by 2-connectivity. Attach the spoke
and continue from the opposite pole. The two portions have lengths
at least \(\operatorname{dist}_J(w,a)\) and \(D\).
For a bare end \(a\), move one step inward to \(a'\). Either
\(a'w\) is present, or the next block is a nonbridge by degree
at least three at \(a'\). Apply the construction there, losing
at most one in each lower bound. This uses all actual edges
from interior junctions to \(w\), retaining those edges in the
run. It also proves that \(w\) is reachable in this case.
Use the reversed argument for \(S\). These routes can use both
outer ports, so their inequality alone does not license a clean
transition on either side.

## Extra gain when a disjoint cell can use unrestricted paths

Use \(A,B,G\) locally as in
[the cell theorem](cell_two.md), with four distinct ports
\(a,b,c,d\) and no edges \(ab,cd\) in the cell.
Here \(b,d\) are port names. We prove
\[
                  G-2A\ge4.
\]
If in addition there are exterior paths of lengths three and
four between the two ports on one side, each internally disjoint
from the entire cell, then
\[
                  G-2A\ge5
\]
under octagon exclusion. The two exterior paths need not be
disjoint from one another. Call their side \(c,d\). In this
second claim no path inside the cell between \(c,d\) can have
length four or five.

Relabel the [complementary charts](chart_ports.md) so
\(G\ge p+2q\), with \(p=d_{ac}+d_{bd}\) the sum on the two
omitted types, \(q=d_{ad}+d_{bc}\), \(A=\min(p,q)\). The
shortest lengths here are proper. In particular \(G\ge3A\).
When \(G=p+2q\), every passage in the two chosen charts is
shortest for its type, by adding the lengths of the two physical
chart traversals. The two simultaneous channels at whichever
left port is doubled in a chart therefore give a \(c,d\) path
of length equal to that row sum of the distance matrix. Both
rows occur.

First record two observations.

1. Suppose \(p=q=k+1\) and a port, say \(a\) after possible
   transposition, is adjacent to both opposite ports. The other
   two cross distances are \(k\ge2\) by square exclusion and
   equal sums. At least one of the proper lengths from \(b\)
   varies, by the
   [equal-sum rigid-port lemma](cell_two.md#a-rigid-port-with-equal-matching-sums).
   Take a proper \(bd\) path of length \(l\ge k+1\), exchanging
   \(c,d\) if necessary. Following it by \(d,a,c\) gives
   \(M_{bc}\ge l+2\). A fan from \(b\) to \(c,d\) in the
   cell minus \(a\) gives \(M_{ad}\ge1+2k\) by prepending
   \(a,c\) to its concatenation. This fan exists by
   2-connectivity of the cap minus \(a\), stopping at first
   arrivals at the targets, so the cap edge \(cd\) is not
   needed. Hence \(G\ge 3A+l-k\).
2. Suppose \(ac,ad,bc\) are edges and \(d_{bd}=2\), via a
   site \(z\). A longer proper \(bd\) path of length \(l\)
   gives \(M_{ac}\ge2+l\) and \(M_{bd}\ge3\) via the three
   edges. Without a longer proper path, the route via \(z\)
   is unique by square exclusion. Neither \(a\) nor \(c\)
   can see \(z\), by squares. A third neighbor of \(z\)
   lies in a component off \(a,b,c,d,z\). This component
   cannot see \(b,d\), since either contact gives a longer
   proper \(bd\) route. It must see both \(a,c\) by
   3-connectivity. Its \(z,a\) passage has length at least
   three by the square through \(d\) if length two.
   Thus \(M_{bd}\ge5\) using \(b,z\), that passage and \(a,d\),
   and \(M_{ac}\ge4\) using \(a,d,z,b,c\). This gives \(G\ge9\).

For the first claim only \((p,q)=(3,3),(3,2)\) could give
\(G-2A<4\). Four unit distances would be a square. In the
first case the two length-one edges share a port, so observation
1 applies. The second case uses observation 2.

For the second claim suppose \(G-2A\le4\).

* For \(A=4\) we must have \(p=q=4\) and \(G=12\).
  The two row sums total eight and are each at least two.
  Avoiding four and five forces two and six. Observation 1
  contradicts equality.
* For \(A=3\), the possibility \((p,q)=(4,3)\) requires
  equality. The two row sums total seven, so one has length
  four or five. Otherwise \(p=q=3\). The two unit edges
  share a port. If that port is \(a\) or \(b\), the other
  left port has two distance-two passages to \(c,d\).
  Their intermediate vertices are distinct by square
  exclusion through the common left neighbor. They give
  a length-four \(c,d\) path. If the common port is \(c\)
  or \(d\), observation 1 after transposition gives a longer
  proper route of length \(l\ge3\) to the other right port.
  Since \(G\le10\), necessarily \(l=3\). Prepending the
  corresponding unit edge gives a length-four \(c,d\) path.
* For \(A=2\) the larger matching sum is at most four.
  With three unit edges label them \(ac,ad,bc\), preserving
  the side \(c,d\). If \(d_{bd}=3\), prepend \(cb\) to a
  shortest proper \(bd\) route. If \(d_{bd}=2\), observation
  2 and \(G\le8\) force a longer proper \(bd\) route of
  length exactly three. Both yield the forbidden length four.
* The remaining distance pattern is \(ac=bd=1\) and
  \(d_{ad}=d_{bc}=2\), via \(r,t\) respectively. Here
  \(M_{ad},M_{bc}\ge4\), by using the other two-edge
  route and the two unit edges. Thus both equal four.
  If \(r=t\), use \(c,a,r,b,d\). Otherwise \(r,t\)
  lie in different components off the ports. A path from
  \(r\) to \(t\) there gives a \(bc\) route by \(b,d,r\)
  then the path and \(t,c\), of length at least five unless
  \(rt\) is an edge. That edge would give the square
  \(r,a,c,t,r\). The component of \(r\) must see a third
  port by 3-connectivity. If it sees \(b\), any route from
  \(r\) to \(b\) through that component has length at most
  two by \(M_{bc}=4\) using \(c,a,r\). Appending \(bd\)
  yields a \(cd\) path of length four or five. Hence the
  component sees \(c\), with an \(r,c\) route of length
  at most two by \(M_{bc}=4\) using \(b,d,r\). Length
  two gives a square through \(a\), so \(rc\) is an edge.
  Interchanging \(a,b\) and \(c,d\) simultaneously gives
  \(td\) as an edge. Then \(c,r,d,t,c\) is a square.

This proves the stronger gain.

## Strings of elementary overlaps

Follow the two initial sites along a string. At each step leave
one site fixed and advance the other along its moving edge.
Because a site belongs to an interval of pairs, a new site
has never occurred earlier. The result consists of two
vertex-disjoint paths \(P_0,\ldots,P_m\) and \(Q_0,\ldots,Q_n\),
either possibly of length zero. The only other edges in the
string are edges of separator pairs, called rungs \(P_iQ_j\).
Include all of them, keeping the adjacent disjoint cells free of
edges within their port pairs.

In order of occurrence the two rung coordinates are nondecreasing.
Every internal site on either path must have a rung, since it
has no neighbors outside the string and has degree at least
three. Thus consecutive rung coordinates differ by at most one
in each position. A step \((1,1)\) gives a square, as do two
successive steps of either kind \((1,0),(0,1)\), by taking
the first and third rungs. Hence there are at most two rungs.
If there are two, they share a coordinate. In particular
\(m+n\le5\), by counting covered internal sites. With only one
moving rail its length is at most three.

For an internal string advancing both rails, take straight
short routes costing \(m+n\) in total. For the long comparison
use two matched routes, individually avoiding every other
boundary site. Write \(V\) for the maximum possible sum and
call \(2(m+n)-V\) the loss. It is at most \(m+n\) by the
straight routes. If both rails have interior sites, there is
a rung with both contacts interior. Indeed the rungs share
one coordinate if there are two, so that common coordinate
must be interior and one other coordinate must be interior.
Swap rails via the chosen rung on **each** of the two
separately tested paths. The sum is \(m+n+2\), so loss
is at most three.

Consequently the only case possibly losing more than three
has \(m=3,n=1\) up to exchange. Its loss is at most four.
The rungs are at \((1,j),(2,j)\) for the same \(j\in\{0,1\}\).
At the end opposite \(Q_j\) they supply exterior paths of
lengths three and four for the adjacent disjoint cell. For
example at \(j=0\) take \(P_3,P_2,Q_0,Q_1\) and
\(P_3,P_2,P_1,Q_0,Q_1\). The other ports of the adjacent
cell are outside this string. Thus the extra gain just proved
applies.

For an initial string include \(sP_0,sQ_0\). Its short cost
is \(2+m+n\). Count its long cost as \(2+V\), using separate
routes from \(s\) to the two far ports, each avoiding the
other far port. Then \(2(m+n)-V\le2\). Indeed it suffices
to consider \(m+n\ge3\). A stationary rail is impossible
in this case, since the required rung at \((1,0)\) or
\((0,1)\) makes a square through \(s\). If both rails
have interior sites, use the interior rung as before, gaining
two in total. At \(m+n=5\) we need one more. The rails have
lengths three and two up to exchange, and the rungs are
\((1,1),(2,1)\). To reach \(P_3\) use the first rung from
the \(Q\)-rail, gaining one, and to reach \(Q_2\) use the
second rung from the \(P\)-rail, gaining two. Finally if
\(n=1\) and \(m=2\) or \(3\), the rung at \(P_1\) must go
to \(Q_1\) by the square through \(s\). The same holds for
the required rung at \(P_2\) when \(m=3\), since both rungs
share a coordinate. Reach \(Q_1\) through \(P_{m-1}\),
gaining \(m-1\), and go straight to \(P_m\).
The final string works in reverse. Empty end strings use
only the terminal edges and have zero loss.

## Summation

For the short comparison choose a shortest matching of cost
\(A_i\) at each disjoint cell, and the straight rails in all
strings. For the long comparison use the unrestricted matching
of cost \(G_i\) at **every** disjoint cell, and the indicated
long matchings in the strings. These choices concatenate into
two simple terminal paths in each comparison. Indeed every
internal string advances both rails, so the unrestricted
cells have disjoint vertex sets. A selected string route avoids
the unused sites of both neighboring pairs. The terminal
strings satisfy the corresponding one-sided condition. Distinct
routes in a single comparison may intersect each other, which
does not affect either simple path.

With sums over the strings including the two end strings, put
\(r_j=m_j+n_j\). We have
\[
 2d\le4+\sum_i A_i+\sum_j r_j,\qquad
 2b\ge4+\sum_i G_i+\sum_j V_j .
\]
If \(h\) of the \(k-1\) internal strings are of the exceptional
\(3,1\) type, at least \(h/2\) distinct disjoint cells have
the stronger gain, since any cell adjoins at most two strings.
Therefore
\[
\begin{aligned}
 2(b-2d)
 &\ge -4+\sum_i(G_i-2A_i)-\sum_j(2r_j-V_j)\\
 &\ge -4+4k+h/2-4-3(k-1)-h\\
 &=-4+(k-1)-h/2\ \ge\ -4+(k-1)/2 .
\end{aligned}
\]
This proves the theorem. The recurrence above also applies
to persistent overlaps between unrestricted cells, but this
independent summation requires the indicated disjointness.

**Distance.** In the theorem, narrowness also implies
\(d\le4k+7\le43\). Indeed \(G_i\ge3A_i\), so writing
\(\ell_j=2r_j-V_j\) for the loss gives
\(\sum_i A_i\le4+\sum_j\ell_j\).
An internal string has \(r_j+\ell_j\le8\), including the
\(3,1\) case. An end string has \(r_j+\ell_j\le7\).
Thus \(2d\le 8+14+8(k-1)\). If there is no disjoint cell
and all overlaps are elementary then \(d\le4\) by the two
straight routes and the bound of five moving edges.

# Allowing adjacent disjoint cells

Here is a stronger result. Call a maximal nonempty run of disjoint
cells a cluster. Continue to require every overlap to be elementary.
Between any two consecutive clusters require the ladder to advance
both rails. The cells **inside** a cluster can be consecutive
without any ladder between them.

**Theorem.** Under these hypotheses and square and octagon
exclusion, if the first and last regions are disjoint cells, then
\(b>2d\). This uses the [end charge](end_charge.md). The new case
is when there is more than one cluster. We first prove two
additional local estimates, returning to the cell notation
\(a,b,c,d\).

## A gain at an endpoint with a length-two exterior on both sides

If each side has an exterior two-edge path and at least one
side also has an exterior three-edge path, then \(G-2A\ge5\).
As before each exterior path is required to miss all other
cell sites. No same-side route of length two or six exists,
and on one side length five is forbidden too. In particular
no site is adjacent to both members of either side.

Suppose \(G-2A\le4\). If \(A=4\) then \(p=q=4\) and all
chart lengths are minimal. The two row sums on the side
excluding five total eight, so they are both four. Equality of
the two matching sums makes the rows identical. A unit entry
would then give a forbidden common neighbor. All entries are
two. The four intermediate sites are distinct by the common
neighbor prohibition, giving an octagon.

If \(A=3\), two adjacent unit cross edges are impossible.
Thus \(p=4,q=3\) with one unit entry and three two-edge routes.
Together these form a physical seven-cycle, since again their
intermediate sites are distinct. Complementary arcs to the
shorter matching of cost three give \(G\ge14-3=11\), impossible.
If \(A=2\), the other matching costs at least four and the
bound on \(G\) forces its cost to be four. Both of its routes
have length two. The six-cycle with the two direct edges gives
\(G\ge12-2=10\), also impossible.

## A simultaneous variation fact

Two **disjoint** proper paths covering all four ports form a
linkage. There are at least two different total lengths among
the linkages of a square-free cell. This assertion is stronger
than allowing independent proper paths in the matching sums.

Indeed there is a linkage, for instance the outside channels
of a chart. Suppose all linkages have the same total. Fix
one, calling its two tracks \(P,Q\), both oriented from left
to right. A passage between sites of one track, internally
off both, must have exactly the length of its span by replacing
that segment. Thus neither track has a chord. A component off
the tracks has at most two contacts per track by the tree
distance argument: join three putative contacts as leaves of
a tree through the component, impossible since their distances
would be distances on a line. Two contacts on the same track
have separation at least three by square exclusion and equality.
There are at least three contacts in total by 3-connectivity of
the cap. In particular the component sees both tracks. It
satisfies the deletion condition in the
[equal-ear lemma](equal_ears.md), again by 3-connectivity.

A connection between tracks is provided by such a component
or by a direct rung. For two different providers with contacts
\(P_i,Q_j\) and \(P_k,Q_l\) satisfying \(i<k,\ j>l\), swap
the tracks. Use \(P\) up to \(i\), the first connection,
then \(Q\) from \(j\), and separately \(Q\) up to \(l\),
the second connection and \(P\) from \(k\). These are disjoint
proper paths, even when some contacts are endpoints. Hence
the two connection lengths must sum to
\[
                        (k-i)+(j-l).
\]
Each length is fixed. By the equal-ear lemma any provider
in such an inversion is a direct rung or the exceptional
component consisting of a single edge with two contacts on
each track.

No exceptional component exists. Suppose its contacts are
\(P_i,P_{i+3},Q_j,Q_{j+3}\). Its low-low and high-high
connections have the same length \(l=2\) or \(3\), and the
other two have length \(5-l\). At \(P_{i+1}\) a third
incidence must lead to a different provider contacting some
\(Q_y\). This inverts with at least one of the indicated
low-low and high-high connections. The new provider cannot
be exceptional, since its length-three contact interval on
\(P\) would strictly interlace the old interval. Two interlacing
equal replacements from different components lengthen the
track by twice the overlap, by using both passages and reversing
the overlap. The provider is therefore a rung. The inversion
equalities give
\[
 y=j+l\text{ if }y>j,\qquad y=j+4-l\text{ if }y<j+3 .
\]
If \(l=3\) the only choice \(y=j+3\) gives a square with
the two-edge connection \(P_i,Q_{j+3}\). If \(l=2\) the
choice is \(j+2\). Reflection gives the rung from \(P_{i+2}\)
to \(Q_{j+1}\), again a square.

All off-track components therefore avoid inversions with other
providers. None can have two contacts on both tracks. Indeed
an internal site strictly between its \(P\)-contacts would
need a third incidence to another provider. Any contact of
that provider on \(Q\) gives an inversion with one of the
two extreme choices. Otherwise, after exchanging tracks if
necessary, choose an inclusion-maximal doubled interval
\([i,k]\) on \(P\) with sole opposite contact \(Q_j\).
No other component has \(P\)-contacts strictly straddling
either endpoint: that would strictly interlace the interval
or properly contain it. No component has \(Q\)-contacts
strictly straddling \(j\), since any of its \(P\)-contacts
would yield an inversion with \(P_i,Q_j\) or \(P_k,Q_j\).
For either \(h=i,k\), deleting \(P_h,Q_j\) now separates
the prefixes of the tracks from their suffixes. A cross
passage from strictly before one deletion to strictly after
the other would also invert with that component. At least
one of the two separating pairs is neither port pair. This
contradicts the separator hypothesis implied by the cap.

There are now only rungs. The left ends have rungs to strictly
positive opposite positions by their cap degrees and absence
of the left-pair edge. The inversion equality forces the two
positions to be one, giving a square. This proves variation.

## Allowing the other port on just one side

At the outer end of a cluster let \(a,b\) be the outer ports
of that cell, \(c,d\) the inner ones. Define \(B^*\) like
\(B\) but allow the other **outer** port internally, still
avoiding the other inner port. Suppose there are exterior
paths of lengths three and four on \(a,b\). Then
\[
                         G+B^*-4A\ge3 .
\]

If \(X-\{c,d\}\) is connected, take a linkage of total length
at least \(A+1\) by simultaneous variation. Within that
connected graph join its tracks by a path of length \(h\ge1\)
internally missing both. Swap the tails using this path once
in each direction, now in two independent choices. The
resulting two simple paths may use the other outer port,
but not the other inner port. Their total is that of the
linkage plus \(2h\), giving \(B^*\ge A+3\).

Otherwise there are exactly two components, one containing
each outer port, since adding \(ab\) connects them. Each outer
port has a fan to the inner pair avoiding the other outer port,
by 2-connectivity of the cap after deleting the latter. These
fans have interiors in their own components. Extend any longest
proper \(ac\) path by a route from \(c\) via \(b\) to \(d\)
using the fan on the other side. This yields
\(M_{ad}\ge L_{ac}+d_{bc}+d_{bd}\). Using both terms of
whichever matching supplies \(B\), the same argument gives
\(G\ge B+p+q\). Hence
\[
          G+B^*-4A\ge 2(B-A)+|p-q|.
\]
Here \(B>A\) by simultaneous variation. A failure thus
requires \(p=q\) and \(B=A+1\). At most one type in each
matching varies, so the varying types share a port. Some
port is rigid to both opposite labels. By the equal-sum
rigid-port lemma it sees just those two labels. It cannot
be an inner port. Indeed any component off the four ports
would have to see at least three ports, hence both inner
ones since the outer pair is disconnected after removing
them. With no interior the required degrees force a square.

Thus say \(a\) has just the neighbors \(c,d\). The two minima
from \(b\) are both \(k\ge2\), and all proper paths from \(b\)
have length \(k\) or \(k+1\). Write \(F=X-\{a,c,d\}\),
connected and containing \(b\). Every vertex other than \(b\)
has degree at least two in \(F\), since it cannot see both
\(c,d\) by the square through \(a\).

There is no even cycle in \(F\). From such a cycle take three
disjoint paths in the cap to \(b,c,d\), allowing a zero
path at \(b\). This uses Menger and 3-connectivity. Trim to
the last cycle contacts and first target contacts. None can
use the isolated-on-deletion site \(a\) or a cap edge before
reaching its target. The two routes from \(b\) to either
inner target via the cycle have even length difference and
thus equal lengths. Both contacts would have to be antipodal
to the \(b\)-contact, impossible. Consequently every block
of \(F\) is a bridge or an odd cycle, since a cycle with a
chord or a proper ear gives a theta and an even cycle.

Root the block tree at \(b\). Each terminal block is a cycle,
as a nonroot leaf vertex cannot have degree one. There is
at least one block since \(k\ge2\). At a terminal cycle with
entry \(z\), every other vertex sees one inner label. The
two cycle arcs from \(z\) to each such vertex differ by at
most one, using the fixed prefix from \(b\) to \(z\) and
the exit edge. Hence the cycle is a triangle. Its two other
vertices see different labels by 3-connectivity (delete the
entry and one label). Two terminal triangles with the same
entry would make a square via one label. With distinct entries
their four-edge \(c,d\) paths make an octagon. There is just
one terminal triangle, and no earlier cycle block, since two
independent odd-cycle choices give spread at least two to an
inner label. If \(b\) were above the entry on a bridge chain
it would have only one neighbor in the cell, impossible.
Thus the entry is \(b\). A length-three path from \(b\)
to \(c\), followed by \(ca\), contradicts the exterior
four-edge path by forming an octagon. This proves the estimate.

## Paying for the ladders

Use two trials. Each trial consists of two separate terminal
paths obtained by concatenating actual matched endpoints. The
two paths in one trial need not be disjoint, and neither
need the different trials. In each cluster of two or more
cells alternate the unrestricted \(G\) and the proper \(B\)
choices in one trial and reverse their roles in the other.
A cluster of one cell will instead use \(G\) in both.
We specify the end adjustments below.

For each group of paths measure its gain by the average over
the two trials of its sum of long lengths, minus twice a
chosen sum of short lengths. Each ladder advancing both
rails uses the straight rails for its short sum. Charge a
base loss of two per ladder. The following conventions may
use a larger loss, charged to one of the adjacent clusters.

* If both rails have interior vertices, the previous argument
  gives loss at most two, including lengths three and two.
  Two unit rails also have loss at most two. In the three-by-two case
  the rungs have coordinates \((1,1),(2,1)\). Take
  \(P_0,P_1,P_2,Q_1,Q_2\) and
  \(Q_0,Q_1,P_1,P_2,P_3\) separately. The total is eight,
  and neither route uses the other boundary sites.
* Otherwise, up to exchange and direction reversal, the rails
  have lengths \(m=2\) or \(3\) and \(n=1\), with a rung
  at \((1,0)\) and also one at \((2,0)\) if \(m=3\).
  Call the \(Q_0\)-end the near end and the \(Q_1\)-end the
  far end. For \(m=2\) use either coordinate with a rung
  at \(P_1\) to designate the near end. Call these the
  medium and long cases respectively. The near pair has an
  exterior two-edge path, and in the long case also a
  three-edge path. The far pair of a long ladder has exterior
  lengths three and four.

In the latter two cases, if the cell at the near end uses
\(G\), traverse the two straight rails and charge an extra
loss of \(m-1\) to its cluster. If it uses \(B\), choose
the two routes
\[
 P_0\leadsto P_{m-1},Q_0,Q_1,\qquad
 Q_0,P_1\leadsto P_m.
\]
Their sum is \(2m+1\), giving loss one. Thus credit one to
the near cluster. The first path visits the other near port
but this is permitted since the adjoining choice is proper.
Neither route uses the other far port. Consequently at the
far end of a long ladder the cell, when scheduled for \(B\),
can always use \(B^*\) instead. These choices also work
with the orientation reversed.

Each cluster has at most one ladder at each end. When a
cluster has at least two cells the end adjustments concern
distinct cells. The rules ensure each single path remains
simple: inside a cluster at most one of two neighboring choices
can use the other shared site. A ladder avoids unused boundary
sites except as expressly allowed, and its two end pairs are
disjoint. The chain interval property rules out further
intersections between different clusters. Endpoint matching
only determines which of the two trajectories in a trial
continues along which route, imposing no further restrictions.

## Final balance

At a cluster let \(i\) count adjacent long ladders presenting
the near end, and \(o\) those presenting the far end.
For an internal cluster of \(r\ge2\) cells take short sum
\(\sum A_j\). Before the ladder adjustments its gain is at
least \(r\) by averaging \(G_j,B_j\) and using the cell
inequality. Using \(B^*\) on the far side of long ladders
adds at least \(o/2\) to this lower bound. The medium
adjustment averages zero and the long near-end adjustment
averages \(-1/2\). Thus the gain including adjustments is
at least \(2+(o-i)/2\).

For one internal cell the raw gain is \(G-2A\ge4\).
If there are \(m_0\) medium near ends, the adjusted gain is
at least \(4-2i-m_0\). This is at least \(2+(o-i)/2\)
unless \(i=2\) or \(i=m_0=1\), since \(i+o+m_0\le2\).
In either exceptional case both sides have exterior length
two and one side has length three, so the raw lower bound
improves to five, enough in both cases.

For an end cluster we prove the lower bound
\(3/2+(o-i)/2\), counting its terminal edges in the lengths.
By symmetry treat the initial cluster. If it has \(r\ge2\)
cells, use the [end result](end_charge.md) through its first
cell. Use shortest clean paths to the two exits for its short
sum \(Z\). For the two long trials use the two unrestricted
and the two clean prefixes respectively. Their combined sum
\(W\) satisfies \(W-4Z\ge1\), giving gain at least \(1/2\).
Start the remaining \(r-1\) cells with \(G\) after the clean
prefixes and \(B\) after the unrestricted prefixes. The same
alternation and ladder adjustments as before give the bound
\(1/2+(r-1)+(o-i)/2\).

For a one-cell initial cluster take the long sum at least
\(2+G\) in each trial. The two unit edges can be prefixed
separately. With \(a,b\) the two neighbors of the physical
terminal \(s\), take short sum \(2+D_0\), where
\[
      D_0=\min(d_{ac},d_{bc})+\min(d_{ad},d_{bd})\le A .
\]
The raw gain is at least \(G-2A-2+2(A-D_0)\).
This is at least two, sufficient unless there is a medium
or long near end. In either case both sides have an exterior
two-edge path, the first through \(s\). The long case adds
a three-edge path on the far-from-\(s\) side of the cell.
Thus \(G-2A\ge5\) there, giving gain at least one after
paying the two extra units. This is the required bound
when \(i=1\).

In the medium case the gain must be at least three before
paying one unit. Otherwise \(G-2A=4\) and \(D_0=A\).
The argument with exterior two-edge paths above rules out
\(A=2,3\) without needing the extra three-edge path. For
\(A=4\) the matching sums both equal four and \(D_0=A\)
makes both rows identical. No entry can be one by the
two-edge prohibition. All entries two give an octagon.
This proves the end bound.

With \(n\ge2\) clusters, the near and far counts of long
ladders cancel in the sum. The adjusted gains of all clusters
sum to at least
\(3+2(n-2)=2n-1\). The base losses on the \(n-1\) ladders
total \(2n-2\). Thus the average long sum minus twice the
short sum is at least one. Each trial has sum at most
\(2b\), while the concatenated short sum is at least \(2d\).
It follows that \(2(b-2d)\ge1\), proving the theorem.
For just one cluster, with the assumed disjoint first and
last regions, use [the disjoint-chain proof](end_charge.md).

The cases still omitted here include non-elementary overlaps
and strings carrying a port unchanged from one cluster to
the next. The theorem also needs a disjoint region at each
terminal end.

**At a terminal triangle.** Under the elementary-overlap
hypothesis, if the very first region is an overlap then \(s\)
lies on a triangle. Indeed the moving site of \(N(s)\) has
only \(s\), its successor and the stationary site as possible
neighbors. All three are required. The first rung of the
initial ladder is therefore at \((0,0)\). No later rung
is possible, since a step to \((1,0)\) or \((0,1)\) makes
a square through \(s\), and a step to \((1,1)\) makes a
square using the first rung. Hence each rail advances at
most once, and at most two elementary overlaps can precede
the first disjoint cell. The same conclusion holds at \(t\).
In particular, for triangle-free terminal neighborhoods
the end restriction is automatic whenever there is a
disjoint cell and every overlap is elementary.
