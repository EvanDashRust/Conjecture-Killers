# Short cycles through branching sites of an arbitrary quotient

A site is a nonempty connected part of a vertex partition.
Keep the graph induced on it. A link is a physical edge
joining different sites. Keep all links in the quotient \(Q\),
counting parallel links individually and two parallel links
as a quotient cycle of length two. A branching site has at
least three links. Quotient lengths count links. Physical
lengths count actual edges. The physical graph is simple.

**Theorem.** Fix \(\eta>0\). There exist \(b\) and \(\epsilon>0\)
as follows. Take a finite 2-connected dyadic-free graph \(G\)
of order \(n\) with at most \(\epsilon n\) bivalents, passing
the [two local tests](short_forests.md) through order \(b\).
Use **any** site partition and delete any set of at most
\(\epsilon n\) links from \(Q\). Fewer than \(\eta n\) of
the original branching sites fail to lie on a surviving
simple quotient cycle of length at most \(b\).

In particular this holds at sufficiently large
[one-defect minimum order](terminal_comparison.md), with
the [comparison dependencies](no_lines.md) for the two tests.
There is no bound on site orders, socket counts, link
multiplicities, degrees or the shares of the physical graph
inside its largest sites. The scale of the error count is
physical order.

Given any \(\eta n\) branching sites, it follows that
\(\Omega_\eta(n)\) edge-disjoint bounded-length quotient
cycles meet this set, each meeting at least one of its sites.
Take a maximal such packing and use its union of links as
the deletion if that union is small. Each quotient cycle
lifts individually to a simple physical cycle by joining
its two sockets at each site, trivially for coincident
sockets. Physical lengths can be larger and these lifts
need not be mutually edge-disjoint. With singleton sites
the packing is already physical. These conclusions impose
no dyadic length on the short cycles.

## An intact site with only bridge links

Suppose otherwise with \(b=i,\epsilon=1/i\). Write \(Z\)
for the deleted links and mark the at least \(\eta n\)
failing branching sites. The orders grow since a graph of
bounded order in such a sequence would itself violate the
first local test. At least \(\eta n/2\) of the marked sites
have order at most \(R=\lceil2/\eta\rceil\).
Call these sites selected.

Use the [marked uniform limit](unique_block.md), starting
the deletion with all bivalents and **both** endpoints of
each link of \(Z\). The enlarged deletion \(Y\) still has
order \(o(n)\). Keep the flags for contacts with \(Y\)
and the distinction between residual links and edges
internal to their sites. Record selection on the vertices
of a selected site. Ignore selections at sites meeting
\(Y\), losing only \(o(n)\) selected sites. Thus the
residual graph \(F=G-Y\) has all the incidences within
each still selected site. This selection transfers by
bounded-size connected exploration of the internal edges.
Each selected site still has at least three links when
flags to \(Y\) are included. By the
[hub packing bound](apex_limit.md#marks-and-path-packing),
multiple lost incidences at one vertex disappear locally,
so each flag represents exactly one. One can retain this
count truncated at two in the limit.

With positive probability the uniform root belongs to
such an intact selected site \(A\). All its residual
links are bridges of the limiting component. Indeed a
finite physical cycle using one such link would transfer
to \(F\), hence use no link in \(Z\). Its quotient
projection after omitting internal steps would be a
nonempty closed trail of bounded length through the link.
Every edge of a closed trail lies on a simple cycle of
at most the trail length. This contradicts selection
for sufficiently large \(i\).

Almost surely the limiting component is infinite and has
one end, by [the block reduction](unique_block.md) and
[the exclusion of chains](no_chains.md), forgetting
the extra decorations. Exactly one component off \(A\)
is infinite by local finiteness and one-endedness. Each
component off \(A\) uses exactly one residual link back
to \(A\) by the bridge property. Delete the unique link
to the infinite component. Its side \(K\) containing
\(A\) is finite and connected. Write \(p\) for the end
of this link in \(K\).

Every finite branch off \(A\) has at least one flag by
[the finite-side test](apex_limit.md#finite-sides-and-the-number-of-ends),
applied after adding its one attachment in \(A\). The
same test applied to \(K\) with its outside attachment
shows that \(K\) contains at most two flags. Thus there
are **exactly two** flags \(u,v\) in \(K\), since every
link of \(A\) other than the infinite direction gives a
flag either directly or in a distinct finite branch.
In particular \(A\) has exactly three links in this
event. Every path in \(K\) between \(u,v\), extended by
the two flag edges, traverses the two corresponding links
at \(A\). A flag directly on \(A\) uses a link because
\(A\) was intact.

## A step on the physical branch

In \(K\) itself all degrees are at least three before
charging one lost incidence at each of \(u,v,p\).
Here \(u\ne v\) and \(p\) can coincide with either.
We will use the elementary consequence of the local test
that a nonempty component attached at just one vertex
cannot be missing all three of \(u,v,p\). Indeed restoring
the attachment would give minimum degree at least three
except there. If its degree is one, prune it to get the
same contradiction with at most one bivalent.

Some nonbridge block is traversed on the block chain
from \(u\) to \(v\). Otherwise there is a unique simple
path between them. Each component off the path attaches
at just one site of it, so every such component must
contain \(p\). Each endpoint requires an extra incidence
beyond that path and its flag. At most one endpoint can
have it from the lost bridge or a component containing
\(p\), impossible.

Take a traversed nonbridge block \(J\), with distinct
entrance and exit \(a,b\). At most one vertex of \(J\)
other than \(a,b\) is bivalent within \(J\). Indeed
neither flag is internal to this passage, and any
off-block component at such an internal site contains
neither flag, by the block chain. Thus an internal
bivalent must itself be \(p\) or have a component
containing \(p\) attached there. Those components are
disjoint at different sites. Apply the
[fixed-pair step theorem](fixed_two_spare_step.md)
to \(J,a,b\), using square exclusion. Fix the other
passages of the block chain. This gives two physical
\(u,v\) paths in \(K\) with lengths differing by one
or two.

## Pairing actual deleted endpoints

All the data now needed in \(F\) are finite. We use an
intact selected site, a connected residual set \(K\)
containing it, and two paths in \(K\) between flagged
vertices with the stated difference, each traversing
a link at the selected site after the flag extensions.
For flags ending directly at that selected site, any
edge to a deleted neighbor is such a link. By taking
a countable union over size bounds we obtain a fixed
bound on \(|K|\) giving positive root probability, with
the root in the selected site. These tests transfer to
the finite graphs. They do not need an infinite component
test in the finite graphs. There are linearly many such
configurations with disjoint residual sets. Otherwise a
maximal disjoint packing would cover \(o(n)\) sites, and
their fixed-radius neighborhoods in \(F\) still have
order \(o(n)\) by residual uniform integrability. Every
root witnessing the configuration lies in one of these
neighborhoods.

Choose the two actual edges to \(Y\) in each configuration.
They avoid \(Z\) since every edge of \(Z\) has both ends
in \(Y\). Keep a linear subfamily with a common pair
of extended lengths \(l,l+\delta\), where \(\delta=1\)
or \(2\). Form a graph on \(Y\) by inserting one edge for
each configuration between its two deleted ends.

This graph is simple. In fact the two ends cannot even
belong to the same original site. Otherwise the projection
of a single extended path would be a closed trail through
a selected-site link, of bounded length and avoiding
\(Z\). The same argument excludes two configurations
joining the same pair of deleted vertices. Traverse one
path forwards and the other backwards. No link is repeated,
since the residual sets are disjoint and every used edge
touches its own residual set. In either case the bounded
trail again gives a forbidden quotient cycle through the
selected site. This check allows the other sites along a
projection to repeat, including sites fragmented by the
deletion of \(Y\).

The simple graph on \(Y\) has unbounded average degree
since \(|Y|=o(n)\). The gcd of \(l,l+\delta\) is one or
two. By the [length-sum consequence of Liu and Montgomery](hub_links.md#packing-paths-of-a-given-number-of-links)
some simple cycle in this graph has a number of edges
for which a sum of that many choices from
\(\{l,l+\delta\}\) is dyadic. Use the corresponding
physical paths. Their interiors are mutually disjoint
outside \(Y\), and the hub vertices on the chosen cycle
are distinct. This is one physical simple dyadic cycle,
a contradiction.
