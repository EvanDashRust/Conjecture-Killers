# From localization to at most two ends under the one-defect test

Use the notation and hypotheses of [local tightness](line_tight.md).
In addition, let every site except for \(o(m)\) have degree at least
three. Use the following **one-defect** test, at every fixed order
eventually. No nonempty finite simple dyadic-free graph of minimum
degree at least two with at most **one** bivalent embeds in G as a
subgraph after deletion of at most one vertex from the proposed graph.
For the applications the test is automatic for orders below N. We do
not assume the two-defect comparison or that any completion of G is
3-connected.

**Conclusion.** For the common \(Y=o(m)\) from tightness, including
all the low sites, the law in \(H=G-Y\) rooted at uniform surviving
line sites is unmarked with at most two ends. This holds for every
subsequential law for which the tightness conclusions hold. In
particular it has minimum degree at least three and no nonempty
finite side behind a single site. We assume localization here.
Producing the regions in the first place is a separate problem.

## Unmarked first, then bounded degree near the paths

Take the joint subsequence retaining all region indicators.
The [intensity argument](line_intensity.md) gives its finite-volume
localization hypotheses. Apply [mark exclusion](marked_localized.md).
Indeed the apex test and marked degrees hold by line tightness,
and any violation of the one-defect test transfers by a finite
neighborhood, also when the omitted vertex would disconnect the
witness. This gives no marks anywhere in the component. A finite
nonempty side behind a vertex, taken with that vertex and pruning
it if a leaf, would violate the one-defect test.

Fix a small tolerance \(\alpha>0\). Take a region U as in
localization. Remove Y and all vertices of degree greater than a
fixed \(\Delta\) **inside U** from this region, the latter at cost
at most \(\alpha m+o(m)\) by the hereditary linear edge bound and
\(|U|\le C_\alpha m+o(m)\). Denote the result by V. Keep only the
vertices R at distance at most j in \(G[V]\) from \(A\cap V\),
where A denotes the path sites. We can choose
\(0\le j\le J=\lceil(C_\alpha+1)/\alpha\rceil\) with at most
\(\alpha m\) in the next layer, by disjointness. Put
\(S=\partial_G R\). Thus
\[
 |A-R|\le 2\alpha m+o(m),\quad |S|\le3\alpha m+o(m),\quad
 |R|\le (C_\alpha+1)m,\quad \Delta(G[R])\le\Delta .
\]
For this fixed tolerance the following stronger fact is useful.
For every \(\xi>0\), some fixed \(D=D(\alpha,\xi)\) suffices so
all but \(\xi m\) vertices of R have **every** G-neighbor of
original degree at most D. Indeed the probability at a uniform
surviving line site of seeing any mark within J in H tends to
zero. The original degrees within \(J+1\) in H are tight.
Each exceptional line site accounts for at most
\((1+\Delta)^J\) sites of R by the construction. First demand
a sufficiently small exceptional probability, then take D large.
This order of choices need not make \(D|S|/m\) small.

## Fragmentation of R

For every \(\eta>0\) deleting at most
\[
                       C_0 |S|+\eta m
\]
edges of \(G[R]\) leaves components of bounded order along the
sequence, where \(C_0\) is absolute. The order bound can depend
on the sequence, \(\alpha,\eta\). We give the precise change to
[the two-defect proof](fragment_m.md#splitting-and-the-bounded-piece-accounting).
Use its diagonal small-component function, first splitting with
cost \(2tm\), and centroid blocks Q, with \(A\) there equal to
\(C_\alpha+1\). For each nonprivate corner x use W, the last
block V with entrance u, and the discards of
[the nonprivate-corner count](fragment_m.md#bounding-nonprivate-corners).
Here V denotes the last block, unrelated to our initial trimming.
In detail, the sets \(W\cup\{x\}\) are disjoint. Cut endpoints
in W cost \(4tm\). A site of W with two S incidences costs
\(O(|S|)\) in total by price two. A last bridge would then
have an impossible leaf. Distinct contacts in \(V-u\) joined
by two or six edges in V cost \(O(|S|)\) by price four or
eight. This argument uses no lower bound on the number of
contacts.

Suppose at least \(|S|+\delta m\) choices remain for a fixed
\(\delta>0\), arbitrarily small t and arbitrarily large m.
Restrict to
\[
                       |W|\le 4(C_\alpha+1)/\delta
\]
and discard every W containing any site failing the neighbor
degree assertion at \(\xi=\delta/4\). The loss is at most
\(\delta m/2\). Every remaining \(V-u\) has a contact with S,
since otherwise V is a bounded 2-connected graph with at most
one bivalent u, forbidden by the one-defect test. Choose **any**
such incidence. Each S site is chosen at most D times, by the
original degree assertion. Hence at least \(\delta m/(2D)\)
distinct sites are chosen twice or more. Take two records per
such site. The constants here are independent of t.

The two approaches to that site yield an adjustable virtual
matching edge between the two x's, exactly as in the two-defect
proof. Every internal bivalent of the u-to-contact network in V
is marked by an S incidence. The two- and six-edge discards and
[clean strands](clean_strands.md) give difference gcd one or
two, with a fixed length bound independent of t. All interiors
are private and avoid all the Q. This is the required input to
[the second splitting](fragment_m.md#why-the-second-splitting-works)
with \(h=D\) and \(\rho=\delta/(2D)\). That contradiction, using
the same first-stage small-component function and the same
logical matching routing, needs no further comparisons. Thus
the nonprivate count is \(O(|S|)+o_t(m)\) with absolute
coefficient. The [finishing argument](fragment_m.md#finishing)
with actual S incidences now proves the edge claim. The only
use of D was in a contradiction for **fixed** positive excess
\(\delta\). It never multiplies the exterior cost.

## Transfer

Flag one endpoint of each deleted edge, S, and all omitted path
sites. The number of flags is \(O(\alpha m)+o(m)\) with absolute
constant upon taking \(\eta=\alpha\). In H every component
meeting an unflagged line site after flag deletion is confined
to R and has bounded order. Perform this at countably many
tolerances tending to zero, passing to a joint subsequence.
The [two-level flag argument](fragment_m.md#the-two-level-use-at-a-line-root)
gives at most two ends. A subsequence contradicting any assertion
would admit the same refinements. This finishes the transfer.

The order matters. The proof does **not** infer absence of marks
from the two-ended or one-ended alternatives alone and then
use that absence to obtain the alternatives. It uses the
many-ended case of mark exclusion before any fragmentation.
