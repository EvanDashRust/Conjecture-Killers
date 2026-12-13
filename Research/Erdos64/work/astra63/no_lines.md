# No linear packing of long paths under two local tests

A dyadic is a power of two at least four. All graphs are
simple undirected, all paths and cycles simple in the
physical graph.

**Theorem.** Fix any \(\eta>0\). There exist a positive
\(\epsilon\) and integers \(B,L\) with the following property.
Let \(G\) be finite 2-connected, dyadic-free, with at most
\(\epsilon |G|\) bivalent sites. Assume both
[local tests](short_forests.md) through order \(B\).

* No nonempty dyadic-free graph of order at most \(B\)
  and minimum degree at least two with at most one bivalent
  becomes a subgraph of \(G\) on deleting at most two sites.
* Each 2-connected subgraph of order at most \(B\) with
  exactly two contacts and all noncontacts of degree at
  least three inside it has contact path lengths of
  maximum at least twice minimum plus two, with gcd one
  of their differences. Contacts are sites incident to
  edges outside this subgraph.

Then **every** vertex-disjoint collection of paths and
cycles each of length at least \(L\) covers less than
\(\eta |G|\) sites. No bound on the maximum degree and
no girth hypothesis are needed. The constants are
ineffective here.

In particular at sufficiently large one-defect minimum
order \(N\), every path or cycle occupies less than any
prescribed fraction of \(N\). The comparison that licenses
the second test at such an order uses the
[computer-assisted margin](two_link_sites.md#the-density-bound-on-each-cycle).
The theorem with explicit tests uses the written arguments.
This extends the [bounded-degree three-connected
case](../shore_push/InvariantLinePackingAlternative.md) to
the stated hypotheses and makes the linear-path regime of
[the gap theorem](path_mesh.md) impossible asymptotically.
It does not exclude a finite minimum or cycles of
unbounded but sublinear lengths.

## Passage to a stationary system of lines

Suppose otherwise. Take \(\epsilon=1/i\) and \(B=L=i\).
We get orders \(n\to\infty\), with \(o(n)\) bivalents
and at least \(\eta n\) covered sites. Break one edge
of each packed cycle. Orient each resulting path arbitrarily.
There are \(o(n)\) endpoints. Use the marked uniform-root
limit [off an enlarged set](unique_block.md), initially
deleting all bivalents and path endpoints. Carry the
directed path edges as extra decorations. The surviving
neighbors **along the paths** of deleted path sites have
vanishing root probability even in fixed neighborhoods,
by uniform integrability off the deletion and only two
path incidences per deleted site. Thus the path sites in
a limit component lie on vertex-disjoint oriented double
rays, called lines. The probability of a line root is
at least \(\eta\).

The first test includes all family 3 comparisons, so the
residual sequence is [edge-hyperfinite](hyperfinite.md).
Keep, for each fixed integer \(j\), an edge set of size
at most \(n/j\) whose deletion bounds all component orders
by a constant depending only on \(j\). Pass diagonally
with the countably many extra binary edge labels. This
does not alter the earlier conclusions, as one can always
forget labels. Each bound carries to the limit since any
violation is witnessed by a finite connected subgraph.
The expected incident deletion counts are at most \(2/j\)
by truncation. The decorated limit is unimodular as usual,
first testing at bounded distances and sizes with finitely
many labels and then taking the generated sigma field.

By the [marked line exclusion](local_reservoir.md#the-line-event-cannot-have-marks)
a component with a line is unmarked. Only the stationary
system of directed lines is used there, so the proof
applies verbatim to this packing. It gives a double chain
or a one-ended 2-connected graph of minimum degree three.
The [ball packing theorem](no_chains.md) rules out the
double chain. Condition on having a line somewhere, an
invariant event of positive probability. This costs at
most a fixed factor in the expected deletion counts.
Now [the invariant system exclusion](diffuse_unbounded.md)
gives a contradiction.

For clarity, in the last exclusion the
[metric argument](line_speed.md) gives positive line speed
and rules out any invariant finite nonempty subfamily.
Thinning the other lines then leaves private changes on
enough of the retained lines. Metric speed gives a power
saving in the number of contacts of the same partner
in each long segment. Hence some **finite simple** graph
on segments has average degree growing polynomially in
the segment length. The balanced subdivision input here
is [Luan, Tang, Wang and Yang, Theorem 1.2, page 2](https://arxiv.org/pdf/2204.12012v2#page=2)
of the February 20, 2023 version. Its order is at least
a constant times the square root of the average degree
for sufficiently large average degree, with one common
edge length. This permits simultaneous choice of a narrow
weight range and even total parity. The resulting cycle
lifts by disjoint physical passages. The
[separate recurrent argument](recurrent_speed.md)
is an additional check on the case of a positive-density
partner, independent of the finite component deletions.
