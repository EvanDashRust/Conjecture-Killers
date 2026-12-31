# Repeated tips in an occupied system, I. The contacts with a real exterior arm

31 December 2026 UTC. We use the choice of a sign independent of orientation from [unordered occupied matchings](unordered_occupied_matchings.md). Here the column contacts need not be a matching. The new issue is that placing all high-load tips among the exterior labels before selecting station spacings would cost too much in the projection. We use **different** label sets for a local image bound and for the final test of station prices.

## 1. Statement

Use [the bracketing and reserve setting](physical_return_rank.md#1-setting-and-result), with the reserve prices now containing \([l,l+G]\) where \(G=G(n)\to\infty\), however slowly. This placement at circumference \(n^{1-o(1)}\), order \(n\le N\) and \(O(n^{9/10})\) low sites follows from [the exterior reserve](exterior_reserve.md). For each fixed reserve size we have bounded reserve order and bounded new low count. Increase the size sufficiently slowly to keep both bounds below \(n^{1/100}\), say. The signed terminal excess in the exterior is bounded above by a constant by closing. Thus the same physical mesh and choice of bracketing paths apply. We may take \(G\le\log(2n)\), by moving to a subinterval and keeping its lower end.

Require the coverage data of [the matching theorem](unordered_occupied_matchings.md#1-statement) with some fixed \(\sigma,\xi>0\) and the following change. At a position of \(P=P^+\) any number of columns may end, including when the position has its own power arm. Their other contacts have span at least \(n^\sigma\) from that site. Every column meets P only at its two tips. It is an actual unit, an ordinary crossing with the menu in [the strip theorem](monotone_occupied_strips.md#1-data-and-estimate), or a two-step path with an actual power arm from its middle site to H. Columns are private off their tips. All power arms to H miss the rails and the columns except at their own bases and possible final labels on P. Their interiors are private except for possible matching conflicts between paired arms. All column changes are in F. The entire system is in a simple dyadic-free graph of order at most n. Original labels in H on P count as holes and are not assigned.

**Claim.** It is impossible that
\[
                    h+z\le n^{1-\xi}                           \tag{1}
\]
where h is the number of labels and z the number of P positions with neither a column nor a power arm. There is no restriction on tip multiplicity, orientation, maximum degree or individual arm prices. We give part I here, then the [unit lemma](occupied_units.md) and [the anchor argument](occupied_anchors.md). This statement does not construct such an assignment at every long path.

Choose a power arm wherever there is one on P. Keep an inclusion-minimal set of columns covering the remaining required positions. Every kept column has a tip which is its only column and has no designated arm on P. In particular the graph of tip pairs has at most m+1 edges, where \(m=|E(P)|=n^{1-o(1)}\). It is a disjoint union of stars, allowing individual edges. Keep the midpoint arms of its two-step columns. All maximum crossing prices and all designated arm lengths sum to \(O(n)\) by the stated privacy.


## 2. Bins and cleanup

Use \(0<\beta<\min(10^{-8},\sigma/10,\xi/10)\), \(B=\lceil n^\beta\rceil\), and \(M=\lceil B^{10^{-8}}\rceil\). Partition P into bins of B sites as before. First remove columns of maximum price above B and columns at the two endpoints if these have at most M incident columns. This costs \(O(n/B+M)\) holes. A vertex of tip degree above M is put in H as a label, also creating a hole there. Send its leaves to it by a power arm through the column, using an available power in an ordinary column too. Remove all those columns and their former midpoint arms. There are \(O(n/M)\) new labels. Since the removed incidences are stars and all columns are private, these additional arms are private as required. We count a site added to H as a hole even if it already had an arm, which we now ignore. These changes are classifications of the existing supports. All remaining contacts have multiplicity at most M.

1. Eliminate the alternating groups and the two disjoint stars of [the matching proof §§3–4](unordered_occupied_matchings.md#3-alternations-without-an-upper-cost-per-step-on-the-axis). As there, take a maximal collection disjoint by underlying bins. The groups for an alternation use distinct tips as in that proof. But for a star permit the two witnesses of opposite sign to share a tip with each other. Each is still strictly separated on both axes from the center. This is legitimate because only **one** witness in each star is used in the simultaneous activation. Use the eligibility threshold \(G/4\) there. In the activation by two stars, if neither selected pair involves an ordinary column, the total fixed-pairing saving is positive and at most \(G/2\). A list of such disjoint activations of length more than \(r_++G\) is impossible by adding their savings to first crossing \(r_+\). Otherwise their difference gcd divides two and the fixed-pairing activation proof applies. For the alternating groups the divisor stays at most eight and the other proof is unchanged. Thus \(O(Tg_*)\) systems suffice, with \(T=\lceil n^{10^{-6}}\rceil\), \(g_*=\lceil n^{1-1/100000}\rceil\). Removing all columns at their bins costs \(O(MBTg_*)\) more holes, charging also opposite tips.
2. Drop bin pairs of current multiplicity below \(B^{.95}\). Greedily keep a matching of at least a \(1/(2M)\) fraction of these columns **only for the estimate**. The same menu projection of [the matching proof §4](unordered_occupied_matchings.md#4-isolating-the-two-orientations-inside-one-bin-pair) costs \(O(M n B^{-.00005})\) records before thinning. Each remaining bin has at most \(M B^{.05}\) partner bins. On each such pair use the three cuts of that proof to split into cells with no star in a cell. Delete all records at the cut sites in this pair, costing \(O((1+n/B)M^2 B^{.05})\) holes up to an absolute factor over all pairs.
3. In each cell whose **ordinary** records have matching number at most four, remove those ordinary records, charging at most \(8M\) more deleted records per cell, by a maximal matching. In every other cell all ordinary records are weakly increasing relative to every unit or ordinary record of the cell in one common choice of directions. Indeed a comparison at different tips is eligible whenever either record is ordinary. No star allows opposite signs at that ordinary record, even if its witnesses have a common tip with each other. For two ordinary records compare them to one member of a five-edge matching missing both their tip sets. The signs therefore agree throughout, and comparisons with a tie need no test.

The sign conclusion remains true after further deletion. In step 1 include one more subcase of the fixed-pairing activation. Use two eligible pairs of unit records with disjoint hulls on each axis, such that after orienting the axes to make their hull orders agree, each individual pair has opposite orders. These are exactly the two forward swaps used for the star test, with their records already specified. Their savings add to a positive number at most \(G/2\). Thus such patterns are absent on the surviving bins. This last deletion can be included in the same maximal family and price test.


## 3. Variation and the localization of a list with bounded tip multiplicity

Here are details needed also in [part II](occupied_units.md). On any sublist of tip multiplicity at most K, \(1\le K\le M\), order the contacts in each bin by site, breaking ties arbitrarily. Designate at each occurrence the partner bin and the cell in this bin pair as its label in the ordered list. This **list label** is for counting only, unrelated to H. Put \(D=C_0\log^4(2B)\) for a sufficiently large absolute constant. In tests restricted to unit records use an absolute constant D instead. The following bounds hold on every such sublist.

* For specified different partner bins, at most \(KD\) successive pairs go from one to the other. Within one bin pair, on its own list, at most \(KD\) consecutive pairs have partners straddling any specified cut between sites on the other bin.
* The total number of maximal equal-label runs is \(O((1+n/B)KM^2B^{.10}D)\), counting bins as separate lists.

Indeed in the first tests thin disjoint directed pairs by a factor \(O(K)\) to keep the four tips of a pair disjoint from those of all other kept pairs. The two source sites within one pair may coincide, since only one record of that pair is ever used after taking the two monotone subsequences. The [alternation proof](unordered_occupied_matchings.md#5-uniform-variation-bounds-and-sparse-breaks) applies precisely as there. Count runs from changes of partner and crossings of the at most three cell cuts at fixed partner, using \(MB^{.05}\) available partners. At a cut on the source axis a change is needed just once.

In the whole list at \(K=M\), delete all records at a site with different list labels. Each such site accounts for a change of list label, and at most M deletions. Recompute the lists, keeping the old cell boundaries and signs. At every remaining covered site the list label is now unique whenever columns occur there. In all the preceding steps together, the number of new holes and the current size of H are
\[
                         O(n B^{-10^{-9}}).                    \tag{2}
\]
In fact the total number of runs in any sublist is \(O(n B^{-.8})\) by the preceding calculation. This sharper statement excludes the count of holes.

Here is a useful localization for a sublist with tip multiplicity K. Divide the source axes into disjoint intervals of any chosen size. Allow both orientations of each bin pair when selecting sources, using each physical bin only once as source. Drop source intervals containing contacts of two different list labels. For each remaining interval with a contact use the opposite hull in the partner bin, the closed span of the opposite contacts from this source interval. Drop an interval if its opposite hull contains contacts of a different list label **in this sublist**. These two removals cost
\[
                              O(KD\, n B^{-.8})                  \tag{3}
\]
intervals. To see this, in each list label separately consider the gaps between consecutive occurrences of the label with some other label in between. There are in all at most as many such gaps as equal-label runs. A source interval whose opposite hull requires deletion straddles a whole such gap with two consecutive contacts from that source, by uniqueness of the list label at each site. Charge at most \(KD\) per such gap by the cut bound.

Any site in the opposite bins belongs to at most \(O(KD)\) retained hulls. Two hulls for different list labels cannot overlap since some endpoint of one would be in the other. For the single possible label use a cut immediately beside the site for nonsingleton hulls extending in that direction. The hulls supply separate consecutive pairs straddling the cut. Singleton hulls cost at most K there. In particular the sum of opposite hull orders is \(O(KD m)\). These statements use no power bound on the original arms.


## 4. Two prices of the occupancy threshold

Choose integers A and J with \(J=\lfloor B^{10^{-11}}\rfloor\) and
\[
                (2+n/m)\log(2n)=A^{o(1)},\qquad A=n^{o(1)} .
\]
For example take \(\log A\) asymptotic to the geometric mean of \(\log n\) and \(\log((2+n/m)\log(2n))\). In particular \(A^C=o(J^\epsilon)\) for every fixed \(C,\epsilon>0\). We will prove:

> In any family of disjoint A-site intervals in the bins, the number containing a site with an arm to H or an endpoint of a remaining two-step column is \(o(m/A)\).

Use the actual H of (2). The following temporary labels are not included in this assertion.

Call a site popular at degree above \(K=\lceil A^{.01}\rceil\) in the remaining column assignment. There are \(O(m/K)\) such sites. Retain for movement only the sublist between two nonpopular sites. In all but \(o(m/A)\) of the intervals this list has at least \(12K\) incidences with origins there. Suppose otherwise, and consider just the many underfilled intervals. Each site except for holes, popular sites and at most \(12K\) other sites per interval has a power offer, either to H or through a column to one of the popular sites. Indeed all available column types give a power between their own tips. Use the popular sites together with H as the temporary labels, choosing one offer at each stated origin. A column into a popular site is used from its nonpopular end only. A two-step column's extra midpoint arm is not used in this argument.


Apply [the two-image count](monotone_occupied_strips.md#4-blocks-with-fewer-than-five-independent-columns) on these intervals with power cutoff \(K'=\lceil K^{1/4}\rceil\). Positions within \(10K'\) of any temporary label along P are omitted, costing \(O(K'(h+m/K))=o(m)\). Thus the short collision spans contain no temporary label. Interiors of the real offers miss P and all temporary labels and remain private except for the permitted pairs. The price loss is \(O(n/K')=o(m)\). Taking maximal disjoint spans and thinning their paired conflicts for projection costs at most \(O(K'(h+m/K)\log(2K'))=o(m)\) positions. On \(s=\Omega(m/A)\) such intervals of length A this leaves at least \((3/2)(sA-o(m))\) images at capacity \(s(A+O(K'))\), impossible.

Thus almost every interval has five columns with mutually distinct X and Y sites in the movement list, by the degree bound K and span exceeding B. Apply (3) to this list. We lose \(o(m/A)\) intervals. The opposite hulls now have total order \(O(KD m)\) and multiplicity \(O(KD)\). Drop intervals with an H site in them or in their opposite hull, costing \(O(KD h)=o(m/A)\), and charge to each interval the following weight:

* A and the order of its opposite hull;
* the sum of price bounds of movement columns at its sites, including midpoint-arm prices;
* the prices of any additional designated arms at these X sites and at midpoints of two-step columns incident there.

These sum to \(O(n+KD m)\). Discarding intervals of weight exceeding \(A^{11/10}\) costs \(o(m/A)\).


## 5. Independent placement of the stations

If \(\Omega(m/A)\) surviving intervals have the property in §4, make a station at each. Five independent columns give three monotone ones. Use [the three-column movement and caps](unordered_occupied_matchings.md#8-station-choices-after-the-order-cleanup) on that triple. When the difference gcd divides two we can take the given X arm, or reach the armed midpoint of its indicated two-step record directly from X. This may be a column outside the movement list; it uses only its first edge to the midpoint. At gcd four take the actual arm of the middle movement record via the approach specified there. No popular contact is used as a terminal merely because of popularity. The price bounds are \(O(A^{11/10})\).

Here are the independence details, stated also for later use. A candidate uses an A-site X interval, an opposite interval of order \(O(A^{11/10})\), up to three crossing supports and one designated arm. The arm may also use the first edge to its midpoint from an origin in one of the two intervals. Suppose the X intervals are disjoint and the Y intervals have multiplicity at most \(O(KD)\). Each interval pair lies in two different bins. We allow the sources to use both orientations over the same row system. Keep a quarter of the candidates by coloring whole bins red for X and blue for Y. Thus an opposite hull need never interfere with the axis of a tested station. Possible conflicts are:

* intersecting Y intervals, at most \(O(KD A^{11/10})\) per candidate;
* use of a common column interior, or equal or paired final arms. Any named column or arm can occur in \(O(1+KD)\) candidates, since it requires a base or an incident tip in one of the two intervals. There are \(O(1+KD)\) additional conflicts per candidate.

The resulting bound on conflicts is \(o(A^2)\). By grouping in \(A^3\)-site blocks on X and then J-site intervals as in [the station choice](unordered_occupied_matchings.md#8-station-choices-after-the-order-cleanup), retain \(\Omega(m/A^3)\) candidates with one per block and no conflicts. For precision, partition into full J-site intervals then full \(A^3\)-site blocks. Omit remainders and any J interval meeting H. The total omitted length plus A per division boundary is \(O((1+n/B)J+hJ+(1+m/J)A^3+m/A^2)=o(m)\). Drop candidates straddling boundaries.


There are \(\Omega(m/A^3)\) blocks with at least a fixed positive fraction of \(A^2\) candidates, by the upper bound \(A^2\). Choose one uniformly and independently per such block and delete both ends of all conflicts. The expected fraction lost is \(o(1)\) by the conflict bound. Extend each chosen station by the two straight X portions to the ends of its block, retaining both cap prices increased by the respective end costs and the original straight reference on the longer block. The residue condition is unchanged.

A fixed positive fraction of the J-site intervals, measured out of \(m/J\), now have \(\Omega(J/A^3)\) whole such stations. Apply [the station test](monotone_occupied_strips.md#2-consequence-of-a-dense-set-of-adjustable-stations) with block size \(A^3\) and fixed sufficiently small exponent depending on this fraction. All costs fit since \(A=J^{o(1)}\). This produces \(\Omega(m/J)\) actual power openings of price at most \(4J\) to H, which are private off H by the selection, unless a dyadic already occurred. Projection allows only \(O(h\log(2J))=o(m/J)\) by (2). This proves §4.

In particular only \(o(m)\) positions have an arm to H or are endpoints of remaining two-step columns. The form for whole A-site intervals will be needed in [part III](occupied_anchors.md). Its proof works for every fixed choice of A satisfying the two growth conditions of §4, with no bound on the rate at which the occupation proportion tends to zero.
