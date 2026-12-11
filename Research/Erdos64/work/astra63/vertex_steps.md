# Two cycles two apart using the same turn

**Written theorem.** Let \(J\ne K_4\) be a finite simple 2-connected
graph of minimum degree at least three, and let \(z\) be cubic. If
\(D=J-z\) has no square, two simple cycles of \(J\) have lengths
differing by two and use the **same two edges** incident to \(z\).
Equivalently, some fixed pair of neighbors of \(z\) has two simple
paths in \(D\) of lengths differing by exactly two. The pair is
chosen in the conclusion. The exceptional \(K_4\) has just lengths
one and two between any two sites of \(D\).

## A two-vertex cut

First suppose \(J\) has a two-vertex cut. There is one avoiding
\(z\). Indeed if \(\{z,a\}\) is such a cut, every component off it
touches both vertices, so some component \(W\) has only one neighbor
\(w\) of \(z\). It has at least two vertices by minimum degree,
so \(\{w,a\}\) now separates \(W-\{w\}\) from \(z\).

Choose a cut \(a,b\) avoiding \(z\) and a component \(W\) off it
avoiding \(z\), minimizing \(|W|\). Each cut vertex meets \(W\)
at least twice, by moving a cut vertex to its unique neighbor as
above if necessary. The subgraph on \(W\cup\{a,b\}\) completed by
\(ab\) has minimum degree at least three. Both it and the similarly
completed exterior \(J-W\) are 2-connected, since a path after any
vertex deletion can replace an excursion to the opposite side by
\(ab\), with no excursion possible if one endpoint is deleted.
Both graphs have at least three vertices.

Apply the [fixed-edge theorem](general_steps.md) to the interior at
\(ab\). Its deletion graph is a subgraph of \(D\). In the completed
exterior take a cycle through \(ab\) and \(z\), possible by subdivision
and 2-connectivity. Removing \(ab\) gives a physical \(a\)–\(b\)
path through \(z\). Use this one exterior path with both interior
paths, so the two incidences at \(z\) stay fixed.

## Choosing an even cycle in the 3-connected case

Now \(D\) is 2-connected, with at most three bivalent vertices.
If it has no even cycle it has no theta, so must itself be an odd
cycle, as any chord or ear gives a theta. Only a triangle is possible
by the degree count, forcing \(J=K_4\).

Among even cycles \(C\) of \(D\), prefer those leaving a cycle
through \(z\) in the exterior \(J-V(C)\). In that case take a
2-connected block \(L\) there through \(z\) and let \(Y\) be its
component. Maximize \(|L|\), then maximize \(|Y|\), then minimize
\(|C|\). If no such cycle exists, every component of \(D-V(C)\)
meets at most one edge from \(z\). Take \(Y\) to be any such
component meeting an edge from \(z\), maximize \(|Y|\), then
minimize \(|C|\).

This latter choice is possible. If all three neighbors of \(z\)
lie on a chosen even cycle, each component of \(D-V(C)\) has at
least three contacts there. Tree parity in any such component
as in the [common proof](general_steps.md) gives a new even cycle
omitting a neighbor of \(z\). If \(C\) spans \(D\), it has length
at least six and at least three sites requiring a chord, hence
at least two chords. The chord shortcuts in the common proof
give a shorter even cycle, to which the previous argument applies
if still needed.

As in the common proof there is at most one chord, necessarily
of even separation, on our chosen \(C\). Use the same index graph
\(F\) on sites with exterior links, with step \(h-1\) for
\(|C|=2h\). Links to \(z\) itself are included. At adjacent
indices, two tails from \(z\) disjoint except at \(z\) and meeting
the cycle only at their respective ends suffice. Both resulting
cycles use precisely the initial edges of those tails.

## When a cycle through z survives

Any exterior component other than \(Y\) would touch at least three
sites of \(C\), and so does \(Y\). Tree parity there gives a new
even cycle missing a contact of \(Y\), retaining \(L\) and enlarging
\(Y\). Thus there is no such component.

Use the proof of the [connected case](step_connected.md) verbatim
with the following changes to the paths in \(L\). To two distinct
projections use a two-fan from \(z\) itself. If one projection is
\(z\), take the trivial path there and an ordinary path in \(L\)
to the other. The argument growing \(L\) by an ear applies since
a larger 2-connected subgraph still contains a cycle through \(z\).
The two-contact lemma only uses square exclusion on the paths
under consideration. When its exterior anchor is \(z\) there
cannot be three successive internal vertices linked to the anchor,
or even two, since \(z\) has at most one edge outside \(L\).
Every component off \(L\) attached to \(z\) and having exactly
two cycle contacts satisfies the conclusion needed there for
a simpler reason given below.

Indeed in this application the two-contact lemma proves a path
by ruling out a terminal cycle all of whose noncut vertices touch
the anchor. For anchor \(z\) the same two required edges are
impossible by cubicity, even without testing a square through \(z\).
For any other anchor all squares tested lie in \(D\). In the final
alternation argument, keep the fan fixed. If the varying routes
from successive odd sites end at \(z\), they both use its unique
edge outside \(L\), so both incidences are still fixed. Thus this
case gives the asserted pair of cycles.

## When no cycle through z survives

Assume no pair has been found. The component \(Y\) touches at least
two distinct sites of \(C\) by 3-connectivity, since it has just
one edge to \(z\). No component of \(D-V(C)\) can miss \(z\).
Indeed such a component needs at least three contacts and is
excluded by the **no extra exterior component** argument of the
[common proof](general_steps.md), using the same \(Y\).
All squares used in that argument have their vertices in \(D\).

Give each link to the cycle the initial edge by which it is reached
from \(z\), either directly or through the unique edge into its
component. Different initial edges give tails disjoint except at
\(z\). Thus all links in a nontrivial component of \(F\) have a
single initial edge. Each of the three initial edges occurs.
Only a direct edge can occur solely at a possible isolate \(j\),
since a component off the cycle has at least two contacts. There
is at most one such direct edge by simplicity. Hence \(F\) has at
least three components. As in the connected case, \(h\) is odd,
\(h\ge5\), and both chord ends are unavailable, say both even.

Any component \(W\) of \(D-V(C)\) other than \(Y\) has exactly
two contacts. It needs at least two, and with three, tree parity
would give an even cycle omitting a contact of \(Y\) since it can
share at most \(j\) with \(Y\). The graph of \(W\) and its two
contacts as in the two-contact lemma has no even cycle or
parity-agreeing contact path, again by omitting such a contact
of \(Y\). Apply that lemma with external anchor \(z\), using
the fact that only one edge from \(z\) enters \(W\) in place of
any square test through \(z\). It follows that \(W\) is a
singleton with **opposite-parity** contacts.

The intact odd class has \(h\ge5\) sites all reached through
one initial edge. Only \(Y\) has enough contacts. So no singleton
component is possible, as it would also touch an odd site. The
remaining two directions must be direct edges. Each can therefore
supply only a single site and cannot be responsible for a nontrivial
index component. Two distinct direct neighbors cannot both be the
possible single isolate. This contradiction completes the proof.
