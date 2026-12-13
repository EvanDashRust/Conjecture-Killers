# An unconditional edge transversal bound with an unbounded hub

A dyadic cycle is a simple cycle of length \(2^k,\ k\ge2\).
Lengths are edge counts in finite simple graphs.

**Theorem.** Fix \(\alpha>0\) and an integer \(\Delta\).
There are \(c>0,L<\infty\) with the following property.
Let \(G\) be a 3-connected graph on \(n\) vertices, all
of degree at most \(\Delta\) except possibly **one**
vertex of arbitrary degree. Suppose vertex-disjoint paths
and cycles each of length at least \(L\) cover at least
\(\alpha n\) sites. Then any set of edges meeting all
dyadic cycles has at least \(cn\) members.

In particular, a Hamiltonian 3-connected graph in this
degree class of sufficiently large order always has
a dyadic cycle. Even after deleting fewer than \(cn\)
edges one remains. There is **no local comparison or
minimum-counterexample hypothesis**. The proof is
asymptotic and does not bound \(L\) effectively. It
uses earlier written expander and limit arguments.

Here is a sequence version. Let \(G\) be 3-connected
of order \(n\to\infty\), with a set \(Y\) of \(o(n)\)
vertices such that

1. \(G-Y\) is 2-connected, and
2. the original degrees off \(Y\) are uniformly integrable,
   meaning that the limsup of their total above a threshold,
   divided by \(n\), tends to zero with the threshold.

If \(o(n)\) edges meet all dyadic cycles, any
vertex-disjoint family of paths and cycles with minimum
length tending to infinity covers only \(o(n)\) vertices.
For the finite statement, negate with \(c=1/i,L=i\) and
use the single possible exceptional vertex as \(Y\).
The same proof then applies. More generally deletion of
up to \(k-2\) exceptional vertices works in a \(k\)-connected
graph, for fixed \(k\ge3\).

## Uniform rooting

Let \(X\) be the edge transversal, \(H=G-X\) and
\(F=H-Y\). Suppose there is a contrary packing covering
at least \(\alpha n\) vertices. Orient all the packed
objects and retain the surviving directed edges in \(F\).
The ends, breaks at deleted edges and surviving neighbors
along these objects of deleted vertices number \(o(n)\).
Mark sites in \(F\) with neighbors in \(Y\) via \(H\).
Take the uniform-root limit on \(F\). The
[hub argument](apex_limit.md#marks-and-path-packing)
applies to \(H\) since it has no dyadic cycle. It needs
no connectivity. Thus the limit is locally finite and
unimodular of finite expected degree. It has minimum degree
three counting one extra edge at each mark and is dyadic-free
even when the marks are joined to a single fresh apex.
All fixed neighborhoods of the exceptional sites above and
the surviving ends of \(X\) disappear by uniform integrability.
Consequently the packing gives a stationary system of
disjoint double rays, called lines, with probability at
least \(\alpha\) of a line root.

Two finite tests replace the finite comparisons.

* No nonempty finite vertex set in the root component
  has at most one exterior neighbor. Otherwise transfer
  a finite connected example with its full residual
  incidences and away from ends of \(X\). This is impossible
  by 2-connectivity of the growing \(G-Y\).
* A nonempty finite set without marks cannot have at most
  two exterior neighbors. Such a set would violate
  3-connectivity in \(G\), by the same transfer, since
  the set also misses \(Y\) and has no edges to it.

In particular the root component is infinite. Any finite
group hanging off a single site is trivial. Every bivalent
vertex in a block with no other incident block therefore
carries an actual mark when bivalent in the component.

## Marked components

We spell out why the marked part of the
[block dichotomy](unique_block.md) applies despite the
absence of the comparison hypothesis there. Everywhere
in the argument the finite groups with a possible single
attachment consist just of their bases by the first test.
A marked group consequently gives a unit arm at the base.
Within a block, a nonlive corner has no exterior branch,
since its side off the center is finite. Thus all nonlive
bivalents in a block have direct marks. No two marks
have a common neighbor, by the square through the apex.

This last fact removes the other use of comparisons, on
parallel parts. At the first suppression of nonlive bivalents
with all live sites kept, each resulting strand has length
at most three. Longer strands would have three consecutive
internal marks. The strands longer than one form a matching,
since otherwise distinct marks share an endpoint as neighbor.
In particular there is no possible first parallel pair of
equal lengths, or of lengths agreeing modulo a power of two
at least four. Two bare edges would contradict simplicity.
These are precisely the parallel tests in the proofs below.

* If all blocks are finite, the core in
  [the incidence tree](apex_limit.md#stationarity-on-the-core-with-all-attachments)
  exists. Indeed every center has at least two live
  corners by the first test. If there are only bridges
  the tree has minimum degree two. These facts also
  rule out a one-ended incidence tree by looking at
  a finite backward side of a joint on a ray.
  [Variable turns](variable_core.md) are excluded by
  [the stationary argument](apex_recurrence.md).
  In its congruence case the power-of-two modulus \(q\)
  is at least four since some direct mark gives an arm
  on a turn or at a joint. Use the strand observation
  for every \(q\). On the cycle in that argument an
  edge off the chosen root has weight divisible by \(q/2\),
  impossible for \(q\ge8\). At \(q=4\) the matching
  leaves just a triangle of weights one, two, one, a
  square.

  In the [constant case](exact_line.md) a nonbridge cell
  would have just two live corners, by the three-corner
  test. Its innermost parallel part would have two
  simple strands of equal length, impossible as above.
  Thus only bridges remain. Use the stationary counting
  proof there with no cells and only unit arms. In detail
  the marked probability \(p\) in physical time is
  positive, and is at least \(1-q_0\) where \(q_0\)
  is the branch probability, since every degree-two
  site is marked. Thus \(2p>1-q_0\). This contradicts
  the [opposite inequality](exact_line.md#the-opposite-inequality)
  using the two forced directions at a branch.
* With multiple infinite blocks use the
  [stationary kernels](infinite_recurrence.md) and
  [infinite turn argument](infinite_turn.md).
  The same trivial groups give unit arms. There is
  variation by the three-live-corner test. Recurrence
  with a unit arm forces the congruences modulo four,
  so the same matching and square argument applies.
* With just one infinite block the attached parts are
  finite by the nearest-block transport, hence absent
  by the first finite test. Use the
  [two-ended](two_ended_marks.md) and
  [many-ended](many_ends.md) exclusions. In both, every
  physical bivalent of the block is itself marked. Once
  stationary recurrence has forced exactness or congruence
  modulo a multiple of four, use just modulus four.
  The reduction to bounded links now follows directly
  from the strand observation. No alternative with a
  hidden internal group or a parallel reduction occurs.
  The remaining finite-cap argument for two ends and
  the cycle with three escapes for more ends use no
  minimality.

Thus a marked component must be one-ended and 2-connected
with every bivalent marked. The [direct-mark
case](one_end_marks.md) gives change gcd one or two.
Use the [marked line argument](local_reservoir.md#the-line-event-cannot-have-marks)
with any direct mark, so its private arm has length one.
It excludes lines there. This case uses no comparison
to recover an arm.

## Unmarked components

Assume the event of no marks anywhere in the component
has positive probability. As in the
[conditional limit construction](unique_block.md#proof),
take in \(F\) the vertices \(U\) at distance greater
than a slowly growing threshold from the marks. The
order is asymptotically the event probability times \(n\)
and the inner boundary in \(G\) is sublinear, including
all possible ends of \(X\). The induced graph \(F[U]\)
has the conditional limit by uniform integrability.

Apply the [splitting proof](integrable_ends.md).
For precision the ambient 2-connected graph here is \(G\),
and the splitting acts on the dyadic-free graph \(F[U]\).
Include all endpoints of \(X\) there among the initially
damaged sites, still sublinear. This modification preserves
the proof. The only comparison to the ambient graph there
is that behind a nonprivate corner of a large block there
must be damage. Otherwise the corresponding direction
off the block has full incidences even in \(G\), against
2-connectivity. The hereditary linear bound and the
physical expander theorem concern only the edges in
\(F[U]\). Thus the sequence is edge-hyperfinite and
there are at most two ends in this law.

With no marks the second finite test rules out a finite
piece behind any two sites. As in the unmarked
[block proof](unique_block.md), more than one infinite
block would give three ends. With no infinite block
there would be a double chain having a nonbridge block
by minimum degree three. Its interior would violate the
second test. With one infinite block it is the entire
component.

For two ends, three longitudinal tracks are excluded by
[the three-track proof](three_tracks_unit.md) whose local
hypothesis is vacuous by the second finite test. With just
two tracks use the [physical return proof](../shore_push/VertexSeparatorLimit.md#closing-real-cycles).
Here are details on its inputs in this setting.

* The [stationary choice of pairs](two_tracks_unit.md#stationary-choice-of-pairs)
  and finite mean band order use local finiteness and
  unimodularity. No finite nonempty side behind two sites
  is possible, so there are no nonbare two-pole expansions.
* In the refinement to elementary cells a 3-connected
  marked cap gives through sums of difference gcd one
  or two. For disjoint marks use the
  [two-mark step](two_mark_step.md). For marks meeting
  at \(w\) delete \(w\), where one track is stationary.
  The remaining graph is 2-connected. Its internal
  bivalents have physical links to \(w\) and so no
  two are joined by paths of length two or six.
  Apply [the clean strand proof](clean_strands.md)
  with zero exceptions. It cannot be a path.
* Thus a nontrivial recurring cell gives increments of
  two by using a bounded number of copies. Elementary
  three-vertex moves alone force a physical square as
  in the cited proof. Parity-compatible end caps and
  positive frequency of the recurring cell close to
  a physical dyadic as there.

This excludes two ends. The one-ended component now
has minimum degree three and the required finite-component
edge deletions by the splitting argument. Pass to the
joint labelled limit with those deletions on \(U\) as
in [the packing proof](no_lines.md#passage-to-a-stationary-system-of-lines).
The [invariant line exclusion](diffuse_unbounded.md)
gives no line on this event either, a contradiction.

## Almost spanning paths remove every degree restriction

**Corollary.** There are absolute constants \(c>0\) and
\(L<\infty\) such that in every finite simple 3-connected
graph \(G\) on \(n\) vertices, if vertex-disjoint paths and
cycles of lengths at least \(L\) cover at least
\((1-c)n\) vertices then every edge transversal of the
dyadic cycles has at least \(cn\) edges. In particular
this holds in all sufficiently large 3-connected graphs
having a Hamilton path, of **arbitrary degrees**.

Suppose otherwise with \(c=1/i\) and \(L=i\). Remove the
edge transversal \(X\) as before. Take \(Y\) by the
[degree threshold](apex_limit.md#choosing-the-thresholds)
in \(H\), after passing to a degree-frequency subsequence.
Thus \(Y\) has sublinear order, and the degrees in \(H\)
off \(Y\) are uniformly integrable. This suffices for
all the uniform-root arguments above, since \(X\) has
sublinear size. We no longer assert 2-connectivity of
\(G-Y\). Instead **every** vertex in the uniform limit
belongs to a line. Indeed the exceptional fraction tends
to zero and a covariant null set of vertices is absent
throughout the component by mass transport.

This implies the first finite test. A double ray through a
vertex of a finite set must exit that set in both directions,
meeting distinct outside neighbors. The second test follows
as before by 3-connectivity of \(G\). Nothing else in the
proof used 2-connectivity after deleting \(Y\). In particular
on the event of no marks the damage count in the splitting
argument uses 2-connectivity of the original \(G\), the
negligible inner boundary and the endpoints of \(X\).
Thus the proof gives a contradiction.
