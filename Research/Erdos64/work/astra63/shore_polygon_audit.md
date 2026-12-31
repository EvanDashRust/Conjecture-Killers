# Independent audit of the degree-tail and prescribed-gap deductions

31 December 2026 UTC. Written review. I found no missing
comparison hypothesis in the direct route below. The prior
mathematical inputs are used as written theorems.

## The short route for a uniformly integrable shore

In `tight_shore_limit.md`, the older [integrable-ends
argument](integrable_ends.md) already supplies edge hyperfiniteness
and at most two ends. The host is 3-connected, hence 2-connected.
The induced degrees are uniformly integrable under the stated
original-degree assumption, and the only sites needing the initial
boundary charge are the \(o(n_i)\) exposed sites. No minimum
order enters. This avoids the separate transfer of physical exits
through the restored high-degree vertices. In particular no
estimate of the form \(C_\Delta\) times an unspecified small
degree tail is needed.

Local convergence sees all physical edges of each finite trapped
part after removal of up to two vertices, including its boundary
contacts, since every fixed-radius boundary neighborhood is
negligible. The trapped vertices would have exactly the same
outside neighbors in the large host, impossible. The same argument
excludes finite components. The two-ended exclusion uses the
local version for a finite-mean unimodular law with no finite trap
behind two sites. This is the same invocation as in the last
paragraph of [remote switching](remote_switch.md), with the
[vertex-pair argument](../shore_push/VertexSeparatorLimit.md).
The finite-mean condition applies to physical degree at the
uniform root. It does not suppose that any fixed-radius ball has
finite mean order. The selected separating guards can have
bounded doubled neighborhoods by countable exhaustion, and the
mean intervening mass is bounded by assigning each physical site
to one preceding guard. In the one-ended case every cut of at most
two sites would leave a forbidden finite part, giving 3-connectivity.

In §5 write \(M_i\) for the sites marked after removing the
hubs. The unmarked event means no mark **in the entire rooted
component**. If it has positive probability, on a diagonal choice
of \(r_i\) the two probabilities of distances above \(r_i\) and
\(r_i+1\) both tend to that probability. The difference accounts
for every exposed vertex of the selected shore. No one there
can see a deleted hub. Positive relative mass preserves uniform
integrability. The vertices deep enough to test each fixed ball
give the conditional limit. On the other event, for an infinite
mark-free component after a finite deletion, each nearest mark
must be nearest to a site on the finite cut along a shortest
route. This gives only finitely many recipients, contradicting
unimodularity. This last statement uses only finite-degree balls.

## The prescribed gap and actual labels

In [short polygon returns](short_polygon_returns.md), with
crossed chord order \(1212\) and a selected gap from a 1 to a 2,
an opposite endpoint labeled 1 is separated from the open gap
by chord 2. An opposite endpoint labeled 2 is separated by
chord 1. Every other open gap is separated by at least one of
the chords. Hence the two-against-two price identity applies
also at the other two chord endpoints. The condition on no edge
between the two parts refers to actual physical adjacencies on
the selected sites.

A shortest connection in the graph without D makes a return
by truncation at the last site of the starting part before the
first hit of the other. It has a nonempty exterior by the
no-edge hypothesis. Thus in the limit without a return the
components used on the two sides are different. A finite one of
these components without a mark would have all original outgoing
incidences confined to D, contrary to host 3-connectivity just
as in the shore argument. The infinite marked-component test
supplies the other cases. When transferring the two bounded arms
one only needs their finite disjointness, with their starts in
the two parts and no later visit to C. Whether the two arms are
in different infinite complementary components is not a local
test and is not needed in the transfer.

The two-instance path using a repeated **actual** pair is simple:
off the two endpoints the supports, including whole cells, were
thinned to be disjoint. The projected density argument keeps
just one support per distinct unordered pair, so each simple
projected circuit uses separate private supports. Coincident
labels in the version with a forbidden set are allowed only at
a deleted site. They contribute at most \(|Y_i|\) different
diagonal pairs. The quotient-shortening claim also holds at
equal exterior-neighbor cells by using one actual turn between
the contacts there, possibly trivial. It asserts simultaneous
uses only along one simple quotient circuit.

The gap argument forces the stated bounded **individual**
returns. It does not turn repeated labels into disjoint physical
supports. The distinction remains necessary in the presence of
two fixed hubs.
