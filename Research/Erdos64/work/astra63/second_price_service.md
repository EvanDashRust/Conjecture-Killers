# Two different destinations of diverging price are necessary

31 December 2026 UTC. Strengthening of [long private service](long_private_service.md) by isolating one high receiver with the [distant destination theorem](distant_price_receiver.md). This does not require bounded prices on the contacts with the one allowed receiver.

## 1. Statement

Use the actual sparse linkage bins, \(S,Z,H=S\cup Z\), \(n=\Theta(M)\), and assignments of [long private service §1](long_private_service.md#1-statement). For a component assignment at station x use its full W with all real contact edges. For each **distinct** contact \(v\ne x\) write
\[
                         p(x,v)=\max A_{xv}.
\]
These are maxima of actual proper prices from x. Let \(d_2(x)\) be the second largest of these numbers, allowing a tie at the largest. There are at least two other contacts by 3-connectivity. For every fixed integer \(B\ge1\),
\[
    \#\{\text{direct}\}
           +\tfrac34\,\#\{\text{component assignments with }d_2(x)\le B\}
                                      \ \le\ n/2+o(n).             \tag{1}
\]

Thus on a list covering \(n-o(n)\) sites, at least \(n/3-o(n)\) assignments need two different destinations with unbounded prices, using a sufficiently slow common threshold. One may keep linearly many of them in **different** W and take one of the two destinations always to be the same y, on a track and with an \(\Omega(b_W)\) menu. The latter statement uses the [forced receiver](forced_occupied_receiver.md); the other destination need not be far or receive a dense set.

## 2. The exceptional contact

Consider W with at least one qualifying assignment in (1), choosing one such x per W. At most four assignments are affected by dropping one W. Use \(b=b_W\) for the maximum over every proper pair. By a first hit on a longest passage through W, some \(p(x,v)\ge b/2\). Suppose first that b tends uniformly to infinity on the list. Then the only price maximum above B is at a single contact y. For any fixed loss fraction, the distant destination theorem puts these y in a bounded list in H outside that loss. Indeed the supplied menu of size at least cb can only be at that one label. In particular y is not fresh.

Equivalently, at any given tolerance there is a sufficiently large **fixed** D above \(2B\) and a fixed bound on list size, such that the preceding conclusion holds for all these records with \(b>D\), up to that tolerance times n exceptions. Otherwise take a violating sequence with D and the permitted list size both tending to infinity and use the same theorem. We work with this fixed-D formulation. For \(b\le D\) keep the original bounded-service test. On \(b>D\), for any two contacts other than y all proper prices are at most \(2B\). Indeed this holds for pairs involving x, and for any other pair attach x at a first internal hit in W and use the longer of the two halves.

All the other contacts in H in these large records can likewise be confined to a bounded list, up to any prescribed further loss. Take one proper x,v offer of price at most B for **every** such v, retaining x as the assigned site. If a linear sublist with one choice per record had uniformly sublinear receiving loads, separate the chosen fixed price and source flank. Both signs at each receiver are then injective. Off-path labels are excluded by [signed arm concentration](signed_arm_concentration.md#2-real-arms-at-the-lowest-opening) and opposite and distant occupied labels by [the occupied rank test](signed_occupied_rank.md#1-scope). Same-flank sublinear spans are excluded by [the bounded-change test](long_private_service.md#4-simultaneous-control-of-the-actual-labels), except possibly at equal-span offers. In the latter case x lies within B logical sites of an H label and there are only \(o(n)\) such distinct starts. Equivalently use a maximal selection with loads at most \(\lfloor\lambda n\rfloor\), for sufficiently small fixed \(\lambda>0\). Its size is below any desired tolerance times n by diagonalization. Every available offer on the remaining records ends at a saturated label. This gives the bounded list simultaneously for all their H contacts, without bounded incidence multiplicity.

## 3. Any large price sits on one last slot

In each large record keep the logical W, x, and a temporary sink q joined to each site of W with a contact different from x and y. Also retain all x incidences and temporarily join x to q. This graph is 2-connected. Deleting q or x leaves it connected, since W itself is connected and another contact exists. After deleting any interior site, each remaining open component has an incidence at x or at another label different from y: otherwise that site and y disconnect the original skeleton. This is the same auxiliary graph as in [the fixed receiver core test](receiver_bipartite_core.md#3-every-edge-except-the-slots-to-y).

Every x,q path other than the temporary edge opens to a proper x-to-other contact passage at a real incidence. Thus its logical length is at most B, and every used slot individually costs at most B at its true maximum. Each non-temporary edge occurs on such a path by 2-connectivity, allowing any represented last incidence at q. No price of a merged graph has been used. The circumference is at most \(2B\) by two disjoint approaches from x,q to a cycle and the longer arc, or directly by the same path bound on a cycle through both. Thus each logical path costs at most \(4B^2\) in logical steps by the [vine bound](vine_triples.md#a-vine-and-the-path-intervals-it-omits).

Consequently in a true proper passage through W all but a possible last slot at y cost \(O_B(1)\) in total. By [whole-component arm access](arm_access_consequences.md#1-uniformly-small-nonbare-bills), outside \(o(n)\) records every such y slot has maximum \(o(M)\), so \(b=o(M)\) uniformly. This is essential for the final power images, which will include the actual choices on the y slots.

The same calculation gives a separate quantitative test even without fixed B. With \(B=d_2(x)\), remove the largest-price destination y, resolving a tie arbitrarily. Every simple path in W has \(O(B^2)\) logical steps by the same argument. Add back any two contact steps and use the uniform \(o(M)\) nonbare bill on proper passages, which does not require the exceptional target to be specified. Thus on a linear list with \(b\ge\delta M\) one has
\[
                          d_2(x)\gtrsim_\delta\sqrt M
\]
outside \(o(M)\) records. This does not use a second high-degree bound.

## 4. Service and images

Fix the bounds and losses in §2. Use the [exact-pair reduction](sparse_linkage_bins.md#4-two-further-consequences) for the larger of \(D,2B\), discarding negligible exceptions. On the large records, since y is old, every fresh pair has maximum at most \(2B\). Thus there are only one or two fresh sites, and in the two-site case every proper passage is exactly the measured rail gap. The physical distance between the two fresh sites in that case is at most \(2B\) on the large records.

Merge the H contacts just within each W, without rail edges. In the large records these contacts are all in a bounded common set. A failure, including a duplicate, opens a power path between two different old labels. It may visit one or both fresh contacts internally. Splitting there gives at most three proper portions, so its price is at most \(3b\). Different W are private off their old and fresh labels. At any fixed fresh site only \(O_B(1)\) such W can meet it, because each has an assigned x within \(2B\). Thus we can separate the records into boundedly many lists with disjoint fresh sets by greedy coloring. At one fixed power and old pair there is at most one failure per list, by doubling. Therefore the large records cost \(O_{B,\epsilon}(\log(2+M))=o(M)\) failures for the fixed tolerances, since \(b=o(M)\). On the short records the same calculation with \(3D\) and \(O_D(1)\) lists works even on all of H, projecting separately at each power as in [long private service §2](long_private_service.md#2-fold-one-short-component-at-a-time).

Use [the exact folded service](long_private_service.md#3-service-at-an-exact-fresh-pair) on the successful records. This argument requires only the one fresh site or exact two-site datum, with its two actual incidences alternatives, and the true single-fold comparison. It gives the same two images per one assignment and at least three per two assignments. All unfolded power choices have price \(o(M)\), since they are proper x-to-old or other-fresh-to-old passages. The contact relocation and site multiplicity bounds depend only on \(B,D\), because the **fresh** gaps are bounded, regardless of the costs at the opposite ends. Large-record offers already use a bounded list of destinations. Take the short-record offers and direct arms on a further bounded list up to arbitrarily small additional losses by [the simultaneous service conclusion](long_private_service.md#4-simultaneous-control-of-the-actual-labels).

Now apply [the two-image calculation](long_private_service.md#5-two-signs-when-a-support-may-be-used-in-two-tests) with the common largest power bound \(D_*=o(M)\), increased if necessary to exceed \(2B+D\). Its dyadic scale deletions cost \(O_{B,D,\epsilon}(D_*)=o(M)\) at fixed tolerances, not a separate \(D_*\) at every power. Two assigned sites of one W are closer than the half-width reserved in the shift test, and the bounded relocation multiplicities were checked above. Inter-owner comparisons are between genuine private arms. The comparison is two images per direct or single-contact assignment and at least three per assigned pair against \(n+o(n)\) possible positions. Let the fixed loss tolerances decrease. This proves (1) and the claimed lower bound for the other assignments.
