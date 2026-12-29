# Two thin pairs suffice in the signed tripod bound

29 December 2026 UTC. Written strengthening of [SignedTripodSaving.md](SignedTripodSaving.md), using its [core proof](SignedTripodCore.md). The conclusion is a dense family of actual three-rail switch systems, even when none of the individual pair prices is a power of two.

## 1. Saving with one unrestricted pair

Keep the three-foot hypotheses of the signed tripod bound, including |a+b-c| a power of two in some ordering, all three actual pair prices at most B, distinct contacts, and a private route avoiding the third foot for each pair. Thus each record occupies three different bins. For each record suppose **two** of its three bin pairs occur in at most h records each. Their common bin will be called I for that record, with the others J and K'. The unrestricted pair is JK'. This choice need not be related to the signs. With z=B/h and log_2(2B)<=z^.0001 the same estimate holds:

    number of records = O(t B z^(-.001)).

To see this, give all bins independent uniform colors I,J,K'. Keep records having their assigned roles at colors of those names. Some choice keeps at least 1/27 of the records. It now suffices to show the bound for this three-partite family, in which IJ and IK' have multiplicity at most h. One may argue by contradiction starting at t h z^.999 records **after** coloring. All other constants are as in the cited proofs.

### Core

Assign mass 1/h to each record. Induced mass is still at most the number of unordered bin pairs, using just IJ. Weighted minimum incident mass above k still guarantees more than k different neighboring bins, using IJ at I,J and IK' at K'. Expansion, connectivity and the protected-bin counts in the incidence graph are unchanged. At the choice of flanks always use a neighbor in a thin direction, namely a J neighbor at I and an I neighbor at either J or K'. Each forbidden neighbor then eliminates at most h records. Other feet of a flank record may be in forbidden bins but a chosen pair does not visit them. Avoid the at most four previously chosen record identities too. The margins of 20h on either side suffice. Every other part of the large-core proof depends only on the protected incidence graph and actual signed tests.

### Forming parents

Represent each record in the small core by IJ. Each cycle grown by Section 1 of SignedTripodSaving.md alternates I,J. Require the wide turns there and record the intervening contacts **only at internal I bins**. This loses only a constant factor. At these bins both the other labels have codegree at most h with I, so the same discount holds. No K' bin is on a constructed parent. After selection every retained record has its I foot on an active parent, and the J,K' feet on passive paths. For every such pair of labels IJ and IK' the multiplicity is at most m=2Th. There is still no restriction on JK'.

### End lists and an additional peeling rule

Use the thresholds, coordinate classes in every modulus, full price vectors and sampling in that proof. We need to sample only the passive J labels. Every use of m in that sampling, in the collision estimate and in continuing from I to either passive role, or from either passive role to I, concerns a bounded pair. During interior growth forbid all records already used on this chain. When the next role forms a bounded pair with the current one, excluding previously used labels in that role costs at most 3Km choices. At an active I we may exclude all records touching a used passive label of **either** role for at most 6Km choices. An unused third role of the selected route is harmless.

The extra issue is the correction step J to K'. Apply this additional rule throughout peeling, including after removals for sampling and between chains. In each live J class, if the number of distinct K' labels still present is at most 10K, remove the records to every K' label of multiplicity at most 10K in this class. As elsewhere a removed record is dropped in full. When the rule first becomes applicable to a class there are at most 10K different K' labels left, and new ones can never appear. Each of those labels can cause at most 10K removals charged to that class over the **entire** process. The total extra potential cost is therefore at most

    O(n W0^5 K^2) = O(n z^(.070+.240)) = o(nh z^.997).

No repeated threshold payment for the same residue class is needed. Unlike ordinary peeling this rule may decrease the potential. Subtract its whole possible cost from the initial budget when counting the disjoint chains.

### Correcting through the unrestricted pair

Only the three-link extension needs to proceed from J to K'. When leaving I choose a record in the prescribed class with **both** other labels fresh, as allowed by the two bounded pairs. Arrive at J with that record's price vector and in its coordinate class for the current modulus. If there are more than 10K different K' labels in this class, choose a fresh record to a fresh one. There are fewer than 3K previously used records and fewer than 3K used labels, so this is possible. Otherwise the particular K' of the arrival record has more than 10K records in the J class. Use another fresh one of them. The K' reached is fresh by the initial choice. Its arriving coordinate need not have been predicted. It has precisely the same price vector and its own arriving class supports the ordinary return to I via the bounded pair. During the one chain, an already used record may have touched the present J as an unused third foot. This is the reason for reserving 10K records, rather than just two, at a surviving small class.

All these exclusions cost o(tau/W0^5) on steps using bounded pairs. Remaining turns use the specified coordinate residue, and the correction increments 2A,2B',A+B'+C are identical to the original proof. No chosen connector visits an unused foot. Deleting the used labels between chains costs the same O(KU) per chain since the contacts remain distinct even on the unrestricted pair. The remaining residue, common-window and final lifting arguments are unchanged. This proves the saving.

## 2. Dense signed modules on one actual route

Take the single path or cycle of [the five-tripod application](FiveTripodSwitches.md#5-dense-unit-stars-on-one-path-or-cycle), of at most O(M L^b) sites, L=ceil(log_2(2M)). Suppose there are m>=M/L^a records with all three feet on the route, every record satisfying the private support and signed test, and all three prices bounded by L^c for a fixed c. The interiors miss the route. Use

    u=a+b+c+2,    B=ceil(L^(5000u)),   z0=ceil(L^(2000u)),
    h=floor(B/z0).

Split into consecutive disjoint B-site bins, allowing a short last bin. Suppose at least m/2 records have feet in three different bins. Call a bin pair heavy if it occurs in more than h of these records. For the records with at most one heavy pair, both other pairs have multiplicity at most h even before restriction. The bound of Section 1 applies and discards only

    O((1+M L^b/B) B z0^(-.001))=o(m)

records. Each remaining triple uses two heavy pairs sharing a bin. Each bin has at most 2B/h heavy neighbors by counting its contacts twice. There are only O((1+M L^b/B) z0^2)=o(m) possible remaining triples. Throw out triples with fewer than 257 records and select greedily disjoint triples of bins. This gives Omega(m/B) modules, each with five records in common order after the separate rail orientations. Use the three-rail identity with the signed role of the third record in its resulting order. At least an inverse logarithmic fraction of modules have the same absolute step d, a power of two at most 2B. Omit the others before any surgery if desired. The adaptive co-orientation can be chosen after this thinning, since the admissible step on a chosen third record is invariant under renaming rails.

The price compression now gives an independent progression of at least Omega(m/(B log^2(2B))) increments of size d on one actual path with the same ends or on one actual simple cycle. If every signed relation has absolute value two, the step is two and the extra thinning by step is unnecessary. This conclusion reserves no simultaneous complementary trajectory. Two close feet in a single bin remain subject to the separate local conditions of FiveTripodSwitches.md.
