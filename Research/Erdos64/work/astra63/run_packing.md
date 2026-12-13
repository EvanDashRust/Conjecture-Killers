# Bounded supports carrying many runs through one edge

All graphs are simple and all paths and cycles are physical
and simple. A dyadic is a power of two at least four.
Call \(m+1\) consecutive **even** lengths a run.
For \(m,r\ge1,\ L\ge 2\), seek \(r\) runs of cycle lengths,
all cycles using one common edge, with successive minima
strictly greater than \(L\) times the preceding maxima.
Require the first minimum to be greater than \(L\).

## Unmarked infinite blocks

Consider an infinite locally finite 2-connected graph \(B\)
of minimum degree at least three, dyadic-free, in which
every finite subgraph passes the
[two-site test](terminal_runs.md). The following two cases
give the desired runs.

1. There are finite connected sets of unbounded order
   with exactly two outside neighbors. Adjoin the two
   neighbors \(s,t\) to each set, with all incident edges
   to the set, omitting \(st\). The resulting network has
   a 2-connected completion by \(st\), by compressing
   exterior excursions. Its blocks form the chain between
   the poles. Prune the poles that are leaves, retaining
   their incident bridges for the final transit. There
   are no consecutive bridges since all internal degrees
   are at least three. The remaining graph with its two
   distinct end ports satisfies the terminal theorem.
   Choose one such network giving both parity runs, with
   the first edge fixed within each. There are arbitrarily
   long exterior paths from \(s\) to \(t\). Indeed a fixed
   interior edge and any sufficiently distant edge lie on
   a common cycle by 2-connectivity. The cycle must enter
   and leave the interior at different poles and does so
   just once. Use exterior paths of one unbounded parity
   against the matching run, restoring all end bridges.
   Arbitrarily separated runs with one common edge follow.
2. There is one end, at least three disjoint rays, and
   the graph is sampled from a unimodular law. Almost
   surely use [the universal region](universal_turns.md)
   for a fixed edge, taking at least \(2m+2\) terms for
   a nonbipartite graph. Take cycles through this edge
   and arbitrarily distant edges. The section exterior to
   the region containing the distant edge joins distinct
   boundary sites. Substitute the indicated interior menu
   through the fixed edge and take even totals. In the
   bipartite case the closure is automatically even.

At one end with no three disjoint rays, the first case
applies by the [two-contact exhaustion](canopy.md#exhaustion-by-finite-regions).
No uniformity of the region orders is needed in a single
infinite graph.

## The marked case without a skeleton hypothesis

Use the law from [the infinite-block reduction](unique_block.md).
On the event of marks there is a unique one-ended infinite
block \(B\) with finite private groups in the residual
component \(F\). The residual edges are physical. Count a
lost incidence as one mark at its site and let \(z\) be
the common apex for comparison only. Suppose every finite
one-defect graph that becomes a subgraph of \(F\) after
at most three vertex deletions contains a dyadic.
The relevant events are countable. As usual, condition on
the root belonging to \(B\) for unimodular arguments there.

**Claim.** There is a finite connected patch in \(B\) with
a tip having an escape to infinity, carrying an apex-to-tip
menu of \(m+1\) terms of step two of some parity using just
**one fixed mark**. The menu uses only this patch and its
private groups, apart from \(z\). Almost surely there are
arbitrarily many far separated such configurations.

For change gcd one or two use the
[single-escape argument](patch_forest.md#sampling-in-the-one-ended-marked-case).
For bounded group orders these are the only possibilities.
Here is the extra check needed to use
[the congruence exclusion](ratio_route.md) without assuming
the finite hosts are 3-connected. Its use of the host
condition in [the diameter proof](large_congruent.md#degrees-and-the-short-diameter-test)
can be replaced as follows. Suppose changes all preserve a
modulus \(d>2\), taking four in the exact case. On the
unmarked event of the strip there cannot be a finite trap
behind at most two sites. Such a trap transfers to \(B\)
with all interior incidences present. Indeed a nontrivial
private group would have a flag, detectable within bounded
distance. A single contact is impossible by 2-connectivity.
With two contacts a connected trapped part and its incidences
form a finite two-pole network in \(B\), of full interior
degrees at least three. It has a nonbridge block and all
blocks are on the chain. By [the small step theorem](fixed_two_spare_step.md)
two through paths differ by one or two, contradicting
the modulus by substitution on a double ray. This proves the
required no-trap property. The rest of the diameter proof
and the finite-piece analysis use no host 3-connectivity.

It remains to consider arbitrarily large groups in an
individual graph. Take the finite group at \(x\) and add
\(z\) adjacent just to its marks off \(x\). There are one
or two by [the contact test](apex_limit.md#finite-sides-and-the-number-of-ends).
This is a connected dyadic-free two-terminal graph with
all other degrees at least three, using terminals \(x,z\)
possibly of degree one. As above every edge is on their
chain, since a branch off the chain without a terminal
would give a one-defect witness on pruning a possible
leaf at its attachment.
Prune leaf terminals. There cannot be consecutive bridges,
so the two new terminals are distinct for large groups.
The result passes the two-site test since deleting \(z\)
if necessary costs just one further site. Thus the
[terminal run theorem](terminal_runs.md) gives a run with a
fixed incidence at \(z\), restoring any end bridges. Use
\(x\) as the tip with an escape in \(B\). This proves
existence in all cases. Recurrence with guards follows as
in [the one-escape proof](one_end_marks.md#concatenation-with-only-one-escape).
In detail, include two disjoint successive connected enclosing
guards in \(B\) with their finite sides. Some finite radius
about some center suffices. For each radius the set of centers
cannot be finite nonempty by sending one unit from each
vertex uniformly to that set. Local finiteness then permits
arbitrary separation.

## From three tips to many scales

Take three such configurations at mutual distance at least
three even after enclosing them. Denote their tips by
\(p_i\). In \(B\) remove the three patches except for the
tips, keeping just exterior incidences there. **Each pair**
of tips has disjoint escapes in this graph.

Indeed, after any one vertex deletion, use the initial
escape from the one of that pair whose enlarged region
and first exterior layer are untouched. Stop it just
outside the region. In the original block after the
deletion this point can reach infinity by 2-connectivity.
For each region use a guard avoiding the deletion to
bypass all visits to its patch. Replace the segment
between first and last visits of the guard by a path in
it. All visits to the patch lie between these visits
because the path started outside the enclosed finite side
and ends at infinity. The guards are disjoint from the
other regions. Simplify the resulting walk. Now apply
[the ray criterion](remote_switch.md#disjoint-rays-and-guards)
to the pair.

In this exterior graph there is a unique infinite
2-connected block containing all but finitely many
sites. Indeed the deletions are finite, and the
[finite puncture argument](universal_turns.md) applies.
Equivalently delete a whole finite connected set
including the patches, then restore any allowed sites.
Trim the two escapes at first hits of that block. The
hits are distinct, and inside the block there are
arbitrarily long paths between them by routing through
arbitrarily distant edges.

If \(B\) is nonbipartite, almost surely there are odd
cycles arbitrarily far away, by mass transport on the
vertices in odd cycles of a fixed length, simultaneously
for each such length by countability. All sufficiently remote such
cycles belong to the exterior infinite block. Link the
two hits to any such cycle by two disjoint paths, stopping
at first contacts. Both arcs are possible so the two
tips have arbitrarily long exterior paths of **each**
parity. In the bipartite case label each tip by its
color plus the parity of its menu, and take two equal
labels. Thus in either case we can fix one pair and
obtain arbitrarily long connections of the parity
needed for **even** total length including their arms.
Neither chosen arm changes its hub incidence.

Freeze one arm and vary the other. Choose finitely many
connections one by one to obtain \(r\) runs with the
required separations. At this step the two mark edges
are treated as having separate free ends. We have a
bounded connected residual configuration with two
distinct marked sites. All passages use the same two
marked incidences and otherwise lie inside that
configuration. The construction uses the infinity
assumptions only to obtain the configuration. No
assertion about the identities of the two actual hubs
is needed in transferring this finite test.

## Transfer and pairing of physical supports

Suppose the marked event has positive probability in the
uniform-root limit off a hub set \(Y\) of order \(o(n)\).
The finite configuration just obtained, with some bound
\(b_0\) on its order, occurs within some fixed distance
of the root with positive probability. Use a countable
union, also bounding its enclosing ball of twice that
radius by local finiteness. Greedy packing as in
[the hub argument](patch_forest.md#sampling-in-the-one-ended-marked-case)
gives linearly many occurrences disjoint off \(Y\).
Keep a linear subfamily with the same list of
starting lengths by bounded order. For each occurrence
choose a real hub incidence at each of the two sites.

If the ends coincide, every passage closes to a physical
cycle without any repeated interior vertex. Otherwise
represent the occurrence by an edge between the two hubs.
By the [bounded-length argument](patch_forest.md#bounded-lengths-in-a-dyadic-free-graph)
there are only \(O(|Y|)\) different unordered pairs.
Indeed the first two terms of the first menu give two
bounded lengths differing by two. Pair the occurrences
at each unordered pair of distinct ends, with at most
one left over there. Match runs of the same index in
both occurrences. Each matched pair of runs gives the
doubled minimum and doubled maximum and every even
integer between, by independent choices. Hence all
separations persist, even on keeping just \(m+1\) terms
in each run. Every cycle uses the same hub edge at
the start of the first occurrence. This gives linearly
many bounded supports disjoint off \(Y\), and sharing
no edges at all. Use the unions of the selected cycles
as the supports.

## Finite theorem

Fix the positive integers \(m,r,L\) with \(L\ge2\).
There are \(a>0\) and \(b<\infty\) such that in any
2-connected dyadic-free graph of order \(n>b+1\)
with at most \(an\) bivalents one of the following holds.

1. There are at least \(an\) edge-disjoint supports of
   order at most \(b\) giving the runs specified above.
   One may erase at most two sites per support to make
   the remaining vertex sets pairwise disjoint. All the
   cycles are in the original supports, before erasure.
2. At least \(an\) vertex-disjoint pieces of order at
   most \(b\) fail the [two-contact test](rank_packing.md).
   Here each is 2-connected with exactly two contacts,
   and all noncontacts have degree at least three inside.
3. There are at least \(an\) pairwise disjoint sets of
   at most \(b\) sites, each supporting a subgraph that
   becomes a one-defect witness after adding at most
   three new vertices with incident edges. A witness
   is nonempty, simple and dyadic-free with at most
   one bivalent and all other degrees at least three.

**Proof.** Suppose not. Take \(b=i,\ a=i^{-3}\) and a
sequence of failures. The last two families have hitting
sets of \(o(n)\) sites by maximal disjoint packings.
Family 3 here covers the single-vertex operation of
[the earlier theorem](edge_scales.md), since the chosen
common vertex can be removed even when it was an old
site. More precisely the remaining pattern is supported
on a subset of the old sites, so hitting those smaller
patterns also hits all the original ones.
Use the union of these hitting sets as prescribed initial
deletions in [the infinite-block conclusion](edge_scales.md#infinite-blocks-in-the-limit).
Thus after passing to a subsequence and enlarging the
deleted set to \(Y\) of order \(o(n)\) we obtain the
law above with positive probability of an infinite block.

All finite one-defect comparisons with up to three
changed sites as above hold in the residual law. Any
fixed finite violating pattern would be visible inside
some bounded ball of positive probability by countable
union, whereas all such copies in the finite graphs
meet the deleted set eventually. The comparison may use
an arbitrary subgraph left after removing those sites,
even disconnected. Thus a positive probability of marks
gives the first packing, by the preceding argument. For
large \(i\) its positive linear fraction exceeds \(i^{-3}\)
and its fixed order bound is at most \(i\), impossible.

Otherwise by [the block description](unique_block.md)
with positive probability the component is an unmarked
infinite 2-connected graph with minimum degree at least
three and at most two ends. At one end use the unmarked
argument above. Two ends are impossible by the
[finite mean proof](spacing_mean.md), using both
[two tracks](two_tracks_unit.md) and
[three tracks](three_tracks_unit.md). As before finite
witnesses occur with positive probability inside a
bounded ball, also bounding the ball of twice the radius.
Greedy selection gives even vertex-disjoint supports,
again a contradiction. This proves the theorem.

In particular in a graph attaining sufficiently large
[one-defect minimum](terminal_comparison.md) \(N\), the
first conclusion holds. Such a graph is 2-connected by
minimal order. Family 3 gives a smaller witness for
\(N>b+3\), and family 2 does too at sufficiently large
\(N\) by the [computer-assisted terminal comparison](two_link_sites.md#the-density-bound-on-each-cycle).
Without invoking that comparison the three alternatives
stand as stated. At bounded degree one can thin the
packing to a linear vertex-disjoint one because each
vertex occurs in at most its degree many supports.

No bound here forces the width of a run to be comparable
to its start or controls the ratios from above.
