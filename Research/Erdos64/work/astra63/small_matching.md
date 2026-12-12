# The four-unit matching comparison at equality

Take a disjoint interval \(X\) between pairs in the projected
core with all pair resources removed. Write \(a,b\) and \(c,d\)
for its ports. Use the smaller matching sum \(A\) of proper
minimum lengths and the larger matching sum \(G\) of unrestricted
maximum lengths. A proper path avoids the two unused ports.

**Classification.** If \(G\le 2A+4\), there are just two
possibilities, up to exchanges within and between sides.

* Two triangles with one common site, the other two vertices of
  each triangle being one port from each side. Here \(A=2,G=8\).
* A hexagon \(a,c,u,b,v,d,a\) with just the chord \(uv\).
  Here \(A=3,G=10\).

This is a computer-assisted local statement. The hypotheses
are simple finite \(X\), no square or octagon, neither \(ab\)
nor \(cd\), nonport degrees at least three, 2-connected cap
\(J=X+ab+cd\) connected after deleting either whole pair, and
no separator of size at most two between the sides other than
a whole side. See [the interval argument](disjoint_core.md#the-intervals)
for these properties between successive disjoint pairs.

## Reduction to a short start

Write \(m_{ij}\) for the four proper minima, and label the ports
by the [complementary charts](chart_ports.md) so that simple
traversals in orders \(a,d,b,c\) and \(b,c,a,d\) exist. Put
\(p=m_{ac}+m_{bd}\), \(q=m_{ad}+m_{bc}\). Then
\[
              \max(p,q)\le p+2q-2A\le G-2A\le4.
\]
Thus every minimum is at most three. The cap must be
3-connected. Otherwise the [hidden cut argument](disjoint_core.md#the-cap-of-every-interval-bounded-by-pairs-is-3-connected)
gives two proper paths of the same type varying by at least
nine, so \(G\ge A+9>2A+4\). This is the only use of the
[nine-edge replay](spread_replay.txt) here.

In [the search](small_matching.py), fix the four minima and put
\(C=2A+4\). The unrestricted maxima for \(ac,bd\) are at
least \(q+m_{bd},q+m_{ac}\) respectively by the two traversals.
Start with the first traversal alone, distributing at most
\(C-p-2q\) extra edges above the three proper minima arbitrarily
among the three legs. This covers it because the other traversal
still has its stated lower bound. All starts are paths. Discard
states with a proper path shorter than a claimed minimum or with
one of the two maximum matching sums exceeding \(C\), using the
larger of the observed maximum and the initial lower bound for
each type. These obstructions persist under extension. At output
test the actual proper minima and cap connectivity after each
pair deletion. The charts at output are automatic from cap
connectivity, as a nontrivial separator between the sides would
disconnect the cap.

## All extensions

The partial cap remains 2-connected. Initially the two added
edges close two cycles sharing a path with at least one edge.
Every extension adds an edge or a tripod with three distinct
old feet and all other sites fresh, preserving 2-connectivity
by adding ears.

Pick any site still deficient for cap degree three. Either it
has a missing physical edge to another old site, or it sees
a component outside the current sites. In the latter case
the component sees at least three distinct old sites by
3-connectivity in the target cap. Taking a tree connecting
three such sites via the component, with just one incident
edge per chosen site, gives a tripod including the chosen
foot. Thus one may use a deficient site minimizing the number
of options. Without a deficit, still try every edge and tripod
since further sites and edges may remain.

Any candidate ear of length \(t\) between two distinct old
sites must have \(t<C\). Subdivide each cap edge once and
join the two subdivision sites by an edge. This preserves
2-connectivity. In the enlarged graph with the proposed ear,
a simple cycle through an ear edge and this last edge gives
an unrestricted physical crossing using the whole ear.
The complementary type costs at least one.

For each pair of feet, test all lengths in this range. Exclude
duplicates and pair edges, and forbid \(t\) if an old simple
path between the feet has length \(4-t\) or \(8-t\). A crossing
using the ear is an old path with a compulsory jump between
the feet and neither foot used elsewhere. Add \(t\) to its
nonjump length and check the minimum and matching conditions
above, including the simultaneous increase in two complementary
maxima. For a tripod the three ear lengths determine its three
positive integer arm lengths by half differences. Require
all three ears to pass. Every new cycle uses one of them
since it cannot revisit the center. Recheck the bounds in
the whole child because different crossings can use different
ears. No order, call or depth cutoff occurs.

## Replay

Run `python3 -B check_small_matching.py` with standard Python
and assertions enabled. This includes the whole search, checking
the jump calculation against physical insertion on every queried
pair, including the rejections. The [log](small_matching.txt)
shows 54 starts, 112 visited states and 1,708 pair queries.
The six distinct labeled outputs become ten on restoring
symmetries. Only at output do we permute sites to compare
classes. A [separate check](check_small_matching.py) builds all
edge subsets on four through seven vertices with the two side
edges absent and compares the complete labeled solution sets.
It checks connectivity by flooding and lengths by enumerating
vertex sequences. The extension proof and complete replay
supply the unrestricted order conclusion.
