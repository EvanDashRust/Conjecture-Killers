# Finite-volume truncations at a line root

Let a random connected locally finite graph with disjoint distinguished
lines L have its root on their union and mass transport between line
sites, with all the decorations below. The statements apply also to
other distinguished root sets. For a set S write \(\mu(S)\) for
the expected number of its sites assigned to the root. Assign each
site in the connected component to a nearest line site, splitting ties,
or break ties equivariantly with independent labels. Equivalently
this defines a measure on rooted decorated graphs by counting the
sites assigned to the original root, moving the root to each in turn.
All sets and transports below are invariant, with auxiliary independent
labels permitted.

**Localization assumption.** There are sets \(U_i\) with
\[
      \mu(U_i)<\infty,\qquad \mu(\partial U_i)\to0,\qquad
      \Pr[o\notin U_i]\to0 ,
\]
where \(\partial\) counts distinct outside neighbors. We call
\(\mu\) the intensity. The measure need not be finite.

## Basic rules

The intensity satisfies all-vertex mass transport by summing a
transport over the two cells in the line-site formula, with the
fractional weights if necessary. This works first for nonnegative
transports. In particular the choice of assignment does not affect
the measure. It is sigma-finite by restricting to sites within
fixed distance R of a line site with that site's R-ball order at most
D, then increasing R and D. Indeed count incidence to those sites,
of total expected count at most D. A nonempty set occurring with
positive probability has positive intensity. On the event of
occurrence some site of it is at finite distance from the root.

For each fixed radius R, with probability tending to one the entire
ball at the root lies in \(U_i\). Indeed a ball around an inside
root that exits must see a boundary site. Restricting to doubled
ball order at most D gives probability at most \(D\mu(\partial U_i)\)
by transport, then take D large. After a subsequence, all sites
eventually lie in the sets almost surely. One may insist that the
**original** degrees on each \(U_i\) are bounded by a finite
constant depending on i. Remove the high tail there at intensity
at most \(2^{-i}\) by finite volume, adding at most that much
boundary. The same conclusions apply, also for any fixed
positive-probability invariant conditioning. These assertions
allow taking subgraphs, restricting to the sites of the subgraph
and retaining the old intensity.

This assumption holds for the line-root passage in
[line tightness](line_tight.md) **before fragmentation**.
Retain jointly the region indicators for a sequence of fixed
tolerances from localization. In the residual graph after removing
the common high set, each region retains its volume upper bound
and its outside boundary can only shrink. In a ball about a
line site count the nearby assigned region sites and boundary
sites with fixed distance and ball-order cutoffs. Nearest-line
membership to a given distance is a bounded-radius test. Finite
double counting bounds the expectations by the respective total
counts divided by the number of surviving path sites. Pass to
the limit then remove the cutoffs. This gives exactly the three
assertions, without requiring convergence of first moments.

## No lost infinite direction

Any invariant set M that occurs somewhere almost surely meets
every infinite component behind a finite deletion. Work conditional
on occurrence. Assign vertices to nearest M sites by a consistent
choice using independent continuous labels. Cells are connected
since a shortest route to the chosen site preserves the choice
at each intermediate site. Infinite cells are impossible.
Otherwise restrict the representatives of the infinite cells
to a set of finite positive intensity. For large i a positive
intensity bounded below lies in \(U_i\). Each such infinite
cell exits \(U_i\) or is wholly inside it. The latter cannot
occur at positive intensity, since each site there can send
a unit to its representative and \(\mu(U_i)<\infty\).
In the former case different cells hit distinct boundary sites,
contradicting \(\mu(\partial U_i)\to0\). Equivalently count
the first boundary sites on shortest routes inside each cell,
splitting ties. If an infinite component after finite deletion
missed M, its nearest-site paths would all pass through finitely
many sites, hence lead to finitely many cells.

The same argument works inside any invariant partition into
connected subgraphs, separately on pieces containing the
target set. For overlapping blocks one must account for
the extra incidence multiplicity. For a fixed i the total incidence inside the
degree-truncated \(U_i\) is finite. For a single infinite
2-connected block with an attaching site, one can avoid the
overlap issue altogether. If an infinite side within that block
after a finite deletion contains no live corner, and nonlive
corners have no other bare incidences, then this side is also
an entire infinite side of the ambient bare graph. It misses
the invariant set of sites with incidences in more than one
block, including bridges. This contradicts the preceding rule.
We will use only this last argument for overlapping blocks.

## Counting branching patches lost at a truncation

Let disjoint finite connected patches P, each with at least three
infinite sides after deletion, occur with positive probability.
They may have two specified distinct infinite sides to be used
for traversals. Take patches contained in \(U_i\). Put
\(S=\partial U_i\) and retain \(U_i\cup S\) with edges incident
to \(U_i\) only, giving H. Both the intensity and the degree
integral on H are finite, using the degree truncation inside
\(U_i\). There is no need to bound degrees on S. In the case of
a subgraph use its own boundary in this construction.

For each original infinite side choose its incident component
of \(H-P\) by following a specified first edge, for instance
one selected by independent labels. These components are
distinct for distinct sides. If finite they contain a site of
S, since otherwise the entire connected side would still be
present. Call the patch lost if any of these components is
finite. The intensity of lost patches, counting one representative
per patch, is at most \(\mu(S)\).

To prove this, contract the retained patches and count each once.
A component remains infinite exactly when the old one was infinite.
Transport between representatives is available by restriction.
On finite components of the quotient, a spanning tree pruned to
S contains every such patch at degree at least three, so the
bound follows by averaging on the component. On infinite components
each lost patch x has either one or at least two infinite directions
after its deletion. Those of the first kind have at least two
finite directions containing S. Those of the second have at
least one. Send one unit in each of two such finite directions
in the first case, in one such direction in the second, stopping
at the first S or lost patch on a path to S. Each recipient
receives at most one unit. Indeed two senders having the same
recipient in their finite sides are ordered towards it. If
the second is not in the first finite side, the first separates
the second from the recipient. Otherwise the first can escape
to infinity avoiding the second. Any path from the first to
the recipient must therefore pass the second, since the
recipient is in a finite side of the second. Both possibilities
contradict first stopping. A receiving lost patch has just
one infinite direction since it lies in a finite side. Thus
the extra units sent by first-kind patches pay for all possible
receipts at patches. All counts are integrable at fixed i,
and cancellation gives the claim.

Consequently for some fixed i a positive intensity of patches
retain three infinite directions and the prescribed pair, with
their nominated incidence edges if desired. Indeed a positive
intensity of full patches survives by the exhaustion, and
the lost intensity tends to zero. Normalize the intensity on
H to a probability law and condition on the component having
such a patch. It is a unimodular law with finite expected degree.
For patches of bounded order use [the nominated traversal](many_guard_walk.md)
there. It gives arbitrarily long lists of k traversals in
order along a simple quotient path with total physical length
\(O(k)\), each using the nominated sides. Uncounted passages
can use any simple connectors in the bounded patches.
All these paths lift to the original graph, independently at
different patches. If initially arbitrary patches occur on
a positive event, a fixed order bound works on a positive
event. Choose disjoint occurrences by least independent
priority in doubled neighborhoods. Local finiteness and
countable exhaustion give positive intensity. This gives the
same traversal conclusion without a moment hypothesis on
the original law.
