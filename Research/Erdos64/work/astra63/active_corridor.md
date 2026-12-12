# High degrees on a stationary sequence of bags

This is the assembly argument for the [private-arm method](armed_slots.md).
We state the exact local comparison used, since it does not follow
from minimality *within* 3-connected or bounded-width graphs.

Consider a sequence of 3-connected simple graphs of bounded pathwidth
with orders tending to infinity. Exclude dyadic cycles through lengths
tending to infinity. Suppose also that we cannot obtain a bounded
dyadic-free graph of minimum degree at least two with at most one
bivalent vertex by the following local operations, even on passing
to a subsequence. Take a bounded subgraph, optionally identify a
specified set of vertices to one vertex \(z\), take subgraphs, and
optionally identify one additional pair. Drop loops and repeated
edges. Here bounded means order bounded independently of sequence
index. No local comparison can be presumed when only 3-connectivity
of the original host is available.

## Extracting the ordinary graph

Order vertices by decreasing degree. Their degree sum is at most
\(2pn\) at width \(p\). Pass to a subsequence where the fractions
of **incidences** at each fixed degree converge, normalized by
order \(n\). Take \(T\to\infty\) sufficiently slowly that the sum
of absolute differences from those limits through \(T\) tends to
zero, by diagonal selection. Put all vertices of degree above \(T\)
in \(Z\). Then \(|Z|=o(n)\), and the degrees of the remaining
vertices have uniformly vanishing tails even before removal of
\(Z\). Form the [stationary bag process](pathwidth_hubs.md#a-stationary-sequence-of-bags)
of \(F=G-Z\), retaining the marks for contact with \(Z\).
Its construction, including the minor count for disjoint links,
requires no connectivity of \(F\). There are no multiple spokes
at any ordinary site of the limit. Adjoining one formal vertex
\(z\) at all marks creates no dyadic, by the hitting-set argument
at each fixed length. Every ordinary vertex now has degree at
least three.

Any finite portion with its actual incidences to the formal
vertex is a permitted local comparison. In the finite hosts
keep an actual edge to a hub for each recorded mark and identify
all used hubs to one vertex, omitting any edges between them.
Any given positive-probability finite window occurs in arbitrarily
large hosts. Almost surely this applies to every window in the
sample, by countability. In particular no ordinary component
is finite. Otherwise keep that component and its spokes,
omitting the apex if unused and removing it if it has degree
one. This is already a forbidden comparison.

Select an ordinary component uniformly among the finitely many,
as in the [guard construction](pathwidth_hubs.md#finding-a-sequence-of-bounded-separators).
Almost surely each component meets every bag index. Any fiber
(all active vertices there in the component) has a finite
connected hull, called a guard. Guards in disjoint finite
windows occur arbitrarily far in both directions. Indeed some
finite window type giving a guard occurs at the origin, and
almost surely every occurring finite type recurs with positive
frequency. For the latter assertion apply the pointwise ergodic
theorem to each indicator. The event of limiting frequency
zero is invariant, and there the indicator has integral zero.
Countably many shifts and window types suffice. We may also
record which vertices of each bag belong to the chosen component.

There are exactly two ends. Any ray eventually escapes all
bounded index intervals since each contains only finitely many
active sites, and hence tends in one direction. After any finite
deletion, intact guards arbitrarily far in that direction force
all such rays to belong to the same remaining component. Both
ends occur, for example by deleting a fiber and using local
finiteness on the infinite sides.

## Removing finite branches

Throughout, a witnessing double ray must join the **two distinct
ends**. This convention includes witnesses for changes and arms.

Let the core consist of the vertices on simple double rays from
one end to the other, with the induced edges. Equivalently it
is the union of blocks along the path between the ends in the
block-cut tree, including bridges. To justify this description,
a double ray exists by taking shortest paths between arbitrarily
far guards and a diagonal limit through a fixed guard. Its tails
go to opposite ends since a geodesic spends bounded length between
first and last visits to each fixed connected guard. A component
off this ray touching two distinct ray sites can put any vertex
of a path between those sites on a double ray by substitution.
More generally take increasingly distant pairs of outer guards
and retain the union of simple paths between them in their finite
closed interval. Contract each bounding connected guard to one pole
and use the finite block chain between poles. Every path avoiding
the guard interiors lifts and can be extended to the ends by rays
on the far sides through the connected guards. Thus on every fixed
inner window this union agrees with the core when the guards are
sufficiently far out. A core site there has a witnessing double
ray, which can be trimmed between the guards once they are beyond
the two wrong-way excursions of its tails. Conversely each lifted
path has such an extension. This finite description gives the
following facts without assuming the blocks themselves finite.

* Each ordinary component off the core has just one core attachment.
  Otherwise a finite path with two attachments contradicts the
  block-chain description on a sufficiently large window.
  Such a component is finite, since an infinite one would give
  another end after removing its attachment.
* Deleting one core site traps no finite nonempty part of the
  core. A double ray through a surviving site has at least one
  surviving tail.
* The core is connected and meets every fiber. Its finite connected
  guards can be used in the same stationary argument. Membership
  and all finite types with this information are measurable by
  the finite description.

Let \(U\) be one such finite branch with sole core attachment \(v\).
It has at least two spokes, since deleting \(v\) and at most
one actual hub cannot isolate its vertices in the 3-connected
hosts. In the comparison retain only \(U,v,z\) and the edges
within or incident to \(U\). If \(v\) has degree at least two,
identifying \(v,z\) forces a dyadic path between them. Indeed
they are nonadjacent, and at most one neighbor is common by
square exclusion. Thus the merger has degree at least three
and at most one neighbor becomes bivalent. A forced dyadic
must split into the claimed path, since using two incidences
from the same preimage would give a pre-existing dyadic.

If \(v\) has degree one with neighbor \(u\), delete \(v\).
The only possible defects are now \(u,z\), so both must have
degree two. Also \(u,z\) cannot be adjacent. Otherwise all
of \(U-u\) has just one other spoke. Removing its actual hub
and \(u\) would separate this nonempty set in the original
3-connected host. Add the edge \(uz\) for this comparison
by **identifying \(v,z\) before deletion**, which has the
same effect. The forced cycle must use this edge, hence gives
a power arm from \(v\) to \(z\) of length at least four.
All resulting arms use only the particular branch and its
own spokes. A bivalent vertex of the core without such a
branch has a direct spoke. Thus all internal bivalents can be
given the decorations used in the slot theorem.

## Repeating arms and changes

Call a nonzero integer \(h>0\) a change if a double ray in the
core permits a finite segment to be replaced with the same ends
and a length difference of absolute value \(h\), keeping the
result a simple double ray with the same tails. Call a power \(r\)
available if a double ray has an arm of length \(r\) to \(z\)
missing that ray except at its start. These two double rays
need not be the same. Whenever both exist,
\[
                              4r\mid h .
\]

For proof, enclose each witness separately between two sufficiently
far connected **core** guards, keeping the finite change or arm
strictly between them. Trim the two outside tails at the last
left visit and first right visit around the witness. The interior
meets neither guard, and both variants have exactly the same
guard contacts. Choose a finite window including both guards,
the witness and all their ordinary intervals. Both kinds of
window recur with positive frequency almost surely. There are
linearly many ordered disjoint pairs of windows, arm first and
change second, within arbitrarily long intervals of indices.
Indeed some finite pair at disjoint ordered offsets occurs,
so that joint type recurs and can be thinned by bounded spacing.

Join successive windows by simple core paths between the
intervening guards, disjoint from both except at their ends.
Any internal interval is strictly between the guard indices,
since otherwise the path would have to meet one guard again.
In each guard connect the specified entering and leaving points
by one path there, possibly trivial. Thus connections, guard
paths and the window segments form one simple path with all
changes independent and arms disjoint off \(z\). Arm interiors
stay clear also of the connections since their ordinary
intervals are strictly inside their own guards. The baseline
using the shorter choices has length at most linear in the
index span by counting introductions.

Retain one residue modulo \(h\) of the successive arm coordinates,
still with linear count. Between two retained ranks \(i<j\)
at least \(j-i\) changes are available. Closing at the two
arms therefore gives the [integer selection lemma](discrete_scales.md)
with step \(h\) and correction \(2r\). If \(4r\nmid h\),
the two-part of \(h\) divides \(2r\), and infinitely many powers
are congruent to \(2r\) modulo \(h\) by periodicity modulo the
odd part. The lemma yields a dyadic cycle, proving the claim.

## The case of no change

If there are no nonzero changes, the core has a cutvertex
separating the ends. Otherwise take four disjoint connected core
guards in order, with disjoint interval windows. Between the
outer pair are two disjoint paths by Menger, trimming at the
outer guards. This can be done in the finite closed interval,
since any joining path can be so trimmed. In each middle guard
join the two paths by a positive-length connector with interior
off both. Either outer path extends individually to a double
ray, using its outer guards and tails on their far sides. Thus
the length on the first path between connector ends equals the
length on the second plus both connector lengths, by replacing
that section. The reverse equality also holds, impossible. This
does not require simultaneous extensions of the two paths.

By stationarity, cutvertices occur with positive frequency. Use
the indicator of introduction of a cutvertex, which is measurable
from the full process. Select an increasing sequence of these
between two far guards with linear count in the index span \(N\).
All separate the ends, so all lie in series. To avoid endpoint
effects, one can fix a finite window type with one such vertex
between two enclosing connected guards all of whose intervals
are in the window, using the cutvertex flag as an extra mark.
Take disjoint occurrences by thinning. Include a fixed bound on how far the left side of the cut
extends to the right of its index, and conversely for the right
side. These two overshoots are finite since a connected side
unbounded in the other direction would also have a ray going
there, by the finite fibers and local finiteness. Some bound
occurs at positive frequency. The two end cutvertices
bound a finite chain. Every vertex strictly between them keeps
all its core incidences. Its core order is \(O(N)\) by the
outer guards. With the decorations at bivalents it forms a
complete slot. Every route extends to a double ray, so the
lengths are equal.

Apply the exact-equality part of the [slot theorem](armed_slots.md).
In the top series expression each chosen intervening cutvertex
is a junction. There are linearly many links in this expression.
The excess is linear as well. With \(k\) parallel and \(a\) bare
links the proof gives at least \(2k-1\) and at least \(k+a-2\)
when \(a>k+1\), with the all-bare and all-parallel cases even
more immediate. Thus we obtain a route with linearly positive
excess and private power arms. There need be no fixed upper
bound on their lengths.

The sum of arm lengths is \(O(N)\). Use the two overshoot
bounds for the ordinary component, including all finite branches,
at the enclosing cuts. All ordinary vertices strictly between
the cuts, including their attached branches, must have indices
between these bounds. There is at most one introduction per step.
Counting the disjoint private interiors and one last spoke per
arm proves the estimate. Discard arms longer than a sufficiently large fixed
power. This costs at most a sufficiently small fraction of \(N\)
marks. The remaining linear positive excess contradicts the
[path placement bound](armed_slots.md#two-placement-bounds).

## Nonzero changes and finite losses

It remains to exclude a component with a mark and a nonzero change.
If it has no finite branches off the core, the mark is on a
double ray, so every change is a multiple of four. Otherwise
we have a power arm of length at least four from a branch at a
core site, hence available on a double ray. There is a largest
available power \(L\) since any one positive change is divisible
by four times each such power. Put \(g=4L\) in the latter case,
and \(g=4\) in the former. All changes are multiples of \(g\).

Take one geodesic double ray in the core. Cut a slot on it between
two arbitrarily far bounded core guards, as in the
[bounded comparison](pathwidth_hubs.md#a-bounded-comparison-inside-the-path).
Use recurrent guard windows with a fixed bound on order and incident
neighborhoods. Their indices tend to opposite infinities, so the
geodesic segment lengths tend to infinity. Delete the two tails
except for their endpoints, keep only the union of simple terminal
paths and call it \(U\). The same incidence-loss argument applies
since the core has no finite trap behind one site. At most a
bounded number \(d\) of internal bivalents of \(U\) have lost
core incidences, called exceptional. Every route extends to a
double ray by the fixed tails, so all route lengths agree modulo
\(g\). In the branch-free case all remaining bivalents are ordinary
marks. The [strand bound](clean_strands.md) contradicts unbounded
order outright.

In the other case give every nonexceptional internal bivalent a
decoration from its actual core site as above. All the arms used
in the [slot proof](armed_slots.md), the [band count](armed_rigid_bands.md)
and the [unary proof](armed_runs.md) have length at most \(L\).
Here is the needed scope check.

* Each original private arm is available since its core site
  lies on a double ray. In a clean network, every chosen route
  extends by substitution to a route of \(U\). Unused parallel
  alternatives giving arms at junctions are avoided by that
  route, and the arms avoid the opposite pole.
* For an arm from a clean bypass of a parallel node, take a
  route through its other alternative. For a spare arm in the
  one-hole rigid node take a route through the specified pole
  avoiding the supplying link. This is possible in the
  \(K_4\) skeleton with parent edge removed, choosing either
  a direct column or a crossing through the hole. The arm
  stays off the rest of the skeleton and avoids the opposite
  pole of the link. This argument applies to each arm
  individually. The nested-cycle construction independently
  checks disjointness of the arms it uses together.

Consequently the upper bound on arm lengths is justified even
where the comparison chose a route different from the original
geodesic. No bound is asserted for arbitrary paths to \(z\).

### Counting the underlying sites

For fixed \(g\) every complete clean subnetwork has bounded
underlying order and edge count. Its series-parallel tree
has parallel degree two, all lengths below \(2g^2\), and each
series step strictly decreases the positive route length.
Consecutive parallel steps are merged. This gives bounded
depth and branching. Decorations are excluded from the count.

If \(d=0\) this already suffices. Otherwise retain nodes of
the reduced decomposition of \(U\) containing an exceptional
vertex in their interior. Assign such vertices to their node
of introduction. There are at most \(d\) leaves, fewer branching
nodes, and at most \(d\) further unary nodes introducing an
exceptional site. Each maximal remaining run is bounded by
\(16g+51\) by the unary proof and ends just above a distinct
one of these counted nodes. Thus only \(O_g(d)\) nodes remain.

For \(k\) retained children and \(d_i\) local exceptions, the
nonretained material at a node has size \(O_g(k+d_i+1)\).
In a series node split into clean stretches at the holes
and local exceptional sites. Each stretch is itself a complete
clean network. In a parallel node there are at most two clean
alternatives, since three would themselves form a clean network
violating the boundary degree conclusion. For a rigid node
use the band count, which gives \(O(k+1)\) links, then expand
the clean ones. The sum of child counts is one less than the
number of retained nodes. This bounds the order of \(U\) in
terms of \(g,d\), the desired contradiction.

## Consequence and scope

Thus no marked component occurs. In the finite sequence only
\(o(n)\) ordinary sites contact hubs, or a positive probability
of a marked introduction would survive. The number of components
of \(F\) is also \(o(n)\), by connectivity of \(G\) since each
must contact a hub when \(Z\ne\varnothing\). Start the
[bulk pathwidth descent](pathwidth_hubs.md#returning-to-3-connectivity)
with these components. Its estimates require just the ordinary
degree tails, few marked sites and few initial components, all
now established. Its stationary-layer step invokes the written
[two-ended theorem](../shore_push/VertexSeparatorLimit.md#transfer)
of revision becce34. It contradicts existence of the sequence.

Equivalently, for every fixed \(p\) there is a finite \(B(p)\)
such that every simple 3-connected graph of pathwidth at most
\(p\) has a simple dyadic cycle of length at most \(B(p)\), or
from a subgraph of order at most \(B(p)\) one can obtain a
dyadic-free graph of minimum degree at least two with at most one
bivalent vertex by the stated local operations. Otherwise take
bounds tending to infinity and observe that the host itself
would serve if small enough and dyadic-free. The latter local
outcome would furnish a genuine minimum-degree-three counterexample
of order at most \(2B(p)\) by gluing two copies at the defect
if needed. This is a locality statement. The proof gives neither
an effective threshold nor an exclusion of all small comparisons.
It does not settle the original problem.
