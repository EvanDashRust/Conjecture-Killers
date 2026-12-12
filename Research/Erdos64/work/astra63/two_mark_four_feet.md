# Four feet in the two-mark step problem

Keep the setting of [the two-mark reductions](two_mark_boundaries.md).
If there is a failure, take \(F\) minimum first in order and
then in edge count among all failures. Thus in the unmarked
graph \(W\) triangles, squares and octagons are absent.
Write \(T\) for the four original ports.

**Theorem.** Every connected nonempty set \(U\) of nonports
with exactly four neighbors has at most two vertices, with
the sole possible exception
\[
                   U=V(F)\setminus T,\qquad E(W[T])=\varnothing.
\]
In particular an off-rail component having just two contacts on
each rail has order at most two. A shortest linkage also excludes
a singleton. For such a linkage, any cyclic component
outside the rails must have
at least five distinct rail contacts.

## A smaller four-port comparison

Consider a subgraph \(J\subseteq W\) with two disjoint pairs
of sites \(L,R\) serving as local ports. For each of its
nonports suppose that **all its incidences in \(F\)** belong
to \(J\), and that it is also an original nonport. Delete
the edges within \(L\) and within \(R\), which no disjoint
linkage from \(L\) to \(R\) can use. Assume that adding a mark
on each of those pairs now gives a graph lexicographically
smaller in order and size than \(F\). Suppose there is a
linkage but no two linkage totals in \(J\) differ by one
or two.

We claim that **every linkage spans \(J\)**. Use induction
on its order. If adding the two marks gives a 3-connected
graph, the linkage family has a step by minimality, since
the unmarked graph is a subgraph of \(W\).
Otherwise delete a set \(S\) of at most two vertices that
disconnects the graph with the marks. Every remaining
component must contain a surviving port by 3-connectivity of
\(F\) and fullness at local nonports. Each surviving pair
is connected via its mark if both members survive. Thus
there are exactly two components, one meeting just \(L\)
and one meeting just \(R\). The set \(S\) is a separator
for the linkage, counting any port in it. Hence \(|S|=2\)
and every linkage visits both sites, exactly one per path.

Take the left component together with \(S\), and similarly
the right one, using unmarked edges. Every linkage splits
into linkages for the two halves with boundary pairs
\((L,S)\) and \((S,R)\), allowing a stationary path for
a shared port. Each half may be varied independently with
the other fixed, gluing at the two separate sites of \(S\).
Thus neither half admits a step. When \(L\cap S\) is
empty, the left half satisfies the induction assumptions.
Its nonports have all their original incidences, and its
order is strictly smaller since the right component is
nonempty. Deleting possible edges inside boundary pairs
has no effect on the linkage. Thus its linkage spans it.

If \(L=\{a,b\}\) and \(S=\{a,v\}\), the shared site
\(a\) stays fixed. Every component of the left half after
removing \(a,b,v\) consists of original nonports with at
most those three exterior neighbors. By the
[three-neighbor result](two_mark_boundaries.md#a-body-behind-three-sites-away-from-the-ports)
and 3-connectivity it is a singleton seeing all three.
There is at most one such singleton by square exclusion.
If present, the moving path from \(b\) to \(v\) must
visit it, since a direct edge would make a triangle.
Thus this half too is spanned. The right half follows in
the same way, proving the induction.

## Consecutive rungs

Under these comparison hypotheses there are at most two
local nonports. Indeed fix a spanning linkage, ordering each
rail from \(L\) to \(R\). There are no same-rail chords,
since they would give a nonspanning linkage. Call an edge
joining the rails a rung. Two strictly inverted rungs,
with their positive rail gaps \(p,q\), give a new linkage
by taking each prefix up to its earlier rung and crossing
to the opposite suffix at its later rung. This omits a
vertex unless \(p=q=1\), which would be a square.
Thus rungs are nondecreasing in order.

Every interior rail vertex has a rung by its full degree.
For consecutive interior vertices of one rail, take the last
opposite neighbor of the first and the first opposite neighbor
of the second. They occur in this order. Equality gives a
triangle and a gap one a square. A larger gap leaves an
intervening interior vertex of the other rail that cannot
have any rung, by the order and the two extremal choices.
So each rail has at most one interior vertex.

## Transporting four neighbors

Suppose \(U\) has order at least three and \(D=N_F(U)\)
has size four. In \(F-U\) there are four disjoint paths
from \(D\) to \(T\), allowing trivial paths. Otherwise
by Menger a set \(Z\) of at most three vertices separates
the sets, counting their own vertices as possible blockers.
In \(F-Z\) the component containing \(U\) has no port,
since any path out to a port has a last exit from \(U\)
through a surviving site of \(D\). This contradicts
3-connectivity or the three-neighbor result. The four
paths use no mark since every port is a distinct end.

Transport the source and sink pairs back to obtain \(L,R\)
partitioning \(D\). Use for \(J\) just the graph on
\(U\cup D\) of all edges meeting \(U\) in \(F\).
This is contained in \(W\), and any linkage extends by
the four fixed paths, adding a constant to the total.
In particular there is no step in \(J\).

A linkage in \(J\) exists. Otherwise one vertex blocks all
paths between \(L,R\) by Menger and connectivity. No site
of \(D\) blocks, by connectedness of \(U\) and actual
incidences to all four sites. For a blocker \(w\in U\),
each component of \(U-w\) has neighbors only among \(w\)
and one of the two pairs. It must be a singleton seeing
all three by the three-neighbor result and connectivity.
There is at most one such singleton per pair by square
exclusion, hence exactly one per pair since \(|U|\ge3\).
But then any further neighbor of \(w\), required by degree,
lies in a pair and makes a triangle.

The comparison now contradicts \(|U|\ge3\) whenever
\(|U|+4<|F|\). In case of equality \(D=T\), the comparison
still applies if \(W\) contains an edge within \(T\), since
all those edges were omitted from \(J\) and just two marks
are added. This proves the theorem. For an off-rail component
the exceptional whole-interior case would force the two
rails themselves to be single edges between ports, contrary
to the condition on \(W[T]\). A singleton with two contacts
on one rail cannot occur for a shortest linkage, as in the
[two-contact lemma](two_mark_contacts.md).

## Port independence

In fact \(W[T]\) is edgeless in any such least failure.
Otherwise every component outside the ports is a singleton
or an edge by the theorem and the three-neighbor result.
In an edge component each end has at least two port
neighbors, and they are disjoint by triangle exclusion.
The resulting partition into pairs forbids every physical
interport edge, by triangles on a pair and squares across
the pairs. Thus there is no edge component. Two singletons
would have at least two common port neighbors, giving a
square. This leaves order at most five, impossible since
the simple graph \(W\) has minimum degree at least two and
girth at least five. It would have to be a five-cycle,
giving the one nonport degree two.
