# Vertex-disjoint regions of prescribed rank

Call a finite nonempty simple graph a **witness** if it
has no simple cycle of length \(2^k\), \(k\ge2\), and
has minimum degree at least two with at most one bivalent.
Write \(N\) for its least possible order, allowing infinity.
A witness would disprove Erdős 64, by identifying the
bivalents of two disjoint copies if one is present.

**Theorem.** Fix a positive integer \(r\). There are
\(a>0\) and a finite integer \(b\) with the following
property. Let \(G\) be a finite simple 2-connected graph
of order \(n>b+1\), free of simple dyadic cycles, with
at most \(an\) vertices of degree two. Then at least
one of the following families has \(an\) pairwise
**vertex-disjoint** members of order at most \(b\).

1. 2-connected subgraphs of cycle rank exactly \(r\).
2. 2-connected subgraphs of rank below \(r\) and order
   at most \(2r-2\) failing the two-contact test in
   [the edge packing theorem](rank_packing.md), with
   exactly two contacts and ordinary interior degrees.
3. Connected subgraphs \(S\) giving a witness by the
   following operation. Select some vertices of \(S\)
   with neighbors in \(G\) outside \(S\). Add one edge
   from each selected vertex to a common vertex,
   either fresh or in \(S\), requiring the result to
   be simple. Allow no change, with empty selection.

In family 3 the **original sets** must be disjoint.
No disjointness of outside neighbors is required. A
witness obtained there has order at most \(b+1\).
Family 2 implies \(N\le2r-4\) by the computer-assisted
terminal comparison. The theorem with the stated direct
tests uses the [physical expander theorem](../shore_push/PeripheralExpanderAdjustment.md)
through the edge packing argument and uses no such
computational comparison to prove the alternatives.

In particular **any graph attaining finite \(N\)**,
if sufficiently large in terms of \(r\), must have
the first packing. Its 2-connectivity follows by the
cut argument in [the edge theorem](rank_packing.md).
This conclusion does not require cubicity, triangle
exclusion or a degree bound. The constants are not
uniform in the rank. Even a large number of independent
cycles need not exhibit a dyadic length.

## The reduction to an infinite core

Negate the theorem, taking \(b=i\) and \(a=i^{-3}\)
as \(i\to\infty\). In each of the three families take
a maximal packing at this size bound. In family 1
call the union of the packed vertex sets \(X_i\).
Each family has a hitting set of \(o(n)\) vertices
by taking the corresponding union.

By the edge theorem, for all sufficiently large indices
there are linearly many pairwise edge-disjoint
2-connected subgraphs of rank \(r\) and bounded order,
since we have excluded its alternative packing of the
second type. All these rank-\(r\) subgraphs must meet
\(X_i\). They give a positive linear lower bound on
the sum of degrees at \(X_i\), counting distinct edges
at the hits.

Apply [the uniform-root limit](apex_limit.md).
Delete the enlarged hub set \(Y_i\supseteq X_i\),
of order \(o(n)\), marking the remaining neighbors
of deleted vertices. The resulting local limit has
finite blocks of rank below \(r\), a positive root
probability of a mark, and no dyadic cycle even when
all marks are joined to a single new apex.

All the finite comparisons required in the core and
arm arguments are valid in this limit. Indeed, a
subgraph of bounded order giving a witness by these
comparisons would use only a finite connected physical
subgraph and a subset of the marks. The marks are joined
to a new apex or directly to one existing vertex.
When a comparison deletes a leaf before the test, use
the connected subgraph remaining after that deletion.
In particular this includes both comparisons at a
parallel part in [the constant case](exact_line.md).
With no mark edges needed, use the empty selection.

For each fixed order bound every occurrence in the
finite marked graphs would meet the hitting set of
family 3, since the chosen marked vertices have
outside neighbors in \(Y_i\). These occurrences need
only be considered in the graph after deleting \(Y_i\).
Any fixed-radius neighborhood there of the surviving
hitting set has \(o(n)\) vertices by uniform integrability.
The existence of such a finite subgraph within any
fixed radius of the root is a bounded local test,
so has probability zero in the limit. Increase the
radius and order bound through the integers. This
verifies all the comparisons almost surely, without
assuming \(N=\infty\) or applying minimality at
orders above \(N\).

Consequently the decorated incidence tree has a
nonempty core supporting the reversible laws in
[the core construction](apex_limit.md). There is
positive probability of a mark projected to the
current core vertex. In particular the invariant
event that the component contains marks has positive
probability. Restrict the tree law to that event,
which preserves unimodularity. For an invariant
event of positive tree probability the core has
positive root probability there by sending unit mass
to the nearest core vertex. Likewise existence of
a mark implies positive root probability of a mark
on that event, by sending to nearest marks and
breaking ties uniformly.

## The two possible kinds of turns

Further condition on whether there is a block where
some two live corners admit two different path
lengths, treating each positive-probability case
separately.

* With variation, [stationary recurrence](apex_recurrence.md)
  bounds every power-length arm off a turn by a quarter
  of the largest power of two dividing the common gcd.
  Any projected mark supplies such an arm on a turn
  or bridge. The [calibrated auxiliary vertex and cycle
  count](variable_core.md) exclude this case. The
  auxiliary vertex calibrates paths with different live
  ends and is never used in a physical cycle.
* Without variation, [the constant-turn argument](exact_line.md)
  applies. All core centers are binary. Its physical
  time change has finite mean and the entropy bound
  on oppositely shifted arm positions contradicts
  their density.

This proves the theorem.

The same core argument has a consequence **without**
the rank condition. In any unimodular, locally finite
connected marked graph of finite expected degree with
only finite blocks, minimum degree three counting one
extra edge at each mark, and dyadic exclusion after
joining the marks to one apex, the finite comparisons
above imply that marks are absent almost surely.
Indeed the proof from the incidence tree onward used
only that the blocks are finite. The rank restriction
in the finite theorem served to obtain that property.
This leaves the case of infinite 2-connected blocks
in the limit, as well as the finite problem.
