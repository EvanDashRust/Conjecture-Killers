# Boundaries in a possible counterexample to a two-edge step

Let \(F\) be a finite simple 3-connected graph with disjoint
marked edges \(e,f\). Write \(W=F-\{e,f\}\), deleting
edges only, and call their four ends ports. The two ends
of \(e\) are sources and those of \(f\) sinks. Assume
\(W\) has no square or octagon. The desired **step** is
two simple cycles through both marked edges whose lengths
differ by one or two. Equivalently take two vertex-disjoint
source-to-sink paths in \(W\), using either pairing, and
vary their total length by one or two. Such a pair of
paths is a linkage.

The [prior theorem](../shore_push/GeneralTwoMarkedEdges.md)
gives a gcd condition. That alone does not give a step.
Here are necessary conditions if the step assertion fails.

* In any failure \(W\) is 2-connected and each separating
  pair in \(W\) cuts off just one singleton port, leaving
  the rest connected. A pair of ports never separates \(W\).
* In any failure, every connected set disjoint from the
  ports with exactly three neighbors in \(F\) is a singleton.
* In a failure of **least order among the stated two-mark
  instances**, \(W\) is triangle-free. Triangles involving
  a marked edge are not covered.

In fact these reductions use only square exclusion.
Minimality below concerns the step problem, independently
of any minimum for Erdős 64.

## A three-foot step

Let a nonempty connected body \(B\) have just three
distinct feet \(a,b,w\) as its neighbors. Suppose its
completion on the three feet by making them a clique is
simple and 3-connected, and the body with its edges to
the feet is square-free. Ignore all edges between feet
in physical routes. If \(|B|\ge2\), then for at least
one of the two fixed pairs \(w,a\) and \(w,b\) there
are two simple paths with interiors in the body and a
length difference one or two.

Indeed if \(w\) has two body neighbors there is a cycle
through \(w\) avoiding \(a,b\). Decompose it into
peripheral cycles avoiding the connected set \(\{a,b\}\)
by [the cycle argument](fixed_two_spare_step.md#reduction-to-a-peripheral-cycle).
Some summand contains \(w\). It is induced with connected
complement. At distance \((n-1)/2\) for odd cycle length
\(n\), or \(n/2-1\) for even length, take a vertex
\(x\) from \(w\) around this cycle. It has a neighbor
in the complement by inducedness and minimum degree.
From \(x\) go via that neighbor to the first of \(a,b\)
within the complement. The two arcs from \(w\) to \(x\)
with this common tail prove the assertion. No added edge
is used.

Otherwise \(w\) has just one body neighbor \(u\).
Each component of \(B-u\) has exactly the three feet
\(u,a,b\) by 3-connectivity. Completing those feet to a
clique gives a 3-connected graph by compressing exterior
excursions after any two deletions. Apply the assertion
by induction with \(u\) distinguished and prepend \(wu\).
In a failure all the components are therefore singletons
touching all three feet. Two would give a square, so
there is just one. A direct edge \(ua\) or \(ub\)
gives a unit step via the singleton. Without either,
\(u\) has degree only two, a contradiction.

In particular this lemma applies to a body with three
feet in a 3-connected host having no further incidences
at any body vertex. The completed connectivity follows
by the same compression.

## Cuts after deleting the marks

Here we detail the transfer of the
[separator reduction](../shore_push/GeneralTwoMarkedEdges.md#vertex-separators)
to actual steps. We use the
[fixed two-spare theorem](fixed_two_spare_step.md)
within individual nonbridge blocks. For a connected
graph whose completion by the terminal edge is
2-connected, each block lies on the terminal block
chain. A nonbridge block with at most two bivalents
apart from its chain ends gives a step by fixing all
other parts of the chain.

The graph \(W\) is connected by 3-edge-connectivity.
Every ordinary vertex can be avoided by a linkage,
by set Menger after that deletion in the 2-connected
remaining host. Each port edge of \(W\) can be prescribed
for a linkage. For example prescribe \(ax\) at source
\(a\), the other source being \(b\). Use set Menger
from \(x,b\) to the two sinks in \(F-a\). If \(x\)
is a sink use a trivial path and connectivity after
deleting that sink too. These linkages do not use
either mark, since each source and each sink must lie
on its own member of the pair.

If \(v\) cuts \(W\), the components of \(W-v\) must
be connected without a bridge by the remaining marks
in \(F-v\). Thus \(v\) is ordinary, there are two
components, and each contains a source and a sink.
Take a component \(A\) containing at least two neighbors
of \(v\), possible by its degree. Complete \(A\) by
an edge between its ports. This is 2-connected by
compressing excursions in \(F-v\), allowing a single
edge. Restoring \(v\) with its incidences to \(A\)
keeps that completed graph 2-connected. The body on
\(A\cup\{v\}\) has all nonport degrees at least
three except possibly \(v\), which has at least two.
It gives a step while a fixed companion stays in the
other component. Here there is a nonbridge block since
\(v\) has two neighbors in the connected \(A\).
Thus \(W\) is 2-connected.

Take a separating pair \(X=\{u,v\}\) in \(W\).
Each remaining component touches both sites and
contains a port since \(F-X\) is connected. There
are two or three components, connected by the marks
surviving in \(F-X\). If one component \(A\) has a
single port \(p\), its paths to either exit through
\(A\) can be tested separately. To prescribe exit
\(u\), take a linkage avoiding \(v\) if it is ordinary,
or using an incidence from \(v\) to another component
if it is a port. The path from \(p\), read outward,
must first leave at \(u\). Neither this path nor its
companion can later use \(A\), since no further port
is there and both exits would be needed. Thus any
\(p,u\) path internally in \(A\) can be substituted.
The case of exit \(v\) follows by exchange.

Each component of \(A-p\) has the three feet \(p,u,v\)
and so is a singleton by the three-foot result with
\(p\) distinguished. There is at most one by square
exclusion. If one, a direct \(pu\) or \(pv\) gives a
unit step, and absent both \(p\) would have degree two
even with its mark. Thus \(A=\{p\}\). Two singleton
components give a square, so there cannot be three
components, since the two ends of their mark path
each have just one port. Also a pair of ports cannot
separate. If both marks meet the pair this follows
from connectivity of \(F-X\), and otherwise the two
remaining ports would force two singletons. A pair
with one port must cut off a singleton.

The remaining cut has ordinary \(u,v\), two components
\(A,B\), and two ports in each. Both marks must cross,
so the ports \(a,b\) in \(A\) are a source and a sink.
In \(H=W[A\cup X]\) all simple \(a,b\) paths can be
tested by fixing the complementary path inside \(B\).
The union of the \(a,b\) paths is the chain \(K\)
of blocks between them. Any component hanging from
\(K\) at a single site contains \(u\) or \(v\), since
otherwise the attachment would cut the original host.
Thus the only possible bivalents in the chain other than
its ends are the occurrences of \(u,v\) there or the
attachments of components containing them. Each nonbridge
block has at most two such exceptions off its own ends.
It would give a step. Hence \(K\) is a path of bridges.

Every bridge separates \(u,v\) since \(H+uv\) is
2-connected by compression in \(W\). Thus \(u,v\)
lie on opposite extreme sides of this chain. Any
intermediate vertex has no hanging component, is
neither \(u\) nor \(v\), and has degree two even in
\(F\). So the chain is just \(ab\). The two sides
of this bridge contain \(a,u\) and \(b,v\) up to
exchange, and each can have no additional site by
3-connectivity of \(F\). Therefore \(H\) is just
\(u,a,b,v\) in order. The same on the other side
gives degree two at \(u,v\) in \(F\), a contradiction.
This completes the cut reduction.

## A body behind three sites away from the ports

We use Lovász's criterion for three prescribed edges in
a finite simple 3-connected graph, as restated in
[DeVos and Nurse, Theorem 1.2, page 350](https://www.journals.muni.cz/eurocomb/article/download/35582/31459/58972#page=2).
We need only the version for independent edges, where
connectivity after deleting the edges gives a cycle
through all three. If two of the three meet and all
three have no common vertex, the same conclusion in
our uses follows directly. Delete the common vertex
of the two, and in the 2-connected remainder join
their other ends through the third edge by disjoint
links, allowing trivial links. This also avoids any
ambiguity from the repeated subscript in item 2 of
the displayed restatement.

Suppose some connected port-free set of order at least
two has exactly three neighbors in \(F\). Take a largest
such set \(B\), and write \(X=N_F(B)\). Each vertex of
\(X\) has at least two neighbors in \(F-B\). For an
ordinary site with fewer one could absorb it into \(B\).
The resulting larger connected port-free set has at
most three neighbors, hence exactly three by connectivity
and the four exterior ports. For a port \(p\) with fewer,
its only exterior incidence is its mark. In \(W\) the
pair \(X-p\) cuts off \(B\cup\{p\}\). This leaves at
least one other port and in fact at least two, since a
pair of ports cannot separate. This contradicts the cut
reduction.

It follows that \(W-B\) is connected. Every component
must contain a member of \(X\), and a component with
just one such member would have to be that site alone
by 2-connectivity of \(W\). It still has an incidence
outside \(B\) in \(W\), impossible. Likewise \(F-B\)
is 2-connected. After one further deletion a component
with just one remaining member of \(X\) would either
be separated in \(F\) by two sites or be a singleton
contradicting its two exterior incidences. Each component
therefore needs two remaining members of \(X\), allowing
only one component.

Contract \(B\) to a vertex \(b\), taking one edge to
each member of \(X\). This simple graph is 3-connected.
When \(b\) survives use contraction after the deletions,
and otherwise use the 2-connectivity of \(F-B\).
Each of the three new edges occurs on a cycle through
both marks by the three-edge criterion, since deleting
the marks and that edge leaves \(W-B\) and the other
two incidences at \(b\). Thus at least two different
pairs of legs through \(b\) are possible. The pairs
have a common foot \(w\). A fixed exterior for each
pair tests **all** physical paths through \(B\) between
the two corresponding feet. The three-foot step with
\(w\) distinguished contradicts failure.

## Excluding physical triangles in a least failure

Now choose a failure of minimum order among all instances
in the statement. Suppose \(D\) is a triangle in \(W\).
It contains at most two ports, and no whole mark.
Write \(H=F-V(D)\).

### A separating triangle

If \(H\) is disconnected, each component sees all three
triangle sites by 3-connectivity. A component missing all
ports would be a singleton by the preceding result,
giving a square using two of those three incidences
and the two-edge route on \(D\). Thus each component
contains a port. For each mark, at least one end lies outside \(D\), and
all ends of that mark outside \(D\) lie in one component.
Hence there are exactly two
components \(A,B\), carrying respectively \(e,f\).

Choose a triangle edge \(yz\) avoiding \(e\) and including
the end of \(f\) in \(D\) if present. This is possible
since the marks are disjoint. There is a \(y,z\) path
through \(f\) internally in \(B\). If \(f\) has an
end in \(D\), go from that end along \(f\) and use
connectivity in \(B\) to reach a neighbor of the other
triangle endpoint. Otherwise \(F[B\cup\{y,z\}]\) is
2-connected by compressing excursions in \(F\) after
deleting the third triangle site. Take a cycle through
\(yz\) and \(f\) there and remove \(yz\).

The smaller host \(F[A\cup V(D)]\) is 3-connected by
compression through the triangle. With marks \(e,yz\)
its unmarked edges form a subgraph of \(W\), so it has
a step by minimality. Replace \(yz\) in both cycles
by the same \(y,z\) path through \(f\). Its interior
is private and the length change is the same, a
contradiction.

### A nonseparating triangle

Assume \(H\) connected. If two ports occur on \(D\),
one from each mark, join their partners inside \(H\).
Using the direct edge between the two ports or the
two-edge alternative on \(D\) gives a unit step.
Hence at most one port is on \(D\).

Call a triangle site high if it has at least two
neighbors in \(H\), and low otherwise. Each low site
has just one such neighbor. Two low ordinary sites
are impossible, since together they are a connected
port-free two-site body with at most three neighbors,
hence exactly three by connectivity. In particular
there is a high site.

We claim there is a high site \(z\) such that contracting
the opposite edge \(xy\) gives a 3-connected graph after
simplifying parallel edges. There are at least three
ports in \(H\), so order after contraction suffices.
If a contraction fails, deleting the contracted vertex
and one outside vertex must disconnect the graph, since
when the contracted vertex survives one can project
connectivity after deletions. The second deletion cannot
be \(z\), since \(H\) is connected. Thus there is
\(t\in V(H)\) such that \(H-t\) has a component
with no neighbor of \(z\), while at least one neighbor
of \(z\) survives in another component.

Such a component contains the noncut vertices of a
leaf block of \(H\), counting a bridge as a block,
as seen by following the block tree away from \(t\).
Write \(B\) for those noncut vertices, and \(r\)
for the attachment of the leaf block to the rest.
Their only possible exterior contacts are \(x,y,r\),
so all three occur by 3-connectivity. They contain
a port. Otherwise they would be just one vertex by
the preceding body result, giving a physical square
via \(x,z,y\). The leaf block thus obtained misses
\(z\) in its exterior contacts at \(B\), and sees
both \(x\) and \(y\).

If all three triangle sites are high, three failed
contractions would require three different leaf blocks
of this kind. Their disjoint noncut interiors cannot
share a mark, since no edge of \(H\) joins distinct
such interiors. This would require three marks. If
there are two high sites, two failed contractions would
require the unique outside neighbor of the low site in
two different leaf interiors. If just \(z\) is high,
a failure forces both low sites' sole outside neighbors
into \(B\). Then \(B\cup\{x,y\}\) is separated from
the remaining vertices by \(z,r\). There is a remaining
vertex since \(z\) has two neighbors in \(H\), neither
in \(B\). These contradictions prove the claim.

Contract the chosen \(xy\) to \(h\), retaining a mark
in preference to a parallel ordinary edge. The surviving
marks are still distinct and disjoint since \(D\) has
at most one port. We only use connectivity of this
simple contraction, making no square assumption on it.

The graph \(W-\{x,y\}\) is connected. Otherwise the
cut reduction gives a singleton port adjacent just to
\(x,y\) in \(W\). It is not \(z\) since \(z\) is
high, so yields a square with \(x,z,y\). In the
contracted graph deleting both marks and \(hz\)
therefore leaves a connected graph, since \(h\) has
degree at least three and at most one incident mark.
By the three-edge criterion take a cycle through both
marks and \(hz\). Fix a representative for the other
cycle incidence at \(h\), using the original mark if
needed. If that incidence lands at \(x\), open the
passage to \(z\) by either \(xz\) or \(xyz\). If it
lands at \(y\), exchange \(x,y\). The extra vertex
cannot be used elsewhere on the lifted cycle. Both
lifts retain both marks and their lengths differ by
one. This completes the triangle exclusion.
