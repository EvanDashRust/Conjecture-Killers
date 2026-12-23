# Actual length intervals on a long isometric cycle

Let G be a subgraph of a finite simple 3-connected H with at most
C m^(4/5) sites missing any H incidence, maximum degree in G at
most Δ and circumference in G at most Cm. Suppose G contains
a cycle of length m isometric in G, meaning that the distance
of any two of its sites in G is their shorter circular separation.
Here C and Δ are fixed. All cycles are simple.

**Theorem.** For some K depending just on C,Δ every integer
congruent to m modulo two in

    [m+K, Rm − K m^(6/7)]

occurs as a cycle length in G. One can require any one specified
edge of the given cycle to remain on all the new cycles.

As with [paths](geodesic_integers.md), R=17/16 is elementary.
For R=2 require dyadic exclusion in G and order at most the
one-defect minimum N, using the computer-assisted site estimate.
Thus in the latter situation every such even m must lie
in [D−O(1),D+O(m^(6/7))] for some power D, taking m large.
No corresponding conclusion follows at odd m without additional
parity control.

## Separating the arcs

Take two opposite arcs A,B with lengths as equal as possible
after leaving two gaps each of r=⌈m^(4/5)⌉ omitted sites. Center
one gap on the prescribed edge. Both arcs are geodesics for
large m. Any A–B path has length at least r. We claim that a
vertex separator of order O(m^(4/5)) suffices, counting terminals
as deletable.

Use the [distant-rails argument](distant_rails.md) with A,B as
rails. We detail the modifications because the cycle is not a
single geodesic.

* Use A∪B instead of P when cleaning. Connectivity, the boundary
  test off that set and Menger are all that is needed. Work in
  the original component containing the cycle. The surviving
  off-rail sites had three disjoint accesses to distinct rail
  sites. At most twice the number of marks disjoint passages
  were lost.
* For an ordered subfamily use the global circumference bound Cm
  in place of 2b. Extra ladder connections have span at most
  ⌈Cm/r⌉+4 by the same zigzag. Each isolated rung has its
  midpoint fan directly to A∪B. There is no need to omit any
  rung meeting a gap since the target of the fan is precisely
  the rail union. Ladders with two or more rungs in one exterior
  component give the same two alternatives as before.
* The cycle with separated replacements has length at most Cm,
  so the monotone subfamily has size O((1+m/r)^2). Squaring
  and restoring the losses gives O(m^(4/5)). Apply Menger.

Delete both gaps and the separator, restoring its sites in A,B
with just their own arc edges as in the [partition proof](geodesic_partition.md).
The components containing A,B are distinct. Both keep at most
O(m^(4/5)) marked sites, since only vertices adjacent to a
deletion or restoration and the restored sites themselves
need charging in addition to the original marks. Any simple
terminal path in either component closes with the original
complementary arc, giving a cycle in G. Thus each terminal
maximum is at most Cm. Each component has geodesic length
m/2−O(m^(4/5)), as required for the path theorem.

Choose lengths from its exact grid on **each** side, keeping
its terminals. The paths are disjoint and close along the original
gaps to one cycle. Their increments add as even intervals.
The total length lost to the gaps in the upper estimate is
O(m^(4/5)), absorbed in the stated error. All bounded remaining
orders can be covered by increasing K.
