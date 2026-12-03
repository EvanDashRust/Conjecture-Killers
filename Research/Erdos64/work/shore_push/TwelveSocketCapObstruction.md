# Why a uniform local replacement must use information from the exterior

Remove six pairwise independent crossing ports from the (3,3) shore.
There are twelve named exterior sockets, two twins belonging to each old
port. Take their outside neighbors distinct in this model. The old physical
cap consists of the six ports and the two true same-color mates. An old
cap path between sockets costs two for twins and three between the two
native sites of a mate. No other socket pair is connected in that cap.

Consider a fixed replacement cap, carrying one unit attachment per
socket, with all internal sites of total degree at least three. A
proposed local proof might require that **every** simple comparison
circuit compatible with the bipartition of its disjoint exterior paths
can be closed in the true cap, using precisely those exterior paths
once each, as one simple cycle of unchanged length. The following
proposition disproves this requirement for every forest cap. It also
rules out arbitrary internally dyadic-free caps on s sites when
2s−1<N for a globally least counterexample order N. It does not
exclude a surgery using additional facts about which exterior
lengths and paths actually occur.

Give a socket the color of its native port. On a single traversal from
i to j the two attachments cost two, so the traversal can close an
even cycle through a bipartite exterior exactly when its *internal*
path length has parity color(i) xor color(j). Any such compatible
path must have length zero and lead between twins: a real mate costs
one internally, but its sites have the same color. Thus in a spanning
tree of a connected comparison component, label each socket by its
native color xor the tree color at its incident comparison vertex.
Any two sockets of one label must be twins attached at the same
vertex. Each label appears at most twice. There are at most four
sockets and at most two occupied sites in the component.

First suppose the cap is a forest. A component on v sites with t
sockets obeys 3v≤2(v−1)+t. Hence t is 3 or 4. A triple is a single
hub with a native twin pair and a singleton of opposite color.
A four either fuses two opposite-color twin pairs at a single hub,
or puts the two pairs at the opposite ends of one edge. In the
latter case the two native ports have the same color. Indeed each
end needs two sockets, and the two equal-label sockets of either
phase must coincide at one end. The twelve sockets therefore group
as four triples or as three fours.

With four triples the twin pairs come from four different native
ports and the four singletons belong to the two other ports. Choose
two distinct triples whose singletons belong to different ports.
At each traverse from its singleton to a twin socket. This visits
four distinct native ports with internal comparison cost zero. With
three fours, pairing three sites per color yields either three opposite
fusions or one opposite fusion and two same-color links. Traverse
two fusions in the first case and the fusion plus a link in the other.
Again this visits four different native sites, at cost zero or one.
Each chosen traversal has a parity mismatch, so two traversals together
are compatible with an even circuit. Two disjoint exterior paths
can close them as one circuit. To reuse all four sockets physically
would need both real mates, at internal cost two, or is impossible
if an exposed native port is among them. Thus no required exact lift
exists in any case.

These are actual local path-length obstructions. For a bad compatible
single traversal, supply one private exterior path of permitted parity
to reach a sufficiently large power D. For two traversals, give the
two private exterior paths their required parities and total
D minus the costs in the cap, making their lengths respectively near
D/3 and 2D/3. A physical cycle on only one such path then also misses
every dyadic. A cycle on both, if physical, has length D plus a fixed
nonzero discrepancy. The exterior test by itself has additional
degree-two sites. This argument does not certify an all-orders graph
against the original conjecture.

**Cyclic replacements.** A socket-free cap component already has minimum
degree at least three. A cyclic branch off the block chain connecting
the at most two occupied sites has an end block with only its articulation
possibly low. A pendant bridge ending at a nonoccupied leaf is impossible.
The cyclic end block has minimum degree at least two, and a one-defect
wedge would fit in 2s−1<N. Consequently such a branch cannot be internally
dyadic-free. The same argument at an end away from a single occupied
site, or within the sole block if there is only one, excludes a cyclic
single-site component.

With two distinct occupied sites u,v, all simple u–v paths have the same
parity. Otherwise at least one would be a positive-length compatible
single traversal. Any odd cycle in a two-connected block on the u,v
chain gives both parities between the two gateways of that block
(two disjoint links to the cycle, and either arc). Extend by identical
paths through the other blocks. Each cyclic chain block is therefore
bipartite and has at most two low sites, its two gateways. The
three-low-site bipartite polynomial descent in TangledDescent.md, applied
to this block at order <N, makes internal dyadic avoidance impossible.
The component has no cycle, so the forest obstruction applies. All
quantifiers in this argument allow degrees larger than three.

If direct socket-to-socket edges without an internal site are also
allowed as replacements, their effective internal cost is −1 (the
total cost including attachments is one). An opposite-color direct
edge fails the single traversal test. Two same-color direct edges can
be combined with compatible exterior paths and have negative total
internal cost, which no true cap has. With exactly one direct edge
there remain ten sockets in two triples and a four. A mixed traversal
of one triple combined with the direct edge again has negative cost.
Hence allowing such edges does not rescue the universal replacement.

The proof is a graph-level argument with independent adversarial
review, without a new Lean theorem. Its role is to restrict the proof
search to genuine exterior constraints, or length transfers which use
different exterior paths. It applies to exact equality of lengths,
not to arbitrary changes by a power-of-two factor.

**An equivalence without any size bound.** Interpret universal liftability
only for *dyadic* comparison cycles and include cycles wholly inside the
cap. A finite cap with this property exists if and only if the unrestricted
Erdős–Gyárfás assertion is false. The forward direction is constructive.
An internal dyadic has no physical counterpart using no exterior pieces,
as the true port cap is a forest. The long private exterior paths above
enforce the same single-transit restrictions even with only dyadic
cycles tested. If a cyclic leaf block occurs, it is itself a counterexample
or wedging two copies at its sole low site constructs one. If a cyclic
bipartite chain block occurs, the stated polynomial routing produces
a dyadic-free minimum-degree-three graph, with the same one-site repair
if needed. Neither extraction needs an order bound when an actual
counterexample is the desired output. Otherwise the forest case has
already failed. Conversely, from any actual dyadic-free graph of
minimum degree three keep the six native sites with their actual
mates and attach a separate copy of that graph by a single bridge
at each unused native port. All cap sites now have degree at least
three. The bridges cannot participate in any simple cycle even after
adding the exterior, and their attached graphs have no dyadic.
Every comparison dyadic therefore already is the physical cycle on
the identical exterior pieces. This equivalence concerns exterior
paths allowed arbitrary geometric lengths of their bipartite parities;
an actual least-counterexample exterior has further constraints.
