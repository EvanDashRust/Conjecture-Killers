# A linear rank lower bound after deleting any set of labels

Use the real weak-interval setting of [the arm projection](signed_connector_packing.md) on a finite simple logical graph G below the one-defect comparison, with all genuine active slots offering \([a,2a+1]\), and all other edges bare. Each simple circuit must lift independently at those choices. Let H be **any** h sites containing all degree losses (degree below three), for instance the two marker ends together with an arbitrary hub set. Put \(L=G-H,\ n=|V(L)|\) and let \(r=|E(L)|-n+c(L)\) be the cycle rank, counting all components.

**Finite claim.** With K the fixed balanced-subdivision constant of [the power count](signed_connector_packing.md), set \(F=2K+2\). Then
\[
   \boxed{\qquad n\le4r+(18+24F)h .\qquad}                       \tag{1}
\]
Neither a degree cutoff on L nor a deletion tie-break is needed. In particular whenever \(h=o(n)\) one has \(r\ge n/4-o(n)\), including labels selected *after* looking at all slots. An order-\(o(n)\) feedback set is impossible. This sharpens the low-chain comparison of [Vivian 366](https://github.com/EvanDashRust/Conjecture-Killers/blob/2ec7d0b0d8976cdff9c82643e7fa1bcc6e6e20c4/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-366.md) for selected labels, using [Pass 364's contact projection](https://github.com/EvanDashRust/Conjecture-Killers/blob/2ec7d0b0d8976cdff9c82643e7fa1bcc6e6e20c4/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-364.md) twice. Earlier work in this campaign used the length-two and length-four projection for a linear bound when the exterior is a forest.

## Dealing with unbounded-degree centers

For any site set Z, at most \(3|Z|\) sites outside Z have at least two neighbors in Z. Indeed take a two-edge path through each such site. Those with a nonbare incidence on the path give a forest on Z, since an active and a bare slot together have an interval of nonnegative excess. This also excludes an active parallel pair. The entirely bare paths give a simple dyadic-free projection on Z by the square test and doubling on lifted circuits. Its order is below N, so it is 2-degenerate. These two counts imply the assertion. Every site of degree at most one in L therefore belongs to a set of size at most \(3h\).

Let S be the sites in L with a neighbor in H. Fix one such contact per site. Take a maximal **vertex-disjoint** family of two-edge paths in L with both ends in S. The center may itself be in S. All selected triples can be extended independently by the chosen contacts to give a family of four-slot connectors between H labels. Two equal endpoint labels would give a four-slot circuit, forbidden either by four bare units or by signed cost at most two. All other extensions have private interiors off H and number at most Fh by the signed projection. Thus a set D of at most \(3Fh\) low sites, the union of the triples, meets every such path.

In \(L-D\) every vertex now has at most one neighbor in \(S-D\). High degrees at D do not justify charging all its incidents individually. Instead enlarge the label set to \(H\cup D\). At most \(3(h+|D|)\) sites of \(S-D\) have a second neighbor in this enlarged set. Every remaining site of \(S-D\) still has at least two neighbors in \(L-D\), and no two of these remaining sites can share a neighbor there. Counting these disjoint neighbor sets gives
\[
                   |S|\le n/2+3h+4|D|\le n/2+(3+12F)h .         \tag{2}
\]
There is no need for an upper degree bound even on an endpoint of a removed triple.

## Rank

Every site outside S in L contributes at least one to the sum of \(\deg_L-2\). Among S, all but at most \(3h\) sites contribute nonnegatively, and the rest each cost at most two. Hence
\[
        2r-2c(L)\ge n-|S|-6h\ge n/2-(9+12F)h .
\]
This proves (1). Adding sites to H to meet all cycles gives the feedback assertion, since (1) applies again with rank zero. It is valid in particular on any subregion whose lost stars are included among the labels before testing.

The bound does not force the cycle rank to be sublinear. It identifies the missing opposite inequality should one seek a contradiction from the low regions. It does not give disjoint physical realizations of an arbitrary cycle basis.
