# Arbitrarily many marked vertices, including all bivalents

Let \(X\) be finite, simple and 2-connected. Mark any set \(T\)
of at least two vertices, including all bivalents. Form \(J_T\)
on \(T\) by joining two marks when some two simple paths in
\(X\) between them differ in length by one or two.

**Theorem.** The graph \(J_T\) is connected, except for a cycle
of length \(2\bmod4\), in which case the two components are
the parity classes around the cycle.

By [the bivalent case](movable_connected.md) it suffices to
show two assertions.

1. If \(X\) has no bivalents, every pair of vertices is joined
   in \(J_{V(X)}\).
2. If \(X\) has a bivalent, each vertex of degree at least
   three has a pair of paths to some bivalent differing by one
   or two.

For the first assertion take any distinct \(s,t\) and treat
\(st\) as a virtual edge, adding it if absent. Use the
[piece reduction](movable_step.md#the-piece-containing-the-switch)
with these initial poles. All nonpole degrees are at least
three. In the final simple 3-connected graph \(R\) with
virtual edge \(uv\), every nonvirtual edge has length one.
By the [unit case](movable_step.md#both-uniform-cases-give-a-switch)
there are two \(u,v\) paths avoiding \(uv\) differing by one
or two. Extend these by disjoint links in \(X\) from \(s,t\)
to \(u,v\), allowing trivial links. Indeed the initial poles
never lie in the final interior, and only \(u,v\) can be
entered from outside the final piece. This proves the first
assertion.

We prove the second by induction on \(|V(X)|\). The induction
hypothesis together with the first assertion and the bivalent
case gives the following in every smaller 2-connected graph.
For any set of at least two marks containing the bivalents,
each mark has a neighbor in its graph of marked pairs. Even
the exceptional cycle has this property.

## Fixing a vertex of degree at least three

Fix such a vertex \(s\) and suppose it has no desired pair
of paths to any bivalent. Suppress the bivalents. If two
strands are parallel, use the parallel construction of
[movable_step.md](movable_step.md#the-piece-containing-the-switch).
If \(s\) is an end of the strands, take that end as the
starting point of the construction with trivial approach.

We may thus assume the suppressed graph is simple. Designate
any actual edge incident with \(s\) as virtual, and perform
the piece reduction as before. Write \(R\) for the final
simple 3-connected graph, \(uv\) for its virtual edge and
\(H\subset X\) for the expansion of its nonvirtual edges.
Here the virtual edge also has a physical realization by a
path with interior disjoint from \(H\). Initially this is the
designated strand. At each reduction there is a discarded
component touching both new poles by 2-connectivity. Use a
path through it, expanding the previous virtual edge if used.

If \(s\) is outside \(H\), the proof of the
[movable-end step](movable_step.md#peripheral-cycles-force-uniform-strand-lengths)
applies directly. It uses only that the exterior root has
private approaches to both poles, and in the all-unit case
that a bivalent distinct from the root is available. Indeed
\(X\) has a bivalent by hypothesis and in the all-unit case
every bivalent is exterior.

Thus \(s\) itself is a pole, say \(u\). Every peripheral
cycle \(C\) of \(R\) avoiding \(u\) has private approaches
from \(u\) to all its original vertices. Use the connected
\(R-V(C)\), an edge to the chosen vertex of \(C\), and expand
all strands, including the virtual edge if needed. The
[translation argument](movable_step.md#peripheral-cycles-force-uniform-strand-lengths)
now shows that \(C\) has either all lengths one or all lengths
two. Every doubled cycle has odd length before expansion.
By the [cycle decomposition](movable_step.md#a-cycle-decomposition-with-one-vertex-avoided),
applied just to cycles avoiding \(u\), all edges in the
2-connected graph \(R-u\) have the same length, one or two.

## Unit edges away from the pole

Suppose first that \(R-u\) has all lengths one. If some
nonvirtual strand from \(u\) to \(z\) contains a bivalent
\(w\), mark the neighbors of \(u\) in \(R\) on the smaller
graph \(R-u\). This includes every bivalent there, and there
are at least three marks. By induction \(z\) has a marked
neighbor \(x\) in the graph of marked pairs. Take the two
simple \(x,z\) paths in \(R-u\) witnessing this. Prepend
the strand from \(u\) to \(x\), using the physical realization
of \(uv\) if \(x=v\), and append the section from \(z\) to
\(w\). This is the forbidden pair of simple paths from \(u\).

Otherwise all nonvirtual edges have length one. Use the
unit case to find two \(u,v\) paths in \(H\) differing by
one or two. Choose any bivalent \(w\) of \(X\), necessarily
outside \(H\), and reach it from \(v\) outside \(H\) by
connectivity of \(X-u\). This again gives the forbidden pair.

## Doubled edges away from the pole

Suppose instead \(R-u\) has all lengths two. Take a peripheral
cycle \(C\) avoiding \(u\). Write \(n\) for its expanded
length, so \(n\equiv2\bmod4\). If \(z\) on \(C\) has a neighbor
outside \(C\) different from \(u\), the corresponding strand
has a bivalent midpoint \(w\). Approach an original vertex
at cyclic distance \(n/2-1\) from \(z\) privately from \(u\),
then take either arc to \(z\) and the step to \(w\). The
approach misses \(w\) because it uses only edges outside \(C\)
and a strand entering the cycle at a vertex different from
\(z\). This gives a difference of two.

Consequently every vertex of \(C\) has \(u\) as its only
neighbor off \(C\). Since \(C\) is induced and \(R-u\)
connected, \(R-u=C\) and \(R\) is a wheel. Take consecutive
rim vertices \(x,y\) both different from \(v\), with spoke
lengths \(a\le b\), respectively. If \(b\ge a+2\), the spoke
of length \(b\) and the alternative route via \(x\) of length
\(a+2\) give the parallel construction starting at \(u\),
with target inside the longer spoke. Hence \(b-a\le1\).
Choose the midpoint of the rim strand at \(y\) going away
from \(x\). Reach \(y\) directly by its spoke or via \(x\)
and append the step to that midpoint. The difference is
\(a+2-b\in\{1,2\}\), completing the contradiction.

## Connected sites

Let \(X\) now be any connected graph containing a cycle, with
marked vertices called sockets. A vertex may carry several
socket occurrences. For every nonbridge block \(B\) project each
socket to the unique vertex of \(B\) in its component after
removing the edges of \(B\). Suppose these projections cover
all the bivalents of \(B\) and include at least two distinct
vertices for every such \(B\).

Then the graph on socket occurrences given by differences one
or two is connected, except when \(X\) has a unique cycle and
its length is two modulo four. In that case it has exactly two
components given by the parity classes of the projections onto
the cycle.

Indeed any edge of the projected graph of marked pairs in \(B\)
lifts to every pair of occurrences over its ends. The two
approaches to different projections lie in disjoint components
after removing the block edges. Thus a connected projected
graph gives connectivity on occurrences too, since occurrences
over the same projection share a neighbor. This settles the case
of any nonbridge block other than an exceptional cycle.

For an exceptional cycle block all its vertices are covered and
the same argument connects each parity class of projections.
Given two such blocks, take two opposite-parity projections on
the first, both away from its attachment toward the second.
There are at least three vertices of each parity to choose from.
The corresponding sockets project to the same vertex on the
second, so are connected there. This joins the two classes.
Finally, with only one cycle, paths between sockets with
different projections have just the two choices of arc on
that cycle. Opposite-parity projections give a length difference
divisible by four, completing the proof.
