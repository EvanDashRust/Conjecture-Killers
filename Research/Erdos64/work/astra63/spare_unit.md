# A unit change with one extra bivalent

Use the minimum \(N\) in [terminal comparison](terminal_comparison.md),
allowing \(N=\infty\). Thus a graph of order below \(N\)
with minimum degree at least two and at most one bivalent
has a simple cycle of length in \(\{4,8,16,\ldots\}\).

**Theorem.** Let \(K\) be a finite simple dyadic-free graph
of order below \(N\). Prescribe distinct vertices \(x,y\)
of degree at least two. Suppose all others have degree at
least three except possibly one vertex of degree two.
Then two simple \(x,y\) paths in \(K\) differ in length
by exactly one.

This strengthens the [ordinary unit passage](unit_passage.md)
to one extra bivalent. In particular it gives a unit change
for **each prescribed pair** among three bivalents, including
any three-terminal piece satisfying these hypotheses. The
argument uses the order bound through the
[both-parities comparison](terminal_comparison.md#no-fixed-congruence-for-terminal-lengths)
and the exclusion of smaller one-defect components. It does
not require the two-mark theorem or a finite search.

## A weighted peripheral lemma

Let \(R\) be finite, simple and 3-connected, with an edge
\(ab\). Give all other edges length one except possibly
one edge of length two. If \(R-ab\) has a cycle of odd
total length, two \(a,b\) paths avoiding \(ab\) have total
lengths differing by one. Each length can be interpreted
as the number of physical edges after subdividing the
exceptional edge once.

Use the [one-edge proof](unit_passage.md) with two
adjustments. First, absence of an odd-total cycle in a
connected graph is equivalent to a binary coloring with
color difference equal to edge length modulo two. Indeed
one can color along a spanning tree and check the other
edges on their fundamental cycles. Since \(R-\{a,b\}\)
is connected, if both \(R-a\) and \(R-b\) had such
colorings they would agree on it up to exchange, giving
a coloring on \(R-ab\). Thus say \(R-a\) has an odd-total
cycle. By [peripheral decomposition](movable_step.md#a-cycle-decomposition-with-one-vertex-avoided)
and additivity of length modulo two, some peripheral cycle
\(C\) of \(R\) avoiding \(a\) has odd total \(2h+1\).

Second, on expanding \(C\) at most one position is a
subdivision site. Every original position has a neighbor
in the connected complement of the unexpanded cycle,
by inducedness and degree. If \(b\in C\), at least one
of the two positions at physical separation \(h\) from
\(b\) is original. Approach it from \(a\) via the
complement and use either arc.

If \(b\notin C\), take disjoint links from \(a,b\) to
different original positions of \(C\), trimmed at first
contact. Extend their portions off \(C\) together with
\(ab\) to a spanning tree of the complement. Delete \(ab\)
and label each original position of \(C\) by a resulting
tree contacting it, respecting the two link ends so that
both labels occur. On the expanded cycle, the pairs at
separation \(h\) form a single cycle since
\(\gcd(2h+1,h)=1\). After deleting at most one subdivision
position this graph **remains connected**. Two original
positions at separation \(h\) therefore have opposite
labels. Use links from the two roots in the two separate
trees and either physical arc. In both cases any exceptional
edge outside \(C\) is expanded in the approaches where used,
with no new intersection because its subdivision site
is private. This proves the lemma.

## Reduction to a minimal block

Suppose the theorem fails. The graph \(K\) is connected,
since otherwise one component would have at most one
bivalent. The union of all simple \(x,y\) paths is their
chain of blocks, including any bridges. The
[both-parities comparison](terminal_comparison.md#no-fixed-congruence-for-terminal-lengths)
ensures at least one nonbridge block on that chain.

Take such a block with roots its entrance and exit.
Away from those roots it has at most one bivalent.
Indeed if a vertex off the two roots loses any incidence,
a component hanging from it off the block must contain
the spare bivalent, since the component contains neither
\(x\) nor \(y\). Otherwise that component together with
its attachment has at most one defect, after deleting
the attachment if it is a leaf. This would contradict
the minimum \(N\). Distinct sites cannot have hanging
components containing the same spare, and a spare inside
the block is already counted. Any unit difference for
these two block roots extends by fixed passages elsewhere
on the chain.

Consequently take a 2-connected counterexample \(B\)
of smallest order, with roots \(a,b\). It has order at
least five. A triangle gives lengths one and two, and
a simple 2-connected graph of order four has a square.
In the completion \(B+ab\), no separating pair \(p,q\)
can leave a component \(D\) missing both roots with
at least two vertices. To see this, take the graph on
\(D,p,q\) of all edges meeting \(D\). Its completion
at \(p,q\) is 2-connected by compression in \(B\), and
all its edges are physical since \(D\) misses the roots.
Every block is therefore on the \(p,q\) chain. If they
are all bridges it is a path with at least two internal
bivalents, impossible since the degrees in \(D\) are
preserved. So there is a nonbridge block, strictly smaller
than \(B\) since the separating pair leaves another
component. Its nonroots retain their original degrees,
with at most one bivalent among them. By minimality
it gives a unit change on a \(p,q\) passage. Link
\(\{a,b\}\) disjointly to \(\{p,q\}\) in \(B\), allowing
trivial links, by 2-connectivity. These links miss \(D\)
because entering it requires first hitting a pole. They
extend both passages with one fixed cost, a contradiction.

## Suppression and lifting

If a nonroot bivalent \(c\) exists, let \(p,q\) be its
neighbors. A physical edge \(pq\) gives a unit switch
immediately. Take an \(a,b\) path through \(pq\), available
in a 2-connected graph by disjoint links to the edge.
It cannot also use \(c\), so one may substitute \(pcq\).
Nor can \(\{p,q\}=\{a,b\}\): removing the two roots would
isolate \(c\) and leave at least two other sites. Among
these there is no singleton component since each has
degree at least three. Thus we would have a forbidden
component \(D\) as above.

Suppress \(c\) if present into the edge \(pq\) of length
two. Use length one on all remaining physical edges and
complete by \(ab\), designating it virtual even if present.
The resulting simple graph \(R\) has order at least four
and is 3-connected. Indeed, after deleting at most two
vertices, any component separated from the surviving roots
would lift in \(B+ab\) to a component with no surviving root.
Here \(c\), if present, can attach to the lifted component
but cannot connect it elsewhere: its two surviving neighbors
would be joined by the suppressed edge. All surviving roots
are together by the virtual edge, and at least one such
root-free component exists under a disconnection, even
if both roots are deleted. This component contains an
original nonroot vertex different from \(c\), so is not
a singleton by full degree. It contradicts either
2-connectivity or the preceding separating-pair conclusion.

Now take the physical graph \(B-ab\), deleting the edge
only if present. Its two roots still have degree at least
two, since their degrees in \(R\) are at least three
and suppression preserved them. The one-spare condition
elsewhere is unchanged. Thus \(B-ab\) has \(a,b\) paths
of both parities by the comparison below \(N\). It contains
an odd cycle, for instance by decomposing the symmetric
difference of the two paths. This cycle is the expansion
of a cycle of odd total length in \(R-ab\). Apply the
weighted lemma and expand the two paths. Both give simple
paths of \(B\) with their original edge counts differing
by one. This proves the theorem.


## Consequences for angle prescriptions and cuts

In a no-defect [minimum graph](terminal_comparison.md),
every prescribed pair of incident edges at a vertex \(q\)
lies on two cycles of consecutive lengths. Indeed that
graph is cubic. Deleting \(q\) leaves exactly its three
neighbors bivalent and all remaining sites cubic. Take the
prescribed two neighbors as roots, and append their two
edges back to \(q\).

In a minimum graph with a genuine defect \(q\) and
nonadjacent neighbors \(s,t\), fix **either** edge \(su\)
other than \(sq\). There are cycles of consecutive lengths
containing the whole path \(u,s,q,t\). Indeed in the graph
after removing \(q,s\), both \(u,t\) have degree at least
two and the only possible other bivalent is the remaining
neighbor of \(s\). Both \(s,t\) were cubic by the minimum
comparison. Use the theorem at \(u,t\), and then close
with the fixed path.

More generally, let a vertex set \(U\) of order below \(N\)
induce a dyadic-free graph, with all its ambient degrees
at least three. Suppose exactly three edges leave it
at three distinct sites. Any simple cycle visiting both
sides uses exactly two of those edges. Its entire
exterior section, including the two cut edges, can be
retained on two simple cycles differing in length by one,
by applying the theorem at the two corresponding sites
in \(U\). This maintains any marks outside \(U\) and
on the cut. For example a nontrivial three-edge cut
in a 3-connected cubic graph has distinct sites on each
side. Two edges incident with the same site on one
nontrivial side would leave a two-edge cut on removing
that site from the side. Thus in a two-mark instance
whose unmarked graph is dyadic-free of order at most
\(N\), a three-edge cut permits a unit change whenever
the cycle crosses it and a nontrivial side contains
neither mark internally.

In fact suppose \(F\) is any finite simple 3-connected
graph with disjoint marks \(e,f\). Let \(W=F-\{e,f\}\)
be dyadic-free and of order at most \(N\). If \(W\) is
not 2-connected then there is a unit change through both
marks. Indeed \(W\) is connected by 3-edge-connectivity.
For a cut vertex \(v\) the graph \(F-v\) is bridgeless,
so joining the components of \(W-v\) requires both
marks in parallel. Thus \(v\) is a nonport, there are
two components, and each contains one end of each mark.
Take a component in which \(v\) has at least two neighbors,
possible by its degree. Restoring \(v\) to that component
of \(W-v\) gives a graph of order below \(N\), with the
two ports as roots and at most one extra bivalent, \(v\).
Its two consecutive port paths combine with one fixed
port path in the other component and the two marks.
