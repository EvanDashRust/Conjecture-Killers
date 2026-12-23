# Exact changes on one of two arbitrary paths

Fix Δ and an integer k≥1. Take finite simple graphs F inside
3-connected hosts H, with F dyadic-free and of maximum degree
at most Δ. Specify one or two vertex-disjoint simple paths in F
as rails with total length a→∞. Suppose z=o(a) vertices of F
are missing any H incidence.

**Theorem.** Eventually there are two different sites x,y on
one rail and k+1 simple x–y paths, internally off **all** rails,
with lengths in an arithmetic progression of step two. Replace
the same interval on just one rail and keep the other rail, if
present, unchanged. The k+1 totals have step two. They need not
include the original length. With one rail the progression can
be made to have the original parity.

No distance hypothesis, upper bound on the longest paths or
comparison with a least obstruction is needed. Equivalently
some ε>0 and threshold suffice for z≤εa, by taking a contrary
sequence with ratios tending to zero. The proof is ineffective.

## Uniform roots after cleaning

Ignore components missing all rails. Use the
[three-fan cleaning](distant_rails.md#cleaning-off-the-geodesic)
to their union. It does not use geodesicity. Every nonempty set
off the rails separated by at most two sites contains a mark,
since some rail site survives and H is 3-connected. Every
surviving site off the rails had a three-fan to them before
cleaning. The cleaned graph J keeps all rail sites and has ≤2z
sites missing an incidence of H. Again discard components
missing all rails. Put n=|V(J)|, so z=o(n).

Take a subsequential local limit at uniform vertices of J,
decorating the rails as oriented paths. We recall the inputs
of the [large skeleton argument](terminal_progressions.md#short-paths-of-prescribed-parity-in-a-large-skeleton)
since J itself need not be 2-connected.

* The limit is unimodular, dyadic-free, of minimum degree ≥3.
  Fixed balls miss marks with probability tending to one by
  bounded degree. Nonempty finite sets behind at most two
  neighbors are impossible by transfer to H, including whole
  finite components.
* Apply [the splitting proof](integrable_ends.md#splitting-and-counting-contacts-in-blocks)
  with all marks of J included in the initial damage. The only
  ambient connectivity check is that each nonprivate direction
  from a block corner contains damage beyond that corner.
  Otherwise that entire nonempty direction has full H incidences
  and is trapped behind the corner with other block sites
  surviving. The [expander theorem](../shore_push/PeripheralExpanderAdjustment.md)
  applies inside the large blocks of J. This gives hyperfiniteness
  and at most two ends. Take limits with cut indicators for a
  sequence of costs tending to zero to get jointly unimodular
  deletions with finite components and expected incident counts
  tending to zero, as in [the line argument](no_lines.md#passage-to-a-stationary-system-of-lines).
* The [two-ended exclusion](../shore_push/VertexSeparatorLimit.md)
  applies to this unimodular limit with no finite traps. Thus
  it has one end and is 3-connected.

Now **a=o(n)**. Otherwise on a subsequence the rail decoration
has positive root probability. The bounded number of tips is
invisible and there are no finite decorated cycles. We have a
jointly unimodular family of oriented double rays, contradicting
[the invariant line exclusion](diffuse_unbounded.md) with the
deletions just constructed.

## The physical adjustment

The limit has three disjoint rays by taking three disjoint paths
from three distinct sites out to successive sphere boundaries
and passing to a diagonal limit. Use
[universal boundary intervals](universal_turns.md) with 2k+1
steps. In some fixed ball with positive probability there is
a finite induced 2-connected W of order at least three with
colors in ℤ/2 on its boundary. Between **every** two different
boundary sites it has k+1 lengths in steps of two of parity
their color sum. Use the bipartition in the bipartite case
and all zeros with the even terms in the step-one case.

This is a finite test looking one radius farther. By transfer
choose such a W in J disjoint from the rails and marks, possible
since a+z=o(n). Its boundary is the true boundary in F since
all sites of W retained their full stars.

There are three vertex-disjoint links from W to the rails in
**F**. After any two deletions some site of W survives with
one arm of its original three-fan. Use vertex Menger and trim
at last W and first rail visits. The links have distinct boundary
ends and distinct rail ends. Two go to the same rail. Adding
these links to each selected W passage gives the claimed paths
with a fixed extra cost.

With just one rail, color each link by its length plus the index
of its rail site plus its W color, modulo two. Choose two of
equal color to preserve parity. For two rails three links alone
do not justify this last refinement. For three rails they need
not even give two contacts on one rail. Neither the position of
the run nor the price of the links is bounded here.

It suffices throughout to have uniform integrability of degrees
at uniform vertices of the **cleaned** graphs J. All fixed
neighborhoods of o(n) exceptional sites are then negligible
by iterating the degree tail estimate, and the cited splitting
and line results allow this formulation.

For o(a) rails the proof of a=o(n) still works, since the
number of tips is negligible. The same substitution follows
if a positive fraction of J lies in components off the rails
**before cleaning** with contacts on at most two rails apiece.
Indeed W can be found about the uniform root with probability
arbitrarily close to one at a sufficiently large fixed radius,
by the almost sure statement in the limit. Choose such a root
in those components with W missing the rails and marks. All
three truncated links stay in its component up to the rail
ends, proving the assertion.
