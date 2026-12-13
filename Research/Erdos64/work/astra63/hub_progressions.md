# Short parity representatives with high-degree vertices

This removes uniform integrability from the **short path**
step of [terminal progressions](terminal_progressions.md)
under the local comparisons available below the
[one-defect minimum](terminal_comparison.md) \(N\).
No degree assumption is made. All graphs are simple.
Lengths count edges of simple paths and cycles. A dyadic
is a power of two at least four.

Let \(R_i\) be finite 3-connected simple graphs of orders
\(n\to\infty\), with \(o(n)\) exceptional edges including
one distinguished edge \(e=ab\). Suppose deleting the
exceptional edges gives a dyadic-free physical graph. Use
the local comparison hypothesis that any nonempty bounded
order simple graph of minimum degree two with at most one
bivalent contains a dyadic cycle, for each fixed bound
eventually along the sequence. This holds in the
growing-sequence contradiction at orders below \(N\).
It suffices to require this of the bounded comparisons in
the proof.

**Claim.** After deleting \(e\) and any \(o(n)\) vertices,
the number of connected components and the sum of their
diameters are both \(o(n)\). Consequently for arbitrary
edge labels in \(\mathbb Z/2\) on \(R_i-e\), each attainable
label sum has a simple \(a,b\) representative of length
\(o(n)\).

## Marks in distance layers

Let \(Y_i\) be the deleted vertices. Mark every remaining
vertex with an incident nonexceptional edge to \(Y_i\).
For each fixed power \(D\ge2\) use a maximal packing of
paths of length \(D\) in the physical graph joining
distinct vertices of \(Y_i\) with disjoint interiors off
\(Y_i\). The union of their interiors has order \(o(n)\)
by the [hub path argument](apex_limit.md#marks-and-path-packing).
In particular there are \(o(n)\) sites with multiple
nonexceptional incidences to \(Y_i\). Outside the interiors
of the packing for a dyadic \(D\), no physical path of
length \(D-2\) in the remaining graph joins distinct marks.
If their chosen hub neighbors agree it would close to
a physical dyadic cycle. Otherwise the packing could be
enlarged.

If the number of components were linear along a
subsequence, linearly many would have order at most a
fixed \(s\). Choose one avoiding endpoints of exceptional
edges and all the packing interiors for powers through
\(s+1\), including two. It has at least three neighbors
in \(Y_i\) by 3-connectivity, with distinct incidences
on the inside. Collapse those neighbors to one apex,
retaining just the component and its incidences to that
apex. All degrees are at least three, and the resulting
simple graph has no dyadic by the packing test. This
contradicts the bounded comparison hypothesis.

Suppose now that the diameter sum is linear along a
subsequence. In each component take complete distance
layers from one end of a diameter. Concatenate their
lists and root at a uniform layer. The total number of
layers is linear, and the seams and exceptional endpoints
touch only \(o(n)\) layers. This holds also for all
the packing interiors at any fixed list of powers.
Every fixed window misses these layers with probability
tending to one. This argument counts layers even if an
exceptional site has many neighbors. Every edge in the
remaining graph stays in one layer or joins consecutive
layers.

As in the [stationary layer argument](cycle_escapes.md#a-region-of-linear-diameter),
the bounded expected number of sites per layer gives a
subsequential stationary limit on integer levels. Number
the vertices in each level from one to its order to make
bounded windows countable. All levels are nonempty and
finite with finite mean order. Every site has degree at
least three counting its mark as one extra edge. Adjoining
one common apex at all marks creates no dyadic by the
packing test in fixed windows. The bounded comparisons
apply to every finite test in the limit.

Each component extends arbitrarily far to the left since
each site has a neighbor one layer earlier. Almost surely
none has a last layer. A positive expected number ending
at any one layer would by stationarity force infinite
expected order at layer zero by summing over nonnegative
last layers. Thus finitely many components meet every
layer and there are no others. They are two-ended as in
the cited layer argument, using recurring bounded connected
hulls of their finite layer sections.

## Eliminating both kinds of strip

Bias by layer-zero order and take a uniform site in that
layer, retaining its component. This is a unimodular law.
Indeed for a nonnegative transport, sum over all roots
at zero and targets at layer \(j\), translate by \(-j\),
sum over \(j\) and divide by mean layer order. The expected
root degree is finite. The total incident degree at level
zero is bounded by a constant times the total order of
levels \(-1,0,1\), by the hereditary linear edge bound for
dyadic-free graphs.

The [marked part of the unique-block argument](unique_block.md)
now excludes marks. It uses only the unimodular marked law,
finite expected degree, the apex and degree conditions and
finite comparisons. Any marked component would have just
one end. Returning to layer rooting, every component has
positive conditional root weight, so all components are
unmarked almost surely.

There is then no finite component trapped behind one or
two vertices. Such a finite trap would be visible with
all its incidences in a fixed window. Its interior sites
are unmarked and avoid the exceptional endpoints, so have
no missing incidences even in the original \(R_i\), against
3-connectivity. The unmarked finite-mean strip is therefore
excluded by the [two-ended theorem](../shore_push/VertexSeparatorLimit.md)
in exactly the [regional application](cycle_escapes.md#a-region-of-linear-diameter).
This proves both sublinear bounds.

## Representatives

Now \(R_i-e\) is 2-connected. Its diameter is sublinear.
If all cycles sum to zero modulo two, all terminal paths
have the same label sum by symmetric difference and a
shortest path suffices. Otherwise a breadth-first tree
has a fundamental cycle of nonzero sum, of sublinear length.
Join \(a,b\) to distinct points of this cycle by two
disjoint paths of sublinear total length using the
[short linkage argument](terminal_progressions.md#short-paths-of-prescribed-parity-in-a-large-skeleton).
It uses precisely the two bounds above on the components
left after deleting the first geodesic. Truncate at first
contact and use either cycle arc. The resulting short
terminal paths have opposite label sums.

## A necessary obstruction for the rerouting step

Retain the hypotheses above. Give the nonexceptional
edges unit length and the other edges except \(e\) any
positive integer lengths. Use their parities for labels.
Take a sequence on which an attainable terminal parity
has no run with \(m+1\) terms in steps of two among paths
in \(R_i-e\), for some fixed \(m\).

Include the ends of the exceptional edges and any further
\(o(n)\) vertices in the deleted set, and add the slowly
growing degree threshold of [the marked limit construction](apex_limit.md#choosing-the-thresholds).
Use the degrees of the physical graph with all exceptional
edges removed. Root uniformly off this set and take a
marked subsequential limit as there. Its conclusions on
apex exclusion, minimum degree counting marks, finite
expected degree and unimodularity hold without the rank
assumption. The bounded comparisons hold by hypothesis.

**Necessary conditions.** Almost surely the component
contains marks and has a unique infinite 2-connected
block \(B\) with one end. In the notation of
[the one-escape argument](one_end_marks.md), either

* \(B\) has only two disjoint rays to its end, or
* the gcd \(g\) of the changes on double rays exceeds
  two. In this latter case at least one bivalent of \(B\)
  lacks a direct mark.

In particular a 3-connected marked block cannot be the
remaining obstruction. Here only a positive-probability
event of suitable blocks is needed to obtain the actual
finite rerouting. The marks can have arbitrary physical
hub ends, even ends on the prescribed parity path.

### Which components can occur

On the marked event use the
[unique-block argument](unique_block.md) as before. On
the unmarked event the limit has no finite trap behind
at most two sites. Indeed the interior of such a trap
would be unmarked and avoid exceptional endpoints, so would
retain all its incidences from \(R_i\). The physical
graphs have only \(o(n)\) vertices of degree below three.
The [fragmentation theorem](hyperfinite.md) gives edge
hyperfiniteness after this choice of enlarged deleted set,
passing to a subsequence if needed. Thus the limiting
component has at most two ends by the
[finite-cut argument](integrable_ends.md), which needs
only hyperfiniteness of the approximating graphs at this
point. In particular the unmarked event can contain only
one-ended 3-connected graphs by the two-ended exclusion
already used. These have three disjoint rays and their
change gcd is one or two by
[the small-gcd test](one_end_marks.md#when-the-gcd-is-small)
with no bivalents.

### Handling every vertex as a potential entrance

Suppose with positive probability there is a one-ended
infinite block \(B\) with three disjoint rays and change
gcd one or two. In the unmarked case use the whole
component. In the marked case all the following
constructions lie inside \(B\) and do not use the apex
or any group.

For every finite subset of \(B\), one can find a finite
induced 2-connected region containing it in its interior
with a run of \(m+1\) terms in steps of two between
**every** pair of distinct boundary sites relative to
\(B\). In the bipartite case take the usual bipartition
colors and the path parity is the sum of the endpoint
colors. Otherwise take all colors zero and require
the runs to be even.

Here is the verification with possible bivalents in \(B\).
Use the [three-ray reserve](universal_turns.md#three-rays-as-a-reserve)
and the collar argument there. Every occurring change
has patches with disjoint simultaneous escapes arbitrarily
far away, including their enclosing guards and finite
sides, by [mass transport](one_end_marks.md#concatenation-with-only-one-escape).
For this use, include also three reserve starts within the
guarded region of each patch. Some finite region supports
each occurring change with these extra starts. The same
transport applies to that augmented condition. Indeed
if only finitely many centers had such witnesses of a
given bounded radius, sending to them would contradict
unimodularity. The choice of three starts is flexible.
The join of two such patches with remaining disjoint
escapes uses only 2-connectivity, one end and this
reserve property. In particular the simultaneous
three escapes outside the two patches can be obtained
using the reserve starts of the patch with fewer than
two deletions near it. At its intact guard one may
join a surviving escape to a surviving reserve ray,
bypassing the other patch on an intact guard.

Thus we can repeat each of finitely many changes having
gcd \(g\), adding them independently. A Bézout identity
split into positive and negative terms gives two totals
differing by \(g\) in each sufficiently repeated batch.
The resulting progression can be taken arbitrarily long.
For \(g=1\) keep the even entries after extending by
the links for the chosen boundary pair. For \(g=2\)
the block is bipartite by the odd-cycle escape argument
in [the parity discussion](one_end_marks.md#removing-the-extension-requirement-at-small-gcd).
This proves the boundary assertion by the same finite
puncture and collar construction as in the three-ray
proof.

Now take three pairwise disjoint such regions
\(Q_1,Q_2,Q_3\). They exist almost surely on this event
by the same bounded-radius mass transport applied to
the boundary property itself. Enclose them in any finite
2-connected subgraph \(W\) of \(B\), using finite ears
to cover their vertices and including their edges. For
**every two distinct vertices** \(u,v\) of \(W\), one
of the three regions misses both. Link \(u,v\) disjointly
to it within \(W\) and trim at first contacts. These
are distinct boundary sites of the chosen \(Q_i\) in
\(B\). In the bipartite case the extended runs have
parity given by the two colors at \(u,v\). Otherwise
start with step-one intervals of at least \(2m+2\)
terms on each \(Q_i\), keeping the even entries only
after the extension to \(u,v\). Thus \(W\) has the
desired runs between all pairs with parity the sum of
their assigned colors.

In particular there is no need to detect in the finite
graph which vertices were true boundary sites in \(B\).
Existence of this last \(W\) within some fixed distance
and order bound has probability bounded away from zero
by countable union. It is now a bounded ball test. In
the finite graphs take a short representative of the
specified parity and form a cycle \(Z\) by restoring
\(e\). Only \(o(n)\) sites off the enlarged deleted set
are on \(Z\). Their bounded-radius neighborhoods in the
graph off that set have size \(o(n)\) by uniform
integrability **there**. Thus \(W\) can be chosen disjoint
from \(Z\), even if \(Z\) contains high-degree hubs.
In the full skeleton take three disjoint links between
\(Z\) and \(W\) by 3-connectivity. All their entrances
are allowed. The [two equal labels](terminal_progressions.md#rerouting-with-a-fixed-parity)
give the required run, a contradiction.

It follows that marks occur almost surely and the
claimed alternatives hold. The case \(g=0\) already
has just two disjoint rays by the
[exact-link exhaustion](one_end_marks.md#other-possible-costs),
and all bivalents directly marked imply \(g=1,2\) by
the cited small-gcd test.

## Descent into finite groups

In fact one can require **uniformly bounded** groups
in the remaining obstruction, after possibly changing
where the uniform root is sampled. Here is a finite
lemma used for that change of root. The construction
uses three tracks as in
[the guarded rim argument](../shore_push/GuardedSeparatingRimCalibration.md),
with small steps furnished by separate bodies.

### A chain of separators with bodies on the side

In a finite 3-connected simple graph \(R\) let \(e=ab\)
and let \(Z\) be a cycle through \(e\). Use arbitrary
positive integer lengths off \(e\). Take connected
nested vertex sets
\[
               U_1\supset U_2\supset\cdots\supset U_d
\]
disjoint from \(Z\). Assume that all edges induced by
\(U_1\) are unit edges and that this subgraph is
square-free. In each \(U_j\) take a connected guard
\(G_j\) containing every site of \(U_j\) adjacent to
its exterior, with \(U_{j+1}\) disjoint from \(G_j\)
when present. At each \(1\le j<d\) suppose there is
also a connected body \(P_j\) of at least two vertices
in \(U_j-(G_j\cup U_{j+1})\) with exactly three distinct
neighbors outside the body in \(R\).

**Lemma.** For \(d\ge20(6m+1)\), there are \(m+1\)
simple \(a,b\) path lengths in steps of two in \(R-e\)
of the parity of \(Z-e\).

Each guard has at least three sites, since \(Z\) and
an interior side survive its deletion, except possibly
the final guard which will not be used. A path starting
outside \(U_j\) and meeting \(U_j\) meets \(G_j\)
on entry.

Use \(6m+1\) successive batches of twenty levels,
writing \(l=1,21,41,\ldots\) for the first index of a
batch. In \(U_l-U_{l+7}\) take a 2-connected subgraph
\(C\) containing the central guard \(G_{l+3}\).
Indeed, after any single deletion, any two surviving
vertices of that guard remain connected inside this
band. Start with a path in \(R\) and use an intact
guard among \(G_{l+1},G_{l+2}\) and another among
\(G_{l+4},G_{l+5}\) to bypass excursions beyond
them. For each guard replace the part between first
and last visits when a bypass is needed. The guards
are disjoint and each lies on the retained side of
the other. Thus all the central guard vertices belong
to one block of the band by its block-cut tree. This
block cannot be a bridge since the guard has at least
three sites. Write \(C_i\) for the resulting disjoint
2-connected subgraphs in order.

Between \(C_i,C_{i+1}\) choose three vertex-disjoint
paths by Menger, trimming to have no other visits to
either end subgraph. Write \(T\) for these three
tracks. They lie strictly between the two central
guards except possibly at their end sites. More
precisely their internal vertices lie in
\(U_{l+3}-U_{l+23}\), and avoid both central
guards, by the first-entry property in either
direction. Each track crosses every guard from
\(G_{l+7}\) through \(G_{l+19}\).
This ensures that interiors of different strips are
disjoint and that no interior meets any \(C_j\).

Use \(P=P_{l+13}\) and its three exterior neighbors,
called feet. All feet are in \(U_{l+13}\), since \(P\)
avoids the guard there. None is in \(U_{l+15}\), since
any neighbor in \(U_{l+14}\) must be on \(G_{l+14}\).
By the [three-foot lemma](two_mark_boundaries.md#a-three-foot-step)
at least two of the three unordered pairs admit a step
of one or two in path lengths through \(P\) between the
two feet, with all internal vertices in \(P\).
Indeed for every distinguished foot at least one
pair containing it does. Completing the feet to a
clique gives 3-connectivity by compressing excursions
in \(R\) after any two deletions. No edge of the
added clique is used.

We show there are two disjoint passages through the
strip, with their two end sites on each \(C_i,C_{i+1}\)
fixed, admitting this kind of step in **total length**.
Use the following routes to reach tracks from the feet.
They may be taken within \(U_{l+7}-U_{l+20}\).
Whenever connectivity to surviving tracks in \(R\)
is invoked after at most two deletions, use an intact
guard from \(G_{l+8},G_{l+9},G_{l+10}\) and another
from \(G_{l+16},G_{l+17},G_{l+18}\). At the first
hit of either intact guard one can continue in it
to the tracks, since each track meets it. This stays
within the stated band and avoids \(P\).

* If \(T\) misses \(P\), link the feet disjointly to
  distinct sites of \(T\), missing \(P\) and stopping
  at first contact with \(T\). For the Menger test
  after deleting at most two vertices, some surviving
  foot reaches a surviving track in \(R\). If the path
  visits \(P\), keep the part from its last exit,
  starting at a surviving foot. Apply the guard
  observation and then Menger in the band without
  \(P\). Trivial links are allowed. Take the two
  links belonging to a pair with a step. If they hit
  the same track, replace the section between hits
  by the passage through the body, and keep another
  track intact. If they hit different tracks, take
  the prefix of one, the passage, and the suffix of
  the other, keeping the third track intact.
* If \(T\) meets \(P\), only one track can do so,
  since each such track needs at least two feet.
  Take the foot \(u\) just before its first entry
  and \(v\) just after its last exit. Remove the open
  section between them, even if it includes a further
  visit to a foot. If \(u,v\) give a step, use it
  there with either untouched track. Otherwise both
  pairs involving the third foot \(w\) give steps.
  Join \(w\) to the remaining tracks or track pieces,
  avoiding \(u,v,P\), stopping at first contact.
  Indeed in \(R-\{u,v\}\) the body sees only \(w\),
  so a simple path from \(w\) to an intact track
  avoids the body. Use the same guard observation
  with the two deletions, since the removed track
  section might be long but each intact track still
  crosses every intervening guard. If the hit is
  on the retained prefix, take that prefix up to the
  hit, the connection and a \(w,v\) passage, followed
  by the retained suffix. A hit on the retained suffix
  works with a \(u,w\) passage and the retained prefix.
  In either case keep an intact companion. For a hit
  on an intact track, use the retained prefix and a
  \(u,w\) passage, continuing to the hit and along the
  intact track to its far end. The third track serves
  as companion.

In each case the same exterior paths work for both
variants. There are no repeated vertices, since the
body interiors are private and the links from the
feet stop at first contact.

### Preserving the parity of the prescribed cycle

Concatenate the chosen two-track passages at each
intermediate \(C_i\) by two disjoint paths inside it
between the two pairs of sites, with pairing free,
by 2-connectivity. Trivial connections at common
sites work as usual. For a segment from \(C_i\) to
\(C_j\) of at least \(2m\) strips, its two-passage
total has at least \(m\) independent increments of
two by pairing increments of one and taking increments
of two singly. Fix the shorter options for the baseline.
The two sites on either end are fixed throughout.

Take the four indices \(1,2m+1,4m+1,6m+1\). We will use
a segment between two of them. For its first end,
link \(Z\) to \(C_i\) by three disjoint paths with
no internal visits to either. These paths avoid the
subsequent strips and guards, since they approach the
central guard from outside and stop at first contact
with \(C_i\). For any pair of hits, two disjoint
paths within \(C_i\) join them to the two starting
sites of the selected segment. At \(C_j\) close the
two passages with a single simple path between their
ends. This constructs an ear of \(Z\) that can
replace the portion of \(Z-e\) between the two chosen
contacts. All increments are retained.

If any of the last three subgraphs is nonbipartite,
use it as \(C_j\) and the first as \(C_i\). At the
final end both closing parities are possible by
linking to an odd cycle and using either arc.

Otherwise use just the last three, and fix bipartition
colors on each. Between two of them let the phase be
the parity of the two-passage baseline total, including
all intermediate connectors, plus the sum of the
four colors at the ends. Phases add across the middle
one, since the parity of its two connectors is the
sum of its four colors, with multiplicity. Thus some
pair has phase zero. Use that segment. The whole ear
between any two hits on \(C_i\), before adding its
links back to \(Z\), has baseline parity equal to
the sum of the two hit colors. Assign each of the
three links the parity of its length plus the color
of its hit plus the length along \(Z-e\) from \(a\)
to its contact. Two links have the same label, so
the baseline ear with those links preserves parity.
Variations by two preserve it as well. This proves
the lemma.

### Choosing the layers recursively

Retain the failure sequence and the short cycles
\(Z_i\) through the prescribed edges from the
rerouting argument. At the initial step sample off
the hubs, including all of \(Z_i\) and all exceptional
endpoints among the deleted sites. At later steps we
will be inside connected induced sets \(U_i\) of orders
\(u_i\to\infty\) off \(Z_i\) and all exceptional endpoints,
with at most four edges leaving \(U_i\).

Each such \(U_i\) has intrinsic diameter \(o(u_i)\).
Use the uniform layer proof above within \(U_i\),
without deleting any sites. The at most four endpoints
with exterior neighbors affect only vanishingly many
windows. There are no marks, so the unmarked strip
contradiction applies directly. Join all these endpoints
inside \(U_i\) by a connected guard \(G_i\) of size
\(o(u_i)\), using at most three shortest paths.
For the marked uniform root law on \(U_i\) include
\(G_i\) among the deleted vertices and use the slow
degree threshold within \(U_i\).

The same necessary conditions on the limit hold at
each such step. The few boundary endpoints are initial
damage in the fragmentation theorem. All other sites
retain their full stars in \(R_i\) before the deletions,
so the finite-trap argument on the unmarked event still
holds. Any finite region \(W\) supplied by the all-pairs
argument is already disjoint from \(Z_i\). Its three
links to \(Z_i\) are taken in the full \(R_i\), so
we do not require connectivity beyond that of \(U_i\)
for the sampling step.

Consider a nonempty component \(P\) off the infinite
block in the limit. It is finite and has just one
attachment \(x\) in the block. It contains at least
two marks. Indeed otherwise a finite occurrence with
all incidences specified would be separated from the
rest of \(R_i\) by \(x\) and at most one deleted site.
The marks record single lost incidences, by the packing
test. At the initial step all exceptional endpoints
were deleted. At later steps the guard contains all
boundary endpoints. Thus these incidence assertions
use the full host.

There are at most two marks in \(P\) by the
[one-contact comparison](apex_limit.md#finite-sides-and-the-number-of-ends).
Moreover there are at most two edges from \(P\) to
\(x\). Otherwise use \(P\), \(x\), all incidences
between them and a fresh apex adjacent to both marked
sites. Only the apex can be bivalent, a forbidden
comparison by apex exclusion. Thus \(P\) has at least
two vertices, at most four exterior incidences and
in every corresponding finite occurrence exactly three
distinct exterior neighbors. The two deleted neighbors
must be different by 3-connectivity. These properties
are detected from the finite description of the body
and its attachment, with the last distinctness supplied
in the host.

If component orders in the finite groups have unbounded
support, choose two such occurrences with disjoint
bodies, one of order tending to infinity. More explicitly,
for each fixed threshold \(s\) some bounded pattern has
positive probability of occurring at bounded distance
from the root with the body of order at least \(s\).
In the approximants there are linearly many potential
roots. Throughout these finite occurrence tests discard
the fixed-radius neighborhood off the hubs of all sites
with multiple lost incidences. This has vanishing density
by the power-two packing at length two and uniform
integrability of retained degrees. Thus the single mark
per site really does record the full loss at each site
of any selected occurrence. Each one chosen pattern excludes only a vanishing
fraction of roots by the bounded-radius neighborhood
estimate in the graph off the deleted sites. Thus two
disjoint occurrences exist. Take a diagonal subsequence
with \(s\to\infty\). The body of one occurrence is
the next \(U_i\), and, except at the initial step,
keep the other as the side body in the current layer.
Both avoid the current guard. The orders and probabilities
need no uniformity in the successive extractions.

If this continues for arbitrarily many fixed steps,
take \(20(6m+1)\) layers. Their guards, bodies and
nesting meet the finite lemma in the full skeleton.
The resulting paths contradict failure. At some
finite step therefore the component orders in the
finite groups must have bounded support. There is
at most one such component per base by the same
one-contact bound applied to their union with the
base. The order bound holds everywhere almost surely,
by countable union over distances from the root.

Consequently the remaining obstruction can be required
to have uniformly bounded groups, although the bound
can depend on the subsequence. The proof uses neither
a bound on the orders of the intermediate guards nor
any repeated congruence of their path lengths.
