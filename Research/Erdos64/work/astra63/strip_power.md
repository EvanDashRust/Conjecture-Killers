# Exposed ends and a pathwidth packing argument

**Result.** The [regional packing theorem](region_packing.md)
also holds if \(G[U]\) has pathwidth at most **four**, with
triangles allowed. At minimum degree three it also gives linearly
many bounded edge-disjoint dyadics when deleting a sufficiently
small fixed fraction of the order in edges attains pathwidth five.

Use the following three inputs. The first two are
[finite checks](width_dp.md) without any restriction on maximum
degree or triangles.

1. At pathwidth five, if all vertices **except at most two lying
   together in the last bag** have degree at least three, and
   there is at least one vertex outside those exceptions, there
   is a simple 4-, 8- or 16-cycle. Indeed forget all other
   vertices first. The prefix table with support at most two
   is empty. Delete edges among the exceptions, which affect
   none of the required degrees.
2. At pathwidth four, one may instead have any two bivalents
   and minimum degree two without controlling their position.
   Equivalently for our use, with at most two sites of arbitrary
   degree and at least one ordinary vertex of degree at least
   three, the same conclusion holds if all ordinary degrees
   are at least three. Delete isolated exceptions and trim leaves
   as in [the boundary argument](external_vertices.md).
3. [Opposite ends](end_search.md). With \(B=32\), a graph of
   pathwidth five with distinct \(x,y\) in the first and last
   bags respectively, \(\deg(x)\ge2\), all other degrees except
   possibly \(y\) at least three, has a dyadic of length at most
   \(B\). Require \(\deg(y)\ge1\). This input is not needed
   for the stated pathwidth-four conclusion.

## A stationary word

Take a sequence with orders tending to infinity, pathwidth at
most five, \(o(n)\) vertices of degree below three, and no
dyadic through bounds tending to infinity. Use the stationary
bag construction in [the fixed-width decision proof](width_decision.md#the-width-of-the-local-comparisons)
with all low-degree sites in the hub set, and include any
distinguished apex there too. No connectivity assumption is
needed in the limiting word. Recall the relevant facts.

* Apart from the hubs the degree tails vanish uniformly. The
  original width puts a linear bound on total degree. Take the
  high-degree tail into the hubs by the diagonal choice of
  [the active argument](active_corridor.md#extracting-the-ordinary-graph).
  Hub count is \(o(n)\). Occupancy of hub slots is almost
  surely constant throughout the limiting word.
* All ordinary intervals are finite, each finite ordinary site
  has all incidences visible, and at most one incidence to a hub
  survives there. With one formal vertex \(z\) adjacent at every
  such mark, ordinary degrees are at least three. There is no
  dyadic in this marked graph. These are the interval and link
  counting conclusions of [the stationary construction](pathwidth_hubs.md#a-stationary-sequence-of-bags).
  One occupied hub slot suffices to place \(z\) throughout any
  finite window when needed.

A finite component of the ordinary graph, together with its
marks at \(z\) if present, contradicts input 1: use \(z\)
in the last bag and restrict to that component. Thus all
components are infinite. Each has two ends and admits connected
guards of bounded order recurring with positive frequency
at separating bag indices, as in [the guard construction](active_corridor.md#extracting-the-ordinary-graph).
Here is why the stationary hypotheses hold. There are at most
six components extending infinitely to either side by the bag
bound. A finite extreme of one of these components would give
a nonempty finite stationary set of indices, impossible. Choose
a component uniformly among them, a stationary choice. Its sites
active at any index are finite and have some finite connected
hull. A fixed bounded hull in a fixed window recurs by the
ergodic theorem on the event that it occurs, taking a countable
union over bounds and shifts. Guards at diverging indices in
each direction separate the two sides and force all rays
escaping to the same side to share an end.

## How an exterior path frees space in every bag

Use a physical double ray joining opposite ends in the component.
Such a ray exists by choosing disjoint tails on opposite sides of
a guard and joining them by a shortest path between the tails.
Its vertex intervals meet every time index by overlap and escape
in opposite directions.

A nonempty finite piece behind one ordinary site \(x\) is
disjoint from the ray since entering and leaving would repeat
\(x\). Retain the piece with \(x\) and optionally the formal
\(z\). At every index at least one ordinary slot is free for
\(x\) after restricting to the piece, using the ray, even if
the ray itself visits \(x\). Extend \(x\) throughout. One hub
slot is available for \(z\) whenever a mark is used. Restrict
to a finite window containing all the piece's intervals.
Thus \(x,z\) are exposed together at the end in width at most
five. Input 1 is a contradiction.

This is precisely the missing local hypothesis in [the marked
path argument](pathwidth_hubs.md#finding-a-sequence-of-bounded-separators).
All its slots use ordinary sites and an apex, and it uses
absence of finite pieces behind one site in the limiting
component. We conclude that almost surely the word has no
marks, or in finite terms only \(o(n)\) ordinary sites have
hub neighbors.

## Two disjoint rays or recurring single cuts

With no marks, every vertex in this limiting component has degree
at least three, and there are no dyadics. If the ordinary intervals
use just five slots (width four), there is no nonempty finite part
behind at most two vertices by input 2, applied to the part and
its edges to those vertices in a finite window. This already
covers the case needed for regional packing: in a graph built
from a pathwidth-four region and an extra vertex, take the extra
vertex in every bag, so it permanently reserves one of the six
slots.

At width five without that reservation we argue as follows.
If the ends can be separated by a single vertex, such vertices
recur arbitrarily far in both directions. Indeed their introduction
indices give a stationary set with no possible finite extreme,
and cutting at one leaves exactly the two infinite sides by the
one-site argument. Choose such a vertex \(x\). At least two
of its incidences go to the same side, say right by reflection.
Choose a second such vertex \(y\) sufficiently far to the right
that all these neighbors are between the cuts. The open left
side of \(x\) and right side of \(y\) are disjoint. The remaining
graph is finite, since an infinite additional component after
deleting both sites would give a third end, and only finitely
many components can occur by local finiteness. Keep this finite
middle including \(x,y\). Only those sites can lose degree.
The degree at \(x\) is at least two, and at \(y\) at least one.

Extend \(x\) to the first bag and \(y\) to the last. The ray
from \(x\) escaping left supplies a slot before its interval
and the ray from \(y\) escaping right supplies one after its
interval. The rays are outside the retained middle except at
their starting sites. Existence follows by local finiteness on
each infinite side. We may choose the cuts with disjoint
intervals, in order. Thus input 3 rules out this case.

If no one site separates the ends, there are two disjoint
double rays each joining the two ends. Deleting any one site leaves a connected graph, so any two disjoint guards of size
at least two admit two disjoint paths by Menger. Enlarge the
guards to order at least two if necessary. Orient each path
from left to right and take a diagonal limit of the ordered
pair of edge sets with orientations. All surviving paths are
double rays, since endpoints escape and cycles cannot arise
on a finite edge set. For each color the net flow across a
fixed finite edge cut separating the ends is one. Such a cut
comes from a finite guard by grouping all but the left infinite
component on the right. Both endpoints of the approximating
path are eventually on their designated sides. A double ray
with both tails on one side has zero net flow. Thus each color
has a strand joining opposite ends, and the colors are disjoint.

Consider now a nonempty finite connected piece with two boundary
sites. If neither ray visits its interior, both supply slots
for both boundary vertices throughout, whether or not the rays
meet those vertices. If a ray enters the interior it must
pass between the two boundary sites and the other ray cannot
enter. Call its exit toward the right \(y\), its entrance
\(x\). The disjoint ray provides one slot throughout for \(x\).
Keep \(y\) on its original interval and extend it to the right
end using the outgoing tail. Indeed, at each index after the
interval of \(y\) this tail occupies a slot outside the piece
different from the disjoint ray's slot. At indices before
the introduction of \(y\), it needs no slot. Thus both sites
can again be put in a final bag, contrary to input 1.

## Consequences of the stationary contradiction

We have exactly the hypotheses in the [two-ended proof](../shore_push/VertexSeparatorLimit.md#elementary-decomposition-of-a-two-ended-region):
local finiteness, minimum degree at least three, two ends,
stationarity with finite mean mass between recurring guards,
and no finite piece behind two sites. For the mass assertion,
select positive-frequency guard indices and allocate each vertex
to its introduction, at most one per step. A fixed-size window
can be enforced around each guard. Thin by independent priorities
within twice that window, keeping positive intensity and disjoint
windows. Expected interguard distance under the law at a retained
index is finite by counting each intervening step just once.
A connected guard containing
the whole active fiber at index \(i\) leaves every site off the
guard strictly to one side of \(i\). Components in any finite
pockets on the wrong side can be included in the padded window:
there are finitely many, each finite. Restrict the guard event
to a fixed bound also covering their intervals, retaining positive
frequency by a countable union. This bounds the material per
band by the gap plus a fixed overhead. The two-ended proof now
forces a physical dyadic, the required contradiction.

For the pathwidth-four regional assertion apply this contradiction
to the graph with one extra vertex adjacent at arbitrary sites,
that vertex in every bag. It gives constants \(L,C\) with
order at most \(C(b+1)\) under exclusion through \(L\), where
\(b\) counts ordinary sites of degree below three. Otherwise take
both the cutoff and the ratio to infinity. Use this in place of
the one-apex lemma in [external expansion](external_vertices.md)
and use 4-degeneracy. The [packing argument](region_packing.md)
now applies without change. This part uses no opposite-end test.

With input 3 we get, unconditionally on the shape of the
decomposition, constants \(L,C\) such that **every** nonempty
graph of pathwidth at most five without dyadics through \(L\)
has order at most \(Cb\), where \(b\) counts vertices of degree
below three. Indeed \(b=0\) is already covered by the ordinary
width-five calculation. Thus at minimum degree three if deleting
at most \(cn\) edges suffices to attain pathwidth five then one
can pack \(cn\) edge-disjoint dyadics through \(L\), taking
\(c=1/(4C(1+L))\). Otherwise remove also the edges of a maximal
such packing. At most \(2cn(1+L)\) sites could be deficient,
contradicting the order bound.
