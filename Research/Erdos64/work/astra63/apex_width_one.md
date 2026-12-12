# Width one after deleting a shared site

**Lemma.** Let \(D\) be finite, simple and 2-connected, with
two distinct specified vertices \(s,t\). Suppose there is an
additional vertex \(w\) joined to every bivalent vertex of \(D\)
other than possibly \(s,t\). Assume \(D\) with these links has
neither a square nor an octagon. If the lengths of simple \(s,t\)
paths in \(D\) have spread at most one, then \(D\) is a triangle.
Edges from \(w\) to the ends are unnecessary.

In particular, for a non-elementary shared-site region between
\(\{s,w\}\) and \(\{t,w\}\) as in the
[separator budget](separator_budget.md), the graph after deleting
\(w\) is 2-connected by 3-connectivity of its cap. Each internal
bivalent vertex sees \(w\), since it has degree at least three
in the cap. Thus the proper lengths vary by at least two, except
in the triangle, where they vary by one.

## Rigid parts

First, under the degree condition no such 2-connected graph can
have spread zero. Otherwise, every edge lies on a shortest
\(s,t\) path (use a cycle through the edge and \(st\) in the
completion). Each is oriented from lower to higher distance
from \(s\). At a first vertex other than \(t\) with two
predecessors, each predecessor has only one outgoing edge.
Otherwise approach by the other predecessor, go backwards
one step and follow the extra forward edge monotonically to
\(t\). This is simple since it moves to a different vertex of
the same level as the merging vertex, then to higher levels.
Both predecessors are therefore bivalent, giving a square
through the merging vertex and \(w\). Thus deleting \(t\)
leaves a rooted tree with at least two leaves since \(s\)
has at least two children. Here \(st\) is absent, since there
would otherwise be a longer alternative. Both leaves must see
\(t\) and \(w\), another square.

## A connector between two routes

Assume the stated spread bound. If \(st\) is an edge, every
alternative has length two, and there is just one by square
exclusion. Every vertex in a 2-connected graph lies on an
\(s,t\) path, giving the claim.

Suppose \(st\) is absent and \(D-\{s,t\}\) is connected.
Take two internally disjoint \(s,t\) paths \(P,Q\) by Menger.
There is a connector between interior sites, meeting the paths
only at its ends. Switching at the connector produces two paths
on separate occasions whose combined length has increased by
twice the connector length. Consequently every such connector
is a single edge, both initial paths are shortest and both
switched paths have length exactly one more. Write \(p,q\)
for two joined sites on \(P,Q\) respectively. They have the
same position measured from \(s\). There is only one connector,
since two distinct ones would be ordered strictly on both rails
and switching twice would increase the combined length by four.

The edge \(pq\) is a bridge in \(D-\{s,t\}\), since any other
connection would contain another connector. On the \(P\)-side
of this bridge, every \(s,t\) route staying on that side
internally is disjoint from the interior of \(Q\). It must use
\(p\), for otherwise a route from the interior to \(p\)
followed by \(pq\) would give a connector of length at least two.
It also has shortest length by the same switching comparison.
Keep this side with \(s,t\), deleting the other side. Every
component after one deletion in this smaller graph still meets
\(s,p\) or \(t\) if one of these is deleted, or if another site
is deleted, by 2-connectivity in \(D\). In particular, after
deleting \(p\), exactly two components remain, one at each
terminal. The part from \(s\) to \(p\) has no component
detached from both these endpoints after a single deletion.
Every \(s,p\) path there extends by the same \(p,t\) tail,
and internal degrees are retained. Consequently in its block
decomposition all blocks lie on the route between its ends,
and any nonbridge block would be a rigid 2-connected part with
the stated degree condition, already excluded. It is just a path.
The argument applies to all four parts at \(p,q\).

The two arms at \(s\) have equal lengths. If longer than one,
their first vertices are bivalent, producing a square through
\(s,w\). Hence both have length one, and likewise at \(t\).
This gives a square on \(s,p,t,q\), impossible.

## Separate components between the ends

Proceed by induction on order. If there are at least two
components of \(D-\{s,t\}\), retain each in turn with \(s,t\)
and all its incidences to them. Both ends are met. By
2-connectivity of \(D\) each retained graph is a chain of
blocks between \(s,t\), with no hanging part. In each chain
the spreads of the blocks add because the choices concatenate
independently at single sites. Nonbridge blocks inherit the
degree condition at internal sites, and are proper subgraphs.
Thus each chain is either a simple path or a sequence of bridges
with a single triangle at some position.

A simple path here has length two or three. Three successive
internal bivalent sites would give a square through \(w\).
At most one such path occurs, by the square through \(s,w\)
using the first internal sites. In a triangle chain there can
be at most one bridge before the triangle, since otherwise
the last vertex before its entry and the third triangle vertex
are both bivalent and have this entry in common. Likewise
there is at most one bridge after it. Since \(st\) is absent,
the length choices are therefore either \(2,3\) or \(3,4\).

Two triangle chains must give identical menus by the global
spread. Two choices of length two or two of length four make
a square or an octagon. Thus the only possible pair consists of
one simple path and one triangle chain. If the triangle touches
a terminal, its third vertex and the adjacent internal vertex
of the path see both that terminal and \(w\), giving a square.
Otherwise the triangle chain has lengths \(3,4\), so the path
has length three. Traverse the four-edge choice and return via
the three-edge path, replacing its middle edge by two through
\(w\). This is a simple octagon. This finishes the induction.
