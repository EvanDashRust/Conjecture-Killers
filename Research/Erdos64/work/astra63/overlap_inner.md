# Inside an overlap with two moving endpoints

Let the overlap have ports \(a,w,z\), and write \(K=J-w\)
for the physical graph after removing the stationary port.
The capped overlap is 3-connected, so \(K\) is 2-connected.
Every bivalent site of \(K\) other than \(a,z\) sees \(w\).
Write \(D,B\) for the shortest and longest simple \(a,z\)
lengths in \(K\), and \(A\le D\) for their distance
in \(J\), allowing \(w\).

**Partial theorem.** Suppose \(J\) has no square. If \(D\ge3\)
and both \(K-a\) and \(K-z\) are 2-connected, the following conditions suffice
for \(B\ge2D-1\), hence for \(B\ge2A-1\).
Adjoin \(N_K(a),N_K(z)\) as the two boundary sets of a
maximal chain of interior separating pairs of \(a,z\), counting
each set only once. Require the successive sets to be disjoint.
The boundary sets may have arbitrarily large cardinality. In the
case of just the two boundary sets there is the stronger estimate
\(B\ge3D-4\), without needing square exclusion or the degree
hypothesis in \(K\).

The two deletion hypotheses are **additional**, implied by
3-connectivity of \(K+az\) but with no corresponding restriction
on cuts through two internal sites. The theorem also leaves
nested overlaps open. At \(D\le2\) the desired estimate
follows from 2-connectivity and square exclusion alone, by
taking two internally disjoint routes.

## Doubling one exit with arbitrarily many entrances

Here is a version of the [chart lemma](chart_ports.md) for larger
port sets. Let \(G\) have disjoint sets \(L=\{x,y\},R\)
with \(|R|\ge3\). Assume that the only set of at most
two vertices meeting every \(L,R\) path is \(L\), and that
each vertex of \(R\) has a two-fan to \(x,y\).
Then one can select two ports in \(R\) and find a chart on
these four ports doubling \(x\), or, by symmetry, doubling
\(y\) with possibly a different selection. The **unselected**
ports may be used internally.

Indeed find three paths \(P_1,P_2,Q\) from \(x,x,y\)
to three distinct vertices \(r_1,r_2,r_3\) in \(R\),
disjoint except for the common start of the first two.
This is the integral flow of the chart proof using capacity
one at every vertex other than \(x\), capacity two at \(x\)
and treating all of \(R\) as sinks. A cut of capacity less
than three would supply a forbidden separator. Truncate at
the first sink. A direct edge causes no duplication here.

We may arrange that in \(G-x\) no single vertex other than
\(y\) separates \(y\) from all three chosen sinks, counting
deleted sinks as separated. If there is such a blocker, let
\(q\) be the first common blocker along \(Q\) from \(y\).
In \(G-\{x,q\}\) go from \(y\) to another sink,
possible by the separator assumption. This route cannot meet
\(P_1\) or \(P_2\), since one could then follow that
path to its sink avoiding \(q\). Use the route instead of
\(Q\). To see that any new common blocker \(q'\) is
impossible, take an old simple path from \(y\) to \(r_1\)
in \(G-x\), available by the fan hypothesis.
Both \(q,q'\) lie on it and \(q'\ne q\). If \(q'\)
occurs later, the new route reaches \(q'\) avoiding \(q\)
and can continue to \(r_1\), impossible. If earlier,
\(q'\) blocks every path from \(y\) to \(q\) by the
same suffix argument. Thus it was already a common blocker
earlier on the old \(Q\), also impossible.

For each \(i=1,2\) test the four ports
\(x,y,r_i,r_3\). If only the two sides separate them
in size at most two, the original chart lemma suffices. Otherwise
there is a further separator \(T_i=\{p_i,q_i\}\)
with \(p_i\) on \(P_i\) and \(q_i\) on \(Q\),
because these two paths are disjoint. In \(G-T_i\), the other
track \(P_{3-i}\) lies entirely on the side reachable from
surviving left ports, apart from a possible deletion of \(x\).
Indeed if \(p_i=x\) the sink of that other track still has
to be reachable from \(y\) by the preceding paragraph.

Interchange the indices so that \(q_1\) precedes or equals
\(q_2\) on \(Q\). We have \(q_2=r_3\). Otherwise go
from \(r_3\) to a left port avoiding \(q_2\), by its
two-fan. This must hit \(p_2\). Before that hit it cannot
reach \(p_1\) or \(q_1\), because each, if not deleted,
is reachable from the left in \(G-T_2\) by the other-track
observation or the prefix of \(Q\). If \(p_1=p_2=x\)
then both separators delete \(x\). This particular case
cannot occur. Indeed the blocker \(q_2\) separates \(r_2\)
from \(y\) in \(G-x\), and \(q_1\) blocks \(q_2\)
from \(y\) there by following the suffix to \(r_3\).
So \(q_1\) would block all three. Consequently \(p_2\)
itself is reachable from the left in \(G-T_1\) by the
other-track observation. This contradicts the separation of
\(r_3\) by \(T_1\).

Since \(q_2=r_3\), we have \(p_2\ne r_2\).
Take a path from \(r_2\) to the left avoiding \(p_2\).
It must hit \(r_3\), and before doing so misses \(P_1\)
and \(Q\), because all their undeleted vertices are
reachable from the left in \(G-T_2\). From its last hit
of \(P_2\) before \(r_3\), splice it onto the prefix
of \(P_2\). This yields an \(x,r_3\) path internally
disjoint from \(P_1,Q\), giving the chart.

## Selecting both sides

Suppose now \(|L|,|R|\ge2\), the only possible separators
of cardinality at most two are whole sides, \(G\) is connected,
and every component after one vertex deletion meets both
surviving sides. Then some two sites on each side give a chart.
If either side has size two this follows from the preceding
result or the original chart lemma. The fan condition follows
from the deletion hypothesis by Menger.

If \(G\) has a cutvertex, take two different leaf blocks.
In the interior of each select a left and right port, possible
by the deletion condition. Neither block is a bridge since
the sides are disjoint. Use local paths avoiding each leaf
block’s articulation, so even when the articulations coincide the
two paths are disjoint. A separator of size at most two for
the selected sets must have one vertex in each block, and
it must hit an endpoint of each selected local pair by
2-connectivity. Deleting opposite types in different blocks
leaves the other two sites connected through the intervening
block chain. Thus the four-port chart lemma applies.

Otherwise \(G\) is 2-connected. We can assume both sides have
size at least three. Consider nonempty sets outside \(R\)
with exactly two external neighbors. Their inclusion-maximal
members are disjoint and nonadjacent. Indeed the external
neighbor count is submodular, being closed-neighborhood size
minus cardinality. Both the union and any nonempty intersection
have at least two external neighbors by 2-connectivity and
\(|R|\ge3\). For two disjoint adjacent members, the union
loses at least one external neighbor from each boundary, so
again has just two.

Select two left ports from different such maximal sets, if
possible. If just one maximal set meets \(L\), select one
there and a second outside the set and its boundary, available by
the separator hypothesis. If no such set meets \(L\) use any
two. No two-site deletion other than the selected pair can
separate them from \(R\). Otherwise the union of components
containing surviving selected sites would lie in a maximal
set of the kind considered, with the other selected site
also inside it or on its boundary. The one-sided result now
applies to this pair, since every right port has a two-fan to
the selected sites by 2-connectivity.

## The separating pairs in a 2-connected graph

Take all pairs disjoint from the two terminals whose deletion
separates them. For a pair \(X\) let \(S_X,T_X\) be the open
components of \(a,z\) after deleting \(X\). There can be
additional components. **Every** component sees both sites of
\(X\) by 2-connectivity. Order by strict inclusion of the sets
\(S_X\), whose vertex boundaries recover \(X\). When a terminal
is bivalent its neighbor pair is the corresponding extreme by
the argument below, or directly from the surviving neighbors of
that terminal.

If \(S_X\subsetneq S_Y\) then
\[
 X-Y\subset S_Y,\qquad Y-X\subset T_X,\qquad
 T_Y\subsetneq T_X.
\]
The first assertion follows by adjacency. For the second, if
the pairs share a site, deleting the new member must interrupt
access from the surviving old site through \(T_X\) to \(z\).
If they are disjoint, at most one deletion in \(T_X\) cannot
interrupt access to \(z\) from **both** old sites, since
\(K\) has no cutvertex. Both old sites still reach \(a\)
through \(S_X\). Thus both new sites lie in \(T_X\).
This gives the third assertion too since \(T_Y\) avoids all
of \(X\). In particular if \(N_K(z)\) is a pair,
every other separating pair is below it, since its surviving
members see \(z\), and the open left component cannot
contain a neighbor of \(z\).

Use the interval between consecutive disjoint pairs \(X,Y\)
with interior \(T_X\cap S_Y\), keeping both pairs as ports.
Delete within-pair edges. It has the chart separator property.
Indeed a separator of size at most two meeting every crossing
here also separates the terminals in \(K\). A terminal path
has a segment from the last \(X\) before the first \(Y\)
to that first \(Y\), whose interior reaches both appropriate
open sides and thus lies in the interval. A separator other
than either pair would strictly refine the chain. Its left
component includes \(S_X\) and a survivor in \(X\),
while its right component includes \(T_Y\) and all surviving
sites in \(Y\). Its left component therefore lies inside
\(S_Y\), strictly since some deleted vertex is in \(S_Y\).
The extra components behind a separating pair may be discarded
in these comparisons. Consecutive intervals meet only at
their common pair, and nonconsecutive ones are disjoint,
by the displayed inclusions and disjointness of successive pairs.

## The single interval

Put \(G=K-\{a,z\}\), \(L=N_K(a)\), \(R=N_K(z)\).
The two deletion hypotheses give connectivity of \(G\),
and each component after one further deletion meets both surviving
sides. For instance delete \(a\) and that vertex from \(K\)
to obtain a path to \(z\), stopping just before \(z\). A separator between \(L,R\) in \(G\) separates
\(a,z\) in \(K\), so if the chain has just its two boundary
sets there are no separators of size at most two except
possibly the two sides, by the ordering just proved.

Select the chart just proved. Its concatenation uses three
paths between neighbors of opposite terminals, each of length
at least \(D-2\). Joining to the two terminals gives a
simple path of length at least \(3D-4\).

## A first interval with a separating pair

Let \(X=\{x,y\}\) be the first separating pair strictly
after the left boundary and strictly before the right boundary,
if there is one. Write \(E\) for the open \(a\)-side
together with \(X\), deleting any edge inside \(X\). By
disjointness of successive sets, neither exit sees \(a\).
In \(G=E-a\) use \(L=X\), \(R=N_K(a)\). Every
member of \(R\) has a two-fan to \(X\). Indeed deletion
of \(a\) and any one other vertex in \(K\) still
allows access to \(z\), hence to a surviving exit for each
surviving neighbor. The only possible separators of size at
most two between these sets are the sets themselves.
A different one would separate \(a,z\) strictly earlier
than \(X\). Its left side lies strictly inside that of
\(X\), since a surviving exit still reaches \(z\) on
the right and the deletion uses at least one vertex left of
\(X\). Thus either exit can be doubled in a chart by the
one-sided result, or the original lemma when \(|R|=2\).

For \(i=x,y\) let \(f_i,F_i\) denote the shortest and
longest lengths from \(a\) to \(i\) in \(E\) avoiding
the other exit, and \(U_i\) the longest allowing it.
Write \(Z=f_x+f_y\). Doubling the other exit \(j\)
and joining the start to \(a\) gives
\[
 U_i\ge f_i+2f_j-2,\qquad
 c_i:=U_i+F_i-2Z\ge -2+(F_i-f_i).
\]

**At least one inequality \(c_i\ge-2\) is strict.** Suppose
otherwise. Then every route to either exit avoiding the
other has a fixed length for that exit.

Every edge within the connected graph \(C=E-X\) lies on
such a route. To see this, collapse the two exits into one,
discarding loops and duplicate edges. The resulting graph is
2-connected. After deleting a site of \(C\), every remaining
site still reaches an exit by 2-connectivity of \(K\), using
a path to \(z\). Deletion of the collapsed vertex leaves
\(C\) connected. Use a cycle through the chosen edge and
a possibly added edge from \(a\) to the collapsed vertex.
The final edge of the resulting path lifts to an actual exit
edge. Exit edges themselves all occur by connectivity of \(C\).

Every prefix in \(C\) of a route to an exit is shortest,
since replacing it and erasing loops cannot shorten the route.
Thus all edges of \(C\) join successive distances from
\(a\) and can be continued forward to an exit. Count edges
to exits as forward. At a first vertex in \(C\) with two
predecessors, either predecessor with a second forward edge
would allow a backward step. Approach through the other
predecessor, step back and then use that second edge and
its forward continuation. This is simple, since the extra
edge either exits or goes to a different site of the merging
vertex's level, followed by strictly higher levels. Hence both
predecessors are bivalent and must see \(w\), giving a square.
It follows that \(C\) is a tree rooted at \(a\).

Set \(h=\max(f_x,f_y)-1\). The deepest vertices of \(C\)
have depth \(h\), by edge coverage and existence of both
exit types. If the exit lengths differ, the chart doubling
the more distant exit supplies two **distinct** neighbors of
it of depth \(h\). These leaves have only their parent and
that exit in \(K\), so both see \(w\), a square.

If the exit lengths agree, exit edges occur only at depth
\(h\), and no leaf occurs earlier by the degree condition.
There is a deepest branching vertex, since the root has at
least two children. If its children are not leaves, each is
unary and sees \(w\), a square. Otherwise two child leaves
each see at least two of \(x,y,w\) since they need two
incidences beyond their parent in \(J\). They share a
neighbor besides that parent, also a square. This proves the
strict assertion.

## Combining the two ends

Use the same two bounds from \(z\) at the last interior pair.
Every intervening interval has four distinct ports and the
chart separator hypothesis by maximality, as shown above. The [individual charge](moving_charge.md) transports
both lower bounds through such an interval along a perfect
matching. Explicitly, for a pair whose type is omitted by
some chart, the sum of its longest proper and unrestricted
lengths is at least the sum of all four proper minima. This
is at least twice the minimum matching sum. Appending a proper
path to an unrestricted prefix and an unrestricted path to a
proper prefix gives the two long estimates, while the shortest
sum increases by at most the minimum matching sum. Consequently
neither charge decreases along these choices.

At a common pair choose the site reached from a strict charge
at the left. Join unrestricted and clean paths there in both
orders. They are simple individually since the pieces meet
only at the common pair. Joining shortest clean paths at the
two sites separately gives \(Z_L+Z_R\ge2D\). Thus
\[
                 2B\ge 2(Z_L+Z_R)-1-2\ge4D-3,
\]
giving \(B\ge2D-1\) by integrality. This includes a single
interior pair with no intermediate transport.

## Allowing branches at the two ends of a single interval

Suppose only that \(K\) is 2-connected, \(D\ge3\),
\(G=K-\{a,z\}\) is connected, and any two-site interior
terminal separator is a whole terminal neighborhood. Thus
\(K-a,K-z\) may have cutvertices. The following variant
localizes the loss to branches directly incident to the ends.

Mark the vertices of \(G\) by their membership in the two
neighborhoods, left and right. Initially each mark comes with
a unit edge from its terminal. While some component after a
vertex deletion at \(v\) lacks one type of mark, discard that
component and project all its marks to \(v\), retaining the
shortest connections of each type through the discarded part.
An existing mark of the same type can instead be retained if
its connection is shorter. The other mark, if present, is
unchanged. Connections end at their mark and are internally off
the retained graph. Connections at distinct marks have disjoint
interiors, and opposite types at the **same** site do also.
Indeed a new connection follows an old one into the discarded
component and then goes to \(v\) through that component. It
cannot meet a previously retained connection at \(v\) internally.

Let \(h_a,h_z\) be the maximum lengths of retained connections
of the two types when the procedure stops. Then
\[
                            B\ge3D-2(h_a+h_z).
\]
No square or degree assumption enters this estimate.
If some site has both marks then \(D\le h_a+h_z\),
sufficient directly. Otherwise there are at least two of each
type. Indeed a meeting set for the two mark sets in the
retained graph is an interior terminal separator in \(K\).
To see this, contract each discarded component to its attachment
in chronological order. A path avoiding a set of surviving
sites maps to a walk still avoiding that set if it visits the
final retained graph. If it does not, its endpoints project to
the same site, already excluded by disjointness of the marks.
For the avoidance assertion, the preimage of each site is
attached to the rest only at that site. Thus a singleton
separator would contradict 2-connectivity, and any two-site
separator is an entire original neighborhood, hence also the
full corresponding set of marks since those neighbors survived.

The retained graph is connected and every component after a
vertex deletion meets both mark sets. Select a chart by the
two-sided result. Expand the outer two connections. Each of
the three channels, joined separately to the two terminals
by its own endpoint connections, would have length at least
\(D\). Adding these inequalities counts each expanded
outer connection once and the two unused inner connections
twice, proving the claim. In particular a failure of
\(B\ge2A-1\) in this setting requires
\[
             2(h_a+h_z)\ge 3D-2A+2\ge D+2.
\]

## Transport through some nested overlaps

Here assume additionally that \(K+az\) is 3-connected and
\(K\) excludes octagons as well as squares. Keep both end
intervals disjoint, but allow overlaps among the interior
separating pairs. Assume at least one interior pair, where
the two boundary neighborhoods do not count as interior pairs.
Then each charge just constructed at either end is **nonnegative**.

In fact at the first pair \(X=\{x,y\}\), the graph \(E-y\)
is 2-connected. It is connected by definition of the open
side and adjacency of \(x\) to it. Deleting \(x\) leaves
that side connected. After deleting any other vertex \(v\)
from \(E-y\), every component meets a surviving member of
\(\{a,x\}\), since otherwise deleting \(y,v\) from
\(K+az\) strands a component. If \(v\ne a\) and \(a,x\)
are separated, \(\{v,y\}\) is a terminal separator
strictly before the first pair. It cannot be \(N_K(a)\)
since \(y\) is not adjacent to \(a\). This is impossible.
Also \(E-y\) is not a triangle because \(ax\) is absent.
Every internal bivalent vertex sees \(y\), since \(K+az\)
has minimum degree three. Thus the
[punctured graph lemma](apex_width_one.md) gives
\(F_x-f_x\ge2\), as required. The same holds at every
other end exit.

Consequently \(B\ge2D\) whenever the middle region admits the
choice of sites from [the moving-site argument](moving_charge.md).
Use the identical argument on the interior pairs, with the
two nonnegative end charges just proved. In particular it
applies to any single stretch carrying one fixed stationary
site between arbitrary disjoint regions. If any traversed
overlap is non-elementary, the strict gain there gives
\(B>2D\). One arbitrary consecutive string of non-elementary
overlaps, even with changing stationary sites, likewise gives
\(B>2D\) by the [turn argument](turn_charge.md).
These applications use only the interior transitions of those
proofs. The degrees of \(a,z\) need not be two.
