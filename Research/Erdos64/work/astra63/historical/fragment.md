# Steps of two across a three-vertex cut

**Written proof, 2026-12-11.** All graphs below are finite and simple.
A cycle or path is simple and its length is its number of edges.
The relevant local hypotheses here concern the completed graph as
well as its deletion. No minimal counterexample to Erdős #64 is
assumed.

**Three-pole theorem, arbitrary other degrees.** Let \(J\) be
3-connected and triangle-free with a cubic vertex \(z\). If \(J-z\)
contains neither a square nor an octagon, some fixed pair of neighbors
of \(z\) has two paths in \(J-z\) whose lengths differ by exactly two.

**Edge case with a fragment.** Let \(J\) be 3-connected and
triangle-free, \(xy\) an edge with both ends cubic, and \(J-xy\)
free of squares and octagons. Suppose \(V(J)\) is partitioned into
\(W,S,U\) with

* \(|W|,|U|\ge2\), \(|S|=3\), and no edge from \(W\) to \(U\),
* \(W\) disjoint from \(\{x,y\}\), and
* at most one edge from each of \(x,y\) into \(W\).

Then \(J-xy\) has two \(x\)–\(y\) paths with lengths differing by
exactly two. Neither \(S\cap\{x,y\}=\varnothing\) nor connectivity
of \(W\) is needed as an initial hypothesis.

Both results concern a difference, with no prescription of its
position relative to a power of two. The proof first treats a
restricted three-pole and then reduces both assertions to it.

## The internally 4-connected three-pole

Here internally 4-connected means 3-connected with no partition
\(W,S,U\) as above having at least two vertices on each side of a
three-vertex separator. In this section suppose the hypotheses of
the three-pole theorem and internal 4-connectivity. We adapt the
[cubic cycle argument](terminal_comparison.md#steps-of-two-in-cubic-3-connected-completions).
An exterior neighbor of a cycle site need not be unique.

Put \(D=J-z\), which is 2-connected. At most three of its vertices
have degree below three. It contains an even cycle. Otherwise no
theta occurs (two arms would have equal parity), so \(D\) itself is
an odd cycle, since any chord or extra ear would give a theta. An
odd cycle of length at least five has too many bivalent vertices.

Consider even cycles \(C\) in \(D\). Prefer those with a cycle
through \(z\) in \(J-V(C)\), and in that case let \(Y\) be the
component there containing \(z\). If this is impossible, each
component of \(D-V(C)\) has at most one edge to \(z\). In this
second case take \(Y\) to be any component of \(D-V(C)\) with an
edge to \(z\). A choice exists, as justified below. Subject to the
preference, maximize \(|Y|\) and then minimize \(|C|\).

We repeatedly use the following observation. If a connected region
outside \(C\) is linked to three **distinct sites** of \(C\), join
the outer ends of three such links by a tree, retaining the three
sites as leaves. Two of the sites have the same path parity in the
tree as on the cycle, by comparing the tree and cycle colorings.
This tree path and either arc on \(C\) between its ends give an even
cycle. In particular, one can omit any specified site except the two
ends by choosing the arc.

To justify existence in the second case, suppose all three neighbors
of \(z\) are on \(C\). Any component of \(D-V(C)\) then links to
at least three distinct cycle sites by 3-connectivity. The tree
observation in it, omitting a neighbor of \(z\), gives another
even cycle with an exterior neighbor of \(z\). If instead \(C\)
spans \(D\), some chord exists since \(|C|\ge6\) and at most three
vertices are bivalent. A chord spanning an odd number of steps gives
a shorter even cycle. Two chords spanning even numbers of steps also
give a shorter even cycle. Indeed if they share an end, use the arc
between the other ends avoiding that end. If disjoint and noncrossing,
replace the two disjoint arcs they bypass by the chords. In crossing
order the two choices of opposite arcs together with the chords give
even cycles with lengths summing to \(|C|+4\). One is shorter since
\(|C|>4\). There must be two chords if none spans an odd number of
steps, since one chord accommodates only two of at least three
vertices of degree at least three. A shorter even cycle either leaves
a neighbor of \(z\) outside already or permits the preceding tree
argument. This proves existence.

For the maximizing choice of \(C\), the same shortening argument
shows that at most one chord is present, and its two ends have the
same parity. Indeed a shorter even cycle on a subset of the vertices
of \(C\) preserves or enlarges \(Y\). Call a site **available** when
it has a link to the exterior. An unavailable site must be a chord
end since the minimum degree of \(J\) is at least three.

Write \(|C|=2h\). Form the index graph on available sites, joining
sites at cyclic separation \(h-1\). It has at most three components.
With every site present the number is \(\gcd(2h,h-1)\). For odd
\(h\) the two components are the two parity classes, and the at
most two deleted sites lie in a single class. For even \(h\) deleting
at most two sites from one cyclic order leaves at most two components.
Moreover, the index graph has **no isolated site**. The two neighbors
of a site in the original index graph are at cyclic separation two,
so deleting both would require a chord making a triangle.

If two adjacent sites in the index graph can be reached from \(z\)
by paths disjoint except at \(z\) and otherwise outside \(C\), their
two arcs have lengths \(h-1,h+1\). Joining each arc to the same two
tails proves the result. Suppose no such pair exists.

### When a cycle through the root survives

Here \(Y\) has at least three distinct neighbors on \(C\) by
3-connectivity. Any other component outside \(C\) would have at
least three as well. The tree observation in that component and
an arc omitting a neighbor of \(Y\) would enlarge \(Y\) while
preserving its cycle through \(z\). Thus \(J-V(C)=Y\).

Let \(L\) be a 2-connected block of \(Y\) through \(z\). Project
each exterior end of each link to itself if in \(L\), and otherwise
to the unique attachment of its component off \(L\) to \(L\).
For two different projections use a two-fan from \(z\) to them
in \(L\), then the two separate components as necessary, and
the two links. If one projection is \(z\), use a trivial path to
that projection and a path to the other one. Thus links from
adjacent sites in the index graph must all have the same projection.
Since no site is isolated, this holds also among links at a single
site, and hence throughout each component.

Consequently at most three vertices of \(L\) have neighbors outside
\(L\). Indeed every component of \(Y-V(L)\) has a link to \(C\)
by 3-connectivity. If \(|L|\ge5\), deleting those at most three
vertices separates at least two remaining vertices of \(L\) from
\(C\), impossible. A triangle is excluded, and on four vertices
a triangle-free 2-connected graph is a square whose four vertices
all need neighbors outside it. This is also impossible.

### When no cycle through the root survives

First exclude components \(A\) of \(D-V(C)\) having no edge to
\(z\). Such a component contacts at least three distinct sites
of \(C\). If it has four or more, take three not including a fixed
contact of \(Y\) and use the tree observation with an arc omitting
that contact. This enlarges \(Y\). With exactly three contacts,
internal 4-connectivity forces \(A\) to be a singleton. Two of
its contacts have the same parity, so the two links and their
shorter arc give an even cycle of length at most \(2+h<2h\).
This cycle avoids \(Y\) and \(z\), preserving the contact between
them and contradicting the choice of \(C\).

Now every available link is reached from \(z\) by one of its three
incident edges, either directly or through a unique component of
\(D-V(C)\). Distinct initial edges give disjoint tails except at
\(z\). As in the projection argument, the absence of isolated sites
forces a single initial edge for all links within each component
of the index graph. Every initial edge is used, so there must be
three components. Thus \(h\) is odd and both chord ends are
unavailable. Number the sites with both ends even.

Every component of \(D-V(C)\) other than \(Y\) has at most two
contacts on \(C\). Otherwise the tree observation there, omitting
a site linked to \(Y\), improves \(Y\), since the initial edge
classes are disjoint. Two contacts and the root now separate the
component, forcing it to be a singleton. Its two contacts have
opposite parity, since a path of length two between same-parity
contacts would allow the same improvement. The intact odd class
has \(h\ge3\) sites, so must belong to \(Y\), leaving no room for
any singleton. The remaining two directions are direct edges from
\(z\) and would have to account for \(h-2\) even sites, forcing
\(h=4\), a contradiction. This proves the internally 4-connected
case.

## A smallest separated set

Use \(R=\{z\}\) for the three-pole theorem and \(R=\{x,y\}\)
for the edge case. Seek a partition \(W,S,U\) as above with both
sides of size at least two, \(W\) avoiding all roots and each root
having at most one edge to \(W\). It is a hypothesis in the edge
case. For the three-pole theorem it exists if the internally
4-connected case does not apply. Indeed take a nontrivial
three-vertex separation. If the root is off the separator choose
the opposite side. If it is on the separator then one side uses
at most one of its three edges.

Choose such a partition minimizing \(|W|\). Every component on
either side meets all three separator vertices by 3-connectivity.
Also \(|W|\ne2\). Two adjacent vertices of \(W\) would have at
least two neighbors apiece among the three separator vertices and
give a triangle. Two independent vertices would have all three as
neighbors, giving a square that survives root deletion or deletion
of \(xy\). In the vertex case, even if \(z\in S\), use the two
other sites of \(S\) in that square.

Each \(a\in S\) has **at least two** neighbors in \(W\). If its
only neighbor there were \(w\), replace \(a\) in \(S\) by \(w\),
move \(a\) to \(U\), and take \(W-\{w\}\) as the smaller side.
It still has at least two vertices, and the root restrictions are
preserved. In particular \(S\) is disjoint from \(R\), so all
roots are in \(U\). Finally \(W\) is connected. A component of
order at least two would suffice in place of \(W\) if there were
another component, while two singleton components would give a
square.

Form \(J_0\) using \(W\cup S\) and a new vertex \(z_0\). Keep the
edges inside \(W\) and those between \(W,S\), omit all edges
inside \(S\), and join \(z_0\) exactly to \(S\). This is a
triangle-free graph of minimum degree at least three with a cubic
root \(z_0\). The graph \(J_0-z_0\) is a subgraph of the graph
with the original root or root edge deleted.

**Connectivity check.** When \(z_0\) survives the removal of at
most two vertices, all surviving separator vertices are connected
through it. Any component separated from them would also be
separated in \(J\). If \(z_0\) is removed along with at most one
other vertex \(v\), every component of the remainder must again
contain a member of \(S\). If there were two or more components,
one contains just one member \(a\) of \(S\). This component also
contains a vertex of \(W\), since \(a\) had two neighbors there.
Removing \(a\) and \(v\) if present in the original graph would
separate these vertices of \(W\) from \(U\). Thus \(J_0\) is
3-connected.

Suppose a three-vertex deletion in \(J_0\) separates two sides
of size at least two.

* If \(z_0\) survives, the side opposite \(z_0\) lies in \(W\).
  Unless the separator is \(S\) itself this gives a strictly smaller
  eligible set in \(J\), using the same separator and putting all the
  original exterior vertices on the other side. The exceptional
  deletion \(S\) leaves only the connected \(W\) and a singleton.
* Otherwise write the deleted set as \(\{z_0,u,v\}\). One side
  \(P\) has at most one vertex of \(S\). It has at least one,
  since otherwise \(u,v\) disconnect \(J\). Let it be \(a\).
  If \(P\cap W\) has at least two vertices, this set with separator
  \(\{a,u,v\}\) is eligible in \(J\) and strictly smaller.
  Indeed if it were all of \(W\), then \(u,v\) would lie in \(S\)
  and the other side would be empty. In the remaining case
  \(P=\{a,w\}\) with \(w\in W\). The degree of \(w\) forces it
  to meet all of \(a,u,v\), and \(a\) needs at least two neighbors
  among \(w,u,v\), giving a triangle.

In both invocations of a smaller eligible set, its vertices are
in \(W\), and the original roots remain outside with no edges
into it. This proves internal 4-connectivity of \(J_0\).

## Lifting without sharing a socket

Apply the internally 4-connected three-pole argument at \(z_0\).
Write \(S=\{a,b,c\}\) with the two paths in \(J_0-z_0\) going
from \(a\) to \(b\). They **may use \(c\)**. We use a single
exterior path that avoids \(c\) completely.

The graph \(J-c\) is 2-connected, and the subgraph \(E\) it induces
on \(U\cup\{a,b\}\) becomes 2-connected on adding \(ab\) if
necessary. Indeed after any one vertex deletion on this exterior,
a path in the remaining \(J-c\) between two surviving exterior
vertices can replace any excursion through \(W\) by \(ab\). A
simple path cannot enter and return via the same end. If one end
was deleted there is no such excursion. The exterior has order at
least four.

In a 2-connected graph there is a cycle through two specified
distinct edges or through a specified vertex and edge. This follows
by subdivision and the two-fan lemma. Use it in \(E+ab\) with \(ab\)
and the original root \(z\) or root edge \(xy\). Deleting \(ab\)
from that cycle leaves a physical \(a\)–\(b\) path in \(E\) through
the required root or edge. With either interior path it gives a
simple cycle of \(J\), since the two interiors lie in disjoint
vertex sets \(U\) and \(W\cup\{c\}\). The cycles have lengths
differing by two and use the same edges at \(z\), or both use
\(xy\). Deleting \(z\) or \(xy\) proves the assertions.

The argument for these two assertions only needed the square
exclusion in the indicated deletion graphs. In particular the
octagon hypothesis can be dropped **here**, independently of
what other cases may require.
