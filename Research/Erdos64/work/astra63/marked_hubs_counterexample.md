# A matching with at most twelve edges per cycle

The [many marked edges theorem](many_marked_edges.md) fails if
uniform integrability is replaced by the bound
\[
                         c(R-Y)\le 2|Y|+2
\]
for every vertex set \(Y\), where \(c\) counts components.
Even the following simultaneous conditions do not suffice.

* The host is simple and 3-connected, with just two vertices
  above degree three and no edge between them.
* The marks are a matching covering every vertex except
  those two, and deleting the marks leaves a 2-connected
  graph without a dyadic cycle.
* There is a prescribed unmarked edge \(e\) such that deleting
  both \(e\) and the marks still gives a connected graph.
  Deleting \(e\) alone preserves 2-connectivity and the stated
  component bound.

This is a skeleton obstruction. No substitution of genuine
nonbare terminal pieces is asserted.

## Construction

Take any even \(n\ge4\) and distinct hubs \(A,B\).
Use a bare \(A,B\) path with interior \(x_1,\dots,x_n\)
in order, and for each \(i\) a separate bare \(A,B\) path
with five new internal vertices \(p_1,\dots,p_5\) in order,
private to that index. Add exactly the three marked edges
\[
                    p_1p_5,\qquad p_2p_4,\qquad p_3x_i
\]
for each index. Take \(e=x_1x_2\), whose ends are both cubic.

The order is \(6n+2\) with \(3n\) marks, forming the claimed
matching. The two hubs have degree \(n+1\), all other sites
degree three. The bare subgraph consists of internally
disjoint paths between the hubs, hence is 2-connected.
Every cycle there has length \(12\) or \(n+7\), the latter
odd. Deleting \(e\) also leaves it connected.

## Connectivity and cuts

Call the subgraph on the five \(p\)-vertices of one index
its piece. It contains the five-cycle in the given order.
Its exits to the rest are at \(p_1,p_5,p_3\), to
\(A,B,x_i\), respectively. After deleting at most two sites
in a piece, every remaining component meets a surviving
exit site. In fact one deletion leaves it connected and
two deletions could only trap a subset of \(p_2,p_4\).
The edge \(p_2p_4\) and the three distinct exit neighbors
of the pair prevent such a trap.

To check 3-connectivity, deleting both hubs leaves the
\(x\)-path with the pieces attached, connected. Deleting
one hub and at most one further site leaves every piece
connected. Each survives attached to the remaining hub
unless its incidence there was lost. In that case the
whole \(x\)-path is available, connecting it to the hub.
Each surviving \(x_i\) is joined through its own piece
to the remaining hub or can use the intact \(x\)-path if
that piece suffered the further deletion.

If both hubs survive, some intact piece joins them.
If both deletions are in a single piece, the whole
\(x\)-path survives and the exit observation connects
every remaining component. Otherwise every piece stays
connected to at least one hub. Each surviving \(x_i\)
connects by its own piece unless its \(p_3\) has been
deleted. In the latter case at most one \(x\)-site
has been deleted, so the surviving segment containing
\(x_i\) reaches a hub via the bare path.
This proves 3-connectivity. In particular \(R-e\) is
2-connected since deleting one vertex of \(R\) leaves
a bridgeless connected graph.

For the component bound, the graph off the two hubs is
subcubic with one component, or two components if \(e\)
is also deleted. Deleting \(s\) sites there gives
at most \(2+2s\) components, with a saving of one per
deleted \(p_1\) or \(p_5\) since each has degree two there.
Restore each undeleted hub. A hub can increase the count
only if all its neighbors have been deleted, in which case
the saving just noted covers it. This works also with
\(e\) absent. Thus both graphs satisfy the bound
\(2+2|Y|\) after a deletion \(Y\), with one to spare if
\(e\) is retained.

## Few marks on every cycle

Off the hubs a piece attaches by just one edge. A simple
path there can use a piece only if one of its ends lies
in the piece. So the path visits at most two pieces,
counting at most six marks including the attachment
edges. A cycle meeting the hubs leaves at most two such
paths on deleting the hubs. All marked edges survive
this operation. A cycle missing both hubs must lie in
a single piece. This proves the bound of twelve.

In particular restricting the marked degree at each
vertex does not address this obstruction. The high
degrees in this example are entirely on unmarked edges.
