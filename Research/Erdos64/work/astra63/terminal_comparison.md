# Terminal paths in a least graph with at most one bivalent vertex

**Written proof, 2026-12-11.** Let a dyadic mean an integer in
\(\mathcal D=\{4,8,16,\ldots\}\). All graphs here are finite, nonempty
and simple. Paths and cycles are simple and lengths count edges. Each
appearance of \(D\) in a different witness may use a different dyadic.

The one-defect equivalence is also in [Ducoffe and Dumitru, Theorem 4.2](https://arxiv.org/html/2609.28594v1#S4.SS1).
For earlier angle and triangle arguments see
[ExceptionalLobeTriangleSmoothing](../shore_push/ExceptionalLobeTriangleSmoothing.md)
and for an earlier two-by-two matching see
[SingleDefectReroot](../shore_push/SingleDefectReroot.md), both at
\(\texttt{becce34c9485c3251fa008afb5a635cc0b16041d}\). Here we minimize
directly in the one-defect class. A further tie-break enables same-order
comparisons in the cubic case.

## Exact reduction

Suppose Erdős #64 is false. Choose a dyadic-cycle-free graph \(H\) with
minimum degree at least two and **at most one** bivalent vertex. Minimize
order, then number of edges, then prefer a graph with a bivalent vertex.
Such graphs exist by hypothesis. Conversely, if there is one with a
bivalent vertex, identify that vertex in two disjoint copies. Its new
degree is four and every cycle lies in a single copy, since a crossing
would repeat the identified vertex. This produces a counterexample of
minimum degree at least three. The minimum used below is in this enlarged
class.

The graph \(H\) is connected by minimality. If it has a cut vertex, choose
a component after deleting the cut vertex that avoids the defect, and
restore just the cut vertex. Only the cut vertex can have degree below
three. If its degree is one, delete it again, leaving at most one vertex
of degree two. The component is nonempty and has enough vertices since
its original vertices had degree at least three. Either way a smaller
graph is obtained, a contradiction. Thus \(H\) is 2-connected.

Two vertices of degree at least four cannot be adjacent, by edge deletion.
If there is no defect, every vertex is cubic, since deleting an edge at a
higher-degree vertex would create at most one defect. If there is a
defect \(q\), both its neighbors are cubic, since deleting \(q\) otherwise
leaves at most one defect.

Delete the defect \(q\) if it exists, or **any** vertex \(q\) in the cubic
case. Then \(B=H-q\) is connected and dyadic-cycle-free. Its bivalent
vertices are precisely \(T=N_H(q)\), of size two or three. All other
vertices have degree at least three, exactly three if \(|T|=3\). No two
terminals have a common neighbor in \(B\), by square exclusion. An edge
between terminals is allowed. The absence of a dyadic cycle through
\(q\) says exactly that **no pair of terminals has a path in \(B\) of
length \(D-2\)**.

Consequently #64 is equivalent to proving that in every such \(B\) some
terminal pair has such a path. Indeed, in the reverse direction attach
one new vertex to all terminals. Any counterexample to this path
assertion gives a dyadic-cycle-free graph in the enlarged class, to
which the preceding copy argument applies. Extra conditions proved for
the minimum below can be imposed on this target.

## Forced lengths and triangle cases

For any two nonadjacent terminals \(s,t\), add \(st\) to \(B\) or identify
the pair. Each comparison is smaller than \(H\) and has at most one
bivalent vertex. In the second, the two neighborhoods are disjoint and
the merger has degree four. A forced dyadic uses the new edge or uses
the merger with one incidence from each side, since any other cycle was
already in \(B\). Thus \(B\) realizes lengths \(D-1\) and \(D'\) between
the pair.

If \(s,t\) are adjacent then \(D-1\) is impossible, as \(st\) would close
the path. With two terminals identification still works, since removing
the loop leaves precisely one bivalent vertex at the merger. With three
terminals the triangle \(qst\) is cubic. Let \(u,a,b\) be their respective
outside neighbors. They are distinct and pairwise nonadjacent, since
any coincidence or adjacency would give a square. Remove the triangle
and add vertices \(v,w\) and edges \(av,bv,vw,wu\). Only \(w\) is bivalent.
A dyadic must traverse this tree between two of its three attachments.
Both routes involving \(u\) have length three already available through
the old triangle. Hence its passage is \(a,v,b\). Its exterior path
extends via \(sa,bt\) to a dyadic \(s\)–\(t\) path in \(B\).

In either adjacent case, removing \(q,s,t\) and adding \(ab\) forces
a path of length \(D-1\) between the remaining neighbors \(a,b\) of
\(s,t\), hence length \(D+1\) from \(s\) to \(t\) in \(B\).
Here \(a,b\) are distinct and nonadjacent by square exclusion even in
the two-terminal case. Also in that case adding a fresh two-edge path
from \(a\) to \(b\) instead gives the dyadic \(s\)–\(t\) path directly.
In both cases the exterior \(a\)–\(b\) spectrum omits all \(D-3,D-4\)
by the two original routes through the triangle.

## No fixed congruence for terminal lengths

Let \(K\) be **any** nonempty dyadic-cycle-free graph smaller in order
than \(H\). Suppose two distinct roots \(x,y\) have degree at least two
and all other vertices have degree at least three except possibly one
bivalent vertex. Then the greatest common divisor of the differences
of simple \(x\)–\(y\) path lengths is one.

First, both parities occur. An edge \(xy\) supplies length one, and if
absent its addition forces length \(D-1\). A common neighbor supplies
length two. Without a common neighbor, identifying the roots forces
length \(D\) unless the merger is bivalent as well as a third vertex.
The only problematic situation is adjacent bivalent roots. Their
other neighbors \(u,v\) are distinct and nonadjacent by square
exclusion. If these have a common neighbor in \(K-\{x,y\}\) there
is a length-four path. Otherwise remove \(x,y\) and identify \(u,v\).
The merger has degree at least \(1+2=3\), since at most one of
\(u,v\) was bivalent in \(K\). This forces a \(u\)–\(v\) path of
length \(D\), giving length \(D+2\) between the roots. Every fusion
here opens a forced cycle between the two distinct preimages.

For the small difference use [Chiba, Ota and Yamashita, Theorem 3,
§2.1](https://arxiv.org/html/2008.09783v1#S2.SS1) with \(k=2\).
Here is the rooted hypothesis check. The graph \(K\) is connected,
since at most three vertices are bivalent and a component with at
most one would already violate minimality. In \(K+xy\) take the
2-connected block containing the edge \(xy\), which is on a cycle
by the parity result. Each component outside this block attaches
at just one vertex. It must contain the possible third defect. If
it did not, the component with its attachment would be a smaller
one-defect graph after pruning a possible leaf. Thus at most one
such component exists. Take the block, deleting \(xy\) if it was
added. Its completion at the roots is 2-connected. Outside the
roots at most one vertex can have degree below three, either the
third defect in the block or the one attachment. If the block has
at least four vertices, the theorem gives two paths of lengths
differing by one or two. If it is a triangle, all simple terminal
paths are in this block, so both parities already give lengths one
and two. Combining the small difference with an odd difference
proves the claim.

This applies to every pair of terminals in \(B\). For a genuine
defect with nonadjacent neighbors \(s,t\), it also applies **after
prescribing the first edge** \(sa\) of the \(s\)–\(t\) path. Use
\(B-s\) with roots \(a,t\). The only possible other bivalent site is
the second neighbor of \(s\) in \(B\). The roots are nonadjacent by
square exclusion through \(q\). Thus paths beginning with \(sa\)
include length \(D\) and either length three or length \(D'+1\),
and their differences have gcd one. The last edge works symmetrically.
In the four-socket exterior below one may prescribe **both** ends
\(sa,ct\) if at least one of the unused sockets \(b,d\) has degree
at least three in that exterior. Apply the claim with roots \(a,c\)
there and append the two edges.

### Two apart, and when the exponents agree

There are two situations where one can strengthen the small-difference
conclusion in the preceding argument.

* In \(K\) take the chain of blocks traversed from \(x\) to \(y\).
  Root each nonbridge block at its entrance and exit, using \(x,y\)
  at the ends as appropriate. Inside each such block the roots have
  degree at least two and at most one nonroot has degree below three.
  Indeed any loss of degree at a nonroot comes from a component away
  from the chain attached only there. Such a component must contain
  the third defect by the same pruning argument as above. Thus each
  nonbridge block separately satisfies the gcd-one result, including
  both parities and a difference of one or two.

  Paths chosen in different blocks concatenate freely. Distinct
  blocks on the chain meet only at successive cut vertices. With at
  least two nonbridge blocks, either one supplies a difference of two
  or two differences of one add to two. With at least three, one can
  also vary the parity in an unused block, so **both** parities have
  a pair two apart. In a two-terminal \(B\) with at least two
  nonbridge blocks, each such block also supplies a length \(D-2\)
  between its own roots. There is no third defect and one may add
  a new bivalent vertex at its two roots, still below the order of
  \(H\). This last observation alone does not synchronize exponents.

* In the genuine two-terminal \(B\) with nonadjacent \(s,t\), suppose
  one terminal, say \(s\), is on a triangle \(suv\). Then the path
  lengths include **three consecutive integers**. Choose \(v\) cubic,
  possible since high vertices are independent. Write \(b\) for its
  outside neighbor. Neither \(u\) nor \(v\) is adjacent to \(t\), so
  \(b\ne t\). If \(u\) is high, apply the gcd-one result to
  \(B-\{s,v\}\) with roots \(u,t\) and possible extra defect \(b\).
  Either prefix \(su\) or \(svu\) can be used with every such path.
  If \(u\) is cubic with outside neighbor \(a\), then \(a\ne b,t\)
  by square exclusion. Use \(B-\{s,u,v\}\) with roots \(a,t\) and
  possible extra defect \(b\), and either prefix \(sua\) or \(svua\).
  In both cases the independent difference of one works with a
  difference of one or two in the remainder.

  If **both** \(u,v\) are cubic, every \(s\)–\(t\) path of length
  \(D-1\) has a companion of length **the same \(D\)**. Such a path
  cannot begin \(suv\) or \(svu\), since shortcutting would give
  \(D-2\). It cannot visit the skipped vertex later, as that vertex
  has just one neighbor outside the triangle. Insert the skipped
  vertex into the first edge. The same insertion works at an
  internal cubic triangle traversed by a \(D-1\) path. With both
  terminals outside this triangle, the path must use two of its
  three boundary edges in one passage, and the longer passage is
  again forbidden by shortcutting.

Here is a quantitative version of the block assertion. Let \(L\) be
the maximum, over the nonbridge blocks, of the difference between the
longest and shortest path lengths between that block's roots. If at
least \(L+1\) such blocks occur and the extreme total lengths are
\(\alpha,\beta\), then the total lengths contain the integer interval
\[
  [\alpha+L(L+1),\ \beta-L(L+1)].
\]
Take \(L+1\) blocks and in each choose a pair one or two apart. If
one step is one, the resulting sums fill an interval of width at least
\(L\), by adding the remaining steps in any order. Otherwise use
\(L\) steps of two and take a pair of opposite parities in the last
block. This gives two progressions of width \(2L\) with opposite
parities and initial terms at distance at most \(L\), whose overlap
in range fills an interval of width at least \(L\). In either case
its endpoints lose at most \(L(L+1)\) from the two extreme sums over
these blocks. Adding the shortest and longest options in each further
block extends this interval without gaps, as their difference is at
most \(L\). Bridges just translate the result. In \(B\) this interval
must avoid every \(D-2\).

### Steps of two in both minimal cases

There is a pair \(s,t\in T\) for which \(B\) realizes two simple
\(s\)–\(t\) path lengths differing by exactly two. There is no
restriction on triangles, cut pairs or the high degrees in the
genuine defect case.

* For a genuine defect, \(B+st\) is 2-connected. In any path
  avoiding one deleted vertex, the excursion through the defect
  can be replaced by \(st\), and cannot occur if \(s\) or \(t\)
  was deleted. The order is at least three by the degrees. Apply
  the [arbitrary-terminal theorem](general_steps.md#arbitrary-terminal-degrees)
  in \(B\), even if \(st\) was already present. The two paths
  avoid \(st\) itself. They are present through each component
  of \(B-\{s,t\}\) separately. For a long chain of blocks in
  \(B\) see the [two-scale argument](serial_alignment.md).
* In the cubic case apply the [vertex theorem](vertex_steps.md)
  at any \(q\). The exception \(K_4\) has a square. The paths
  use the same terminal pair, though the proof may choose which
  pair. Also, by the [fixed-edge theorem](general_steps.md)
  every edge of \(H\) is on two cycles differing by exactly two.

The comparison already yields a dyadic path for this terminal pair.
If a pair two apart has a dyadic **upper** endpoint, the lower
endpoint closes through \(q\) and proves the contradiction. There
is no argument here that the two existence statements align.
A \(D-2\) path alone would suffice without any companion.

### A uniform obstruction to bounded switches

The following control checks the limits of the preceding argument.
For **any** integer \(M\ge128\) there exists a 2-connected graph
\(H_0\), cubic except for one bivalent vertex \(q\) with nonadjacent
neighbors \(s,t\), with no dyadic cycle of length at most \(M\).
In \(B_0=H_0-q\) the **entire** \(s\)–\(t\) spectrum through \(M\)
is
\[
   \{7,16,17\}\ \cup\ \{31,64,65\}.
\]
The two triples belong to the two first-edge choices, also to the two
last-edge choices. Each has gcd of differences one, a step of one, a
length \(D-1\), and a dyadic together with its successor. Their union
has no pair two apart, no \(D-2\), and no simultaneous \(D-1,D\) at a
single exponent. This obstructs deduction of a bounded companion from
these short witnesses and local degree conditions. It does not settle
the unrestricted question about the spectrum in a least graph.

To construct the central graph, use two branches between \(s,t\),
internally disjoint, with parameters \((P,Q)=(8,16),(32,64)\).
Within one branch take edges \(sa,bt\), an \(a\)–\(b\) path of length
\(P-3\), edges \(au,vb\), and two \(u\)–\(v\) paths of lengths
\(Q-4,Q-3\). Use fresh internal vertices throughout. Add \(sqt\).
Until the final expansion the interiors of the long paths are
bivalent. A simple terminal path in one branch chooses just one of
the lengths \(P-1,Q,Q+1\). The cycles within one branch have lengths
\(2Q-7,P+Q-5,P+Q-4\), giving \(25,19,20\) and \(121,91,92\).
Cycles using both branches have lengths
\(38,47,48,71,72,80,81,82\). Cycles through \(q\) have lengths
\(9,18,19,33,66,67\). This exhausts the central cycles, since both
the branches and the two inner alternatives join only at their
specified ends. The central graph is 2-connected. Start with \(sqt\)
and the first branch's direct route forming a cycle, then add the
remaining paths as ears with distinct old ends.

There are \(27+147=174\) internal bivalent sites to fill other than
\(q\). Take a finite connected 174-regular graph \(R\) of girth
\(g>M\) without cut vertices. One explicit existence proof takes
the ball of reduced words of length at most \(M\) on 87 generators
and their inverses. For each positive generator extend right
multiplication wherever it stays in the ball to a permutation of the
ball, possible by injectivity. Its inverse agrees with the inverse
letter wherever that step stays in the ball. In the finite group
generated by these permutations no nonempty reduced word of length
at most \(M\) acts trivially, since it moves the empty word. Its
undirected Cayley graph is simple of degree 174 with the required
girth. Vertex transitivity excludes a cut vertex since every finite
connected graph of order at least two has a non-cut vertex.

Choose a shortest cycle \(C\) in \(R\) and a vertex \(z\) outside it,
possible since \(C\) has no chord and the degree exceeds two. Expand
\(z\) to the central graph, assigning one incident link to each of
the 174 sites. Expand every other vertex to a path of 172 vertices,
assigning two incident links to each endpoint and one to every
interior vertex. Each base edge becomes exactly one ordinary edge
between its assigned sites. This is a simple graph with the stated
degrees. After deletion of a vertex in one expansion, the other
expansions are connected together since \(R\) has no cut vertex.
Every surviving component of the affected expansion still has a link
to them, by the assignment on the paths and 2-connectivity at \(z\).
Thus \(H_0\) is 2-connected.

Any cycle using links, and any \(s\)–\(t\) path using links, projects
on those links to a nonempty closed trail in \(R\). The links are
distinct physical edges of the base. Such a trail contains a simple
cycle, hence uses more than \(M\) links. Only this **lower bound**
uses projection. The short spectra above are therefore exact.
Finally choose the two cycle links at each expansion on \(C\) to
meet either at the same path endpoint or at consecutive vertices.
The lifted simple cycle can then be made to have any length from
\(g\) to \(2g\), in particular a power of two. Make this choice.
Thus the example explicitly fails global dyadic-freeness and cannot
be used as a least obstruction or as a counterexample to #64.

## A simultaneous alternative at every cubic edge outside triangles

In the cubic case fix an edge \(uv\) on no triangle. Write its other
neighbors as \(a,b\) at \(u\) and \(c,d\) at \(v\), and let
\(X=H-\{u,v\}\). The four vertices are distinct, and no edge goes from
\(\{a,b\}\) to \(\{c,d\}\), by square exclusion. Each of the two
relations on these two sets defined by a path in \(X\) of length
\(D-2\) or \(D-1\), respectively, contains a perfect matching.
Indeed the turn \(a,u,v\) belongs to a cycle of length \(D+1\) and
one of length \(D'+2\) by the nonadjacent terminal argument with \(u\)
deleted. Such a cycle continues at \(v\) to one of \(c,d\). The three
other turns give the remaining rows and columns. A two-by-two relation
without empty row or column has a matching. The matched paths need
not be disjoint.

**Additional condition.** For any prescribed cell, say \(a,c\), if
\(X\) has no \(a\)–\(c\) path of length \(D-1\), then at least one
of the following holds.

1. There are vertex-disjoint paths in \(X\) from \(a\) to \(b\) and
   from \(c\) to \(d\) whose lengths sum to \(D-4\). Equivalently they
   close through \(u,v\) separately to vertex-disjoint cycles in \(H\)
   with dyadic total length.
2. Each of the pairs \(a,b\) and \(c,d\) admits a path in \(X\) of
   length \(D_i-4\), with no claim of disjointness. They yield cycles
   of lengths \(D_i-2\) through the two specified turns.

To prove this, replace \(vc\) by \(ac\) in \(H\). The order and size
are unchanged, \(v\) is bivalent and \(a\) has degree four. The tie-break
forces a dyadic, hence an \(a\)–\(c\) path \(P\) of length \(D-1\)
avoiding \(vc\) in \(H\). It cannot lie in \(X\). If it uses \(u\) but
not \(v\), it starts \(a,u,b\), and the rest closes through \(b,u,v,c\)
to a dyadic. If it uses \(v\) it uses both \(uv\) and \(vd\).
The orientation \(a\cdots d,v,u,b\cdots c\) is impossible, since using
\(dv,vc\), the reversed \(c\)–\(b\) segment and \(bu,ua\) to close
the initial \(a\)–\(d\) segment gives a simple cycle of length \(D\).
The only remaining possibilities are
\[
 a\cdots b,u,v,d\cdots c
 \qquad\text{and}\qquad a,u,v,d\cdots c.
\]
The first gives the disjoint paths in item 1. The second gives the
\(d\)–\(c\) path in item 2. If item 1 fails, the reflected comparison
replacing \(ua\) by \(ac\) also gives the \(a\)–\(b\) path in item 2.
All reversals use actual edges of \(H\).

## Two matchings and a disjoint alternative at a genuine defect

Suppose \(q\) is bivalent with nonadjacent neighbors \(s,t\). Write
\(N_B(s)=\{a,b\}\), \(N_B(t)=\{c,d\}\) and
\(X=B-\{s,t\}\). All four sockets are distinct by square exclusion.
They have degree at least two in \(X\), and all other degrees are at
least three. Degrees larger than three are allowed throughout.

* **Lengths \(D-2\).** As in [SingleDefectReroot](../shore_push/SingleDefectReroot.md),
  add one fresh vertex to \(X\) adjacent to any three sockets. There
  is at most one remaining defect. The forced two-edge passage cannot
  use a same-side pair, since it could be replaced by the physical
  turn at \(s\) or \(t\). Thus the cross relation for \(D-2\) meets
  every triple, and contains a perfect matching.
* **Lengths \(D-1\).** If \(a\) has no neighbor in \(\{c,d\}\), add
  \(ac,ad\) to \(X\). Only \(b\) can remain bivalent. A dyadic using
  both new edges could replace \(c,a,d\) by \(c,t,d\) exactly. Thus
  one new edge is used and the row of \(a\) in the cross relation for
  \(D-1\) is nonempty. By symmetry, if
  \(\operatorname{dist}_B(s,t)\ge4\) this relation also contains a
  perfect matching. Equivalently, \(B\) then has \(s\)–\(t\) paths of
  length \(D+1\) realizing both first and both last edge choices.
* **One cross adjacency.** A socket meets at most one opposite socket
  by square exclusion. Suppose \(ac\) is present. If either \(b\) or
  \(c\) has degree at least three in \(X\), add just \(ad\). There
  is only one possible defect and the forced path from \(a\) to \(d\)
  has length \(D-1\). If both \(b,c\) are bivalent this argument
  supplies no such path. A \(D-1\) path between adjacent \(a,c\)
  would itself violate dyadic exclusion.
* **Two actual paths.** For any absent \(ab\), add \(ab\) and a
  fresh path \(c,z,d\). The only defect is \(z\). A dyadic using
  just the latter path would lift through \(t\), so either \(X\)
  contains an \(a\)–\(b\) path of length \(D-1\), or a dyadic uses
  both additions. In the latter case removing them leaves two
  vertex-disjoint cross paths with distinct ends and total length
  \(D-3\). The symmetric statement holds for absent \(cd\).

The last alternative yields a cycle of length \(D+1\) through both
\(s,t\) in \(B\) by joining the two paths via the physical turns.
This does not give the sought cycle of length \(D\).

**Bipartite exterior.** If \(X\) is bipartite, each side of sockets
\(a,b\) and \(c,d\) must split between the two colors. Indeed, if
\(a,b\) have the same color, the \(D-2\) matching puts all four
in this color. This precludes cross adjacencies, so the \(D-1\)
matching applies, contradicting parity. Also, all four sockets must be
bivalent in \(X\). Choose the coloring
with \(a,c\) red and \(b,d\) blue. If any socket has higher degree,
add an edge joining the two sockets of the *other* color. This leaves
at most one bivalent vertex. All new cycles are odd, contrary to
minimality.

Now add both \(ac\) and \(bd\) to \(X\). A dyadic must use both,
yielding disjoint paths either on the two same-side pairs or on
\(a,d\) and \(b,c\), of total length \(D-2\). In fact each socket has a \(D-1\) path to every nonadjacent
vertex of the opposite color. For instance, given a blue vertex \(y\)
nonadjacent to \(a\), add \(ay\) and \(bd\). At most \(c\) is deficient.
A dyadic cannot use \(bd\), since its deletion leaves a bipartite graph
with the original coloring. Hence it uses \(ay\) only.

### Disconnected exterior

If this \(X\) is disconnected, each component needs at least two
bivalent sockets by minimality. Thus there are two components with
two bivalent sockets each, one from each side since \(H\) has no
cut vertex. Write \(L_1,L_2\) for their terminal-length sets. For
each side, adding a fresh two-edge path forces a length \(D-2\).
Attaching a fresh triangle to the two sockets at different triangle
vertices also gives a smaller graph with one bivalent vertex. Its
new passages have lengths three and four. Length four was already
available via \(s,q,t\) and the two attachments, so the component
must realize length \(D'-3\). Both claims concern each component
separately. The sets of exponents witnessing \(D-2\) are disjoint
between components. A \(D-3\) witness on one side cannot share its
exponent with a \(D-1\) witness on the other. In either collision,
joining the disjoint paths by the two true turns at \(s,t\) gives
a physical cycle of length \(2D\).

### A genuine defect on a triangle

For this paragraph take adjacent neighbors \(s,t\) of the defect
\(q\), with outside neighbors \(x,y\) respectively. In
\(K=H-\{q,s,t\}\), the distinct nonadjacent \(x,y\) are both
bivalent by minimality. Their path lengths omit \(D-3,D-4\)
through the two physical routes. Write \(a,b\) for the neighbors of
\(x\) in \(K\).

Either \(K\) contains a \(D-1\) cycle through \(x\), or **both**
first edges occur among the \(D-2\) paths from \(x\) to \(y\).
For the choice \(xa\), remove \(x\) from \(K\) and attach three
fresh vertices \(v,r,w\) by
\[
 av,\ bv,\ vr,\ rw,\ wy,\ ar .
\]
Only \(w\) is bivalent and the order is one below \(|H|\).
A forced dyadic is not internal to the new portion, whose only
cycle is the triangle \(a,v,r\). It uses exactly one simple passage
between distinct members of \(\{a,b,y\}\) since two disjoint passages
would need four distinct ends. This includes a passage that goes
through the third attachment. Between \(a,b\) the possibilities are
two and three. Between \(a,y\) they are three and four. Between
\(b,y\) they are four and five. The old graph already supplies two
on \(a,b\), and four and five from either of them to \(y\), using
only removed vertices internally. Thus the forced passage has length
three. Between \(a,b\) it gives the stated \(D-1\) cycle via \(x\).
Between \(a,y\) it gives the desired \(D-2\) path beginning with
\(xa\). Exchange \(a,b\) for the other first edge.

## A capacity bound for arbitrary degrees

The incidence parity method in
[balanced parity bounds](../reviewer/balanced_parity_bounds.md)
can be applied to any bipartite subgraph of this least \(H\), including
unbalanced pieces and deficient vertices. Use disjoint sets of columns
\(U\) and rows \(R\), with \(U\ne\varnothing\), and only the chosen
crossing edges. Write \(n=|U|,m=|R|\). Then
\[
 e=\sum_{w\in R}\min(3,\deg_U(w))\ \le\ m+2(n-1).
\]
In particular if the rows have degrees at most three this gives
\(m\ge 2+\sum_{u\in U}(\deg_R(u)-2)\).

Keep any three incident edges at each row of higher degree and all
incidences at the other rows. Introduce one binary variable per retained
edge. Require even parity at each row and impose
\[
 Q_u=\sum_{i\sim u} x_{ui}
       +\sum_{i<j,\ i,j\sim u}x_{ui}x_{uj}=0
 \quad(\bmod\ 2)
\]
at every column except a chosen free column. The value on \(k\) selected
incidences is \(k+\binom{k}{2}\) modulo two, so weights one and two are
excluded at constrained columns. A nonzero solution would connect each
used row's two selected neighbors by one edge. This is simple because
repeated pairs would give a square in \(H\). Every simple cycle lifts
to a simple cycle of twice its length since rows are private and
disjoint from columns. The resulting graph on active columns is smaller
than \(H\) and has all degrees at least three except possibly one.
If that column has degree one, delete it. Its neighbor now has degree
at least two, all others at least three, and a nonempty graph remains.
This contradicts minimality.

Over the binary field form the product of one plus each equation's
left side. Its sum over all assignments is one, since only the zero
assignment satisfies every equation. A monomial omitting any variable
sums to zero. The total degree bound \(m+2(n-1)\) proves the inequality.

**Equality.** For every trimming and every choice of free column, the
coefficient of the product of all variables is one. Indeed at equality
this is the only monomial that can have nonzero sum. It counts modulo
two the choices in which each row claims one incidence, each constrained
column claims two, the free column claims none, and every retained edge
is claimed exactly once. Equivalently, the graph of column-claimed
edges has degree two at all but the free column, zero there, and degree
\(\min(3,\deg_U(w))-1\) at each row. There is no assumption of a
unique orientation.

### Application to the bipartite exterior

Let \(A,C\) be the red and blue classes of \(X\) above. Use \(A\) as
columns. Then \(e=3|C|-2\) since \(b,d\) are the only bivalent rows.
The bound implies \(|C|\le |A|\), so by symmetry the parts are equal
and both bounds are tight. Their total degree excesses above three on
ordinary vertices are equal. With a fixed trimming, deleting one
column of retained degree less than two would violate the bound on
the remaining nonempty columns. Thus no bivalent vertex has a higher
degree neighbor (degree at least four), and no cubic vertex has two
such neighbors. The latter follows by trimming away both incident
edges in that event. The restriction on bivalent neighbors here is in
\(X\).

For **each** \(v\in A\) and every choice of three retained edges at
each high blue vertex, an odd number of spanning subgraphs of \(X-v\)
consist of a \(b\)–\(d\) path and vertex-disjoint cycles off that path.
Indeed these are exactly the column-claimed graphs above. The two
blue endpoints have degree one and every other retained vertex has
degree two. The reflected statement holds on exchanging colors.
For a high blue vertex \(z\) adjacent to \(v\), this permits prescribing
**any two** of the other edges of \(z\) in such a subgraph. Trim to
these two edges and \(zv\). This does not assert which edges are on
the path rather than on separate cycles.

More generally hold all other trims fixed and let \(p_{ij}\) count
modulo two the same spanning subgraphs using edges \(i,j\) at \(z\)
with no trim there. Every triple of distinct indices satisfies
\(p_{ij}+p_{jk}+p_{ki}=1\). Fixing an index \(0\) and taking
\(\lambda_0=0,\lambda_i=1+p_{0i}\) gives
\(p_{ij}=1+\lambda_i+\lambda_j\). Thus a pair that cannot occur
must cross one fixed bipartition of the incident edges.

There is also an odd count for **two simultaneous paths**. Add \(q\)
as a free red column and \(s,t\) as blue rows, with only \(as,sq,qt,tc\)
in addition to the edges of \(X\). The two omitted edges \(sb,td\)
are not used in this comparison. The left side and bound both rise by
four, retaining equality. Both new rows must therefore claim their
edges to \(q\). In \(X\) the column-claimed edges now have degree one
at all four sockets, degree two elsewhere. Thus, for every trimming
on the blue side, the number of spanning systems consisting of two
vertex-disjoint paths pairing the four sockets and disjoint cycles
on the remaining vertices is odd. Exchanging colors also works.
The parity is **summed over the three pairings**. It does not
prescribe a cross pairing or give the required total length \(D-4\).

### A second descent rules out a subcubic bipartite exterior

This is the rainbow count in the [three bipartizing edges proof](../structural/2026-11-29_three_bipartizing_edges.md)
with a shorter singular case available at the actual one-defect vertex.
Suppose every nonsocket of the bipartite \(X\) has degree three.
Set \(h=|A|=|C|\). Write \(M\) for the binary incidence matrix with
rows indexed by \(C\) and columns by \(A\).

If \(Mz=0\) for a nonzero column selection, then every row has zero
or two selected neighbors. If at most one of \(a,c\) was selected,
pairing at the rows gives a smaller graph with at most one defect.
If both were selected, include \(q\) as an additional column and pair
via \(a,s,q\) and \(c,t,q\). Both terminals are repaired and only \(q\)
is bivalent. These private two-edge paths give a smaller dyadic-free
comparison in either case, so \(M\) is invertible.

Label each \(y\in C\) by the \(a,c\) coordinates of \(M^{-1}e_y\),
and label each \(x\in A\) by the \(b,d\) coordinates of
\(M^{-\mathsf T}e_x\). None of the labels can be zero. Otherwise
that selection of cubic columns has one odd row. Discard one incidence
there and pair the rest, again leaving just one defect. Use the names
\(1,2,3\) for the three nonzero colors \((1,0),(0,1),(1,1)\).
At each ordinary vertex the three neighbor labels sum to zero and
therefore are all distinct. At the two deficient vertices on either
side the neighbor labels sum to \(1,2\), respectively. Their two
neighbors thus have the other two colors in each case.

Let \(A_i\) be the red class of label \(i\) and \(d_i\) its number of
sockets. Counting the incidences to \(A_i\) in two ways gives
\[
  3|A_i|-h=d_i-\mathbf 1_{i\in\{1,2\}} .
\]
The three right sides sum to zero. Modulo three this excludes
\(h\equiv 2\), forces \((d_1,d_2,d_3)=(1,1,0)\) for \(h\equiv0\),
and forces \((0,0,2)\) for \(h\equiv1\).

For \(h\equiv0\), select red colors 1 and 3. Each ordinary blue site
and the blue socket missing 2 join one vertex of each selected color.
The other blue socket has a single selected neighbor, of color 3.
Discard this incidence. One bivalent vertex of color 1 was selected
and one of color 3 is created. For \(h\equiv1\), select red colors 1
and 2. Discard one incidence at each blue socket. The losses are in
opposite colors, with no old bivalent vertex selected.

In either case the resulting nonempty graph is bipartite with a
single degree-two vertex on each side, all others cubic. Its parts
have equal size \(j\) by degree sums. It has a private uniform
two-edge representation in \(H\). Apply the capacity proof again,
since a second pairing would give a smaller comparison whose cycles
lift with lengths multiplied by four. A parallel pair in the second
pairing would already give a four-cycle in the intermediate graph,
hence an eight-cycle in \(H\). The required inequality
\(3j-1\le j+2(j-1)\) fails. This excludes the subcubic bipartite
exterior. Thus any bipartite exterior of a genuine defect with
nonadjacent neighbors would require higher-degree vertices on **both**
sides with equal positive total degree excess.

### Maximum cuts of an extracted four-pole

This applies to any smaller dyadic-free graph \(Q\) with four pairwise
nonadjacent bivalent sockets, all other vertices cubic, and **no**
socket-to-socket path of length \(D-1\). In particular it applies to
the [four-pole from the degree-four comparison](bipartite_exterior.md).
The minimum number of edges whose deletion makes \(Q\) bipartite is
at least two. If it is two, **every** maximum cut has, up to exchanging
the colors, just one of these two forms.

1. One red and one blue monochromatic edge, with two sockets of each
   color.
2. Two red monochromatic edges, with all four sockets blue.

No monochromatic edge in either form touches a socket. Consequently
deleting one arbitrary vertex never makes \(Q\) bipartite. If it
did, one could color that vertex last with at most one monochromatic
incident edge since its degree is at most three.

The ingredient used here is the full bipartite projection in
[2026-11-29, three bipartizing edges](../structural/2026-11-29_three_bipartizing_edges.md),
sections “Two deficient vertices on each side” (including the singular
case), “Six deficient vertices on one side” and “Residual links in
every maximum cut”. These exclude smaller nonempty bipartite graphs
of degrees two and three with bivalent counts
\((2,2),(6,0),(4,1)\) in the two parts, or their reversals.
The proofs use only these degrees in the crossing graph, and every
successful projection has private two-edge lifts. At a one-defect
output use the minimality of \(H\) directly, so the completion by two
copies in that source is unnecessary. The starting graph need only
be smaller and dyadic-free.

For the case split choose a maximum cut, equivalently a coloring
minimizing monochromatic edges. Write \(i,j\) for the red and blue
monochromatic edge counts and \(r\) for the number of red sockets.
The monochromatic edges form a matching by single-vertex flips.
Deleting them gives total deficits from degree three on the two sides
\[
  (d_R,d_B)=(r+2i,4-r+2j),\qquad d_R-d_B\equiv0\pmod3.
\]
If a socket meets a monochromatic edge it is now a leaf. The
remaining neighbor of each such leaf is an ordinary vertex by socket
nonadjacency, and is incident to no monochromatic edge. Otherwise
flipping the socket preserves the cut size and lets its neighbor
strictly improve it. These neighbors are distinct, since flipping
two such sockets with the same neighbor would again allow a strict
improvement. Thus deleting \(h_R,h_B\) such leaves in their respective
colors leaves only degrees two and three with bivalent counts
\[
 (d_R-2h_R+h_B,\ d_B-2h_B+h_R).
\]
If there are surviving sockets of both colors we may join one such
opposite pair by a single edge, reducing both counts by one. This
graph is still bipartite, simple and dyadic-free since a new dyadic
would require a path of length \(D-1\) already in \(Q\).

Here are all cases with \(i\ge j\) and \(i+j\le2\), using this last
edge whenever available. The bound on leaves uses that a monochromatic
edge cannot have two socket ends.

| \(i,j\) | \(r\) | \(h_R,h_B\) in order | final count pairs in order |
|---|---|---|---|
| 0,0 | 2 | 0,0 | (1,1) |
| 1,0 | 1 | 0,0 or 1,0 | (2,2) or (1,4) |
| 1,0 | 4 | 0,0 or 1,0 | (6,0) or (4,1) |
| 2,0 | 0 | 0,0 | (4,4) |
| 2,0 | 3 | 0,0 or 1,0 or 2,0 | (6,0) or (4,1) or (2,2) |
| 1,1 | 2 | 0,0 or 1,0 or 0,1 or 1,1 | (3,3) or (1,4) or (4,1) or (2,2) |

The \((1,1)\) case is excluded by the capacity bound directly.
The cited projections eliminate all entries except \((4,4)\) and
\((3,3)\), proving the claim. In the latter case **any** of the four
possible opposite socket edges gives a smaller dyadic-free bipartite
graph with three bivalent vertices per side. These four comparisons
are separate.

### Limitation of the orientation parity alone

An explicit small control has two color classes indexed \(0,\ldots,7\).
In red order the masks of blue neighbors (bit \(j\) indicates \(j\))
are
\[
 40,144,240,81,44,14,134,69.
\]
On each side vertices 0 and 1 are bivalent, vertex 2 has degree four
and the rest are cubic. The two high vertices are nonadjacent. All the
orientation parities above hold in both directions, even after every
trim and for the two-path test. Here are exact counts. Rows of each
array indicate which incidence to the high row was dropped, in column
order \(4,5,6,7\). Entries give the counts at free columns \(0\) through
\(7\), followed by the simultaneous two-path count.

```
red columns                blue columns
7 1 1 1 7 3 3 1 13         3 1 1 1 7 1 3 3  9
3 1 1 1 3 7 3 1  9         1 3 3 3 1 3 1 1 11
3 1 1 1 3 3 7 1  9         7 1 1 1 3 1 7 3 13
1 3 3 3 1 1 1 3 11         3 1 1 1 3 1 3 7  9
```

To reproduce the table, independently at each trimmed row choose all
but one incident edge. Count choices giving column degrees all two
except zero at the free column, or degrees one at both sockets and two
elsewhere for the last entry. Each count checks \(2^2 3^6\) choices.
The control contains a square on red 2,3 and blue 4,6. It refutes
only an attempted contradiction from the stated parity and degree data.

These comparisons are written necessary conditions. They leave open
the terminal path assertion and Erdős #64.
