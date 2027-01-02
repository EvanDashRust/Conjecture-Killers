# Several active rails with a separate signed comparison on each

2 January 2027 UTC. This is the finite multi-rail version of [the sparse donor proof](radial_ap_donors.md) and [the intersecting calculation](radial_ap_overlap.md). Only **one** of the rail price tests is used to refute any one proposed support. In particular there is no need for a comparison joining the start of one rail to the end of another.

## 1. Geometric and price hypotheses

Use an ambient finite simple graph on at most n sites. Take a family of oriented true simple paths \(Q_j\), each of length at most M edges. On each take disjoint intervals of at most r consecutive sites called active bins, with \(r\ge2\), and write b for the **total** number of bins. They need not occupy consecutive positions on a path. All the bins are disjoint as physical vertex sets.

Let G contain the active bin subpaths and all the structures specified in the test below. Use the following conditions.

* For each j, the sites of G lying on \(Q_j\) are confined to its **own** active bins. The arms and off-bin paths have no \(Q_j\) visits except at their stated tips. Passive sites and donors are off all \(Q_j\). Outside G, paths \(Q_j\) can share unused sites of their flanks. Within G the pieces of different bins are disjoint. Include no extra edges between active bins when contracting them or representing incidence paths.
* Every simple path between the ends of a single \(Q_j\), using its own two outer flanks and a simple central path in G of the allowed price, is available for the signed comparison at j. In particular this is so if the entire graph G is available at that comparison. Write \(S_j\) for the prices available there through
\[
                      2M+C_g L r^5\ln^{12}(2n),                \tag{1}
\]
with L as specified below, and require \(2(S_j-S_j)\cap[1,g]=\varnothing\) at fixed \(g\ge2000\). Include \(Q_j\) itself. The sets at different j can use unrelated divisors, exterior prices and fixed colors.

The second condition is literal. A disjoint support that cannot be inserted at the stated rail or is unavailable in its price graph is not licensed by this statement. The central path may touch any other active bins, including different intervals of its own rail, in any simple order.

## 2. Disjoint contacts to outside donors

Take d disjoint donor paths in G off the active bins and the arms and tripods of [the finite donor statement](radial_ap_donors.md#1-finite-statement). Starts lie in active bins, one record per start at most. All records are disjoint except at their final donor sites. Each donor has length through L and at most r sites used as landings. Each first leg is through \(g/2\), every leg is through L and \(L\ge r\). Then
\[
                            \#\text{records}\le10^4(b+d).       \tag{2}
\]
The two different final tips of a tripod can belong to different donors.

Indeed the multiplicity calculations for one bin and one donor take place at sites of that **single bin**. In the compact density argument each bin can be a separate name, even if the bins reappear in alternating order on their original paths. The auxiliary graph and triple calculation use only distinct names and genuine private segments inside these bins. Passage through a bin visits just the portion of that interval between the indicated contacts. Suppressing the donor sites with no junction leaves at most r sites there. Thus the same bound \(O(r\ln^2(2n))\) holds on diameter in links after the two losses, and the maximum cost of a link is \(O(L+r+1)\). The light crossing is retained by the argument in [§3 there](radial_ap_donors.md#3-keeping-a-light-crossing-in-a-small-test).

In the resulting representation choose **any** rail with a represented source bin. Its first and last contacts in this representation are the two extreme contacts of the first and last used bins on that rail. In particular they are different even if there is just **one** used bin on this rail. Each used source bin in the density calculation has more than ten distinct starts. Its two extremes lie as subdivision sites in different merged arm links. In the one-donor tripod case the restored special branch is at an internal start. In the three-name case each extreme has its own center. Thus the extreme sites remain on different links and the chosen light crossing is not cut at its interior. The marker insertion and bypass argument of [the finite comparison](radial_ap_donors.md#4-the-comparison) works with precisely these first and last hits.

For clarity, when a compact connection uses several bins on the chosen rail, it need not use any intervening rail gap. Both **outer** flanks lie outside the entire support except at the two selected hits. They may be appended to every represented option, using the true path on \(Q_j\) even across gaps between active bins. A different displayed rail does not need its own exterior inserted in this same path. Its used bin segments have already been charged in G. The resulting four-price comparison has the single signed guard (1). The compact witness size, including the number of donor fragments used, is the same \(O_g(r^5\ln^{12}(2n))\) as in the finite proof.

## 3. Two disjoint exits per center, with arbitrary overlaps between centers

Use N disjoint initial spokes of price through \(g/2\), with different active starts and different centers off the bins. Each center has two further paths of combined cost through L to two different passive sites among a list of u such sites. It is not itself passive. The two paths are disjoint after leaving the center and stop at first passive hits. They miss the active bins, every displayed path and the strict interiors of the spokes. Between centers the two-path systems may intersect arbitrarily. Let W bound the number of sites of G used, counting the active bin sites and the passive list but without any budget for the unneeded gaps on the \(Q_j\). Assume \(L\ge\max(r,\ln^2(2n))\). Then
\[
                 \boxed{\quad N=O(b+u+W\ln(2n)/L).\quad}       \tag{3}
\]
The coefficient can be absolute for sufficiently large n with g fixed. If targets are on disjoint passive paths of total order V rather than already at individual sites, divide those paths into disjoint portions of at most \(\lfloor L/4\rfloor\) sites and extend the two arrivals to distinct ends of their portions. In a common portion use opposite directions in their order there. This requires that the paths to the donors miss every donor internally, with combined cost at most \(L/2\). It adds \(O(d+V/L)\) passive sites and includes the used passive path volume in W. Different arrivals at the same tip in **different** records are permitted.

Use one auxiliary vertex per active bin and run [the binary separation](radial_ap_overlap.md#3-if-such-short-repairs-are-absent) on the whole collection. Passive terminals are counted by their actual sites. A simple path visiting several active vertices lifts at a cost through \(O_g(r)\) per step. Indeed it visits each one at most once, so visits to two distinct active bins on the **same path** use disjoint true intervals, with no jump along a gap charged as a single edge. A physical loss is covered by a single auxiliary loss as in [the center test](radial_ap_overlap.md#2-the-test-on-many-inseparable-centers-in-one-bin). This assertion is about individual connections avoiding losses, not several arbitrary connections simultaneously retaining disjointness.

At a pair-repaired stop choose the 24 centers from one active bin. Their starts all lie in one displayed path \(Q_j\). After lifting, take the torso and its true representation before choosing a marker, as in the center test. Use the first and last **actual** hits on \(Q_j\) of this representation. There are distinct hits since the inner starts survive. Even if these extremes now lie on one represented edge the same-edge marker rule of that test applies. All terminal prices use the fixed outer flanks on \(Q_j\). Overlaps between a represented path and an earlier part of its own rail within these two hits are harmless: the represented path replaces that whole section, it does not have to traverse it as well. The displayed price in (1) pays for both flanks and every internal movement. The proof with the two projected bypasses therefore still excludes the stop. Strictly, it excludes 24 centers **at any one bin** at such a stop.

At a low-weight stop or a discarded exceptional side all tested centers again use just one active bin for the two-fixed-ends contradiction. Its center paths contain no active visits. Apply [the terminal and history accounting](radial_ap_overlap.md#4-paying-zero-decrease-steps) using b for the initial active count. In the final application to the concatenated movements all donors are off every displayed path. Split each into portions of length through L with at most r chosen centers. The number of such portions is \(O(b+u+W\ln(2n)/L+Z/r)\) for Z exceptional steps. Apply (2) **once to the whole family**, with those portions as donors. This absorbs \(Z/r\) for large r, and bounded r uses \(N\le br\). This proves (3). The sparse representation checks and terminal budget charge require no multiplication by the number of active rails.

In either §2 or §3 a failure gives a certificate at just one terminal pair. It uses at most four options besides that rail, with off-rail cost \(O_g(Lr^5\ln^{12}(2n))\), by the compact proof and the token argument. At an application with a different allowed graph for each j, all the indicated options at the chosen j must lie in **that** graph. In particular one cannot use a deleted contact from another rail solely because its original occurrence was affordable there.

[Finite controls](radial_ap_donors_check.py) and [receipt](radial_ap_donors_check.txt) verify separated-bin first and last contacts, the two bypasses in arbitrary post-marker backbone orders, bracketing the special two-landing tripod, middle-slab losses and the fixed power margins used in [the one-cut](radial_ap_cut.md) and [aligned-tip](radial_ap_tripods.md) applications.

## 4. Other active bins as endpoints

There is a further version of (3) when each of the two continuations is also allowed to end on an active bin. It must end at a **different bin from its own start**, and if both ends are active, their two bin names must differ. Their open portions still miss every active bin. Only their actual endpoints on the bins are now permitted. All the other hypotheses are unchanged. Several bin names on one displayed path are permitted.

To verify this, stop the two continuations at the corresponding active vertices in the contracted graph, recording the actual incidence of each arrival. Their end sites are still distinct from each other and the source name. A small cut never merges the two ends. A newly introduced passive site just cuts a path at its first such hit. In lifting the selected auxiliary paths retain the actual first and last contacts inside a visited active bin with the true subinterval between them. If a contracted path has an endpoint center, any direct incident link used there lifts at that very center. Losing a site of that subinterval is paid by the bin loss.

In the repaired-center argument deleting the chosen bin and its incident edges still leaves the required off-bin block. Indeed if a short connection uses an incidental contact to that bin it consumes the bin vertex itself. Its omission in the comparison also omits every physical site of that bin. The two bypasses in [the center proof](radial_ap_overlap.md#2-the-test-on-many-inseparable-centers-in-one-bin) are therefore obtained in the same manner. At a low-weight stop there must be an active name for any remaining center, and it requires **two other** names. Thus at weight through six there is exactly one active bin when centers are present. At a zero-decrease transfer the one active name, one old passive and one new passive on that side again force the two ends to be passive. The token paths avoid all active sites. These are the only places that needed the passive endpoint convention.

In particular one may take disjoint bins of size \(\lfloor g/20\rfloor\) on all rails and charge tripods with tips in three different bins by (3). This does not count alignments with another tip in the initial bin.

## 5. When only the replacement, not the fixed flanks, has a small cap

For [a true interval in the terminal route](ap_panels.md#1-a-covering-with-separate-guards) it suffices that a **single simple path in G** between two distinct active sites of that interval, of length through
\[
                              C_g L r^5\ln^{12}(2n),             \tag{4}
\]
can replace the interval between those sites at the given signed test whenever it avoids the unchanged flanks. The fixed portions of \(Q_j\) can pass through deleted sites. They need no extra price allowance in (4). All active bins in this application are true consecutive subpaths in the allowed graph, and every contact with the displayed paths in the selected support must be at an active site. In particular if the signed guard permits replacement only at logical vertices, use active intervals entirely of actual unit links with every site a logical vertex.

For the single replacements of a tripod, use the indicated pair of tips. For a compared pair of ears, a reversal is still a single simple path at the extremes of the changed portion. For the compact tests take the **first and last hits of the represented support** on its one chosen \(Q_j\). All four compared routes between the hits use only the compact support and the true subsegments of represented bins. Even when the marker represents a portion of a longer merged edge, its extensions to the two hits have already been included in the support. These central paths cost at most (4), independently of the number and lengths of gaps between the represented bins. The fixed flanks add no test beyond the original one-interval comparison.

For auxiliary calculations directly on bare parts of \(T-Z-e\) all lifted edges here have their actual ordinary cost. If instead using nonbare links, require the represented passages to project to the permitted simple path with a genuine choice per link. In particular contracting through a deleted site and reinstating an arbitrary exterior representative would not justify (4).
