# Excluding variable turns on the marked core

Use the [core and finite groups](apex_limit.md), including
the additional finite comparisons as in
[constant turns](exact_line.md). Call a corner of a core
block **live** if it belongs to the core. Every such block
has at least two live corners. A turn goes through a block
between distinct live corners.

Here we exclude positive variation on a component with
projected marks. Use the [recurrence argument](apex_recurrence.md).
Write \(g>0\) for the common divisor obtained there and
\(q\) for its largest power-of-two factor. We use the
following properties.

1. All paths of any given turn are congruent modulo \(g\).
   Some turn has nonconstant path lengths.
2. On any one actual path realizing a turn, at positions
   \(x_i\) from its start, consider arms of power-of-two
   lengths \(c_i\) to the apex, including one and two.
   An arm meets the chosen path only at its base and stays
   in that block and its private groups before reaching
   the apex. Arms need not be compatible with **each
   other** for the recurrence test. Then
   \[
                c_i\le q/4,\qquad
          \min\big(|\{x_i+c_i\bmod g\}|,
                    |\{x_i-c_i\bmod g\}|\big)\le g/2 .      \tag{1}
   \]
   Indeed a single cost with \(2c_i\) divisible by \(q\)
   has \(2c_i\) congruent to arbitrarily large powers
   of two modulo \(g\), by periodicity modulo the odd
   part. Two sets larger than half would realize every
   residue as a difference, in particular a recurrent
   power-of-two residue.

A mark projected onto a physical core joint likewise
supplies a cost at that joint. A mark projected to a
center supplies an arm at a nonlive corner, which can
be put on a turn by 2-connectivity. Thus \(q\ge4\).
We show that these properties are incompatible.

## Reducing one block

Choose a core block \(B\) with a nonconstant turn.
Keep all live corners. Record the following elementary
reductions, retaining the physical expansion of each edge.

* Suppress a nonlive vertex of current degree two by
  concatenating its edges in series.
* Merge parallel edges of the same physical length,
  retaining both possibilities in the expansion.
* Stop upon encountering parallel edges of different
  lengths.

All edges start at length one. All expansions have a fixed
through length and are built out of series and parallel
operations with disjoint interiors. Their internal vertices
are nonlive, with no other incidences in the original block.
The reduced graph stays 2-connected on its remaining
vertices, by projecting connections after one deletion.
A loop cannot arise since that would require a degree-two
vertex with just one neighbor while at least three vertices
remain. On two vertices both are live. The process cannot
end at a single link, since then all turns would be constant.

Every reduced edge occurs on a simple path between any
fixed pair of live vertices, by disjoint approaches to
the ends of the edge, including trivial approaches. Parallel
edges can be interchanged. All such lifted paths are simple.
Hence parallel edges agree modulo \(g\), and upon stopping
for unequal lengths one of the expansions has length
at least \(g+1\).

Otherwise the remaining graph \(H\) is simple and
2-connected, with all nonlive vertices of degree at least
three. We explain the device for handling **arbitrarily
many live vertices**. Fix one live \(a\). Add a formal
vertex \(p\) adjacent to precisely the live vertices.
Take \(ap\) as virtual root. Give each other edge \(yp\)
a formal weight cancelling modulo \(g\) the common length
of the \(a,y\) paths in \(H\). Thus all \(a,p\) paths
avoiding \(ap\) have the same residue. This device tests
congruences only. These formal edges never supply physical
arms or lengths in (1).

The augmented graph is simple and 2-connected. Use the
[innermost piece argument](rigid_routes.md#suppression)
at \(ap\). Explicitly, if the graph is 3-connected use
it with roots \(u=a,v=p\). Otherwise, among components
missing both roots after a two-vertex separation, choose
one of minimum order. Such a component exists since the
roots are adjacent. Restore the two separating vertices
\(u,v\) and put in \(uv\) as virtual root edge, naming
\(p\) second if present. The result \(J\) is simple
and 3-connected. Indeed the interior sites have degree
at least three, so its order is at least four. It is
2-connected by projecting connections through the restored
edge. Any separating pair would leave a smaller component
avoiding the poles, since the old interior was connected.
All paths from \(u\) to \(v\) avoiding \(uv\) have one
residue modulo \(g\). They can all be used in the same
external context on an \(a,p\) path avoiding \(ap\).
Take such a path visiting the interior by 2-connectivity,
then replace its passage through the interior. Removing
the final edge to \(p\) produces a real turn on expansion,
even when this last edge varies.

As in [the cycle argument](rigid_routes.md#a-cycle-in-the-completion)
choose a cycle \(C\) of \(J-v\) through \(u\), maximizing
the component of \(v\) outside it. Every vertex of \(C\)
has a neighbor in that component by the gap argument
there, which does not use weights. In particular both
arcs from \(u\) to any other vertex can use the same
continuation to \(v\) avoiding the rest of \(C\).
Thus each edge of \(C\) **not incident to \(u\)** has
length divisible by \(g/2\), by subtracting the two
arc congruences at its ends. All edges on \(C\) are real
expanded links since \(p\) is absent there. Any arc
starting at \(u\) and stopping before returning can be
used as part of an actual turn, by the same continuations.

## Small costs

If \(q=4\), every nonlive bivalent of \(B\) lies
on a turn, hence has cost one by (1), so has a direct
edge to the apex. No two can have a common neighbor
by square exclusion. In reducing \(B\) we can suppress
these bivalents first. The resulting strands have length
at most three, and those of length above one form a
matching, as in [the rigidity proof](rigid_routes.md).
No parallel pair is possible by congruence and simplicity.
On the cycle \(C\), every edge off \(u\) now has even
length, hence length two. Since they form a matching we
get just a triangle of lengths one, two, one, a physical
square.

## Charging the expanded links when \(q\ge8\)

Here is a short version of the [arm count](armed_slots.md).
It needs no assumption on the number of incidences of a
private group at the apex, beyond the finite comparisons.

On a physical cycle of length \(b\ge q\), let \(m\) sites
have arms to the apex costing powers \(c_i\le q/4\),
disjoint except at the apex and otherwise off the cycle.
The excess \(2m-b\) is nonpositive, strictly negative
if \(b\equiv2\bmod4\). Indeed number the cycle positions
modulo \(b\). The positions \(i+c_i\) and \(i-c_i+q\)
over armed sites are all distinct. A collision of like
signs closes along an arc of length the difference of
the costs to twice the larger cost, a dyadic. A collision
of unlike signs closes to \(q\) along the arc of length
\(q-c_i-c_j\), strictly between zero and \(b\). For strictness
note that each site supplies two positions of the same
parity, whereas each parity has odd size.

Each exact expanded link of length \(l\) has a route
with \(m\) such arms at distinct internal positions,
mutually private and missing the rest of the route.
The arms use only the expansion and groups of its
internal vertices, and
\[
                  2m-l\ge
  \begin{cases}
     -1 & l=1,\\
      0 & l=2,\\
      1 & l\ge3.
  \end{cases}                                               \tag{2}
\]
For completeness, decompose the expansion in series
and parallel, combining adjacent operations of the same
kind. All parallel alternatives have equal length,
at least three by simplicity and square exclusion.
Each alternative contains at least two internal
bivalents of the block. This follows for a path from
its length, and otherwise by descent to a parallel
operation within it. The bivalents are nonlive.
Thus a parallel part has at least four marks in
the finite groups of its internal vertices. Exactly
as in [the two finite comparisons](exact_line.md#parallel-parts-and-the-unused-branch),
its terminals must both have degree two within it,
and an unused alternative gives an arm from either
one terminal avoiding the other. In particular every
parallel part is binary. The arms inside the used
alternative are independent of that extra arm. Each
selected arm, even one at a junction, is off a real
turn since the chosen route through the entire link
extends to a turn. Hence (1) supplies the required
cost bound.

For (2), use either alternative at a parallel operation.
In a series of \(k\) parallel parts and \(a\) single
edges, all junctions between single edges are bivalent
and can be armed. If \(k=0\) this proves the bound
directly. If \(a=0\), add the child bounds. Otherwise
choose one of the single edges and at each parallel
part use its unused alternative to arm the terminal
towards the chosen edge. These are distinct internal
junctions. The resulting excess is at least
\[
                 k-a+2k+2\max(0,a-k-1)\ge2k-1 .
\]
This proves (2) by induction. In particular an even
length of at least four has excess at least two.

Unequal parallel links would give a physical cycle
of length greater than \(q\). The sum of their excesses
is positive unless one is bare. In that case the sum
is nonnegative but the cycle length is two modulo four.
Both contradict the cycle bound.

Finally expand \(C\) using (2) in each link, adding
the excesses without arming any joints. All arms used
in different links have disjoint interiors and avoid
the rest of the cycle. Two or more links off \(u\)
give length greater than \(q\) and excess at least
\(2+2-1-1>0\). Otherwise \(C\) is a triangle, with
opposite length \(w\) divisible by \(q/2\), and the
incident lengths \(a,b\) satisfy
\(a\equiv b+w\bmod q\). If \(w=q/2\), one incident
length exceeds \(q/2\), giving total length above
\(q\) and positive excess. If \(w\ge q\), the excess
is positive unless \(a=b=1\), in which case \(q\mid w\)
and again the cycle length is two modulo four with
nonnegative excess. This proves the contradiction
and excludes variable turns.
