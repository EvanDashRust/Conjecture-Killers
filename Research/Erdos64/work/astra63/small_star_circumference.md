# A power saving in circumference when high degrees are rare or their mass is diffuse

31 December 2026 UTC. This is a written asymptotic deduction with the stated earlier proof dependencies. The simple incidence count in §3 needs neither the folded-apex service hypothesis nor any spacing of images. The case of arbitrarily large degrees at polynomially few sites uses a separate argument in §4.

## 1. Conclusion

Let N be the least order of a finite simple dyadic-free graph of minimum degree at least two with at most one bivalent, N infinite if no such graph exists. Fix \(\epsilon>0\) and fixed constants in the order estimates. Consider a finite simple graph G of order \(n\le2N\) with no dyadic cycle and \(O(n^{1-\epsilon})\) sites of degree below three. Either of the following additional bounds suffices.

* There are \(O(n^{1-\epsilon})\) sites of degree at least four. **No bound on their degrees** is required.
* For one fixed \(\rho>0\) we have \(\sum_v d_G(v)^{1+\rho}=O(n)\).

Then for some \(\eta>0\) the circumference of G is \(O(n^{1-\eta})\). This includes a subcubic G, polynomially small total excess \(\sum_v(d_G(v)-3)_+=O(n^{1-\epsilon})\), or any fixed maximum degree. In the excess case the shortest proof uses §3 directly since the incident degree sum on any set of size \(O(n^{1-\delta})\) is \(O(n^{1-\delta}+n^{1-\epsilon})\).

This applies also to the circumference after arbitrary deletions, by containment in G. The reserve used below need not survive those deletions. At the one-defect and unrestricted order minima the same conclusion applies when one of the additional bounds holds. Indeed the unrestricted minimum is at most \(2N\) if N is finite, by using a full-degree minimum graph if available or identifying the two bivalents of disjoint copies. A simple cycle in that wedge lies on one side. There is no claim here of an absolute order or circumference bound.

## 2. Getting the reserve and exact setting

If no fixed power saving holds, we can choose a sequence with \(n\to\infty\) and circumference \(m=n^{1-o(1)}\). Along it \(N=\infty\) since \(n\le2N\), so the order comparisons needed at or below N are licensed. This is a contradiction argument for existence of an exponent and has no specified computable threshold.

Use the two-connected block L of a longest cycle. It has at most \(O(n^{1-\epsilon}+1)=o(m)\) sites below degree three. In fact, every site becoming low upon restriction to L has a nonempty component of \(G-V(L)\) attached there and nowhere else on L. Different such sites use different components. A component containing no old low site, with its attachment vertex restored, contradicts the one-defect comparison if it has order less than \(N-1\). Prune the attachment if it is a leaf, leaving its neighbor with degree at least two. There are at most \(O(1)\) larger such components even at finite N.

Apply [the exterior reserve theorem](exterior_reserve.md#statement) to L. For any **fixed** H₀ we obtain a reserve of bounded order with an integer interval of width H₀ and an exterior simple path of length at least \(m/2\). They meet just at their ends, without shared edges. This is the fixed-width consequence of that theorem, prior to its optional diagonal growth. Take one reserve choice and that path as our new cycle. The bounded region contains its entire reserve arc and meets the rest of this cycle only at its two ends. Its order is below the prescribed U for all large n. This uses a possibly different long cycle from the starting one. We will never require the reserve to be an interval of prices on a predetermined surviving cycle.

Use [simultaneous changes](simultaneous_changes.md#2-physical-setup) on this new cycle in G with F equal to G. Use \(\beta\) as small as in [exact matching §1](exact_bad_matching.md#1-statement). The sparse alternative is impossible at this length by [the sparse calculation](sparse_unarmed.md#7-conclusion), including its [many-bin](many_fresh_bins.md), [two-bin](paid_bin_services.md) and [spacing](paid_bin_spacing.md) inputs. Hence we have the exact regime at the final cycle C, still of length \(n^{1-o(1)}\), with \(e>H_0+1\). Take \(g=e/\gcd(e,4)\) above any fixed threshold needed below, by choosing H₀ large enough before the argument.

Here and in the following sections **small** means \(O(n^{1-\delta})\) with some fixed \(\delta>0\), which may decrease a finite number of times. Choose a fixed \(0<\theta\le\beta/10^6\), set \(T=\lceil n^\theta\rceil\), and make the [label cut of many fresh bins §1](many_fresh_bins.md#1-scope-and-reduction) using the same fragmentation with \(R=\lceil n^{\theta/2000}\rceil\). This part of that construction is independent of the size of bins. Thus H includes the protected regions, all low sites and all sites of degree above T, is small, and every component W off C and H has order at most T. In the first alternative of §1 include **all** sites of degree at least four in H as well. Enlarging this cut is harmless for the component order. Each resulting W is full in G counting all its actual boundary incidences.

Use disjoint consecutive bins of at most
\[
                        B'=\lfloor n^{1-4\beta}/(100T^2)\rfloor
\]
sites covering the unprotected runs, with \(k=O(n^{4\beta+2\theta})\) bins. Include any singleton bins in H and omit them from the bin comparisons. They can be kept in the matching proof as ordinary bins with no requested tips. The total omitted length is small. A label from H can still lie on an unprotected bin as an ordinary cycle vertex. It is never a fresh contact. All other cycle vertices are fresh.

By [bad matching](exact_bad_matching.md), [the flexible version](exact_flexible_rungs.md) and [the moving-end reduction](moving_hulls.md#4-combining-with-matching-estimates), at a cost in fresh positions of
\[
                       O\big(T^3(n^{1-\beta/150}+k^2)\big)
\]
we may require that every W touching two or more bins has all its proper fresh-to-fresh costs zero modulo g. The cost is small. It pays every fresh site of an offending W. The matching proofs allow this slightly larger k, since \(k^3 n^{1-20\beta}\ll n^{1-8\beta+6\theta}\) and \(k^3Q^3\) with \(Q=\lceil n^{\beta/4}\rceil\) also fits. Direct chords between fresh sites of different bins are bad. Taking a maximal matching of them and charging degree at most T outside H loses only a further small term. None of these operations removes a required edge of the paths actually tested. The marked sites are counted as losses when a service is required there.

Choose the [maximum whole-bin passages](pure_bin_maximum.md#2-forming-the-maximum-routes). Their total length t satisfies \(n^{1-o(1)}\le t\le n\) in the asymptotic sense, so every small error is \(o(t)\). Three bins with all their pure attachments and four more W fit the volume and price-difference requirements. In the degree count the full stars used are those of actual G.

## 3. A short direct proof when the degree cost of H is small

Write \(I=\sum_{v\in H}d_G(v)\). Assume I is small. This holds, in particular, under the moment hypothesis in §1, by Hölder's inequality
\[
            I\le |H|^{\rho/(1+\rho)}
                          \left(\sum_v d_G(v)^{1+\rho}\right)^{1/(1+\rho)} .
\]

By [the geometric count](pure_bin_maximum.md#3-paying-the-rigid-decisions-and-changed-branches), apart from at most \(102t/g\) charged positions and \(O(k)\) bin ends, every nonbivalent in a selected through core that is on the maximum passage is a pole of a parallel decision with a private nontrivial unused alternative missing the old bin internally. Take one such alternative per needed decision. With all its hanging parts at internal joints it sees H, since otherwise full interior stars give a unit change, contrary to common congruence. Its open support is private. This costs at most \(2I\) demand sites even with both poles charged. We do not need to fold its exterior or find any powers.

Every internal bivalent of the through core on the maximum passage needs a further edge in G unless it lies in H. A direct unused edge to H, or an off-core hanging part at it, costs one incidence at H since every such hanging part must see H or violate the one-defect order. At most \(O(I)\) positions are paid this way. Outside the old bin these are all the cases. On the old bin we must also count positions needing a mixed W, having already charged the small losses for offending components and chords.

For W with at least three fresh sites, make one assignment per demanded site. Use [the private terminal regions](mixed_maximum_service.md#2-at-least-three-fresh-contacts), **without** deleting any repeated-bin sites. This part needs only distinct assigned contacts, not distinct bins. An immediate leg has \(g\mid 2\), impossible. Otherwise the private open region behind the last joint sees H since all its leg prices a have \(g\mid2a\), excluding a unit change. These tests consume different incidences into H. A two-contact mixed W likewise needs an H incidence or has a unit change, and pays at most two demands. The total mixed cost is \(O(I)\).

Consequently
\[
                          t\le 102t/g+O(I)+o(t),
\]
impossible. The argument charges one edge to a private region whenever needed. Merely multiplying the number of sites in H by the order of a component would not suffice here.

## 4. Arbitrary degree on polynomially few exceptional sites

Now take the first hypothesis of §1, with all high sites included in H. In [maximum passages §5](pure_bin_maximum.md#5-folding-locally-only-with-repeated-poles), every pole outside H is cubic. Two actual incidences are already used on its maximum path, apart from path ends. Add all bin ends to the pole labels J at the outset and omit their demands. Thus if both poles a,b remain unmarked, an unused alternative U there has **one** incidence at each. No pole hypothesis is needed.

Here is the direct comparison. U is not one of the charged short alternatives, so its maximum proper a,b price exceeds two. It has at least two incidences into H. Indeed otherwise its through core has at most one open bivalent, since a hanging part at an open site must account for the missing restoration itself. Every nonbridge term gives a unit change by [one-spare variation](spare_unit.md), and a path with at most one open bivalent has length at most two.

One may use the successful H fold of the cited §5. Equivalently, when asking for an offer at a, identify a and **all** the H ends, keeping b separate, then prune the leaf b. Every internal vertex was full before this last pruning. One neighbor may now have degree two, and the merged site still has at least three incidences unless a duplicate is present. A duplicate or a forced dyadic opens between a and H or between different H sites. Its open interior avoids b. Repeat separately for b. Both tests have order below N. All H-to-H failures cost \(O(|H|\log(2n))\) powers on choosing just one per failed U for projection, since the poles are not internal and the U bodies are disjoint. Omit both demands at these failures. In the first formulation a successful H fold already forbids an H-to-H failure. When just one pole is unmarked use the ordinary merged comparison of the cited §5, also allowing the other pole to be a bin end. All a,b tests are individual power offers, never simultaneous passages inside U.

Thus the sole extra hypothesis of maximum passages is discharged. Apply [mixed service §§1–5](mixed_maximum_service.md) with the resulting offers. The image bound gives
\[
                 \frac43(1-C_0/g-2/150)\le1+o(1)
\]
for an absolute \(C_0\), impossible by the initial choice of H₀. This completes the fixed power saving.

For clarity, if one starts instead with a **given** near-linear cycle in a damaged F and wants to keep all subsequent circuits in F, the exact-phase argument §§2–4 after obtaining the reserve applies with an actual reserve there and with all damage owners in H. For the circumference conclusion this further placement requirement is unnecessary. The argument above deliberately moves first to a possibly different long cycle in G.
