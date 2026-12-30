# One correction on a cycle removes the odd-prime escape at every fixed price

30 December 2026 UTC. We combine [one long active turn](occupied_light_clusters.md#4-correcting-on-just-one-parent), [repeated passive contacts](repeated_passive_changes.md), the [simple end graph](SignedTripodSaving.md#5-extracting-a-simple-end-graph), and [terminal correction](terminal_correction.md). This removes the common odd prime exception in [the prefix bound](power_prefix_bounds.md). The *old* price p is fixed.

## 1. A three-bin statement

Take t disjoint physical paths of at most B sites in a dyadic-free graph. Use \(B\to\infty\) with \(\log(2Bt)=B^{o(1)}\), and fix any positive integer p. A record consists of the following.

* An actual link of price p between x in a bin X and y in a different bin Y. Its interior misses every bin. All primary contacts are distinct. There is at most one record per unordered pair X,Y.
* An arm from x to h on a bin Z different from X. Its interior misses every bin and the actual endpoints are fixed. The available prices at most B include a unit pair and all residues modulo \(4p\). The arm may overlap that record's link.
* The h sites may repeat, and Z may be Y. No h is any primary contact. Different records have private supports except for their h sites.

Then the record count is
\[
                           O_p(tB^{1-\gamma}),
                    \qquad \gamma=10^{-13}.                     \tag{1}
\]
The size parameter B can be a fixed constant times the cost scale, so the x,h prices need no lower bound. Such a bound will instead justify that Z differs from X in the application.

### Finding one reserve pair in a long turn

The number of **different ordered X,Z pairs** is \(O(t B^{1-10^{-9}})\). Keep one representative per ordered pair, thin by a two-color assignment to the bins and use [repeated passive projection](repeated_passive_changes.md#1-uniform-saving) on the unit arms. Since X,Y pairs are simple, the records with \(Z=Y\) are paid. Assign three colors independently to keep a positive fraction of the rest with disjoint bin roles X,Y,Z. Thin independently per X and Y bin to one coordinate residue modulo \(2p\), at constant loss depending only on p.

Write
\[
 z=B^{10^{-9}},\quad h_0=B/z,\quad R=\lfloor Bz^{-.010}\rfloor .
\]
Suppose (1) fails on a sequence. Split each X list in order into chunks of R consecutive records. Incomplete chunks cost \(O(tBz^{-.010})\). A whole chunk with all Z names different charges one ordered X,Z pair per record. Each such pair is charged at most \(O(z^{.010})\) times, since its X bin has at most that many chunks. These two losses are \(o(tBz^{-.001})\).

Discard those chunks. In each other chunk reserve two records whose Z bin is the same. Remove those two records from the working links completely, a negligible further loss. Their x sites remain in the physical X bin. With \(u,v\) those sites, there is a simple detour between them at cost at most \(3B\). Use the first arm, the Z interval between the two h sites, and the second arm reversed. If the h sites coincide the turn is just that vertex. Varying the first arm gives every residue modulo \(4p\) for the gain over the old u,v interval. Other chunks can share this Z bin or even the h sites. **Only one such detour will be used in the whole final cycle.**

## 2. A common odd divisor on the working links

The count of working links exceeds \(tBz^{-.001}\), since \(z^{-.001}=B^{-10^{-12}}\). Use the [parent, list and progression construction](SignedTripodSaving.md#1-producing-long-cycles-with-many-genuinely-free-contacts) with mass \(1/h_0\), where \(h_0\ge1\) bounds multiplicity. No restriction on p relative to primes is used to form these objects. The direct expansion argument applies on t bins since \(\log(2Bt)=z^{o(1)}\). Use X turns for active sectors and Y bins as passive labels, exactly as in [the one-turn variant](occupied_light_clusters.md#4-correcting-on-just-one-parent). Put
\[
 N=\lceil z^{.004}\rceil,\quad D_0=\lfloor Bz^{.002}\rfloor,\quad
 D_1=\lceil Bz^{.005}\rceil,\quad
 W_0=\lceil z^{.014}\rceil,\quad K=\lceil z^{.120}\rceil .
\]
Every parent uses an even number of links. Each turn between registered positions in a bin costs zero modulo \(2p\). Thus every parent length, and either arc between two positions of a single active sector, is zero modulo \(2p\). The internal X turns during parent construction have at least \(B z^{-.001}/100\) working contacts strictly inside. Since this is greater than \(3R\), each contains an entire good chunk including its two reserve sites. Indeed in the original order on the bin, at most two good chunks are only partially inside, and no working records lie in discarded chunks.

Take the K-parent chains with successful progression step \(2\le W\le W_0\). Its initial process uses at most \(z^{.100}\) active turns. Fix one later internal active turn on its long side before extending the progression, omitting that turn from all packets. It visits other whole internal X turns of that parent, so it contains both reserve sites of a good chunk in one such turn. This costs at most \(D_1\) in initial length, and these positions remain available regardless of all choices at the other parents. Fix one available reserve gain \(\Delta\) on this turn with
\[
                     \Delta\equiv 2^{\nu_2(4p)}\pmod{4p}.
\]
It can have either sign and \(|\Delta|\le 3B\). Register it but do not yet make the change.

At each end use the ordinary lists leading to sampled Y bins, matching the arrival coordinate modulo W in the active sector. Every baseline chain from a sampled endpoint to a sampled endpoint, before turning on sampled bins, has price divisible by \(2p\). It contains an even number of working links and the chosen arcs and intervening turns have the stated divisibility. Let a be its progression residue modulo W. By the [fresh two-link extensions](SignedTripodSaving.md#4-the-adjustment-on-fresh-records), we can increase a by \(2p\) modulo W at each extension. This uses the fixed p price and coordinate classes, including for the provisional last list. Since \(\gcd(W,2p)\mid a\), choose fewer than W extensions to get
\[
                                  a\equiv2p\pmod W .             \tag{2}
\]
The last lists are still sampled as in that proof. The reserved parent is earlier in the chain. Each realized chain includes **every** price of its progression residue throughout
\[
                         [KD_0/z^{.001},\ KD_0/2].              \tag{3}
\]
Indeed the initial price is \(O(z^{.100}D_1+KB+W_0B)=o(KD_0/z^{.001})\), including the fixed long arc. At least \(K-O(z^{.100}+W_0+1)\) other turns can use arcs of length at least \(D_0-2B\), in the same residue via the usual packets. Fixing its two list entries later changes no residue or window guarantee.

Select entries and a simple end graph by [the same incidence count](SignedTripodSaving.md#5-extracting-a-simple-end-graph). Take one common W and residue \(\Delta\bmod W\), and choose one coordinate class modulo W at each sampled end bin. The first thinning costs only \(W_0^2\), since (2) already fixes the baseline residue at each W. Thus there are \(\Omega(t z^{-.184})\) simple edges on \(O(t z^{-.25})\) bins. All interior labels are disjoint across these chain edges. We have made no use of Z in this graph, and the reserve records have supplied no working link.

The [consecutive even cycle argument](SignedTripodSaving.md#5-extracting-a-simple-end-graph) gives W consecutive even cycle lengths j in \([j_0,2j_0)\). Indeed the edge-to-order ratio is much larger than W, and one keeps the last W of \(2W\) consecutive even lengths in a bipartite subgraph. Each simple end cycle of these lengths offers all prices congruent to \(2pj\) modulo W throughout the **common** window
\[
                       [\,4j_0 KD_0/z^{.001},\ j_0KD_0/3\,] .  \tag{4}
\]
The turns on the sampled bins are zero modulo W and cost at most B each. Adding the j progressions (3) and these turns gives (4), including slack for endpoint rounding.

Take a dyadic Q well inside (4) with \(Q\equiv 2^{\nu_2(4p)}\bmod 4p\), say between twice its lower end and half its upper end. This is possible because p is fixed, so the compatible powers have bounded successive ratios. For each candidate cycle we can apply **one** registered correction of common residue \(\Delta\bmod W\). The equation
\[
                              2pj+\Delta\equiv Q\pmod W
\]
has an even solution among the W consecutive even j, since \(\gcd(4p,W)\mid Q-\Delta\). Select such a cycle. For any one of its chains take the actual gain \(\Delta'\) registered there. The value \(Q-\Delta'\) is in (4), with required uncorrected residue. Make those simultaneous choices, then change only the reserved interval on this chain. The detour uses no material of any chain except that interval's two endpoints, since Z is an omitted color and the two link records were put aside before constructing any parent. The result is one actual simple dyadic cycle. This proves (1).

## 3. Transfer to a long first core

Use [the four-step and general prefix bound](power_prefix_bounds.md), in particular x,t,y,E,s,b, the matching, the first test at x, and a fixed \(p\ge4\). We prove its boundedness conclusion for **every fixed p**, with no common odd prime exception. No uniform threshold is claimed in p.

As there consider only \(s>m^\delta\) and a uniformly growing chosen restoration, with all its price, width and label guarantees from [§3](power_prefix_bounds.md#3-a-fixed-real-price-menu-near-or-far). The case \(b>s\) was already covered by [activation without a margin](activation_without_margin.md). Use \(2p\) terms in each parity instead of p in that same-label end calculation, so costs up to b give all residues modulo \(4p\) and a unit change. Assume \(b\le s\).

Fix a maximizing x,t path in E. Reach an interior point of this path from the restoration base r in the open core, at the first such hit. This costs at most \(2s\). Indeed start on the open part of a through path via r, reach it from the first interior vertex of the maximizing path by an approach inside the open core up to first hit, then follow it to r and erase loops. The entering approach extends together with the initial edge of the maximizing path and a suffix of the path via r to a simple x,t passage. Both parts separately cost at most s. Reverse and truncate the resulting join at its first hit of the maximizing passage. The open core is connected as in [the three-step proof](three_step_return.md#2-one-wire-with-all-six-residues).

Use the longer of the two portions from that hit back to x or forward to t. In the latter case prepend the old suffix in reverse from y to t. This gives an arm from one of x,y to the specified label with **all its indicated prices** between \(s/2\) and \(4s+p\). Indeed the join and terminal choices are common and the selected portion costs at most s. The other tip is not visited. In particular when t is y, no other rail site occurs before the label. All these choices remain private between records, along with both crossing options.

Group by \(D\le s<2D\) for D dyadic. On a class all arm prices are at most \(10D\). Labels off A cost
\[
              O\big(|H|+ (1+n/D) D^{7/9}\log^6(2n)\big)
\]
records at this scale, with \(n=m\log^{O(1)}(2m)\) bounding all the path scores, increased to include \(2D\). This is [the exterior multiplicity calculation](exterior_power_tail.md#2-one-scale-and-arbitrary-multiplicity) with the [adjustable replacement](cheap_or_occupied.md#2-which-prices-suffice). Explicitly, at score-bin diameter \(D/256\), two arms to a common off-rail label cannot start in one bin. Orders of two common labels between two bins must reverse and pairs carrying four common labels cannot alternate by the two- and four-gap tests. Thus for labels with multiplicity in \([l,2l)\), \(l\ge16\), random bin sampling at rate \(1/(2l)\) keeps two occurrences at a light pair with constant probability. Different chosen labels give actual links with a unit change at cost at most \(20D\). The adjustable projection bound on this simple sampled graph pays for the class as in the cited proof. Sum over the logarithmically many l, charging the smaller multiplicities directly. All rethreadings use the original stopping comparisons.

### On-rail labels

Use physical cells as in [terminal correction §3](terminal_correction.md#3-localization-from-a-high-crossing-with-a-cheap-power-option), now with \(\eta=\delta\gamma/10\). Their number is \(O(m^\eta\log^{O(1)}m)\). Take one pair of distinct cells. The high x,y paths obtained by appending the prescribed suffix to the maximizing prefix have price at least D. Apply the two-interval transversal there, making the primary bin pairs simple. Use a partition of **all of A** with all cut sites retained as singleton bins, including any protected endpoints. Discard records with a primary tip on those cut sites, at cost \(O(n/D)\). No record is discarded just because its h site is one of those cut sites. Split further on the fixed realization at score diameter \(D/256\) and at cell boundaries, keeping only the two chosen cells' boundaries for this test. There are \(O(1+n/D)\) bins including every possible occupied label. As usual no interior of a skipped slot is needed as a contact.

Orient the primary link with the chosen arm at its first contact. The h bin cannot be this first bin by the score bound on a one-interval substitution. The h sites are in H, disjoint from all primary contacts. The three-bin result with \(B=\lceil 16D\rceil\) thus bounds this cell pair by \(O_p(nD^{-\gamma})\) records, since \(\log(2n)=D^{o(1)}\). Summing over cell pairs and the dyadic classes of D costs
\[
                    O_p(m^{1+2\eta-\delta\gamma}\log^{O(1)}m)
                                   =o(m/V_{36}).
\]
The exterior loss summed over classes is also \(o(m/V_{36})\), since \(|H|=O(m/V_{26})\). No case with a shared h and a large through price needs an unused copy of a vertex of A.

We are left with pairs inside one cell. Use the wire from the original x tip via any simple x,t passage through r, as in [the prefix bound](power_prefix_bounds.md#3-a-fixed-real-price-menu-near-or-far). Its spread is at most \(m^{1-\epsilon'}\) for some fixed positive \(\epsilon'\) outside the stated three-contact exceptions. Use [terminal correction §§1–2](terminal_correction.md#1-localized-crossing-theorem) **without** any price or prime assumption beyond those wire data and the fixed p. This costs \(O(m/V_{30})\) more records.

This finishes the growing-restoration exclusion at count \(o(m/V_{36})\) for all odd factors together at fixed p. Applying [the diagonal and the bounded-decoration proof](power_prefix_bounds.md#4-from-large-restorations-to-large-cores) unchanged now gives a bounded first core and bounded restoration orders, outside \(o(m/V_{45})\) losses. One may run the theorem at both ends separately. If simultaneous prefix choices are needed, use the second round of [far prefixes](far_prefixes.md#3-selecting-both-ends), shifting the subsequent indices by four. Test the first end before shrinking its region and retain its bounded choices on records missed by the second cut.

## 4. All fixed prices that are not multiples of four

At one bounded end use [the first-inner comparison](first_bare_rung.md#3-a-unit-change-a-power-or-the-first-single-edge-to-a-label). Unless there is exactly one physical H incidence it gives a bounded power cost c from x to H, possibly visiting y. The price is at least two because no edge of this region joins its exterior contacts. With just the price p on the crossing, \(2c\) is a recurring high power residue modulo \(2p\) if \(4\nmid p\). Use [the same-side test](station_price_gcd.md#1-statement).

With a single incidence, the prefix is \(x,u,t\). A bare final step gives the same price two. A nonbare whole slot from u gives a bounded power c at u with \(c\ge2\) by the [power crossing comparison](spare_progressions.md#ordinary-pieces). In the latter case use the two station prices from the opposite sides, \(1+c\) and \(p-1+c\). Their sum plus the extra p equals \(2c\) modulo \(2p\). These prices use different records when applied. Again the test works. All period bounds hold for sufficiently large m at fixed p.

Take separation \(V_{28}\) there and the first cut H. These last losses are \(O(m/V_{31})\). Together with [the price-four and shorter conclusions](power_prefix_bounds.md#5-price-four), for **any fixed** J the selected matching at \(m/V_{74}\) can discard every price through J except
\[
                              8,12,16,20,\ldots .
\]
For those remaining bounded prices each chosen end has only bounded first regions, and the forward separator cannot already be the opposite tip except for the indicated losses. This is an asymptotic restriction at a specified count. It does not imply any fixed bound on an unrestricted counterexample.

The [finite checks](check_one_turn_correction.py) and [output](check_one_turn_correction.txt) test residue completion, cluster losses and the long-approach geometry. The proof uses written dependencies, including the auxiliary parent construction. It is not a formal verification.
