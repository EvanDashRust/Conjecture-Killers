# Terminal runs at arbitrary degree, with fixed incidences

Use finite simple undirected graphs and physical edge counts of
simple paths and cycles. A dyadic is a power of two at least four.
Write \(N\) for the [one-defect minimum](terminal_comparison.md),
allowing infinity.

**Theorem.** For each \(m\ge1\), every sufficiently large connected
dyadic-free graph \(X\) of order below \(N\), with two distinct
terminals of degree at least two and all other degrees at least
three, has **both** of the following runs of terminal path lengths:
\[
                  a,a+2,\ldots,a+2m,\qquad
                  b,b+2,\ldots,b+2m,
             \qquad a\text{ even},\quad b\text{ odd}.
\]
Within each run the paths can use one fixed first edge and one
fixed last edge. These choices can differ between runs, and are
not prescribed in advance. No maximum degree bound is required.

The starts and the size threshold are uncontrolled. When
\(N<\infty\), the order formulation alone could be vacuous.
Here is a version independent of \(N\). Say that \(X\)
passes the **two-site test** if there is no nonempty simple
dyadic-free graph \(J\) of order at most \(|X|\) with minimum
degree at least two and at most one bivalent, such that deleting
at most two vertices of \(J\) gives a subgraph of \(X\).
The same theorem holds replacing the order restriction by this
test. The remaining subgraph need not be induced or connected.

At sufficiently large one-defect minimum order, close the even
run after deleting a genuine defect. This gives consecutive even
cycle lengths through it, with the next edge on either side
also the same throughout. The order comparison is on \(N-1\)
vertices. With no defect we have the [cubic minimum](serial_reassembly.md)
and runs of consecutive even cycle lengths through each edge
by [the bounded-degree proof](terminal_progressions.md). These
statements do not place a dyadic in a run.

## Scope of comparisons

Work under the two-site test. In particular there is no one-defect
subgraph. The [block and link arguments](terminal_progressions.md#assembling-the-finite-graph)
apply. Addition of a single edge or identification at two ports
requires deleting at most one site of the comparison to recover a
subgraph. In the [aligned tree argument](power_extras.md#excluding-unbounded-aligned-trees-with-bounded-insertions)
the fresh bivalent is added only at a proper subgraph omitting
at least two vertices. The comparisons are therefore valid also
when \(X\) itself is the whole two-terminal piece. In particular
every nonbare link has a [unit change](unit_passage.md).

All bounded tests on the physical graph or on a connected portion
of it using [a single common vertex](hyperfinite.md) are allowed.
In residual limits the ordinary physical sites in any given
finite pattern transfer to the finite graph. A lost incidence may
be represented by joining to a common apex \(z\). Even after this,
a further comparison by adding an edge, merging sites at one
vertex, or adding a vertex with chosen neighbors is allowed. Delete
\(z\) if still present, and that one additional changed vertex.
This covers in particular

* the private groups and [unused alternatives](armed_slots.md#boundary-degrees-and-spare-arms),
* the two boundary comparisons [after adjoining the apex](compact_spine.md#two-starts-of-opposite-parity),
* the stack merger in [size from path length](large_congruent.md#degrees-and-the-short-diameter-test).

These tests involve boundedly many sites for each fixed pattern.
They have order below the growing host order eventually. This
also covers a test in a second limit of finite portions of a
first limit, transferring its finite pattern back in succession.
The tests on bare regions do not use the virtual parent edges
or any exceptional link interiors as physical edges. For bounded
substitutions the expanded physical graphs, with such exceptions
omitted, are subgraphs of \(X\).

## The two parities

First drop the assertion on first and last edges. Suppose a
sequence of growing failures exists. Arbitrarily many nonbridge
blocks on the terminal chain give arbitrarily many independent
unit changes, so we may take a growing nonbridge block. Runs of
both parities in any link lift to both in the whole, by fixed
choices outside, possibly interchanging parities. With bounded
rigid skeleton orders the [bounded menus and aligned trees](terminal_progressions.md#assembling-the-finite-graph)
already contradict failure.

By [descent in the number of changes](marked_skeleton_limit.md#why-a-lowest-dense-node-has-bounded-substitutions)
it suffices to consider growing rigid skeletons with at most two
nonbare children or with uniformly bounded child orders. Indeed
a growing child with at least two other nonbare siblings would
give a growing failure with bounded independent step count. In
a growing sequence minimizing this latter bound another such
descent is impossible. Apply the [rigid result](spare_rigid.md).
In the first case use the at most two nonbare children as
exceptions. In the second use ordinary substitutions. Both parities
are attainable by the unit change at a nonbare child, or, when
all children are bare, by the two port comparisons on the opened
rigid graph. This contradiction proves the two runs.

The crucial part of the rigid result is the exclusion of all
remaining change gcds in the marked one-ended limit. With bounded
private groups a modulus greater than two would require
[arbitrarily large congruent pieces](large_congruent.md).
The [zigzag argument](zigzag_choices.md#an-unbounded-number-of-changes-on-a-full-terminal-path)
gives unboundedly many independent bounded changes on a single
path. [Charging omitted branches by scale](ratio_route.md)
gives positive density on a choice of such paths. The
[arithmetic test](discrete_scales.md#integer-selection-lemma)
then gives an actual dyadic via private arms. The other cases
use the [sparse](hub_progressions.md), [bounded substitution](dense_hub_progressions.md)
and [one-escape](compact_spine.md) arguments.

## Keeping the end edges fixed

We record the following detail of the rigid result for the
case of bounded substitutions. For a run of each parity the
end edges can be fixed within that run.

* With many ordinary nonbare links on an open route, freeze
  the first and last and use the other unit changes. Take
  the route two changes longer if necessary.
* Otherwise the number of marks on cycles is bounded. With
  no marks use a short cycle of the desired parity after
  opening. With marks retain one specified marked link on
  the short cycle whenever the construction uses it to
  adjust parity. All reroutings through a finite region with
  three links use a fixed pair of links for a run. Only the
  passage within that region varies, away from the parent
  ends. If the retained marked link touches a parent end,
  choose its passage once per parity.
* The [nested strips](dense_hub_progressions.md#nested-sets)
  vary only inside the strips, away from the short cycle.
  Likewise in the [single escape construction](compact_spine.md#routing-to-the-short-cycle)
  the approaches and the external links can be fixed. In
  the case of two initial choices at a common hub, take
  sufficiently many terms on **each** initial choice and
  use just one for each parity. In the gcd-one case the
  incidence is already fixed. The varying sections are
  beyond the initial incidence. Thus even if the hub is
  a parent end the first or last edge can be fixed.

For the whole graph, if the number of blocks grows, freeze
the two end blocks. Otherwise choose a growing nonbridge
block as before. Its ports have degree exactly two in it.
Root its decomposition at an extra port edge. The opened
root is not series, by 2-connectivity of the block. A
growing immediate child suffices by the result without
fixed end edges, applied to a growing nonbridge block
of its chain or to the many independent blocks there.
Indeed if the child meets a parent port it has just
**one** incidence there, since another root link uses
the other. Fix the skeleton path through the child and
everything outside. If the children have bounded orders,
the root must be growing and rigid, since a parallel
root has at most two children by the port degrees.
Apply the preceding rigid observation. This proves the
fixed-incidence assertion.
