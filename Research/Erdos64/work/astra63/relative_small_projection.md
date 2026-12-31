# Removing the ambient logarithm for the probe menus

31 December 2026 UTC. This is the small-menu version of [menu projection §1](menu_projection.md#1-a-projection-for-private-link-menus). It is used on the sparse side of [the microscopic probe](relative_probe_step.md).

Take t disjoint physical path bins with at most B sites apiece. A record joins sites of different bins, all contacts distinct. It uses one private support missing all bins except those sites. Its menu gives true simple passages between its two fixed contacts using that support. Record supports are disjoint. Suppose each record has either a power price, allowing one and two, or two prices differing by one or two. The indicated prices are positive integers at most B. The number of records on each bin pair is at most h. With \(z=B/h\ge1\) require only
\[
                            \log_2(2B)\le z^{.0001}.
\]
In a dyadic-free union the number of records is \(O(tB z^{-.001})\), with no condition on t. Power records already satisfy this by [signed saving](SignedTripodSaving.md#statement). Partition the remaining records by whether the chosen difference is one or two. We prove the bound separately for each. It is enough to treat \(z\to\infty\).

## 1. A core for a fixed difference of one or two

Use the [small dense core theorem](SignedTripodCore.md#statement) with the mass \(1/h\) per record, replacing its two-foot power condition by the stated pair of prices. Precisely the same conclusion holds. We check the adaptation, since simply choosing a single price of each varying record would not justify the original core condition.

All induced choices depend only on recorded endpoints. For the expansion of the incidence graph attach a representative price to each link in the two-foot convention, one half on each of its two spokes. Use this convention at all tree and reserve connections. Half-price spokes are formal; every completed record in a circuit is taken at its real representative passage. The contact-degree and order bounds, vertex cuts, large-order contradiction regime \(n'\ge B^{5000}\) and parameter \(R=\max(B,\lceil\log_2(2n')\rceil)\) are unchanged, where \(n'\) is the order in bins of the selected minimal system. In particular reserve pruning and the large-set linkage budget in [the core proof §§1–2](SignedTripodCore.md#1-dense-core-and-incidence-expansion) are unchanged.

At [the central configuration §3](SignedTripodCore.md#3-a-signed-switch-from-a-record), choose a two-foot central record with the flanks and the external paths as there. Use one of those two exterior paths and the center link for a single circuit. This uses at least three protected bins, because the flank route passes through a different protected neighbor. Take the two prices of the central link in separate copies of this **calculation** on the same topology. Denoting the two circuit prices by c and c′ we have
\[
                             |c-c'|\in\{1,2\}.
\]
For each price separately attach three disjoint stems to distinct fresh reserves as in the cited proof. Keep its real price on the two central spokes when measuring this circuit and the changes on its arcs.

Here is the detail for formal half-edges. All three stem ends on this circuit can be taken off the link's internal record vertex. That vertex has degree two in the incidence expansion, both its edges on the circuit, so a stem from outside truncated at its first hit cannot meet it first. The link is private. The arcs between the three hits therefore either take that link in full or miss it. Each of the three switches between a pair of stems is an honest choice with fixed reserve contacts. Stems, or an arc away from this record, need not commit any different price to that record. The three signed changes \(c-2c_i\) sum to c when the three successive arc prices are \(c_i\), and similarly for c′. Reverse the second three signs to get six signed changes with total a nonzero signed power of two.

As there, only one of those changes from any one system will be used on a particular circuit. The arrays have length six instead of nine, with entries \(O(R^{10})\). The same \(R^{145}\) systems, \(O(R^{170})\) off-reserve budget and pigeonhole of \(R^{50}\) equal arrays suffice. Take one different system per entry. The repeated available step is the power one or two, within the former allowance \(2B\). The directed-cycle and padding proof of [§4 of the core calculation](SignedTripodCore.md#4-correcting-a-growing-modulus-at-the-end-trees) is now unchanged. In particular completed passages are real, and the two different costs of a central link are never needed simultaneously. This gives the claimed extension of the small-core theorem.

## 2. The quantitative bound

Given at least a sufficiently large fixed multiple of \(thz^{.999}\) varying records, the extended core theorem produces an induced subsystem on \(t'<B^{5000}\) bins with minimum incident mass above a fixed large multiple of \(z^{.999}\). This is the same counting invocation as in [signed saving §1](SignedTripodSaving.md#1-producing-long-cycles-with-many-genuinely-free-contacts). On this subsystem use the menu proof with one representative per record and retain the other price as an option on the residue-correction tail. Every menu qualifies because no odd prime divides both its prices. Its logarithmic estimate now needs only
\[
                       \log_2(2Bt')=O(\log_2(2B)).
\]
The absolute factor 5002 here has no effect on the proof. For instance the diameter estimate is \(O(\log^3(2Bt'))=o(z^{.004})\), and the variation count used there is still \(O(z^{.0781})=o(z^{.100})\). The parent lengths, list sizes, peeling costs and sampling calculation were all in terms of this subsystem, with \(O(\cdot)\) constants. Thus the same contradiction follows. This usage takes the core itself for the short-cycle growth stage, without applying a further large-order reduction at \(t'\).

The usual signed tripod and [two close feet](CloseTripodProjection.md#statement) already have logarithmic conditions only on B. In [two thin pairs](TwoThinPairs.md#1-saving-with-one-unrestricted-pair), check the following detail if extending beyond the menu version. At a protected central three-foot record with two bounded pairs, the proof uses the two flanks at its **common** thin-pair bin, and one at each of the other two bins. The first two can indeed be taken in different protected neighbors, and the latter two in protected common-role neighbors. This gives the same signed cycle system, with one occurrence of the sign combination per different system. The packing and end-list argument is that of two thin pairs, without using an upper bound on the original number of bins.
