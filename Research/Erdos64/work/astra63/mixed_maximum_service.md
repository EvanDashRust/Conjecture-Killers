# Mixed positions after choosing the maximum passages

31 December 2026 UTC. Use [the maximum-bin construction](pure_bin_maximum.md), including its notation and conditional service conclusion. This argument handles the active positions **after** the maximum passages \(P_X\) have been fixed. The relevant center of a star need not be on \(P_X\) even when it was on the old bin. The proof permits both changes in order and omitted positions.

## 1. Hypotheses and demands

Keep a sufficiently large divisor g of e. Assume that, after the negligible exceptions of [moving hulls §4](moving_hulls.md#4-combining-with-matching-estimates), every mixed W has **every proper passage** between different fresh contacts of price zero modulo g. Mixed means touching at least two bins. In particular this includes proper passages within one bin of that W. The discarded components are paid by the total number of fresh positions they touch. In addition charge as small the positions touched by direct chords between different bins, by [the bad matching bound](exact_bad_matching.md) and the degree threshold. Keep the volume allowance for tests on up to three complete bins with all their pure systems and at most four mixed components.

We now have a subset of the sites \(X\cap P_X\) which require service from mixed components, each site used once as a demand. They need not appear on the new route in old order. The following analysis uses only one unaltered \(P_X\) from each bin. Their total length is t, with \(t\ge m-o(m)\). The old y-type label set H has size \(O(n^{1-\alpha})\) and [the enlarged set J](pure_bin_maximum.md#5-folding-locally-only-with-repeated-poles) has size \(O(n^{1-\alpha/20})\), decreasing \(\alpha\) at the outset if needed. We may omit demands on J. An opening or an arm to a label may use original G edges. All prices inside the unlabelled bin tests used to enforce congruences, in contrast, are actual allowed edges in F.

Omit from the mixed demands all sites sharing their original bin with a different fresh contact of one and the same W. This costs \(O(m/g)\) positions by [the neutral endpoint hull bound](neutral_endpoint_hulls.md#2-actual-contact-classes). The proper cost on any such same-bin pair is zero modulo g and equal to the actual coordinate separation modulo e, and interlacing pairs in different resources allow the true reversal on the bin. Repeated incidences at a site do not multiply this loss. One W now has at most one demand per original bin. We still use **all** its fresh contacts for the degree tests.

Assign each remaining demand having access to a W with at least three fresh contacts to one of those W. These assignments are at distinct sites. At the other demands use an inclusion-minimal list of mixed two-contact W covering them. In particular each chosen member has a required site seen by no other chosen member. The list on its actual two tips is simple and is a disjoint union of stars, including single edges. Each leaf in a star with at least two edges is required. A center need not be required.

## 2. At least three fresh contacts

Use the [last-separator construction](many_fresh_bins.md#3-a-terminal-branch-private-from-the-other-assigned-sites) with all fresh sites other than an assigned x as distinct absorbing destinations. From an inward neighbor use the last compulsory joint p admitting two disjoint approaches to different destinations. If the neighbor itself admits the two approaches, use it as p. A single further separator would contradict the choice by Menger, and cannot be a destination since W is connected and at least two absorbing sites are available.

In the immediate case the x leg has length one. Otherwise there is a nonempty component \(D_x\) behind p seeing just x among the fresh sites, and **every** x,p leg in it can be used with the two approaches. For each of these tripods the sum of the two prices using x minus the opposite price is twice its leg. Hence
\[
                             g\mid 2a
\]
for every possible x leg of price a. This excludes the direct case. The \(D_x\) are private and contain none of the other selected joints, by the same three-disjoint-approach argument as in the cited construction. In detail, a selected joint inside a different \(D_{x'}\) would need to send two of its three paths to fresh contacts through its one exterior joint. Distinct such components meeting without containing each other's joints would let a different fresh contact be reached without the requisite joint. Different p's therefore give disjoint supports, and a repeated p is the only possible shared internal site in one group.

Each \(D_x\) has at least two incidences into H. Otherwise in \(D_x\) with x,p restored the through core has at most one bivalent besides the terminals: every loss at a joint to a hanging part requires the sole omitted incidence or violates N there. A nonbridge term supplies a unit change by [one-spare variation](spare_unit.md) on its chain ends. In a chain of bridges only two steps would be possible since there is an open site and at most one internal bivalent. Neither is compatible with the display. This proof applies also to a W with two fresh contacts in different bins and just one or zero H incidences, using its required zero residue instead.

In low-multiplicity groups at p we will therefore merge x and the H contacts of \(D_x\), retaining p if it has at least two incidences and omitting it if it is a leaf. No edges among the old terminals are kept. All interior stars are full, before the possible loss at the neighbor of the omitted leaf. The merger has degree at least three unless there is a duplicate. Hence we get a power from x to H or a power between distinct H sites, with a possible use of p internally. In high-multiplicity groups also merge p, obtaining the corresponding alternatives with H enlarged by p and **no internal p visit**.

## 3. Keeping high groups apart from the conflict threshold

Form a list of sizes consisting of the number of assignments at each selected p and the number of edges of each chosen two-contact star. Its sum is at most the number of mixed demands, since each edge can be charged to its own required site. Choose j between 1 and 150 so the total sizes strictly between
\[
         K_1=n^{j\alpha/10000},\qquad
         K_2=n^{(j+1)\alpha/10000}
\]
sum to at most \((t+\#\mathrm{bins})/150\). Discard these intermediate groups at cost at most twice that in demands, counting possible star centers. This step separates the number of labels from the remaining possible conflict multiplicity. In particular subsequent projections are **not** paid at the same threshold used to define high groups.

To J add each high p and each high star center, meaning size at least \(K_2\), to get Z of size \(O(n/K_2)\). Ignore demands at the new labels. For high p use the merged version of §2. For the remaining low p groups of size at most \(K_1\) use just H and keep p when required in §2. High-group failures with two Z ends have private opening interiors and thus number \(O(|Z|\log(2n))\). Low-group failures first select one per common p for projection, costing \(O(K_1 |H|\log(2n))\) demands in all. These charges are small. We keep the successful powers from the original x positions, with conflicts only at low p's, at most \(K_1\) offers per such group and at most one per bin.

## 4. Two-contact stars, including a missing center

In each mixed two-contact W the two fresh sites are in different bins. In the test using those sites, W and H, the latter have at least two incident edges by §2. If either tip is in Z, merge both fresh tips and H ends simultaneously and use the power at the other tip or charge an opening between Z labels. There is at most one demand per such edge outside Z. All these openings have private interiors, so this costs \(O(|Z|\log(2n))\). Retain the successful offers to Z on their actual demand sites.

For the remaining stars of size at most \(K_1\), an offer from either site in one W to H can be obtained by identifying it with the H ends. Keep the other tip at degree at least two, omitting it if it is a leaf, exactly as in §2. This yields a power or an opening between two H labels. Its sole possible visit to an old cycle site in the open interior is at the **opposite tip**.

* In a star of size at least two with center u on the selected path in its own bin, take one power or test from u on every edge. The possible opposite visits are at distinct leaves. In a single-edge star take one from each required end.
* If u was **omitted** from its own selected path, take a test from each required leaf instead. Before doing so we may ignore the leaves repeated in any one selected path of another bin, at a total cost \(O(t/g)\). To see this, two such leaves x,w in a selected path \(P_X\) have a passage through u using their two distinct resources. The open passage misses all selected paths, since u is off its own \(P_{X'}\). Compare its insertion on \(P_X\) with the unmodified \(P_X\), keeping \(P_{X'}\) in the same state in both tests. In the region of the two **original** bins the paths are disjoint in the original pairing. Their total difference therefore forces the separation of x,w **on \(P_X\)** to vanish modulo g. For interlaced pairs from different centers the same two-return reversal is a true route on \(P_X\). Hold the other one or two involved bins at their selected paths to free their centers. This last test can need **three** whole bins, all within the indicated volume bounds. The sites in each repeated group therefore obey the [neutral endpoint hull estimate](neutral_endpoint_hulls.md#2-actual-contact-classes), on \(P_X\) with new coordinates. All discarded positions cost \(O(t/g)\), independently of the number of centers. A remaining group can conflict at u but has at most one offer in each bin.

Discard a star with a failed test between H labels, charging one failure per star. The openings then have disjoint interiors off H since stars have different old sites, so at most \(O((1+K_1)|H|\log(2n))\) positions are lost. At any center on a selected path the powers used there can be required distinct. If two are equal, join them through the center. Their distinct open resources and distinct possible leaf visits yield a doubled power. Equal H labels close a forbidden cycle. Otherwise project one such comparison per center and again discard those stars within the same loss bound. Thus on a successful star of size \(a\ge2\) with the center present, at most \(a+1\) demands have been paid by a **different** power on each of its a edges, all based at the one surviving center. There are at most \(O(\log(2n))\) of these per center.

These operations need no single external turn to be realized through a deleted apex in the ordinary price comparison. All actual edges directed to H or Z are used only for degree checks and power openings in G.

## 5. Counting on all the new paths

Choose \(\alpha\) at the outset small enough that also the number of bins is \(O(n^{1-\alpha})\). Use
\[
       Q_0=\lceil n^{\alpha/100000}\rceil,\qquad
                    4Q_0<D\le8Q_0
\]
with D dyadic. The total price of the offers is \(O(n)\). Indeed every pure body is used at most twice, every mixed open arm body outside its possible common p at most once, and each two-contact body at most twice. Even repeated visits to the centers add only a constant per offer. The number of offers itself is at most \(t+\#\mathrm{bins}\). Their origins on all \(P_X\) have multiplicity \(O(\log(2n))\) per site by the pure comparison and the star check of §4. A site can be a center used for other demands even when it already pays its own degree by a pure alternative or another group. That adds at most one center list there.

Drop offers of price exceeding \(Q_0\), at cost \(O(n/Q_0)\), and all offers with origins within \(2D\) on their path of any Z site, at cost \(O(Q_0 |Z|\log(2n))\). Also drop pure offers based at any newly promoted center, and omit demands there if still present, within the same latter bound. A pure arm misses all selected paths and Z internally. A mixed arm may visit a repeated p or its opposite tip internally. In the latter case its only possible visit on a selected path is **in another bin**, no such tip belongs to Z and no repeated p is in Z. Off the paths and labels each arm can conflict with at most \(O(1+K_1)\) others. At a given old cycle site there are at most \(O(1+K_1)\) visits as an internal tip. No selected path contains an internal mixed-body vertex, since only pure bodies were available in making these paths.

Within one bin the only possible intersections away from the labels and origins are inside a pair of offers of one pure U. Indeed low p groups have at most one offer in that bin, low stars with an omitted center have at most one there, and different arms of a present center go through different open components with distinct possible leaf visits. A single-edge star giving arms from both tips has its origins in different bins. The four types of supports are private across different bodies, apart from the allowed visits at sites of other bins.

If two equal offers occur at one origin, meaning equal prices, they come from different groups and give a doubled power, by joining at that origin. The actual arms were chosen from disjoint edge sets there. In particular a direct edge was used at most once. Equal end labels would close a forbidden dyadic, including the fact that two equal unit edges cannot occur. Choose one comparison at each such origin. Thin to comparisons with private interiors off Z by a factor \(O(1+K_1+\log(2n))\), using the preceding intersection and visit counts. The fixed-power projection costs \(O(|Z|\log(2n))\) comparisons after this thinning. Drop **all** offers at such origins, costing
\[
                    O\big((1+K_1+\log(2n)) |Z|\log^2(2n)\big).
\]
Every loss so far, apart from the explicit fractions of t and \(O(t/g)\), is small. Each lost offer removes at most two units of credit in what follows.

Place two images on the coordinate axis of each \(P_X\) for each surviving offer of price p at x,
\[
                              x+p,\qquad x-p+D .
\]
A coincidence for two distinct origins x,w in one bin, except inside a pure pair U, gives a power through their intervening path. A coincidence of the same image type has \(|x-w|=|p-q|\), giving price \(2\max(p,q)\). A coincidence of different types has \(|x-w|=D-p-q\), giving D, since \(D>4Q_0\). The closed intervening interval misses Z and has length at most D. The two actual arms cannot enter this interval internally. Thus an equal destination closes a dyadic. Otherwise the comparison gives a path between different Z sites, internally off Z.

Choose a maximal family of these collisions with disjoint closed intervals across the paths. A collision path can meet at most
\[
                       O\big(D(1+K_1)+\log(2n)\big)
\]
other paths internally. Its closed interval can meet inward appearances from other bins at at most \(D+1\) sites, each at most \(O(1+K_1)\) times. Each of its own two arms has the preceding conflict bound and at most one other-bin visit lying on at most one of the disjoint intervals. Hence thin again by this factor for a fixed-power projection. The maximal family has size \(O((D(1+K_1)+\log(2n))|Z|\log(2n))\). Remove all offers whose origin in that bin is within D of one of these intervals. Every such collision has now been removed by maximality. The cost in offers is at most
\[
                      O\big(Q_0^2(1+K_1+\log(2n))|Z|\log^2(2n)\big)
                              = O(n^{1-\delta})
\]
for some fixed \(\delta>0\), using \(K_2/K_1=n^{\alpha/10000}\) and \(|Z|=O(n/K_2)\).

The two images of an offer cannot coincide with one another. At a common origin all the surviving offers have different prices and hence different images. Within one pure pair at distinct origins at most one image can have been lost, because the sum of images determines the origin uniquely. No other coincidences are left.

Thus a pure offer earns at least \(3/2\) images on average, including any singleton left from its pair. A star of a edges at a surviving present center with \(a\ge2\) earns \(2a\ge4(a+1)/3\) images before the small losses of this section. Other mixed offers earn two per demand. Write \(C_0\) for a sufficiently large absolute constant in the preceding \(O(t/g)\) losses. Comparing these credits with the available sites gives
\[
 \frac43\left(t-\frac{C_0t}{g}-\frac{2t}{150}\right)-o(t)
            \le t+O\big((D+1)\#\mathrm{bins}\big)=t+o(t).
\]
The near-linear size hypothesis turns every stated small term into \(o(t)\). This is impossible for sufficiently large fixed g or any larger modulus.

The deduction uses the local hypothesis of [maximum passages §1](pure_bin_maximum.md#1-data-and-one-local-hypothesis) only on the indicated unused pure alternatives, after all genuine exterior incidence checks. The separate small-degree result dispenses with that input.
