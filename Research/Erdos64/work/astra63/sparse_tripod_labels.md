# A power saving for private tripods reaching single-site exterior labels

31 December 2026 UTC. This uses the [private-arm estimate](sparse_reachers.md), [permutation rungs](permutation_rungs.md), and [signed tripod pricing](SignedTripodSaving.md). The terminal role may be a single site used repeatedly. We avoid needing a distinct contact there by keeping that role entirely away from the long parent cycles. The cap on its degree will use the **whole original path** as sampling unit.

## 1. Statement

Let a simple dyadic-free graph have n sites. Let H be a set of sites and \(\mathcal P\) a list of pairwise disjoint paths in its complement, with
\[
                           |H|+|\mathcal P|=O(n^{1-\epsilon})
\]
for fixed \(0<\epsilon\le1\). Suppose there are tripods as follows.

* Each has two different tips on **one** path of the list, the third tip y in H. All tips on the path list are distinct over all records.
* The legs are positive-length simple paths sharing only the center. The leg to y has one or two edges. No path site or H site lies on the tripod except its three tips.
* Tripods are disjoint except for possible coincidences of the third tip. For a given original path the third tips on its records are distinct.

Then the number of records is \(O(n^{1-\xi})\) for some \(\xi>0\) depending only on \(\epsilon\). Constants also depend on the input constant. No minimum-order license or maximum degree is required for this lemma.

Use \(B=\lfloor n^{\epsilon/1000}\rfloor\), taking n sufficiently large. Drop tripods of more than \(B^{.01}\) edges at a cost \(O(n B^{-.01})\) records by disjointness of the open supports. For each remaining tripod the sum of the two prices involving y less the remaining price is twice the length to y, hence is two or four.

## 2. Nearby tips

Suppose the two path tips have distance less than B along their path. Greedily keep a subfamily with pairwise disjoint closed spans. This loses at most a factor \(O(B)\), using distinctness of the tips. In all the original paths replace each kept span by the passage across its tripod. The resulting paths are simple and mutually disjoint. Every kept center now has a private arm at power price one or two to its actual y. The y labels are distinct on each resulting path.

By [the direct estimate (2)](sparse_reachers.md#1-statement), at most \(O(n^{1-\epsilon/500})\) were kept. Thus the original near count is \(O(n^{1-\epsilon/1000})\).

## 3. Distant tips on a pair of busy bins

Partition every path into consecutive bins of B sites, a last shorter bin allowed. The bin count is \(t=O(n/B)\). Remaining tripods have their path tips in different bins. A pair of bins is busy when it has more than
\[
                                 h=\lfloor B^{.95}\rfloor
\]
records. Choose a maximal collection of bin-disjoint busy pairs, of size r. All records on busy pairs cost at most \(2Br\) since every such pair meets the selected bins.

On each selected pair take all its records as rungs between its two bins, using only the path between the two path tips. By the [two-rail permutation theorem](permutation_rungs.md), one simple path between the ends of one bin traverses at least \(c B^{.95\cdot.75}\) of these rungs, for an absolute \(c>0\). Its total order is at most
\[
                                B'=\lceil 8B^{1.01}\rceil
\]
since there are at most B rungs and each has at most \(B^{.01}\) edges. Every traversed center supplies an arm of price one or two to H. Unused rungs create no requirement. Different selected pairs give vertex-disjoint paths with private open arms. For each such path all y labels are distinct, by the hypothesis on the original path containing **both** bins.

Apply [the interval estimate (1)](sparse_reachers.md#1-statement) at \(B'\), \(P=2\), with one interval per path. Thus
\[
          rB^{.7125}\ll r(B')^{2/3}+(B')^9 |H|\log^{14}(2+n).
\]
Since \(1.01(2/3)<.7125\), absorb the first term. In particular the total \(2Br\) has a fixed power saving against n since \(B^{11}|H|\log^{14}(2+n)=O(n^{1-\epsilon/2})\).

## 4. The remaining bin pairs with a degree cap at H

All remaining pairs of ordinary bins have multiplicity at most h. First impose a cap of \(4B\) records at any one y. We show that for a set of m ordinary bins and k such exterior points supporting a subfamily its size is
\[
                              O((m+k)B^{1-.00005}).            \tag{1}
\]
The logarithmic bounds in the projection arguments are automatic here, as n is polynomial in B and the saving parameter \(Z=4B/h\) grows at least as \(B^{.05}\). We may count a point as a one-site bin. Choose a bipartition of ordinary bins retaining at least half of the records with tips in different classes. Call the ordinary classes I,J, the point class K. There is multiplicity at most h on every bin pair: one for either ordinary class with K by the original per-path condition. We will use the repeated passive convention of [occupied power bins §1](occupied_power_bins.md#1-a-simple-projection-with-repeated-passive-contacts) in the three-role argument. Here are details to check the required extension.

**Parent formation.** Use [signed tripod pricing §§1–5](SignedTripodSaving.md#1-producing-long-cycles-with-many-genuinely-free-contacts) with numerical bin bound \(4B\), multiplicity h and parameter Z. There is no need for its large-order core reduction: the whole graph of bins already has logarithm \(O_\epsilon(\log B)\). In a contrary list of more than a sufficiently large constant times \((m+k)h Z^{.999}\) records, use just the IJ representative pairs of mass \(1/h\), each arising from one record. Their total mass exceeds \((m+k)Z^{.999}\), and at each bin it is at most Z. The long-parent construction thus applies directly on at most \(m+k\) bins. The minimum-order dense subsystem at each greedy step has the required expansion and diameter after the small deletions, since \(O_\epsilon(\log^3 B)=o(Z^{.004})\). Parent cycles use actual IJ steps, and no K point occurs on one of them. In particular the distinct-contact requirement for the long turns holds. As in [the two-thin-pair proof](TwoThinPairs.md#forming-parents), record the free internal contacts **only at I**. This still leaves a constant fraction of the internal turns by alternation. Excluding records whose J bin belongs to the same parent loses at most \(2\lceil Z^{.004}\rceil h\) per I bin. No K bin needs exclusion.

Randomly activate parents as in that construction, requiring the J bin of each retained free incidence to be outside active parents. A retained record has exactly one active contact. The open tripod cannot be used in an active parent: the represented IJ edge of any such record would have both bins on the same parent. There are \(\Omega((m+k) h Z^{.998})\) retained records, with private open supports outside the active parents, passive J bins and K points. The per-pair multiplicity among the new labels is at most \(2\lceil Z^{.004}\rceil h\) for all three pairs. One of the ordinary bins might be joined to many different K labels, but each pair with the same label still has multiplicity at most one before forming parents.

**Classes and progressions.** Use the exact simultaneous sector, modulus and price-vector classes of §§2–3 there. Each K point is one passive sector of coordinate zero. Count records at such a point by incidences. Its cap \(4B\) is within the upper contact bound \(U=\lceil4B Z^{.005}\rceil\) used in the proof, including when all these records have the same actual contact there. Each active sector has distinct positions. Sample **only J** for the two end lists, growing the interior chains between active parents through J. All active-parent turns, the variable progression and the grouping by its step W therefore need no distinct coordinates at K. In avoiding used labels, the exclusions in every prescribed incoming class cost \(O(\lceil Z^{.004}\rceil h(Z^{.120}+Z^{.014}))\), negligible against its threshold of order \(hZ^{.990-5(.014)}\), by all three pair caps. A record is removed in full at each peeling step, regardless of which of its turns might be needed.

**Residue and closure.** For prices \(a=IJ,b=IK,c'=JK\) use the three extensions in [§4 there](SignedTripodSaving.md#4-the-adjustment-on-fresh-records) with increments \(2a,2b,a+b+c'\) modulo the odd part of W. The signed price \(b+c'-a\) is two or four, so these generate all residues there. The extension through a fresh K uses only that point as its turn, cost zero exactly, and the two incident records are different. The same incoming price-vector class has the necessary fresh exits by the preceding count. No K point is visited twice in one chain. Delete all used labels and incident records before the next chain, including all records at each visited K, at the same \(O(U)\) per label. The ordinary J end lists have unchanged loop, parallel-pair and contact estimates. The final simple end graph and the common-window cycle in §5 there use only these ordinary J labels for joining, so a shared K cannot become a repeated visit on lifting. The possible unused third foot of an end record is avoided by its actual IJ route. These are all the uses of contact distinctness, proving (1) since \(hZ^{.999}=O(B^{1-.00005})\).

## 5. Removing the cap

Use (1) first for K points of degree at most B. For a dyadic class \(s\le\deg<2s\) above that threshold, beginning with \(s=B\), there are at most \(tB/s\) such points. Keep each **whole original path** independently at rate \(p=B/s\). Its two ordinary bins in a given record survive together. Conditional on retaining a record, the expected number of surviving records at its K point is at most \(1+2sp\), since all its other uses come from distinct other original paths. Drop every K point with more than \(4B\) remaining records. By Markov's inequality each original record of this class survives with probability at least \(p/4\) for large B. The expected number of ordinary bins plus even the original K points of this class is at most \(2pt\). Apply (1) in each outcome and take expectations. This gives \(O(t B^{1-.00005})\) records originally in this class.

There are \(O(\log n)\) classes. Since \(t=O(n/B)\), \(|H|=O(n^{1-\epsilon})\), this has a fixed power saving in total. This proves §1. Sampling unrelated individual bins instead of entire original paths would lose an extra factor p and is not used.
