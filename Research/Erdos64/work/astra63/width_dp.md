# Sharp bounds with two bivalent vertices and bounds for prefixes

**Computer-assisted theorem.** In a finite nonempty simple undirected graph
of minimum degree at least two with at most two bivalent vertices, a
physical simple dyadic cycle of length at most eight exists at pathwidth
at most three. At pathwidth at most four the corresponding bound is
sixteen. Both bounds are best possible. Neither the mutual distance of
the defects nor the width after adding an edge between them is restricted.
In particular any specified edge can be avoided at minimum degree three
at these widths, by deleting the edge. A disconnected graph is allowed.

We also recover the ordinary minimum-degree-three bound sixteen at
pathwidth five in [the older research log](../../outputs/ResearchLog.txt).
That search used different state conventions. We get the following
more detailed local version.

Let \(v_1,\ldots,v_k\) be distinct vertices in **any** finite simple graph.
Require at most \(p\) neighbors outside each prefix of this list, counting
distinct vertices external to the prefix, including later list members.
All listed vertices have degree at least three, except for exactly
\(f\) of degree two. Put \(s=|N(\{v_1,\ldots,v_k\})|\) counting
external sites only. If \(k>0\) and the edges incident to the list
contain no simple 4-, 8- or 16-cycle, then the following upper bounds
on \(k\) hold. A dash means impossibility.

| p | f | s = 0 | 1 | 2 | 3 | 4 | 5 |
|--:|--:|--:|--:|--:|--:|--:|--:|
|4|0|–|–|–|8|15|–|
|4|1|–|–|15|23|30|–|
|5|0|–|–|–|15|23|30|

In particular every nonempty part with at most two external neighbors
in a putative counterexample to #64 needs a prefix with at least six
external neighbors in **every** ordering. The same holds after removing
any other edges that preserve the required degrees on the list. The
prefix hypothesis is essential to the calculation.

## Normalization

Use a bag of \(p\) sites, initially isolated. At each step introduce
one more isolated site, forget one of the \(p+1\), possibly the new one,
and immediately before forgetting it add an arbitrary subset of its
possible edges to the other bag sites. This makes no repeated edge.
The bag left behind has no internal edges. The first \(p\) sites
are the first \(p\) introductions in the order below.

For the local version retain only the listed sites, their external
neighbors, and the edges incident to the list. Append \(p-s\) isolated
sites to this graph as padding. Order introductions by first need,
when a site is forgotten or a neighbor is forgotten, whichever comes
first. At step \(t\) the number needed to date is exactly \(t\) plus
the size of the external neighborhood of the first \(t\) sites.
Consequently introducing through position \(p+t\) by that step suffices,
and we forget exactly the prescribed list in order. Every remaining
neighbor is available. At the end the positive degrees in the bag give
exactly the final support.

For a complete width-\(p\) graph use its ordinary interval representation
with bag size at most \(p+1\), introducing before forgetting within a bag.
The original forget order satisfies the prefix condition since each
external neighbor remains active just after forgetting its neighbor,
and until it is itself forgotten. We may also retain the original
introduction order and introduce through position \(p+t\) by forget
\(t\), appending \(p\) padding sites after all real introductions.
This works because at most \(p+t\) sites had been introduced at the
original forget. Introducing earlier never loses a needed overlap.

## Exact state and transitions

[The forward program](width_dp.cpp) stores the number of forgotten
bivalent vertices and each active degree capped at three. Every
forgotten vertex has all its edges, so its degree is checked just
once. Also store all systems of vertex-disjoint simple positive-length
paths with active endpoints. The descriptor is the matching of their
endpoints and the set of active sites internal to the paths. The row
stores the set of possible **total** lengths below the length bound
\(D\), one bit per length. Include the empty system with total zero.
The runs use full rank \(\lfloor p/2\rfloor\). No system with more
paths is possible. All old edges have a forgotten endpoint.

Any new cycle must use one or two of the just added edges at the
forgotten site \(u\). Removing them leaves **one** old path with
the corresponding endpoints. With two new edges, \(u\) must be
unused in that old path. With one, it is one end. The code checks
exactly these closures by adding one or two to an old length in
a rank-one row and testing against the forbidden set. This excludes
counting the edges of a separate path as part of the cycle.

For new open path systems, remove the newly used edges and discard
isolated vertices. All remaining path ends were active. Conversely:

* Using no new edge allows any old row except one ending at \(u\).
* One new edge extends a path ending at \(u\) to an unused site or
  joins it to a distinct path at an endpoint.
* Two new edges require \(u\) unused and make a path of length two
  between two unused sites, extend a path, or join two distinct paths.

No internal site can be reused. Joining mates is the closure test
above. The surviving matching and internal set are updated, \(u\)
removed, the extra slot moved to its place if necessary, and the
total increased by the number of new edges. These operations use
old paths as wholes. Thus the total suffices even if individual
lengths for a simultaneous choice are unknown. As lengths never
decrease, truncation loses no tested cycle. The transition is exact.

Canonicalization sorts by degree and the sorted single-path masks
with empty internal set, then minimizes over ties. All degrees,
internal sets and matched ends use the same bijection. The resulting
quotient admits every future operation upon renaming. Positive
acceptance needs at least one step, no active degree one, and at
most the allowed number of bivalents including the active ones.
Isolated active sites may be dropped. Breadth-first closure proves
nonacceptance at all orders. Where the reachable graph is a DAG,
a topological pass counts the longest possible path to each state,
one forgotten vertex per step. This gives the prefix table above.

## The two-sided test at width four

[The second program](width_join.cpp) first completes the search with
at most one forgotten bivalent, checking acceptance with two allowed
overall. It stores also all distinct first successors at which the
second is forgotten. Take the cut immediately after this event.
If the graph has fewer than two defects, forgetting all real sites
is already covered by the first part.

Everything still to be added lies on the surviving bag and unseen
vertices, all of the latter having final degree at least three.
The unseen part, excluding edges entirely in the bag, is a state
of the **same forward search with zero defects**, up to a permutation.
Indeed for \(n\) real vertices if \(t<n-p\), reverse the steps
from \(n-p\) back through \(t+1\). Start with the last \(p\)
real survivors at time \(n-p\) as isolated. At each reversed step
introduce the originally forgotten site and forget the originally
introduced one. This works also when they coincide. The sites now
forgotten are exactly the previously unseen sites. They have no
neighbors in the left interior. Every edge touching such a site
can be added at its first forget in this reverse order by interval
overlap. If \(t\ge n-p\), the empty right state suffices.

Add any subset of the six possible bag edges on the right, checking
cycles and updating paths by the same one-edge matching rule, now
without forgetting either endpoint. Take all relative labelings.
The sum of capped degrees at each slot must be zero or at least
three. There is no remaining budget for a bivalent.

A crossing simple cycle cuts into a disjoint path family on each
side with the same endpoint set, no common internal site, and a
connected union of the two endpoint matchings. Conversely these
conditions give one physical simple cycle of the sum of the totals,
since the interiors outside the bag are disjoint. For four slots
the possibilities are one pair or two **different** perfect
matchings on all four slots. The bitsets in the program just index
right states ruled out by each individual left degree or realized
left path row and length. An empty set after all exclusions rules
out that cut. All 143,030 cuts close against 8,338 labeled right
states. No dominance pruning is used.

## Replay and controls

From this directory run `bash width_check.sh` with a C++20 compiler
named `g++` and Python 3.10+. See [full receipt](width_receipt.txt).
All state budgets must finish with CLOSED. [Direct tests](width_test.cpp)
enumerate simple physical paths, disjoint pairs and cycles in samples,
including all 24 relabelings, edge insertions and joined graphs. They
test crossing detection separately from the degree condition. Inspecting
a spurious accepted join revealed an inverse relabeling error during
development. The tests cover that failure mode. All earlier C++
counts were discarded. The [independent Python search](width_reference.py)
instead adds edges at introduction. It completes width three and
reconstructs two sharpness examples by actual edges, enumerating
their cycles directly. The Python width-four through-sixteen search
was resource-limited, so the width-four upper bound rests on the C++
closure and the proof of its coverage.
