# Rigid pieces with exceptional links

A dyadic is a power of two at least four. All paths and
cycles are simple. Use the bounded one-defect comparisons
of the [sparse proof](hub_progressions.md). In particular
these hold along any growing sequence of physical graphs
below the [one-defect minimum](terminal_comparison.md)
\(N\), allowing infinity.

Let \(R\) run over finite simple 3-connected skeletons
of orders \(n\to\infty\), with parent edge \(e=ab\).
Besides \(e\), designate \(o(n)\) exceptional edges.
Each exceptional edge has an arbitrary nonempty menu
of positive integer lengths. Give every other edge
of \(R-e\) one of the following substitutions.

* A bare unit edge.
* An ordinary nonbare link as in
  [bounded terminal pieces](marked_skeleton_limit.md#bounded-terminal-pieces),
  with a uniform order bound \(K\). Thus the link is connected
  and 2-connected upon adding the pole edge, with private
  interior and all internal degrees at least three.
  Require two of its through lengths to differ by one.

The physical graph \(P\) of all these ordinary substitutions,
including bare edges and all skeleton vertices but **omitting**
the parent and all exceptional edges, is dyadic-free.
An expanded length is the sum on a simple \(a,b\) path
of \(R-e\), choosing one length on each used link, independently.

**Theorem.** For each fixed \(m\ge1\), eventually every
attainable parity of expanded lengths has \(m+1\) terms
in steps of two. At indices having at least one ordinary
nonbare link there are in fact \(2m+2\) consecutive lengths.
No degree bound or cycle bound on the number of nonbare
links is required.

In particular take a growing rigid skeleton opened at its
parent, with one exceptional link containing the spare
bivalent and arbitrary order, all other links ordinary and
of bounded order. Suppose the full physical graph is simple,
dyadic-free and below \(N\), with private link interiors
and no further internal degree loss. Use all through lengths
of the exceptional link for its menu. Both parities are
attainable by [the one-spare unit theorem](spare_unit.md).
Indeed the parent ends have degree at least two, every other
skeleton vertex has degree at least three, and all simple
terminal paths project to skeleton paths with these choices.
The ordinary unit changes follow from the
[ordinary link theorem](unit_passage.md#two-terminal-consequence).
Thus both parities have the required runs in the actual
opened physical graph. The same conclusion holds if the
exceptional link is absent.

## The sparse case

Suppose first there is no ordinary nonbare link. If the
claim fails on a subsequence, choose an attainable failing
parity on each member. Freeze one length on every exceptional
edge, realizing that parity on one simple terminal path.
Apply [short representatives](hub_progressions.md#representatives)
to these labels modulo two. There is a cycle \(Z\) through
\(e\) of sublinear skeleton order realizing the chosen parity
on \(Z-e\).

Apply the [sparse reduction](hub_progressions.md#a-necessary-obstruction-for-the-rerouting-step)
and [one-escape routing](compact_spine.md#using-one-escape-at-the-actual-hub)
with this \(Z\), including all exceptional ends among the
first deleted sites. They give the required run unless
at some sampling stage one obtains a bare one-ended
infinite block with uniformly bounded groups and change
gcd zero or greater than two. For the bounded groups
use the [finite descent](hub_progressions.md#choosing-the-layers-recursively).
That remaining case is impossible by the
[positive density theorem](ratio_route.md) together with
[large congruent pieces](large_congruent.md). For gcd
zero take the congruence modulo any integer greater
than two. All these arguments use the frozen exceptional
lengths only on exterior routes. Thus the original menus
give the desired run.

## Omitting exceptional links in the dense proof

Suppose now every index of a contrary subsequence has an
ordinary nonbare link but lacks \(2m+2\) consecutive lengths.
Freeze any one length on each exceptional edge. Mark just
the ordinary nonbare links. A cycle through \(e\) uses at
most \(2m\) marks, since each supplies an independent unit
change. All cycles therefore use at most \(4m\) marks by
the [richer-arc argument](many_marked_edges.md).
We verify that the [bounded substitution reduction](dense_hub_progressions.md)
applies with these marks and the exceptional links omitted
from the physical graph.

Write \(S\) for the ends of \(e\) and of all exceptional
edges, so \(|S|=o(n)\). The skeleton has \(O(n)\) edges,
using the hereditary linear bound for bare edges of \(P\),
bounded circumference in the marked-edge graph, and the
exceptional count. The graph \(P\) therefore has order and
size \(O(n)\), and all sites outside \(S\) have full degree
at least three. Throughout the proof keep the full skeleton
for connectivity, cycle counts and routing, including the
exceptional edges. All physical path packings, comparisons
and dyadic exclusions use \(P\) or its subgraphs.

**Short cycles.** Consider \(R-e\) after any deletion of
\(o(n)\) vertices. First remove the exceptional edges as well.
Now components correspond to physical components as in the
[dense layer proof](dense_hub_progressions.md#components-and-layers),
discarding interiors between deleted poles. With linearly
many components one could choose a bounded one avoiding
all sites of \(S\) and the prescribed packing interiors.
All its skeleton incidences are then ordinary, so the same
three-neighbor and collapsed-apex test contradicts the
bounded comparisons. In the linear diameter-sum test,
every fixed window of the complete distance layers misses
\(S\) with probability tending to one. Consequently all
sites sampled in the stationary strip have precisely
the ordinary incidence data used there. After eliminating
flags, complete finite patterns in this strip transfer to
the **full** 3-connected \(R\), since none of their sites
lost an exceptional incidence. The marked-cycle argument
and unmarked strip exclusion of that proof still apply.
The component count and diameter sum are therefore
sublinear. Restoring each exceptional edge can add at
most one to the diameter sum, by joining two components,
and cannot increase their number. Thus the short linkage
argument in \(R-e\) supplies a short cycle \(Z\) through
\(e\) and any chosen marked edge \(f\).

**Sampling.** At the first stage include \(S\cup V(Z)\)
in the enlarged deleted set. Every incidence at every
retained skeleton site is now ordinary. All edges between
deleted sites number \(o(n)\), by the
[power passage argument](marked_skeleton_limit.md#bounded-terminal-pieces)
for ordinary edges and the exceptional count for the rest.
All substitutions retained or incident to a retained
vertex have bounded order. Thus the skeleton and physical
limit correspondence, hub packings and flag tests in that
argument are unchanged. The physical fragmentation input
has only \(o(n)\) sites of potentially low degree, all
initially deleted. [Fragmentation](hyperfinite.md) does
not require connectivity. The joint degree thresholds in
the [repeated sampling proof](dense_hub_progressions.md#repeated-sampling)
can be used since the physical degree at a skeleton site
is at most \(K\) times its original skeleton degree.
On the event without flags, all transferred incidences
are again full skeleton incidences. Thus the unmarked
event and the three-ray small-gcd event give the same
contrary reroutings as there, retaining \(e,f\) and varying
\(f\) by one. On the flagged event the infinite block is
bare and the same finite group count holds.

**Subsequent stages.** All selected bodies are disjoint
from \(S\), so neither inside nor incident to their
vertices is there an exceptional edge. The
[nested sets argument](dense_hub_progressions.md#nested-sets)
therefore applies without change, including the ordinary
unit alternative for a mark incident with a side body.
The three tracks and the exterior links are taken in
\(R\). Any exceptional edge used outside has fixed length.
There is no restriction on the parity of the ear replacing
part of \(Z\), since the retained \(f\) interlaces the two
runs. Hence the same descent ends at uniformly bounded
groups unless the required interval has already been found.

**Small connected subgraphs.** In the
[connecting tree proof](compact_spine.md#connecting-terminals-off-a-small-deletion)
at the first stage, take distances and minimum connecting
trees in the full skeleton after the indicated deletion.
The double-counting estimate there excludes every fixed
neighborhood of \(S\) at the uniform forest site, exactly
as in its sparse case. The degree sum used in that estimate
is still linear. All physical packings are in \(P\) and
projection of their affected sites uses only ordinary
links. Thus every fixed ball in the limiting strip again
has only ordinary incidence data. The rest of the strip
test uses the same full transfer and cycle bound as above.
Both augmentations are in the full skeleton. At later
stages the new sampling region is disjoint from \(S\).
Consequently the [routing with one escape](compact_spine.md#routing-to-the-short-cycle)
still works. Its finite menu tests use bounded ordinary
links and the exterior connections may have arbitrary
fixed lengths. When the construction drops \(f\), it uses
a menu already containing consecutive lengths.

These checks leave only the same congruence obstruction
with uniformly bounded groups as in the sparse case.
The transfer of unmarked interior incidences used in
[large congruent pieces](large_congruent.md) is valid here
too, since every retained site avoids \(S\). Again
[positive density](ratio_route.md) excludes the obstruction.
This proves the theorem. It gives no absolute location
for the resulting runs.
