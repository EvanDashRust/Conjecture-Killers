# Three separated contacts with one short dyadic arm

29 December 2026 UTC. This addresses the three-contact case of [short crossing reduction](short_crossing_reduction.md) when **all three** pair spans are large. The third rail is used only within disjoint small cells.

## Statement

Use an actual logical cycle and the price-trimming hypothesis of the least weak-singleton opening. Write \(M\) for the global logical circumference, \(L=\lceil\log_2(2M)\rceil\). Take \(F\to\infty\) with \(F\ge L\) and set
\[
           \ell=\log_2 F,\qquad
           B=2^{\lceil\ell^3\rceil},\qquad U=2^{\lceil\ell^{110}\rceil}.
\]
Suppose \(UL^2=o(M)\). At every fixed \(a,c\ge1\) the following family has size \(o(M/F^a)\).

Each record has three distinct contacts on the cycle with all cyclic pair spans at least \(2U\) in logical steps. Each pair can be joined by a genuine path of a specified positive integer price at most \(F^c\), otherwise missing the cycle and the third contact. The three paths of one record need not be simultaneously available. Different records have disjoint supports, including their tips. Require some signed expression of the three prices, with two plus signs and one minus sign, to have absolute value a power of two. This includes a bare tripod with an arm of length one or two. All choices in the proof, including the rail prices and selected record paths, are simultaneously realizable whenever their logical supports are disjoint.

One may use exponents \(u,v\) in place of \(3,110\) whenever \(u>2,\ v>34u\). A close pair of contacts requires a different argument.

## Three nested scales

Suppose there are at least \(M/F^a\) records. Cut the cycle at its \(O(L^2)\) exceptional edges in [price trimming](route_trim.md), and once if necessary. The remaining total chosen rail price is \(O(M)\). On each piece assign integer coordinates by these prices. Label the three contact roles A, B and C by order from a fixed origin on the original cycle.

Choose a fixed price triple \(p_{AB},p_{AC},p_{BC}\), losing at most \(F^{3c}\). Let \(g\) be its gcd. It is a power of two by the signed expression, with \(g\le F^c\). Keep a common coordinate residue per role modulo \(2g\). Increasing a loss exponent to \(a_0=a+6c+4\), there remain at least \(M/F^{a_0}\) records. On a given rail every gap between retained contacts of the same role has price divisible by \(2g\).

Put
\[
 d=2000(a_0+2),\qquad a_j=a_{j-1}+2d+4\quad(1\le j\le3),\qquad
 h=2^{\lceil(a_3+20c+20)\ell\rceil}.
\]
At each width \(U,B,h\) take aligned half-open bins in each coordinate piece. The partitions are nested by powers of two. Ignore empty bins and use the actual rail segment between extreme sites in each other bin. At width \(T\) there are \(O(M/T)\) of them, with at most \(T\) physical sites each. The three tips of a record are in three different bins by the span hypothesis.

Apply [two thin pairs](TwoThinPairs.md) at each width to the records having fewer than two pairs of multiplicity above \(\lfloor T/F^d\rfloor\) in the original trimmed family. All prices are at most \(h\), the signed relation is real and the scale requirement \(\log_2(2T)\le(F^d)^{.0001}\) holds. This discards \(O(MF^{-.001d})=o(M/F^{a_0})\) records over the three tests. On every bin at most \(O(F^d)\) other bins form a heavier pair with it, by the number of contacts. Thus a collection of \(s\) bins supports only \(O(sF^{2d})\) possible triples of the remaining records, using two heavy pairs meeting at a bin. This counts all three choices of the common bin, and bounds ordered triples as well.

There is a \(U\)-triple with at least \(U/F^{a_1}\) records. Within it there are \(O((U/B)F^{2d})\) possible \(B\)-triples. Discard those of size below \(B/F^{a_2}\), losing a vanishing fraction. A greedy choice of triples with all bins disjoint gives \(\Omega(U/(BF^{a_1}))\) such triples since each selection costs at most \(3B\) records. Within each selected \(B\)-triple the identical count at \(h\) gives \(\Omega(B/(hF^{a_2}))\) disjoint \(h\)-triples of size at least \(h/F^{a_3}\). Here and below the three letters denote the three actual rails of the chosen \(U\)-triple.

## A spare rail and two independent straight changes

Within an \(h\)-triple, select at least \(\lfloor F^{3c+3}\rfloor\) records ordered alike after orienting the three rail intervals independently. Indeed ordering the first and using the monotone subsequence theorem twice gives at least the fourth root of the initial count up to rounding. Trim the subinterval on each rail to its first and last selected tips.

We will keep two through paths from A to A and from B to B in this order, using the C interval as a spare. Both paths must admit independent alternative prices differing by \(2g\). The choices do not use any outside part of C. Every price of a complete through path from its own left port to its own right port will be divisible by \(2g\).

Start with A active, B occupied by the other path, C vacant. A predetermined switch may transfer one path to the vacant rail at a fresh record. The third rail at that record remains in its previous status. At any station, a used pair route misses the unused third foot, so the other path on that rail is undisturbed. Move in the common order throughout, using a new index for each switch. Between switches each occupied rail follows its original subinterval. All intervening unselected contacts are ordinary sites of the rail if traversed. No off-rail route of an unselected record is used. Thus all switches, detours and straight portions are simple and disjoint across the two paths.

Offer the following three operations, each followed by restoration with the inverse switches in reverse order on fresh records.

* For the pair A,B first transfer the other path from B to C.
* For A,C make no initial change.
* For B,C first transfer the active path from A to C, then the other path from B to A.

In each middle section the active path is on one of the indicated rails and the other indicated rail is vacant. Use triples of new records in the section. At a triple \(i,j,k\), follow the straight active rail or detour to the free rail and back through any two records. With prices \(D_0,D_{ij},D_{jk},D_{ik}\) these give
\[
                     D_{ij}+D_{jk}-D_{ik}-D_0=2p
\]
for the chosen pair price \(p\), by cancellation of the two rail gaps. The other path stays fixed. Each triple starts and ends in the same state. By [the first collision grouping](FiveTripodSwitches.md#3-compression-to-a-true-increment), \(O(\log h)\) successive triples give two actual choices differing by \(2p\). Both are true single passages.

There are integers \(z_{AB},z_{AC},z_{BC}\) of absolute value at most \(O(F^{2c})\) whose linear combination of the three prices is \(g\), by two applications of the extended Euclidean algorithm. Use \(|z_{ij}|\) groups on the corresponding pair and orient the comparison of the two prices by its sign. Thus one obtains two alternatives differing by \(2g\) on the active path. In a later section repeat the entire construction with the roles of A and B exchanged. The other path now receives its own two alternatives. All four simultaneous choices are disjoint. In particular, a free portion of a rail traversed in one choice is never required by the complementary trajectory. The total number of records required is \(O(F^{2c}\log h+1)\), within the supply.

Every rail portion has length a multiple of \(2g\). Each path uses an even number of crossings of each pair of rail names, since the positioning switches are restored on that same path and each detour uses its pair twice. Hence its price is divisible by \(2g\). All these constructions cost \(O(h)\) since the rail sum is at most \(3h\) and the chosen crossings cost \(O(F^{3c}\log h)\). As another, separate use of the same record bank we can join any one end of the A interval to any one end of the B interval by one \(AB\) route with the appropriate rail pieces. Its price is \(p_{AB}\) modulo \(2g\) and \(O(h)\). Use an interior record to avoid the unused ends. We call the pair of primary intervals with these two options a local pair.

## Making all fixed pairings

In the chosen \(B\)-triple the local pairs have disjoint A intervals, disjoint B intervals and mutually private C supports. Their orders on the two primary rails are arbitrary. The intervals can be used in either direction. Any one can be passed straight on both rails independently, or on just one rail with its own choices. The single crossing option is used only when neither of those straight visits is needed. We claim that deleting the two extreme pairs in each primary order cannot leave a monotone list, for all sufficiently large parameters.

Suppose otherwise. Orient the two primary rails so the remaining order agrees. Reserve single \(AB\) closers from alternate local pairs, and place between successive closers a local pair with its two straight options on A and a fixed straight option on B. Close any consecutive subchain by its two actual closers, using the original rails through all other omissions. One can take the closer contact itself as the section end on each rail. The flank portions within each reserved local pair remain on their own rails. On the through passages every prescribed low and alternative has the proved residue. Divide prices by \(g\). Both closer prices are \(p_{AB}/g\) and all intervening baseline increments are even. Every such closed cycle has even total in these units, with independent steps of two between successive closers.

There are \(B/F^{O(1)}\) or more reserved sections and the total baseline is \(O(B)\), using disjoint intervals, the three rails and the \(O(h)\) cost per local pair with at most \(O(B/h)\) such pairs. The closing prices are \(F^{O(1)}\). Thus [Pass 403, Section 4](https://github.com/EvanDashRust/Conjecture-Killers/blob/f3eb6c5/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-403.md) gives a power in these units, since \(\log B\gg(\log F)^2\). Multiplying by \(g\), a power of two, gives a genuine physical dyadic. This proves the claim.

Trim the two primary intervals at their outermost local pair positions on each rail. For either of the two perfect matchings between different primary rails choose two internal local pairs with the appropriate relative order. For the cap matching take them in the same order, and for the swapped through matching in opposite order. Such choices exist by the claim. Use one \(AB\) route in each to join the required outer rail portions. These two options use different records in different cells. The two intervening primary intervals between cut tips are omitted. No partial passage through the C rail is needed in these two cells.

Every retained flank contains a full extreme local pair interval on its own rail. On those intervals take the straight options already proved. If both intervals of a local pair are used they admit independent choices, even for different flanks. If only one is used it has its own choices unconditionally. Give each path an independent step of \(2g\) using one of its flanks. For the straight perfect matching use the ordinary two rails except at a single local pair whose straight passages both vary independently. Unneeded visits in a matching can simply be omitted to supply individual paths. The cost of each prescribed passage is \(O(B)\), since only a bounded number of local activations is needed. All the other intervals are traversed on the original rails or omitted; their contacts do not require any extra path.

## Applying the flexible pair theorem

Use prices divided by \(g\). Straight options and all gaps between the selected sites on each primary rail have even price. Crossings have the common parity \(p_{AB}/g\bmod 2\). This gives one consistent coloring, zero on all A ports and that parity on all B ports. Each passage has two prices differing by two, so the required identity is obtained by using that difference and a zero difference. Only physical price **sums of complete passages and gaps** are divided, and those sums are positive integers in the scaled units. A dyadic in scaled units would lift to a physical dyadic.

We have \(n\gtrsim U/(BF^{a_1})\) sites on the two primary rails. All have mutually private intermediate supports, including the C intervals. Each site realizes the fixed-pairing alternatives for every visit, simultaneously for two visits. The total intervening primary gap bill is at most \(2U\). Apply [the total flexible pair theorem](total_flexible_pair.md) with its parameter \(W=BF^{O(1)}\) large enough to pay for both the local options and the total bill. Its conclusion \(\log n=O(\log^{34} W)\) contradicts \(\log U\gg(\log B)^{34}\). This proves the assertion. No passage is ever assumed to go through an intervening auxiliary window of another selected site.

[Finite controls](check_spare_rail.py) check actual path choices and simultaneous occupancies. [Receipt](check_spare_rail.txt). The concentration and scale estimates rely on the cited written results.
