# A turn through an infinite block

Here is the infinite version of the deterministic part of
[variable turns](variable_core.md). All paths and cycles
used as length witnesses are finite and simple.

Let \(B\) be a locally finite infinite 2-connected block
with infinitely many live vertices. Suppose that

* **No infinite connected set avoiding all live vertices
  has finite vertex boundary** in \(B\).
* At its nonlive vertices there are finite private groups
  with marks and a common apex as in
  [the finite-group argument](apex_limit.md#power-costs-at-the-actual-physical-joints).
  In particular a nonlive bivalent has a power-length arm,
  and the finite comparisons on parallel parts in
  [the constant case](exact_line.md) hold.
  The graph including these groups and the apex is simple
  and dyadic-free.

A turn is any path between distinct live vertices. Let
\(q\ge4\) be a power of two. The following conditions
cannot hold simultaneously.

1. All turns between the same two vertices agree in
   length modulo \(q\).
2. Every power-length arm to the apex off a turn, using
   just the block and the finite groups, has cost at
   most \(q/4\). The arm must meet the turn only at its
   base. Costs one and two are allowed.

The argument does not require finite expected block size.

## The boundary hypothesis under mass transport

In a unimodular random graph with finite expected degree,
consider
an invariant choice of live sites within each block.
Almost surely every block with at least one live site
has the first property. To verify it, each physical
vertex sends unit mass for each incident such block,
divided uniformly over the nearest live vertices within
that block. Thus the expected total sent is finite.

An infinite set as above would send infinitely much
mass to a finite set. Indeed every shortest path to
a live vertex must pass through the boundary, and
its endpoint is nearest also from that boundary site.
Local finiteness gives only finitely many possibilities.
Infinite reception has zero root probability, hence
almost surely occurs nowhere. For the last inference,
if there is a recipient of infinite mass anywhere in
the root component, send one unit from each vertex to
the nearest such recipients, split equally, and use
mass transport again.

## The reduction stabilizes locally

Apply the series and parallel reductions of
[the finite case](variable_core.md#reducing-one-block)
only inside \(B\), keeping all live sites. Stop if
unequal parallel lengths are encountered. Use a fair
order, for instance repeatedly examining the first
\(k\) original vertices and their current incident
edges with \(k\to\infty\), performing applicable
reductions one at a time. We need no invariant choice
of their order.

Every finite set of vertices and edges in an infinite
2-connected graph lies in a finite 2-connected subgraph.
Start with a cycle. For a new vertex add a two-fan
from it to the current subgraph, stopping at first
contacts. This is an ear. The fan follows by adding
a target joined to that subgraph, taking a path to
the target and for each interior vertex taking a path
avoiding it. Apply finite Menger in this finite union.
Add any missing edges at the end. Thus in particular
each original edge \(e\) lies on a fixed finite path
between two chosen live sites.

Follow the expanded link containing \(e\). Every time
it changes its physical edge set strictly increases.
The fixed path has to cross this link from pole to
pole, as both path ends are live and link interiors
have no other exits. Therefore the common through
length of the link is bounded by the fixed path length.
Every vertex of the expansion is on a through path,
so the entire expansion stays in a fixed finite ball.
Hence this link stabilizes.

In the absence of an unequal parallel pair we obtain
a simple locally finite graph \(H\) of surviving vertices
and stabilized links. All incident edges at a surviving
vertex stabilize, since they account for disjoint sets
of its finitely many original incidences. Fairness now
gives simplicity and degree at least three at all
nonlive survivors. Every pair of surviving vertices
can still be joined after deleting any other survivor
by projecting a finite original path avoiding it.
Thus \(H\) is 2-connected. The boundary property
holds in \(H\) as well. Lift a connected set by
including all link interiors between its vertices.
No new live sites occur. Finitely many edges leave
a set with finite vertex boundary by local finiteness,
so lifting leaves boundary finite.

## The finite cycle used for charging

If unequal parallel links occur at a finite step,
the cycle argument in [variable turns](variable_core.md)
applies directly, with modulus \(q\). Every link extends
to a turn by the finite-subgraph argument. This excludes
that outcome.

Otherwise augment \(H\) by the formal vertex \(p\)
as in the same proof, fixing a live \(a\) and setting
the other weights at \(p\) modulo \(q\). A separating
pair cannot use \(p\) since \(H\) is 2-connected.
Every component left by a separating pair away from
\(p\) that does not contain \(p\) is finite, by the
boundary property. It also misses \(a\), since
\(a\) is adjacent to \(p\) unless removed. Hence if
there is a separating pair we can take a smallest
such component and use exactly the finite 3-connected
piece proof. Its extensions to the original turns
use only finite paths.

If the augmented graph is 3-connected, use \(u=a,v=p\).
For any finite cycle of \(H\) through \(a\) the component
of \(p\) in its complement in the augmented graph has
**finite complement**. Indeed \(H\) minus the cycle
has finitely many components, and all those without
live sites are finite. Thus one may choose the cycle
minimizing the size of the complement of that component.
The [gap argument](rigid_routes.md#a-cycle-in-the-completion)
still works. Any strict enlargement of the component
would decrease this finite number, and any bypass used
there is a finite path. Each vertex of the cycle therefore
has an approach from \(p\) seeing no other cycle vertex.

In both cases the proof of [variable turns](variable_core.md)
now applies to a finite cycle. For \(q=4\) the strand
matching holds without any suppression at infinity.
Each initial nonlive bivalent has a direct mark, so
its chain has at most two internal sites, and the
first parallel pair is already impossible. For
\(q\ge8\) all arms use finite expansions, and each
arm is tested separately off an actual finite turn.
The cycle count gives the same contradiction.
