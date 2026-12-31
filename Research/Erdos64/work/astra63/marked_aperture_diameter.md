# Quantitative breakup of the finite marked regions

31 December 2026 UTC. A deterministic obstruction in the one-ended, diffuse case. There is no maximum-degree assumption, no order minimum, and no probability hypothesis in the diameter calculation. It bounds an **intrinsic diameter**, separately from the size of a finite region.

## 1. The setting

Let B be a simple graph and T a set of marked vertices such that adjoining one common apex z at T creates no dyadic cycle. A dyadic has length \(4,8,16,\ldots\). For an integer \(b\ge2\) consider any family of connected induced regions \(B[U]\) of diameter at most b. Take as boundary the vertices in U with a B neighbor outside U. For every pair of distinct boundary sites x,y require both of the following.

* Some simple x,y path in U of length at most b contains a mark of T.
* The lengths up to b of simple x,y paths in U contain a nonconstant menu of difference gcd one or two.

The two demands can use unrelated paths. A single usable change of one or two suffices for the second. Define J as the **edge union** of all chosen regions. Even if they overlap arbitrarily, every connected component of J has diameter at most
\[
                               10^6 b^2 .                       \tag{1}
\]
In particular there is no infinite component when B is locally finite. One may allow finite access lengths in place of the direct edge to z if they are independent of the path, at most b, and between different chosen disjoint regions the two accessed marks close every intervening path with no dyadic. The applications below need only direct marks.

## 2. An elementary additive estimate

Given \(16b\) independent nonconstant integer menus, each of diameter at most b and difference gcd one or two, their sum contains a step-two progression of diameter at least \(4b-2\). The following proof is included to ensure that the list of menus can vary without restriction.

Choose \(8b\) with the same gcd g, translate them to start at zero and divide by g. All are primitive, contain zero and have positive diameter at most b. Sort by nondecreasing diameter and distribute alternately to two lists of \(4b\) terms. Their total diameters \(D_1,D_2\) differ by at most b, by telescoping the successive gaps. Write \(D=D_1+D_2\ge8b\).

In either list the sum of the first b terms covers every residue modulo each \(1\le d\le b\). Indeed addition of any primitive zero-containing set strictly increases the occupied residues until they are full, since the set generates the cyclic group. Each later term of diameter d then adds at least d new elements, using its endpoints. In each residue class, take the previous largest element plus d. The first b diameters cost at most a quarter of the total by sorting. Thus the sumsets of the two lists miss at most \(D_1/4,D_2/4\) elements of their respective integer hulls.

For every integer i between \(\lceil D/4\rceil\) and \(\lfloor3D/4\rfloor\), the intervals \([0,D_1]\) and \(i-[0,D_2]\) have at least \(\lceil D/4\rceil+1\) common integers, since \(\min D_j\ge(D-b)/2\). The total omissions are smaller, so i is in the sum. Undo the normalization, fix the unused terms and keep a single parity if necessary. Since \(D\ge8b\), the integer interval has diameter at least \(4b-1\), as seen by considering D modulo four. This proves the asserted step-two estimate. All assignments are legal sums of actual choices.

## 3. A geodesic with frequent marks and independent increments

Take any geodesic P in J. Every edge of P belongs to a chosen region. Any two visits to one such region have indices at distance at most b, since paths of length at most b inside the region are in J. Ignore the first and last \(b+2\) edges of P. From the rest take every \(3b\)-th edge and one region containing it. The selected regions are vertex-disjoint, since otherwise one could move between the two corresponding initial vertices within \(2b\) edges. Their intervals on P from first to last visit are disjoint, of length at most b, with two distinct boundary ends. Replacing these intervals by arbitrary simple passages in their own regions gives a simple path. Unchanged sections meet the replacement supports only at the intended ends.

On alternate selected regions take a fixed short passage through a marked site and designate this mark as a checkpoint. On each other region take the variable menu. Consecutive checkpoint positions on any baseline obtained this way differ by at most \(10b\). Indeed the two unchanged gaps together cost at most \(6b\), and at most three replacements contribute to the interval, each at cost at most b. Every replacement has length at least the geodesic segment it replaces.

Group consecutive variable menus into packets of \(512b\) terms with a possible incomplete last packet. By §2 in each full packet one can vary the total by even increments of radius at least \(32b\) on both sides about a fixed attainable baseline. Indeed split into 32 batches of \(16b\) and add their progressions before centering. Fix the incomplete packet arbitrarily. All other passages are held fixed at the selected baselines in each test. No locations inside the packet itself are prescribed while it varies.

If the original geodesic has length above \(10^6 b^2\), the baseline length is at least that large. Both end margins outside the first and last checkpoints have length at most \(20b\), by construction. Let D be the least power of two at least \(20000 b^2\). From the first checkpoint find a later checkpoint at or just beyond distance D, and another at or just beyond \(2D\). Both exist since \(D<40000 b^2\). Each overshoot is at most \(10b\).

Among the three checkpoints two have the same parity of position, using position plus access length in the variant of §1. Their separation differs from D or \(2D\) by at most \(10b\), and appending the two accesses gives an even total within \(12b\) of that power. Between the checkpoints there is a whole variable packet. In fact at least \((D-10b)/(10b)>1024b\) consecutive variable terms lie between them, one per checkpoint gap. Two packet lengths suffice even if the run starts or ends partway through a packet. Adjust just one such packet. The path between the checkpoints and the two accesses now give a simple dyadic cycle, proving (1).

## 4. How far a class of short cycles can extend from one adjustable region

There is a separate, sharper confinement for a **single** region with many prices, even if subsequent turns may not be adjustable. Let U induce a connected subgraph of B. Fix \(L\ge3\) and \(b\ge L\). Assume B itself has no dyadic cycle. For any two distinct boundary sites x,y suppose the available simple x,y lengths in U contain an integer interval of diameter at least L and upper endpoint at most b. In a bipartite B one can instead take a step-two progression of diameter at least L. Its automatic parity is the right one, since it has the same parity as every x,y exterior path.

Consider all finite chains of cycles of length at most L, consecutive cycles sharing an edge, starting on a cycle containing **some edge of U**. Every site of every such chain lies at B-distance less than \(4b\) from U. No diameter bound on U itself is needed, and no mark or degree rule enters this assertion. In particular in a locally finite B the union is finite if U is finite. This gives a local quantitative version of the [overlap extension test](infinite_block_gaps.md), with an explicit reset rule when the entrance or exit changes.

Let D be the least power of two at least \(4b\). For a distinct boundary pair x,y write its indicated interval or progression as having low \(a_{xy}\) and high \(b_{xy}\). Call an exterior x,y path with no internal U site short enough when its length t satisfies
\[
                                 t<D-b_{xy}.
\]
No such exterior path can have \(D-b_{xy}\le t\le D-a_{xy}\), since joining it inside U would produce the forbidden cycle D. In the bipartite case \(D-t\) has the correct parity. Consequently any substitution retaining both ends, increasing length by at most L, preserves the short-enough condition. With a change of ends a new length at most \(t/2+L\) is also short enough, since \(t<D,\ L\le b\le D/4\).

Inductively every edge of a chain is either internal to U or lies on some short-enough exterior path. For the first cycle, any noninternal edge lies on an arc between successive U visits. There are at least two distinct such visits. The same test works whenever the next cycle C has at least two U sites. Otherwise a shared edge belongs to a previously obtained exterior path P. There are at least two contacts of C with P. An edge of C not already on P is on an arc between consecutive contacts with P. If the open arc misses U, substitute it for the old segment, keeping the ends of P. If instead the arc contains a site of U internally it has exactly one, w. This is the only U site of C, different from both ends of P. Use the portion from w to whichever arc endpoint includes the desired edge, and the shorter side of P from that endpoint. This is a simple exterior path changing the pair and costs at most \(L+t/2\). This proves the induction. Since \(D<8b\), each position on any of the resulting ears has distance at most half its length from U, proving the claim.

## 5. Supplying the exterior intervals with only two escapes

The paths inside U in §4 serve **only to close one exterior ear at a time**. Hence they are allowed to visit z once when \(B+z\) is dyadic-free. In the parity case it even suffices that every indicated closing path has the parity of the corresponding exterior path. This permits a two-escape construction in the diffuse marked setting, without three disjoint rays to the end.

Use an infinite locally finite simple one-ended 2-connected B with marks T, dyadic-free after adding z. Assume that interchangeable finite sections on double rays have change gcd one or two, and finite change witnesses of a fixed generating list recur arbitrarily far from each finite set with the guards required in [one-ended extension](weak_apex_law.md#the-one-ended-alternatives). Assume the marks are infinite. These hypotheses hold almost surely on the marked event of the direct, bare vertex-rooted theorem there when every site is on a double ray. No minimum comparison is assumed here. Work on such a realization. For every L and every finite set of prescribed vertices, there exists a finite induced 2-connected U containing them in its interior such that each pair of distinct boundary sites has closing paths inside \(U+z\) through z with the interval of §4.

For the parity case B is bipartite, by the same two-escape test on an odd cycle. Fix one bipartition class having infinitely many marks. Use marks only from this class as the two apex entries. The closing path will have the same parity as any exterior connecting path. When the gcd is one use any infinite set of marks.

First use the one-escape extension from one such mark as in the cited proof. It gives a finite connected patch P with a tip u and a ray escaping it, carrying prices from this mark to u in a full interval of diameter at least L or the corresponding step-two progression. In the direct case this construction may **start at that specific mark**. Each future change is attached after the current tip with the same connector for both choices, so the original mark remains unchanged. No second mark is needed in P. Surround P by two disjoint successive connected finite guards, and include all sites on their finite sides in the recorded footprint. Choose a second mark v of the indicated class sufficiently far outside this footprint, together with two further guards enclosing v whose footprints miss the first. For the last choice one may need v to have its own bounded guarding footprint arbitrarily far away. In the unimodular application this follows by taking the invariant sets of marks that admit such guards within each bounded footprint size. For a bipartition without a distinguished orientation, choose it by a fair bit before applying transport and take a color with infinitely many marks. Every site admits finite guards. Some such bounded type occurs infinitely often by visibility and the impossibility of a finite nonempty invariant set. This local guard recurrence at marks is included in the deterministic hypotheses for this construction.

There are two vertex-disjoint rays, from u and v, avoiding P except at the first start. To see this restore only u with its outgoing edges after removing P. After deleting one further vertex, at least one of the two enlarged footprints is untouched, including its first external neighbor layer. That corresponding tip can reach the outside of its footprint. For v start along a ray in B. For u use its prescribed escape. A vertex in the outside reached this way can still reach infinity off P after the single deletion. Take a ray in the 2-connected B after that deletion and bypass any visit to P in one intact guard. The footprints can be chosen with their extra neighbor layers disjoint. This verifies the ray version of Menger, allowing deletion of either start. It uses no common third ray.

Take a finite connected set containing P, v and the prescribed sites, enlarging also by their neighbors. Outside it is an infinite 2-connected block J with finite complement, by the [finite puncture argument](one_end_marks.md#exhaustion-by-invariant-sets-with-finite-components). Stop the two rays at their distinct first hits in J. In J take a finite 2-connected graph containing all the J sites adjacent to the complement, including these two hits. Together with the complement of J it induces the required U. All its boundary sites are in that finite collar. After one vertex deletion every surviving part of the complement still reaches the collar, by first exit and 2-connectivity of B. Thus U is 2-connected. Join the two given boundary sites disjointly in the collar to the two ray hits, in whichever assignment Menger gives. Continue along the two ray prefixes to u and v. The two marks and z now close via the designated P passage. These are simple paths at their actual prices. Every pair may use its own links and assignments. This verifies §4 with b the order of U plus one.

In particular, for an individual edge e let \(b_L(e)\) be the least possible bound b for one such closing family with e in the region, permitting internal closures without z as well. Every edge accessed from e by a chain of overlapping cycles of lengths at most L lies within distance \(4b_L(e)\) of that region. By requiring also that the region have diameter at most b, one obtains the bound \(5b_L(e)\) from **either endpoint of e**, using that strengthened definition of \(b_L(e)\). This controls radius at each scale but does not claim a bound on \(b_L(e)\) as L grows.

## 6. Long geodesics must miss almost all fixed-cost regions

Return to the direct version of §1. On any geodesic of length n in B, the number q of edges covered by regions qualifying at cost b satisfies, with absolute constants \(c,C>0\),
\[
                 q \le C b^2 n\,\exp(-c\sqrt{\log(2+n)}).       \tag{2}
\]
No uniformity of degree or of mark frequency is assumed. The geodesic may instead be taken in any subgraph containing all the full regions counted on it.

Ignore \(2b+4\) end positions, then greedily take covered edges separated by at least \(3b\) in geodesic order. The disjointness and first-to-last contact proof of §3 still applies, now with possibly large gaps. Use successive groups of \(16b+1\) retained edges. At the first take a checkpoint through a mark, and use the other \(16b\) to give an independent increment of two from an attainable baseline by §2. The resulting simple path has length at most \(2n\), since each selected interval adds at most b and the original chosen edges are separated. If \(q\ge1000 b^2\), there are at least \(q/(200b^2)\) checkpoints of one common position parity. For smaller q the stated bound follows by enlarging C.

Translate the first retained coordinate to zero. Write the retained coordinates as \(F_0<\cdots<F_{s-1}=M\), with density \(\rho=s/(M+1)\). Any two with indices \(i<j\) now offer the actual even cycle lengths
\[
                       F_j-F_i+2+2u,\qquad 0\le u\le j-i .
\]
A checkpoint is strictly before its own increment and strictly after the preceding one. The [nested-scale integer selection lemma](discrete_scales.md#sharper-dependence-by-counting-at-nested-scales) gives
\[
              \log(2+M)\le C_0\bigl(1+\log^2(2/\rho)\bigr).
\]
Indeed every tested dyadic is forbidden, and the lower cutoff there loses only \(O(1+\log(2/\rho))\) further exponents. When \(M<\sqrt n\) we have \(q=O(b^2\sqrt n)\). Otherwise \(\rho\ge q/(600 b^2 n)\) and the display yields (2).

Thus for some absolute \(c'>0\) a proportion tending to one of the edges of **each** n-step geodesic fails even the cost allowance \(b=\lfloor\exp(c'\sqrt{\log n})\rfloor\). In particular along a ray all of whose prefixes are geodesics, the local cost of obtaining the two tests must grow on a density-one set at least at this rate.

## 7. Application to bounded-radius connections and exhaustion

On the marked one-ended event in §5, every finite set lies in the interior of a region meeting both tests of §1 at some finite cost. Take the finite list of change witnesses generating gcd one or two, and also a marked double-ray section. Enclose them and the prescribed set in a connected finite set. Each witness has a pair of escaping tails, and the two alternatives for an individual change have the same two tails. Stop each pair at its first hits of a common infinite block in the complement, using a collar as in §5. The two boundary arrivals can be linked to the chosen pair of hits inside the collar for each individual test. The resulting menu contains differences generating one or two, and the separate marked passage meets the first test. This argument uses only the physical graph B for the passages. A site on a double ray can be taken as a marked section, with the ray extended by one step on both sides. These are the [two-escape collar choices](patch_menus.md#a-fixed-list-from-one-ended-graphs).

For a fixed radius s retain the marks that have such a cost-b region containing their whole B-ball of radius s in its interior. Every component of their distance-s graph has **ambient diameter at most \(10^6 b^2\)**. Indeed all edges of the qualifying near connections belong to J by using the region at just one endpoint. This is an effective breakup estimate even for finite clusters in an individual realization. It does not bound the order of a cluster of unbounded degrees.

Taking all qualifying regions equivariantly, their edge unions J increase to B as b tends to infinity. They have finite components by (1) and local finiteness. This gives a quantitative exhaustion for [local cycle bands](local_cycle_bands.md). The [finite arithmetic and geometry controls](check_local_cycle_bands.py) and [receipt](check_local_cycle_bands.txt) are separate from the asymptotic and mass-transport arguments.
