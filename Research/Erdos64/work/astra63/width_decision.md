# A terminating decision procedure at any fixed pathwidth

**Proposed written theorem.** For integer \(p\ge0\) let \(T(p)\)
assert that every finite nonempty simple graph of pathwidth at
most \(p\), minimum degree at least two, with at most two vertices
of degree two, has a simple dyadic cycle (length \(4,8,16,\ldots\)).
No condition on triangles, connectivity or maximum degree is imposed.

There is an algorithm which, given \(p\), terminates with either

* an explicit graph refuting \(T(p)\), or
* an integer \(b\) certifying \(T(p)\) with the stronger conclusion
  that a length at most \(b\) always suffices.

The assertion \(T(p)\) implies the original Erdős–Gyárfás conclusion
on graphs of pathwidth at most \(p\). A refutation with exactly two
bivalent vertices need not refute #64. With at most one, it does,
by [gluing](terminal_comparison.md#exact-reduction). This is a
decidability result. There is no claim here of practical running
time, an executed decision at arbitrary \(p\), or a bound independent
of \(p\).

## Reduction without increasing width

For the extraction compare [the three-connected core](../shore_push/ThreeConnectedEdgeExtraction.md).
Choose a nonempty set of vertices avoiding both possible defects and
having at most two external neighbors. All vertices of degree at least
three give an initial choice, since there are at most two defects
and a simple graph of minimum degree two has at least three vertices.
Minimize the set by inclusion. Retain it and its external neighbors
with all induced edges, giving \(J\). Completing those external
neighbors to a clique gives \(K\), adding at most one edge. There
are at least four vertices as every chosen vertex retains at least
three neighbors.

The graph \(K\) is 3-connected. Upon deletion of at most two sites,
any disconnection leaves a nonempty component missing the surviving
external neighbors, since these form a clique. It is contained in
the chosen set, with external neighbors only among the deleted
sites even in the original graph. It cannot equal the entire
chosen set since a different component survives and every external
neighbor had a link into the chosen set. This contradicts minimality.
Thus \(J\) itself has minimum degree at least two with at most two
bivalents. We keep **the decomposition of \(J\)**, a subgraph of
the input. No width bound on \(K\) is needed.

## The width of the local comparisons

Suppose \(T(p)\) is true but no uniform bound exists. Extract \(J\)
as above from examples excluding dyadic lengths through successive
bounds tending to infinity. Their extracted orders tend to infinity,
or the extracted graphs themselves contradict \(T(p)\).
Use the [active corridor argument](active_corridor.md) with
two refinements.

1. Use \(J\) for all physical paths, cycles, marks, minor counts,
   decompositions and comparisons. Put the ends of the added edge,
   if any, in \(Z\) in addition to the degree-tail set. Thus every
   ordinary vertex has degree at least three in \(J\). Finite
   separation contradictions are in \(K\), where the only possible
   added edge has both ends in \(Z\). A finite ordinary piece claimed
   to be trapped after deletions has lost no possible exit by this
   convention. If any exceptional endpoint is used as an actual hub,
   use its spokes in \(J\) only. The final bulk descent requires
   connectivity for the initial component count, and \(J\) is
   connected since removing one edge from a 3-connected graph
   preserves connectivity.
2. Take the introduction/forgetting decomposition of **all of \(J\)**
   of width at most \(p\) and erase the hub slots while keeping the
   same clock. The \(o(n)\) hub steps become blank. The stationary
   process and incidence estimates are unchanged. In any fixed
   window about a uniform step the probability of even one hub
   introduction or forgetting tends to zero, since there are at
   most \(2|Z|\) such steps. Consequently in any fixed window of
   positive limiting probability we can realize the prescribed
   ordinary data with all occupied hub slots permanent throughout
   that window.

All local comparisons in the proof use a finite ordinary subgraph
and optionally the single formal vertex \(z\) at some of its marks.
The additional pair identification, when used, is always with
\(z\). This includes the branch comparison, the boundary-degree
argument and the spare-arm comparison. If the formal vertex is
used, enclose the entire intervals of all ordinary sites involved
and at least one participating mark in a finite window. The edge
of that mark to an actual hub needs an overlapping bag, so some
hub slot is occupied **throughout** the chosen realization of the
window. Thus the ordinary data use at most \(p\) slots at each step
in it. Add \(z\) throughout, using just that one freed slot.
This keeps width at most \(p\). If an ordinary vertex is identified
with \(z\), delete its interval and keep the full interval for the
merger. Every retained or inherited incidence has a common bag.
Deleting sites or edges costs nothing. If \(z\) is unused simply
restrict the original decomposition.

Hence every comparison yielding a dyadic-free graph with at most
one bivalent vertex and all other degrees at least three contradicts
\(T(p)\) itself. This supplies precisely the comparison exclusions
used in the proof, without any minimization within a wrong class.
The active argument rules out a positive fraction of ordinary sites
adjacent to hubs, and its [final descent](pathwidth_hubs.md#returning-to-3-connectivity)
rules out the sequence. In that descent the stationary layer inputs
still transfer to \(K\), since the windows avoid all hub contacts.
This proves the existence of a uniform bound when \(T(p)\) holds.

## Finite decisions and termination

For each integer \(b\ge4\) it is decidable whether there is any
input of the indicated class avoiding all required lengths at
most \(b\), irrespective of order. Here are explicit automaton
instructions to avoid relying on a graph logic oracle.

Encode a word on \(p+1\) named slots. Start and finish empty.
Introduce a vertex into a free slot, specifying exactly the subset
of active slots to which it is adjacent, or forget the vertex at an
occupied slot. Reject other operations. Each word gives a graph
of the required width and each graph of that width has such a word.
Use its vertex intervals, break ties by introducing before forgetting
at a bag, and record each edge at introduction of its later endpoint.
This ensures simplicity, respects interval overlaps and does not
force any extra edges.

First-order conditions on the resulting graph compile into finite
automata on these words. A vertex variable is a bit track with a
unique one at an introduction. Equality means simultaneous bits.
Adjacency is checked at the later introduction by remembering
whether the earlier named vertex is still active, its slot if so,
and testing the neighbor subset. Track validity and these tests
are finite. Use product, complement relative to well-formed tracks,
and existential projection of a track with determinization to
implement Boolean operations and quantifiers. Minimum degree two
and at most two bivalents are first-order conditions, using distinct
neighbor witnesses and excluding three distinct vertices of degree
two. Require at least one vertex. To test a cycle of each required
length through \(b\), quantify that many pairwise distinct vertices
and require adjacency in cyclic order, with no chord restrictions.
Negate these existence tests. Reachability of an accepting state
in the finite automaton decides the bounded-length question, with
a finite closed reachable set as a checkable certificate of emptiness.

Increase \(b\) by one starting at four. If this automaton has empty
language, report the bound. Also test every well-formed word of
at most \(2b\) steps with the same restrictions. An accepted word
there has order at most \(b\), hence is a genuine counterexample to
\(T(p)\). Either stopping test is sound. If \(T(p)\) is false, the
second test eventually finds a witness. If true, the first test
eventually succeeds by the preceding argument. No state cutoff
or assertion about an infinite list of cycle lengths is hidden
in a finite automaton.

## A stronger alternative for graphs with a possible missing edge

There is a terminating algorithm for the following related task,
even without assuming \(T(p)\). Either it produces a genuine
counterexample to #64 of pathwidth at most \(p\), or it lists
**all**, up to isomorphism, dyadic-free graphs \(J\) of width at
most \(p\) that are 3-connected or become 3-connected upon adding
one edge. In the list outcome it also gives an order and length
bound \(b\) such that all larger such graphs have a dyadic of
length at most \(b\). The list may include graphs with exactly
two defects.

To see this, in the preceding contradiction argument for large
\(J\) assume only the absence of a minimum-degree-three
counterexample at width at most \(p\). We claim all the
one-defect comparisons that are actually needed can be made at
width at most \(p-1\). This is sufficient. From a one-defect
example at width \(p-1\) glue two copies at the bivalent site,
extend its interval throughout each decomposition and concatenate.
The increase in width is at most one, the minimum degree is at
least three, and no simple cycle crosses the gluing vertex.
The no-defect case needs no gluing.

Keep the hub occupancy count in the finite alphabet of the
stationary process. It is almost surely constant over all
integer steps, since any fixed window sees no hub change with
probability tending to one. Condition on that count.

* At count at least two, every ordinary window uses at most
  \(p-1\) slots. Adding one full interval for the merger
  gives width at most \(p-1\), including when the merger
  absorbs one ordinary vertex. This also covers comparisons
  without a formal vertex.
* At count zero or one, no finite ordinary component or
  nonempty finite piece behind a single ordinary vertex is
  possible. Enclose every relevant interval in one window
  without hub changes. Every ordinary spoke there goes to
  the **same actual hub** if there are spokes at all.
  Removing that hub and the ordinary separator would isolate
  the piece in \(K\), contrary to 3-connectivity. This is true
  whether or not that hub is an endpoint of the added edge.
  Thus the argument of [pathwidth_hubs](pathwidth_hubs.md)
  excludes marks directly. It uses no minimum-order comparison.

This proves mark sparsity in both cases. The final bulk descent
is unchanged. In particular, in the absence of a width-\(p\)
counterexample to #64 there cannot be a sequence of these \(J\)
of orders tending to infinity avoiding dyadics through lengths
tending to infinity.

Dovetail direct search for a width-\(p\) counterexample to #64
with tests for emptiness at bounds \(b\) on **orders above \(b\)**
in the indicated class \(J\). The word test handles connectivity
as well. Require at least four vertices for 3-connectivity. Encode an arbitrary vertex subset by a bit at each
introduction and use projection for its quantifier. A disconnected
remainder after deleting up to two vertices has a nonempty proper
subset of the surviving vertices with no crossing edge. To allow
the added edge quantify its two distinct endpoints and augment
adjacency just in the connectivity test. This gives a finite
automaton. When emptiness holds, enumerate all words of at most
\(2b\) steps to obtain the list, identifying isomorphism by finite
permutation tests. If a full counterexample exists the direct
search eventually finds one unless the list was obtained first.
Either outcome is valid.

Thus at any fixed width, even for arbitrary degrees, there is
a procedure to obtain a full counterexample or reduce the original
question to hosts with **bounded physical terminal pieces**. Indeed
any hypothetical width-\(p\) counterexample must contain one of
the listed graphs by the extraction, with no extra incidences at
its nonboundary sites. If all listed graphs have two defects, the
two missing incidences must still be supplied in the larger graph.
No assertion that arbitrary assemblies can be decided or have a
dyadic cycle is made.
