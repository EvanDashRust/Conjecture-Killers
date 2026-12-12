# A third edge of margin at two bivalent terminals

All graphs below are finite, nonempty, simple and undirected.
A dyadic cycle is a physical simple cycle of edge length \(2^k\)
for an integer \(k\ge2\). Let \(N\) be the least order of a
dyadic-free graph of minimum degree at least two with at most
one bivalent vertex. Use \(N=\infty\) if no such graph exists.
Finiteness of \(N\) is equivalent to failure of Erdős 64
by [the two-copy argument](detour_margin.md#minimization).

**Computer-assisted theorem.** Let \(X\) be connected and
dyadic-free, with distinct bivalent vertices \(s,t\) and
all other degrees at least three. Write \(d,b\) for the
shortest and longest simple \(s,t\) lengths in edges. Then
\[
             |V(X)|\le N \quad\Longrightarrow\quad b\ge2d+3 .
\]
This eliminates equality in the earlier margin problem under
these hypotheses. We do not assume that \(X\) is the result
of deleting a vertex or an edge from any graph. In particular
there is no prescribed exterior return.

## Reduction to the disjoint case or a fork

The [two-edge margin](detour_margin.md) already gives
\(b\ge2d+2\). Suppose equality is possible. Choose \(X\)
first by minimum order and then by minimum size among all
violations above, with no additional hypotheses. Any proper
connected subgraph with terminal degrees at least two and
all other degrees at least three satisfies the new bound,
allowing any choice of terminals. Indeed if it has smaller
order, it has order below \(N\), so its terminals must both
be bivalent. A spanning subgraph retains both original
bivalents if it satisfies these degree bounds. Hence the
choice of \(X\) applies to both cases.

Use the [smallest surplus-two reduction](surplus_two_core.md).
Its order hypothesis is automatic for finite \(N\). For
infinite \(N\), the same proof applies with every comparison
in the one-defect class forcing a dyadic regardless of order.
More explicitly, in place of any comparison that attaches
an extra triangle to a prospective graph with at most one
bivalent, force a dyadic directly in that graph. For finite
\(N\) the comparisons in the reduction omit another nonbare
piece with more than enough interior vertices. The exclusion
of a hanging component uses only that the component with
its attachment, pruning a hanging leaf, would have order
below \(N\). The block and crossing bounds use the proper
subgraph property just proved.

Thus \(X\) is 2-connected, \(d\ge7\), and deleting \(s,t\)
leaves a connected graph. In the [pruned core](core_detour.md#core-and-arms)
there are exactly two marks on either side by 2-connectivity
and the bivalent terminals. Each arm has a leaf edge at its
terminal. The alternatives are

1. a 2-connected core with disjoint mark pairs and an
   interior separating pair, or
2. an edge \(xy\) with terminal triangle \(x,y,t\), after
   reflection. The two other arms from \(s\) to \(x,y\)
   have common dyadic minimum \(m\ge8\) and maximum
   \(2m+1\) or \(2m+2\) each.

## The disjoint case

We record the argument with the ordinary bounds, for use
also apart from the above minimization. It rules out the
first alternative for **any** such equality block of order
at most \(N\). Use a maximal separator chain with the
[listed steps](core_budget.md#the-steps-and-the-numbers).
At each pair the prefixes use real arms with all their
possible lengths. Clean means avoiding the other site,
unrestricted means it may also be visited. The ordinary
[transport budget](gap_transport.md#verification) applies with
the actual maxima throughout. Its upper bound is
\(2(b-2d)=4\).

* [All rungs alone](ordinary_rungs.md) are impossible. An
  interval means either a disjoint step or an active overlap.
  There is at least one. The [terminal triangle reduction](ordinary_triangle.md)
  and [nonbare rung exclusion](nonbare_rung.md) imply that
  the approach to the first interval from each end consists of
  two raw arms or a bare triangle and one private gap.
  These arguments can use the [immediate predecessor](predecessor.md)
  for a private piece of surplus one after stripping its
  compulsory edges. That theorem was proved independently
  without the present ordinary exclusion.
* If the two first intervals are the same, the
  [shared-interval proof](shared_interval.md) gives a
  contradiction. It includes shared active steps and the
  possibility of a stationary rail before the interval.
* For distinct first intervals, any approach with a nonbare
  piece has [output at least three](nonbare_interval.md).
  With raw bare arms use [the ordinary chart](bare_ordinary_chart.md)
  for a disjoint step and [the exterior two-edge test](fork_active.md)
  for an active step. After a triangle with bare moves use
  [one](one_move_chart.md) or [two](two_moves_ordinary.md)
  moves for a disjoint step and the [weak active calculation](ordinary_triangle.md#a-weak-active-step-after-two-bare-moves)
  otherwise. Thus each end gives \(O\ge3\) or is one of
  the short prefixes A–E in the [short-prefix proof](ordinary_short_prefix.md).
  Two bounds of three already exceed the budget, even with
  an empty gap. A short prefix opposite another short prefix
  is impossible by conclusion 1 there. A short prefix opposite
  a different first interval with \(O\ge3\) is impossible
  by conclusion 2, whose incoming hypotheses are checked
  there for both types of approach.

This exhausts the disjoint case. The two estimates count
only distinct steps when using the budget. At a join at least
one of the two paths is clean, and in a crossing comparison
the two clean approaches are disjoint outside the crossing.
Thus all length comparisons use simple paths.

## The fork without an exterior return

Write \(A,B\) for the two arms ending at \(x,y\), also
using the letters for their sets of lengths. All sums from
opposite arms close with offsets one and two. Each arm
offers \(2m-1\) or \(2m-2\), by the
[shifted triangle test](ordinary_rungs.md#comparisons-with-two-nonbare-pieces).
Indeed the only eligible power after the shift is \(2m\).
The construction applies also at surplus three, since it
needs only the order saving, degree conditions and separation
of the ends. Both arms cannot offer \(2m-1\), by offset two.

Delete \(t\) and add \(sy\), keeping \(xy\).
The graph is simple by distance. Only \(x\) can be bivalent
and the order is below \(N\). A forced dyadic uses \(sy\)
and a path from \(s\) either through \(B\) or through
\(A\) then \(xy\). Again only \(2m\) is possible. Thus
\[
              2m-1\in B\quad\text{or}\quad 2m-2\in A .
\]
If \(A\) lacked \(2m-2\), both arms would offer
\(2m-1\), impossible. Hence both have \(2m-2\)
by reflection. This excludes \(2m,2m+1\) from both
by offsets two and one, so **both maxima are \(2m+2\)**.
Closing against those maxima now excludes \(2m-3,2m-4\)
from both arms. These last two exclusions require no
return via a deleted defect.

Choose the naming so that \(A\) lacks \(2m-1\).
The arm has a leaf at \(s\). It also has a leaf at \(x\).
Otherwise in this arm alone add a new two-edge path from
the neighbor of \(s\) to \(x\) after deleting \(s\).
The only bivalent is the new internal vertex. The neighbor
recovers its lost edge and \(x\) now has degree at least
three. The other arm is omitted so the order is below \(N\).
A forced cycle uses the two new edges. It has length in
\(A+1\), so it forces \(2m-1\in A\), impossible.

The block count in the smallest surplus-two reduction gives
a single nonbridge block in \(A\), since the surplus is three
and each nonbridge block costs at least two units in this
count. Thus stripping both leaf edges gives a 2-connected
block with bivalent terminals (by order below \(N\)), other
degrees at least three, distance \(m-2\) and maximum \(2m\).
It lacks deficits \(1,2,3,5,6\) from its maximum. Its order
plus eight is at most \(N\), since the opposite arm has
at least thirteen interior sites.

This is precisely the **single-block** input excluded in
[the second stage of the fork proof](fork_closure.md#return-to-the-fork).
To specify the dependencies, the [gap tests and graph
reduction](repeat_gap.md#applying-the-gap-test) need just
the dyadic \(m\), the displayed lengths and deficits, the
degrees, the order saving and absence of dyadic cycles in
the block. They first exclude \(m=8\) and then force
disjoint marks and an interior separating pair.
The [rung exclusion](repeat_rung.md) can use
[the predecessor theorem](predecessor.md) at every smaller
two-bivalent block of margin two. With half weights for
the five missing deficits, both distinct first steps give
\(O>4\) by [active](fork_active.md), [nonbare or mixed](gap_disjoint.md)
and [bare](fork_disjoint.md) transport as in the second
stage. This exceeds the budget eight. No existence of a
repeated arm or of the original graph with a defect was
used at that stage. This proves the theorem.

## What this implies for the original problem

In a graph attaining finite \(N\) with a sole bivalent vertex
\(z\), the longest cycle through \(z\) has length at least
\(2g+1\), where \(g\) is the shortest through \(z\).
Indeed its neighbors are cubic and deletion leaves a connected
graph, by minimality. Apply the theorem with \(d=g-2\)
and restore the two edges. If a cubic graph attains \(N\),
delete any edge. It cannot be a bridge by the same minimality.
With \(d=g-1\) we get a longest cycle of at least \(2g+2\)
through that edge for shortest through length \(g\).

Erdős 64 is therefore equivalent to \(b\ge2d+3\) in **all**
connected dyadic-free graphs with two bivalent terminals
and all other degrees at least three, with no order limit.
If 64 holds, \(N=\infty\) gives the bound. If it fails, attach
a triangle at the defect of a graph attaining \(N\), or at
any vertex when there is none. Its two new vertices are
bivalent and have \(d=1,b=2\). The first order violating
the three-edge bound is thus in \(\{N+1,N+2\}\) when
finite. The order restriction in the proved direction
leaves the existence of \(N\) open. A range spanning
a dyadic does not force its attainment.

## Replays

Use the [earlier margin dependencies](detour_margin.md),
the [five-deficit checks](fork_closure.md#evidence), and
the [immediate predecessor](predecessor.md) including its
tight chart. Additional replays here, with Python 3,
assertions enabled and g++ supporting C++17, are

~~~sh
set -eo pipefail
python3 -B check_one_move_chart.py --audit | diff -u one_move_chart.txt -
python3 -B check_two_moves_ordinary.py --audit | diff -u two_moves_ordinary.txt -
python3 -B check_shared_interval.py
~~~

The last three rows are in [the shared interval proof](shared_interval.md#two-short-sides).
The written reductions and older computations are essential.
There is no new Lean certification.
