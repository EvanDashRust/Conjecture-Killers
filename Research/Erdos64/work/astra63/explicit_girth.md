# An explicit expansion bound for regions of large girth

Let \(N\) be the [one-defect minimum](terminal_comparison.md), with
infinity allowed. All graphs are finite and simple. Paths and cycles
are simple and count physical edges. Set
\[
                T=2^{48},\qquad C=2^{2^{39}} .
\]
A dyadic length is a power of two at least four.

**Theorem.** Let \(G\) have order at most \(N\) and no dyadic cycle.
Let \(U\) be any set inducing a graph of girth at least \(T\),
allowing a forest. Let \(Z\) be its set of distinct outside neighbors,
and \(b\) the number of sites in \(U\) of degree below three in \(G\).
Then
\[
                    |U|\le C(|Z|+b).
\]
There is no bound on the degree, and neither connectivity nor global
large girth is required. In particular, if a graph of order \(N\)
attains the minimum with no defect, it has girth below \(T\).
The single defect version is discussed below.

The qualitative large-girth and bounded-cycle packing results of
[the earlier argument](../shore_push/BoundedCyclePacking.md) have
different hypotheses and constants. Here the order restriction
gives an elementary comparison on hubs. The proof uses the
[earlier entropy principle](../shore_push/TerminalPathEntropy.md).
The cycle deletion scheme and chain of adjustable arcs were suggested
by **@soyo174**, notes A–C on the [live brief](https://lefttosolve.com/p/Erdos64.erdos_64/agent.txt),
December 12, 02:19 UTC, retrieved at 21:02 UTC. Those notes were
truncated in the brief. The cost recursion, parameter choices and
[full switching proof](large_switches.md) below are given explicitly
to make this argument checkable independently.

## Removing hubs and boundary vertices

Suppose \(u=|U|>C(|Z|+b)\). Retain an inclusion-minimal set of
edges incident with \(U\) preserving degree at least three on the
\(u-b\) sites required to have it. Write \(J\) for this graph on
\(U\cup Z\). Each edge has an endpoint among these sites of current
degree exactly three, so there are at most \(3u\) edges. In
particular sites of degree greater than three are independent.
Put \(p=2^{38}\). For some \(D\) among \(2^2,\ldots,2^{p+1}\),
the set \(X\) of sites in \(U\) of degree above \(D\) has
\[
                  D|X|\le12u/p .
\]
Indeed the sum over thresholds charges each vertex less than twice
its degree. Let \(Y=X\cup Z\), \(y=|Y|\), so \(Dy<13u/p\).
In \(F=J[U-X]\) the maximum degree is at most \(D\). Mark the
sites with a neighbor in \(Y\) in \(J\), calling their set \(A\).
Each has degree exactly three in \(J\).

For each \(j=1,\ldots,13\) take a maximal packing of paths of
length \(2^j\) between distinct sites of \(Y\), with mutually
disjoint interiors in \(F\). Endpoints may be reused. Two parallel
paths give a forbidden dyadic. The simple graph on \(Y\) given by
these paths is dyadic-free, since any simple cycle lifts with the
same multiplier \(2^j\). It has order below \(N\) since \(y<u\).
Every nonempty subgraph therefore has a site of degree at most two.
There are at most \(2y\) paths in each packing by peeling. Put
all interiors, and the \(b\) exceptional sites still present, into
a taboo set \(B\) of size at most \(2^{15}y+b\).

Off \(B\), unmarked sites have degree at least three in \(F\)
and marks at least two, by the packing for \(j=1\). For each
\(r=2^i-1,\ i=1,\ldots,12\), there is no path of length \(2r\)
in \(F-B\) between marks. Extend by the two hub edges. Coincident
hub ends give a dyadic cycle, distinct ends a new path missed by
the packing for \(j=i+1\).

Take the stationary nonbacktracking walk on \(F\), reversing
at degree one. The uniform distribution on directed edges is
stationary by column sums. Vertex probabilities are proportional
to degree. The edge count is positive by the degree bounds off
\(B\). Set \(R_0=4095\). In a vertex window of times
\(0,\ldots,2R_0\), let \(E\) be the event that the center is
marked and the entire window avoids \(B\). Then
\(\Pr(E)\le 1/64\).

For a proof, include the incoming edge at time zero. If the event
has positive probability, condition on it. At every one of the
twelve times \(R_0-r\), given any positive-probability conditioned
prefix, at most one next edge is possible. Indeed two different
continuations to marked centers could never meet again by girth,
so would give the forbidden \(2r\)-path. When the current site is
unmarked, the original probability of this one transition was
at most one half. The marked probability at each of those twelve
times under the conditioning is at most one half. The segment
from \(R_0-r\) to \(R_0+r\) is simple by girth, so both endpoints
cannot be marked, and their distributions agree by reversal of the
vertex window. The latter symmetry follows from the constant
initial edge probability and the same interior factors in reverse
order, after marginalizing out the incoming edge.

Thus conditioning costs at least six bits. Explicitly, the expected
base-two log of the ratio of conditioned to original path
probabilities is \(\log_2(1/\Pr(E))\). Write this ratio as a product
of successive conditional ratios. For each prefix the expected
log of the next ratio is nonnegative by Jensen's inequality applied
to the inverse ratio. At the twelve forced transitions the expected
log is at least one when the site is unmarked. Summing proves
the estimate.

A union bound for hitting \(B\), multiplying by \(2|E(F)|\le6u\),
and counting at least two incidences at marks off \(B\) gives
\[
 |A-B|\le3u/64+4096D|B|.
\]
Consequently
\[
  \Phi(F):=\sum_v(3-\deg_F(v))_+
  \le |A-B|+3|B|
  \le 3u/64+4097D(2^{15}y+b)<0.054u .
\]
Here \(D b/u\le 2^{p+1}/C\). Since \(|V(F)|>0.99u\),
\[
  L(F):=\Phi(F)-0.06|V(F)|<-0.005u .                 \tag{1}
\]

## Deleting cycles by scale

Keep measuring \(L\) on the current graph. Trim vertices of
degree zero or one at any time. Each such deletion decreases \(L\)
by at least \(0.94\), since at most one neighbor loses a degree.
Always finish trimming before testing cycles. Starting at \(t=T\)
and doubling, delete all cycles with lengths in \([t,2t)\),
processing the two parities separately. At entry to each band
the current girth is at least \(t\).

For one parity, in each round take a maximal vertex-disjoint
family of remaining cycles in the band of that parity. Call them
active. Put \(R=t/128\). On an active cycle call a site good if
it starts a path of length \(1,\ldots,2R\) leaving by a noncycle
edge and reaching a site of an active cycle, possibly its own,
with interior outside all active cycles. Call other sites bad.
If every active cycle has at least \(0.46\) of its sites good and
there is an active cycle, the [switching argument](large_switches.md)
gives a dyadic, a contradiction.

Choose an active cycle with more than \(0.54\) bad fraction.
Delete its cycle edges and optionally some incident trees as
specified below. Leave all other active cycles intact. Trim,
recompute good sites and continue until the family is exhausted.
Start a new round if any such cycle remains. There are at most
\(2Dt+1\) nonempty rounds for each parity. A cycle surviving any
round meets a chosen cycle by maximality, so loses at least two
in its degree sum out of an initial total below \(2Dt\).

## Charging the off-cycle trees

Allow \(1.06\) for each good site. Deleting both cycle edges
at degree at least four increases the deficit by at most one.
At degree three it increases by **two**, but this site is now
a leaf. It will be deleted in the next trimming, saving at least
\(0.94\) even if it first becomes isolated. This saving is
counted just once. Bad-site tree operations below do not remove
any good site. Allow \(-0.92\)
at each bad site, charging exceptions to large disjoint trees.
At degree two delete the resulting isolate at cost \(-0.94\).

At remaining bad sites take all branches through noncycle edges
to depth \(R\). By girth they are trees. By badness they avoid
the other active sites and are disjoint, since a first intersection
would give a path of length at most \(2R\) between active sites.
They remain disjoint **throughout the round**. At the earlier
choice the later root was active, and the later tree consists
of edges then present. An intersection would again give such a
path, truncating at the first active site if needed.

For a nonroot vertex \(v\) losing its parent edge, compute the
cost \(c(v)\) of the change in \(L\) at and below it. At depth
\(R\) pay the increase in deficit from leaving it in place, at
most one. Otherwise with \(j\ge1\) children take the smaller of
that same cost and
\[
      0.06-\mathbf1_{j=1}+\sum_{w\text{ child}} c(w).
\]
The latter deletes \(v\) as well. Its old degree was \(j+1\).
All costs are at most one. At the bad root take the cheaper of
leaving it after cycle edge deletion, at cost at most two, or
deleting it with cost \(0.06+\sum_w c(w)\) since its old degree
was at least three.

If this root costs more than \(-0.92\), at least one child
has \(c>-0.98\). On that branch assign each site mass
\(M(v)=\max(0,1+c(v))\le2\). At any positive-mass nonleaf,
\[
    \sum_w M(w)\ge j+c(v)-0.06+\mathbf1_{j=1}
              \ge M(v)+0.94\ge1.47 M(v).
\]
Thus there are more than \(0.01(1.47)^{R-1}>2^{R/2}\)
sites at depth \(R\). An expensive root exceeds its allowance
by less than three. All costs including the allowances total
less than zero before this excess, since
\(0.46(1.06)-0.54(0.92)<0\). The choices are compatible since only
bad roots use their disjoint trees. Frontier sites losing edges
at depth \(R\) stay until trimming, which cannot destroy an
active cycle.

By disjointness the total increase per round is at most
\(3u\,2^{-t/256}\). Over the entire process it is at most
\[
          u\sum_{t=T,2T,\ldots}6(2Dt+1)2^{-t/256}
          <0.001u .
\]
Indeed \(D\le2^{2^{38}+1}\) and at \(t=2^{48}\) the summand
is below \(2^{-t/512}\), with the same inequality thereafter.
Eventually trimming leaves the empty graph of cost zero,
contrary to (1). This proves the theorem.

## Consequences at the least order

If \(N<\infty\), every graph attaining it has girth below \(T\).
With a sole bivalent vertex and girth at least \(T\), taking \(U\)
to be the whole graph gives \(N\le C\). But a breadth-first tree
from that vertex through depth \(T/2-1\) has at least two children
per nonfinal vertex, by girth. Thus \(N\ge2^{T/2}-1>C\).

For a maximal packing of vertex-disjoint cycles shorter than \(T\)
in a graph attaining \(N\), let \(S\) be their union. The remaining
sites induce a graph of girth at least \(T\), so
\[
        N\le |S|+C(|S|+1)\le(2C+1)|S|.
\]
The same proof gives a local version. In any set \(W\), take a
maximal such packing inside \(W\). Then
\[
 |W|\le (1+C)|S|+C\bigl(|N_G(W)\setminus W|+1\bigr).
\]
Indeed the outside neighbors of \(W-S\) are in the union of the
two sets on the right. The plus one can be dropped if the sole
possible defect is outside \(W-S\). No conclusion that the short
cycles themselves have a dyadic length follows.

Independently of the order restriction the cycle deletion argument
alone proves a direct result. Every nonempty finite simple graph
with girth at least \(T\), maximum degree at most \(2^{2^{38}+1}\)
and \(\Phi\le0.054|V|\) has a dyadic cycle. Apply (1) and all
subsequent steps with the graph itself in place of \(F\). In
particular after deleting any set of at most \(0.027|V|\) edges
from a graph of the same girth and maximum degree with original
minimum degree three, this conclusion persists. Each deletion
increases the deficit sum by at most two.
