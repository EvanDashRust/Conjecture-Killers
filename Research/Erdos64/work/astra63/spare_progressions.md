# Long progressions with a third bivalent

Write \(N\) for the [one-defect minimum](terminal_comparison.md),
allowing infinity. Use finite simple graphs, simple paths and
cycles, and call a power of two at least four a dyadic. Other
powers of two, including one and two, are allowed on crossings.
All lengths count physical edges.

**Theorem.** Fix \(m\ge1\). In a sufficiently large 2-connected
dyadic-free graph below \(N\), with distinct roots \(s,t\) and
all degrees at least three except possibly at the roots and at
one further bivalent \(w\), there are \(m+1\) terms in steps of
two **of each parity** among the \(s,t\) lengths. Within each
run the first and last edges can stay fixed. The choices may
differ between runs and are not prescribed in advance. The two
runs may have unrelated starts. There is no degree bound. The same
conclusion holds in a connected graph with these degree conditions
and root degrees at least two if the union of its simple \(s,t\)
paths has sufficiently large order.

Consequently in a sufficiently large connected dyadic-free graph
below \(N\) with exactly three bivalents and all other degrees
at least three, at least **two of the three pairs** have this
property. In a 2-connected graph all three do. Internal visits
to the third bivalent are allowed.

The progression assertions also hold replacing the order
restriction by the [two-site test](terminal_runs.md).
We use the [ordinary progression theorem](terminal_runs.md)
and the [rigid result with exceptional links](spare_rigid.md).

## Ordinary pieces

Use the [block and rooted SPQR conventions](terminal_progressions.md#assembling-the-finite-graph).
A link with poles \(a,b\) is bare if it is a single physical
edge. Otherwise it becomes 2-connected on adding the pole edge.
All edges of the link are on simple passages between the poles.
The interior of an expansion is private, with all its degrees
preserved. Thus a terminal path using the link can be expanded
by **any** passage, independently of every other used link.
Conversely such paths and menus lift through all ancestors by
fixing a circuit through the parent and the relevant child in
each skeleton. A reversal does not change the set of lengths.

An ordinary link has internal degrees at least three. Every
nonbare ordinary link is a chain of blocks between its poles,
possibly with one bridge at either end. Consecutive bridges
would give a bivalent interior vertex. Deleting its possible
leaf poles gives a connected graph \(J\) with terminal degrees
at least two and other degrees at least three. The new terminals
are distinct, by the absence of consecutive bridges. Each
nonbridge block supplies a [unit change](unit_passage.md),
so every such link supplies a unit change.

An ordinary nonbare link of sufficiently large order has
the desired two runs, by applying the ordinary theorem to
\(J\) and restoring any end bridges.

**Power crossing.** Every ordinary link supplies a passage
of power length. Use one for a bare edge. With no leaf poles
take a common neighbor or identify the poles, dropping a
possible loop. This gives two or a dyadic respectively,
by the [terminal comparisons](terminal_comparison.md#no-fixed-congruence-for-terminal-lengths).
With one leaf pole take an edge between the terminals of
\(J\), or add one if absent, giving a passage of length one
or \(D-1\) before restoring the end bridge. With two leaf
poles add a fresh bivalent at the terminals of \(J\).
This uses fewer vertices than the original link. A forced
dyadic yields a passage of length \(D-2\) in \(J\), and
the end bridges restore length \(D\).

## The chain to the spare

Consider a contrary growing sequence of 2-connected graphs.
The ordinary case allows us to assume there is a spare \(w\).
Root the reduced decomposition as above, at an additional
\(st\). Follow the unique child containing \(w\) in its
interior until \(w\) itself is a skeleton site other than
the poles. This last node is series (S), since an interior
site in a rigid node (R) would have degree at least three
and a parallel node (P) has only its poles. Call the indicated
child at each earlier node the continuation.

All other children are ordinary, and have uniformly bounded
expanded order by the ordinary conclusion and lifting.
The orders of the rigid skeletons on the chain are uniformly
bounded by [the rigid theorem](spare_rigid.md) with just the
continuation exceptional. The physical opened node has
terminal degrees at least two and only one possible further
bivalent, so [the one-spare unit theorem](spare_unit.md)
gives both attainable parities. Each P has just two children.
With three, both poles of its expansion would have degree
at least three, giving a forbidden one-defect graph.
At each S there are boundedly many ordinary nonbare children
since they all give independent unit changes. Consecutive
bare edges would have a bivalent at their joint, possible
only at \(w\) in the last S. Thus the number of children
is bounded there as well. It follows that the chain grows
in length, and each node contributes only boundedly many
vertices outside its continuation.

We count the following nodes before the last S.

* Count an S if it has a nonbare ordinary child.
* At an R with parent edge \(e\) and continuing edge \(f\),
  count the node if another nonbare link can lie with
  \(e,f\) on a circuit. Also count every R with disjoint
  \(e,f\).

Each counted node supplies a step of one or two while keeping
the continuation freely usable. For the first two tests take
the unit change in the other link. For disjoint \(e,f\)
with all remaining links bare, apply the
[two-mark step theorem](two_mark_step.md) to the simple
3-connected skeleton. Its edges outside \(e,f\) are physical.
Delete those two edges from each chosen circuit and keep
the two disjoint paths. Their total length varies by the
stated step. If instead there is an ordinary nonbare link
\(h\) and no circuit uses all three, then \(e,f,h\) form a
three-edge cut and there is no second such \(h\), exactly
as in the [rigid parent argument](canopy.md#every-rigid-parent-adds-a-menu).
On each of the two nontrivial shores the graph is physical
and 2-connected, with at most one bivalent besides the two
ends there of \(e,f\). Vary the path between these ends in
one shore by the one-spare unit theorem, fixing the other.

These steps add independently. Even if two choices enter
the continuation at opposite ends, each permits every
continuing passage, with reversal as necessary. The deepest
counted node itself has a unit change on its whole expansion,
using its ordinary child at an S or the one-spare unit theorem
at an R. Reserve this for parity. With \(2m\) other counted
nodes, pair increments of one and keep increments of two,
giving at least \(m\) independent increments of two. Thus
there are boundedly many counted nodes. We obtain a growing
consecutive run with no counted node.

## Two rails and the sum of their displacements

Follow the two poles inward through this run, keeping two
disjoint physical rails. Start the sum of distances along
the two rails at zero. Call this sum the position. At every
step the continuation poles are the new ends of the rails.

* At a P both rails remain stationary. The other child gives
  a private power crossing between them.
* At an S the noncontinuing links are bare. On either side
  of the continuation there is at most one, so the sum
  increases by one or two.
* At an R the parent and continuing edges are \(xb,xc\)
  with a shared pole \(x\). All edges of \(F=R-x\) are bare.
  Indeed \(F\) is 2-connected and every edge lies on a
  \(b,c\) path, hence on a circuit with both marked edges.
  Stay at \(x\) on one rail and follow any simple \(b,c\)
  path of \(F\) on the other. The displacement is its length.
  Every internal bivalent of this two-pole slot \(F\) has
  a private ordinary link to \(x\), by the minimum skeleton
  degree. These links supply power arms by the preceding
  comparison. We may discard the other links to \(x\).

If at such an R the slot has no internal bivalent, its
\(b,c\) paths have a unit change by the ordinary result.
Count this R as well and shorten to a growing run free
of all counted nodes. The same independence and parity
argument applies. All remaining slots have an internal
bivalent. Their decorated orders including their links
to \(x\) are uniformly bounded. This permits the
[single-incidence version of the slot lemmas](nonbare_path.md#decorations-with-just-one-apex-incidence)
even if a nonbare link to \(x\) has degree one there.

Each rail stays simple since each new piece is inside
the previous continuation and meets the preceding material
only at the two poles. A stationary rail may use the same
vertex for many steps. A power arm from a site on the
moving rail to the stationary \(x\), otherwise avoiding
the chosen route, gives a crossing at its corresponding
position. At positions \(i<j\), private crossings of costs
\(a,b\) close a physical simple cycle of length
\[
                          j-i+a+b .                          \tag{1}
\]
Indeed the two rail subpaths have this total displacement
\(j-i\). One subpath may be trivial, but they cannot both
be trivial. At distinct nodes the crossing interiors are
private by the link decomposition. This also holds for
an arm starting at an endpoint of an R slot, since it
avoids the other endpoint. In particular (1) requires no
common apex for the different nodes.

## Excluding long remaining runs

First consider the R slots with two or more different
through lengths. They cannot have positive density among
the nodes of a growing run. Apply the
[varying-slot argument](nonbare_path.md#what-a-varying-slot-must-offer)
to each separately, with its own stationary pole as apex.
There is a positive length difference \(h\) and an off-route
power crossing of cost \(c\), with the two-part of \(h\)
dividing \(2c\). Bounded orders allow the same \(h,c\)
on a positive fraction if varying slots have positive
density. At odd occurrences take the route and its
crossing. At even occurrences retain the choice differing
by \(h\), initially using the shorter route. Fix the rest.
The positions of odd crossings are strictly increasing
because an entire even slot intervenes, and total
displacement is at most a constant times the run length.

Keep a most frequent position residue modulo \(h\) and
subtract the first retained position, obtaining
\(0=F_0<\cdots<F_{r-1}\) of positive density in their span.
By (1) each \(i<j\) gives physical cycle lengths
\[
                    F_j-F_i+2c+hu,\qquad 0\le u\le j-i.
\]
Indeed the intervening choices only affect rail segments
between the two crossings. Infinitely many dyadics agree
with \(2c\) modulo \(h\), by periodicity modulo the odd
part and divisibility by the two-part. The
[integer selection lemma](discrete_scales.md#integer-selection-lemma)
now gives a dyadic cycle, a contradiction.

Thus a growing consecutive subrun exists with all R slots
exact. For each such slot of length \(d\), put bounded
power crossings at **all** \(d+1\) positions, including
the endpoints. The slot \(F\) is 2-connected, so its
[exact decomposition](exact_line.md#parallel-parts-and-the-unused-branch)
is parallel at the top and \(d\ge3\). In detail, use
a fixed route. Each bivalent has its own power arm.
Every other internal site is a pole of a traversed parallel
part, as are the two outer poles. Choose one such part
there and take a power arm via its unused alternative,
avoiding its other pole. The comparison is valid since
each alternative has at least two internal bivalents
with private decorations. This is the
[matched-pair assignment](power_extras.md#both-ends-of-unused-branches-in-a-marked-exact-expansion),
now also used at both outer poles. Different unused
alternatives have private interiors even when nested.
The only conflicts are the two poles choosing the same
unused alternative, forming a matching of size at most
\((d+1)/2\) for that slot.

Also put a bounded power crossing at each P. Where several
crossings occupy the same position retain just one. Let
\(n\) be total displacement plus one, \(p\) the number
of occupied positions and \(r\) the number of exceptional
matched pairs. If \(s_1,s_2\) count S nodes of displacement
one and two, respectively, we have
\[
 n=1+s_1+2s_2+\sum_R d,\qquad
 p\ge n-s_2-2,\qquad r\le \sum_R(d+1)/2 .
\]
Indeed only the middle positions in S steps of size two
and the two ends might be unoccupied, since S nodes are
never consecutive. For a fixed power \(K\) strictly
larger than all the bounded costs, the
[two-image count](power_extras.md#tail-recursion)
gives \(2p-r\le n+2K\) by (1). Equivalently assign
the two images \(i+a,i-a+2K\) at each occupied position.
A collision outside the matching would yield a dyadic
cycle by (1), and within a matched pair at most one
image can be lost since both costs are below \(K\).
It follows that
\[
                    s_1+\sum_R (d-1)/2\le 2K+3.
\]
Thus both the R count and the number of unit S steps
are bounded.

What remains are arbitrarily long alternating P and S
runs with every S step of size two. The P positions then
have spacing two and bounded power costs, including one
or two. Formula (1) contradicts the
[spacing bound](nonbare_path.md#an-elementary-spacing-bound-including-cost-two).
This finishes the 2-connected case.

## Connected graphs

For specified roots \(s,t\), their simple paths use exactly
the block chain between them, including any bridges. Every
nonbridge block on this chain, rooted at its entrance and
exit, has at most one further bivalent. Indeed a site off
the roots of the block losing incidences to an outside
branch must have the spare in that branch. Otherwise it
would be a forbidden one-defect graph with its attachment,
after pruning a possible leaf. Here the branch misses both
original roots because the site lies off the block entrance
and exit. This is the [block reduction](spare_unit.md#reduction-to-a-minimal-block).
Likewise two consecutive bridges require either a spare
at their common site or a branch containing the spare,
so there is at most one such joint. A growing chain thus
has arbitrarily many nonbridge blocks or a growing one
after passage to a subsequence. The unit changes in the
former case, and the 2-connected conclusion in the latter,
prove the result on the chain by concatenation.

Finally suppose the graph has precisely three bivalents.
Every edge belongs to some simple path between two of them.
For a bridge, each side contains a bivalent, since otherwise
deleting the bridge gives a forbidden one-defect graph on
the side missing all three. For a nonbridge
block, each bivalent projects to itself if in the block and
otherwise to the unique attachment of its outside component.
At least two different projections occur. Otherwise only one
site in the block could have degree two, since every outside
component must contain a bivalent by the same pruning test.
Use any two distinct projections and a simple path between
them through the desired edge, available by 2-connectivity,
then append the approaches.

In fact every edge belongs to paths for at least two pairs.
For a bridge take both pairs crossing its cut, and for a
nonbridge block take two pairs with distinct projections
within each pair. Thus every vertex lies in at least two
of the three path unions. Their orders sum to at least
twice the graph order, so at least two have order at least
half the graph order. Apply the chain result separately.
This distinction matters if a large hanging branch with
the third bivalent is invisible to one particular pair.

In fact the obstruction to a uniform statement for a
preassigned pair on connected graphs can be described
conditionally. If arbitrarily large ordinary two-terminal
graphs occur below \(N\), then \(N=\infty\) and both their
terminals are bivalent by comparison. Attach a triangle
at one terminal, sharing just that site. The other terminal
and the two new sites are the three bivalents. The new
pair has just lengths one and two, and there is still no
dyadic cycle. Conversely, on a growing sequence failing
at a prescribed pair for fixed \(m\), their path union
has bounded order. Every component off it attaches at one
site and must contain the third bivalent. Thus there is
just one such component and it grows. Restore its attachment
with its edges into the component. If the attachment is a
leaf remove it again. Its neighbor cannot itself be the
third bivalent, since then pruning that new leaf would
give a forbidden one-defect graph. We have therefore
obtained growing ordinary two-terminal graphs. This
equivalence makes no assertion that either sequence exists.

## Fixed numbers of further bivalents

Fix any \(k\ge0\) and allow at most \(k\) bivalents outside
\(s,t\), retaining root degrees at least two and the same
order and cycle hypotheses. For sufficiently large order
of the union of simple \(s,t\) paths there is still a run
of \(m+1\) terms in steps of two, in at least one parity,
again with first and last edges fixed within the run.

First take a 2-connected graph. In its rooted decomposition
retain every node having a further bivalent in the interior
of its expansion. Each such bivalent first appears as an
internal skeleton site at an S. Thus there are at most \(k\)
nodes introducing a bivalent, all leaves of this retained
tree among them, and at most \(k-1\) branching nodes when
the tree is nonempty. An empty tree is the ordinary case.

On a contrary sequence all unretained children have bounded
order by the ordinary theorem. A P has at most two unretained
children, since taking three alone gives a forbidden graph
of minimum degree three. An S has boundedly many unretained
nonbare children by the independent unit changes. Consecutive
bare links cost one introduced bivalent per joint, so the
total number of children is bounded at S as well. The
[rigid theorem](spare_rigid.md) applies with at most \(k\)
exceptional links, namely the retained children. At least
one parity is attainable. Thus rigid orders are bounded
also. A growing sequence requires a growing consecutive
chain of nodes with just one retained child and no
introduced bivalent.

Apply the same count on this chain, without reserving
the deepest node. At least \(2m\) counted nodes suffice
for the required run. In the argument for disjoint marked
edges any shore on which a step is required is still
physical and has at most one bivalent besides its roots,
since all the extra bivalents lie outside the shore or
inside the continuing link. The uncounted run argument
uses only the ordinary links off the continuation. At a
P with two ordinary siblings of the continuing link, use
one sibling for the crossing and ignore the other. This
proves the 2-connected assertion.

Finally in a connected graph each consecutive-bridge joint
and each bivalent away from the two ports of a nonbridge
block on the root chain costs a further bivalent, either
there or in a branch attached there. These charges use
distinct bivalents. Arbitrarily many nonbridge blocks
therefore give arbitrarily many ordinary ones, with
independent unit changes. Otherwise a nonbridge block
must grow, so the preceding assertion applies.

## Fixing the end incidences

Here are the modifications for the asserted fixed first and
last edges within each run. They work at arbitrary root degrees.
In an ordinary link use the [ordinary theorem](terminal_runs.md)
including its fixed incidences, restoring any end bridges.
A run fixed at both poles in a child lifts to a run with
both end incidences fixed at any ancestor. Indeed the outside
passage, including its order of visiting the poles, is fixed.
When adding unit changes from many blocks on a chain, or many
ordinary links at an S, freeze the first and last block or
link beforehand.

For a growing R use the
[fixed-incidence observation](terminal_runs.md#keeping-the-end-edges-fixed).
The same verification applies when up to \(k\) links
containing interior bivalents are exceptional. In the sparse
case their lengths and physical passages are frozen for the
desired parity and their ends avoided by the variable region.
In the dense case all exceptional passages are again fixed.
Any parity change at a retained ordinary link is chosen once
per run. In the two-menu case at a common hub take one whole
menu per desired parity, as in the cited observation.

Finally in an unbounded count of nodes along a chain with
one continuation per node, reserve the deepest counted
node for parity when needed. Freeze one entire passage
through that expansion for each parity, or just one passage
when one run suffices. At higher counted nodes discard at
most two increments as follows. Track each root at the
outside of this chain as long as it remains a pole of the
continuation. At the first transition where it ceases to
be a pole, fix the chosen circuit around the continuing
link and every passage on that circuit outside the link.
This determines its incidence. If it persists to the bottom,
the frozen passage there determines its incidence. Earlier
choices around a continuing link with the root as a pole
cannot change that incidence. Indeed the simple route from
the root through the link must start immediately with that
link, so the incidence is the one chosen on its expansion,
even when the traversal of the full route is reversed.
Thus \(2m+3\) counted nodes suffice with both end edges
fixed per run. The bounded-count argument is unchanged.

## Scope of the order hypothesis

For the two-site version, work inside a growing host \(X\)
passing the [test](terminal_runs.md#scope-of-comparisons).
All ordinary pieces inherit this test. The rigid results
use exactly the bounded physical comparisons described
there, with exceptional links omitted. The one-spare unit
theorem requires no one-defect subgraph, plus the parity
comparisons on physical pieces. Even its adjacent-pole
case with a spare may just delete the two poles and merge
their two remaining neighbors. Deleting the merger recovers
a subgraph. The power crossing comparison adding one fresh
bivalent restores fewer vertices than it removed. The
slots at adjacent marked edges use a physical apex \(x\)
and physical decorations, with the identifications and
prunings of the slot lemmas. Thus every additional
comparison has order at most \(|X|\) and gives a subgraph
after deleting at most two sites. The conditional equivalence
concerning triangle attachments above uses the original
order restriction only.

## At a minimum

In the [cubic branch](serial_reassembly.md) of a sufficiently
large minimum, delete an arbitrary vertex \(q\). Its three
neighbors are bivalent in the remaining 2-connected graph
of order below \(N\). For **each** prescribed pair of edges
at \(q\), closing the two terminal runs by these edges gives
runs of \(m+1\) cycle lengths in steps of two of both parities
through the pair. Within each run the next edge on either
side can also stay fixed. This gives no control over where
the runs start.

## Consecutive lengths across a three-edge cut

In a sufficiently large cubic minimum, prescribe any two
of the joins of a nontrivial three-edge cut. Then there
are \(2m+2\) consecutive cycle lengths using precisely those
two joins. In fact on the larger side the theorem gives
both parity runs for each prescribed pair of ports. The
other side gives a unit change by [the one-spare lemma](spare_unit.md).
Either progression interlaces with its translate by one.
If the entire other passage is fixed, one still gets both
parity runs. Indeed each side of the cut is 2-connected
by the [three-edge shore argument](clean_strands.md#decomposition-and-clean-pieces),
and the three ports are distinct.

There is also an application at arbitrary degree. Let \(F\)
be finite, simple and 3-connected, with disjoint marked
edges \(e,f\), such that \(W=F-\{e,f\}\) is dyadic-free
and has order at most \(N\). If \(W\) has a cut vertex
and is sufficiently large, the simple cycles of \(F\)
through both marks have runs of \(m+1\) terms in steps of
two of both parities. If some cut vertex has a single
neighbor in one component of its deletion, there are even
\(2m+2\) consecutive lengths.

Indeed \(W\) is connected. For a cut vertex \(v\) the
graph \(F-v\) is 2-connected, so the two marks must
join exactly two components of \(W-v\) in parallel.
Thus \(v\) is not a marked end and each component \(A\)
has two distinct ports. Consider the part consisting
of \(A\) and \(v\) with all their unmarked edges.
If \(v\) has at least two neighbors in \(A\), this part
is 2-connected. Otherwise a cut at \(y\ne v\) leaves
a component missing \(v\). It needs both marks to leave it
in the bridgeless graph \(F-y\). Yet the component at
\(v\) still contains a site of \(A\), which is separated
from the other side in \(F-\{v,y\}\), a contradiction.
If \(v\) has just one neighbor in \(A\), take \(A\)
alone. This is a nontrivial shore of a three-edge cut,
so it too is 2-connected with three distinct cut ends.

The selected graph on either side has order below \(N\)
and at most one further bivalent besides its two ports.
On the larger side choose both parity runs. In the other
component take a fixed path between the ports avoiding
\(v\), possible by connectivity. The two marks close these
passages to simple cycles. If either selected graph omits
\(v\), the two selected graphs are disjoint. Then use
the unit change in the smaller selected graph to get the
consecutive interval just as at a nontrivial three-edge cut.
