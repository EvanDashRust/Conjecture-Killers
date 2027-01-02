# Few nonplain advances without a degree bound

2 January 2027 UTC. In the [short-deletion regime](puncture_local.md#2-two-regimes), all the rigid skeletons of a physical ordinary opening have short diameter at their true minima. The [two-path clock](shared_two_track_clock.md) does not require a maximum-degree bound for this conclusion. A cheap advance with a change of one or two and **two actual closures** at that advance allow a dyadic comparison on any descending chain. There are only subpower many nonplain decisions along the chain, including decisions with large maxima. The application to [full circumference](shared_linear_cycle.md) does not use a uniform slope on two-contact extrema.

## 1. Physical setting

Take a simple 2-connected dyadic-free graph G on \(n\le2N\) sites under the strict one-defect comparison, with at most one low site in G. Assume that under any deletion of subpower size, any two originally subpower-distance sites that stay connected are still at subpower distance. It suffices in §§1–4 to have this for at most two deleted sites. All subpower bounds are along a sequence and uniform at fixed subpower allowances. Take the generator scale, physical link, bounded private and local price inputs in [the ordinary cycle proof](shared_ordinary_cycle.md#1-result-and-inputs) and [the minimum clock](shared_two_track_clock.md#1-the-geometric-price-test). No small-degree assumption is made.

Use a genuine strict-order ordinary body in G with two bivalent poles, full other stars and a true exterior bypass. Every open site has all its G incidences there. Use [the recursive decomposition into actual bodies](../../astra63/general_pole_geometry.md#physical-bodies-and-decomposition). We will consider downward steps to an arbitrary chosen child on an arbitrary branch, and retain all possible prices in that child. A plain step is a parallel decision with only that child in the selected alternative. Such an alternative has two ordinary leads. Every other step is called nonplain.

**Claim.** The number of nonplain steps on any one descending chain in this derivation is \(n^{o(1)}\). The bound holds simultaneously for all such initial bodies in G, and for all choices on the chain. No assertion about the number of distinct children in a whole tree is meant here.

At every child occurrence the exterior is genuine, by using the other constituents of the same series string and the opposing route in the parent, allowing the parent's true exterior to replace a marker. In particular at every rigid occurrence T we can weight the marker e by the minimum genuine exterior bypass price. The minima on all links, including e, are at most \(s=n^{o(1)}\) by the parity of incidences at the two poles, using the short generator rank in G. The [ordinary cheap unit test](radial_affordable_rigid.md#2-two-cheap-prices-on-every-genuine-ordinary-piece) applies at every nonbare nonmarker link. It is enough to use a genuine open component at a link with a direct alternative. The same inexpensive pairs are available for all nonunit parallel branches.

The local wave from a constant segment in T reaches a nonbare link or e within subpower cost, as in [the bare wave](shared_rigid_marks.md#3-marks-within-short-distance) by projected generation and embedded loss. Distances in T even after deleting T vertices are precisely the corresponding G distances, using its interior minima and the actual exterior at e, by [projection](puncture_local.md#4-projecting-to-a-physical-skeleton). Thus all originally close pairs in T have subpower distance after any two site losses, by 3-connectivity. Apply [the clock](shared_two_track_clock.md#1-the-geometric-price-test). With an omitted marker we have the permitted true independent lifts avoiding it, and its own price can either be retained or set to one for the diameter conclusion. Hence **every** such T has subpower weighted diameter, uniform by taking a worst sequence of occurrences.

After any two site losses its diameter is still subpower. After a bounded number of further link losses every finite distance is subpower, by splitting a shortest-path tree into a bounded number of pieces. In particular this applies to three prescribed link losses and no vertex loss. Every pair of nonadjacent sites admits three internally disjoint paths of total subpower weight. Indeed take a short path, a short backup after deleting any one of its internal vertices and another for any further internal loss on the backup. Menger applies on this short union. For adjacent sites the single link suffices for protection after site losses.

## 2. Cheap visits to two or three prescribed links

Take the marker e of T and a nonmarker link f. There is a simple cycle of subpower total weight through them. More generally, a third link h compatible with e and f on **some** simple cycle can be included at subpower weight. The following is the certificate for the latter statement.

First suppose the three edges are independent. Removing all three leaves a connected graph by the [three-edge criterion](../path_packing.md#the-prescribed-edge-fact). Indeed incompatibility here is exactly a three-edge cut. Join all six endpoints in the remaining graph by paths of subpower weight, using §1, and retain the three links as well. Protect every site of this witness, using subpower total additional weight for connections after every two site losses by §1. We now have a subgraph of total subpower weight. Take its common block and a 3-connected torso preserving the protected sites as in [the short witness proof](radial_signed_labels.md#4-a-small-witness-retaining-one-nonseam-edge). At every suppression keep existing edges between protected sites in preference to parallel replacements. In particular the three prescribed edges survive and their endpoints are joined **without** those edges by the original witness. Thus they cannot form a cut in this torso. Lift a simple cycle through the triple, obtaining the required bound.

When two links meet, protect the endpoints of all three, padding to at least four sites, with the actual three edges retained. They do not have a common vertex of all three, by compatibility. In a simple 3-connected graph two links meeting at z and a third missing z lie on a simple cycle. In the graph off z use a path between the other two ends through the third edge, available by 2-connectivity, allowing that edge alone if it joins the prescribed ends. Restore z. The same argument applies in the torso. For just two prescribed links, protect their endpoints and take a cycle through them in the common block. These arguments do not ask for a short solution at an arbitrary prescribed pairing.

## 3. Real caps of matching parity

At a downward step find a reference traversal of the parent through its chosen child, with advance u outside that child. Thus every choice in the child, in either required direction, lifts at that additional cost. Require \(1\le u\le Q\) with \(Q=n^{o(1)}\) a common upper bound chosen large enough below. At a nonplain step choose also a second advance \(u+d\le Q\), \(d=1\) or 2. We record the cases.

* For a parallel step, keep the two leads and all other constituents at minima. A second child on the selected branch supplies its unit pair. At a plain step \(u=2\).
* At a rigid occurrence let f be the slot of the continuing child. Use a cheap cycle through e and f by §2. If its slot f contains another child, use that child's cheap unit pair and the remaining constituents at minima. The sum of the minima of all constituents is bounded by the slot minimum. If another nonbare link compatible with e and f exists one can instead use §2 at that triple and the other link's cheap unit pair. Use all other links of that traversal at minima.
* In the remaining case the only possible additional nonbare slot h is incompatible with e,f and unique. This is [the three-link test](../../astra63/general_pole_geometry.md#nonplain-steps-and-the-possible-third-edge), including the possible common vertex at a marker end of degree three. The skeleton has bounded order. Indeed delete e,f and h when present, leaving just a literal bare graph. Mark the at most six endpoints in it. Off these marks the original T incidences are present. By 3-connectivity and [embedded loss](../../astra63/effective_embedded_loss.md#verification-of-the-returned-bound) its order is bounded. Use [the nonplain test](../../astra63/general_pole_geometry.md#nonplain-steps-and-the-possible-third-edge) for the two advances differing by one or two. No route through f can use h, the slot f has just the selected child and at most two leads, and the other links used are bare. Hence the prices of both advances are bounded.

On the chosen **lower** advance write the two physical sides from the parent poles down to the child poles as disjoint tracks, allowing a trivial track. There is a connector between them of subpower price and otherwise disjoint from both, using no edge or open site of the continuing child. For a parallel step take an opposing branch at minimum. At a rigid step find a shortest link path joining the two track vertex sets in the skeleton with e and f deleted. Those sets each include a marker end and an f end. The graph remains connected by 3-edge-connectivity and has subpower weighted diameter by §1. Take a minimum lift. Its open vertices avoid all used slots and the tracks. This connector does not reuse the through edges on the tracks, even for a connector of one link, since such a track link has both ends on the same side.

Using just the outer portions of the tracks up to these hits with the connector gives an upper cap of price a, a genuine parent traversal avoiding the child interior. Using their inner portions gives a lower cap of price b joining the child poles outside the child. These are alternative uses, as in [the clock identity](../../astra63/general_pole_geometry.md#bounded-advance-positions-on-a-clock). Each has positive price through Q after one common enlargement, and
\[
                            a+b-u=2\,|\text{connector}| .       \tag{1}
\]
No upper or lower cap requires a simultaneous choice of the second advance at **its own** step.

## 4. Three nearby phases at a power spacing

Number the steps \(0,\ldots,k-1\) from the outside inwards, with data \(a_i,b_i,u_i\) as above. Take Q integral at least ten. Write
\[
       F_0=0,\qquad F_j=\sum_{i<j}u_i,\qquad
       F_k\le n .
\]
The last inequality holds because the selected lower advances extend any last child passage to one simple parent passage. At \(i<j\) use the lower cap of step i and the upper cap of step j, with all intermediate advances at their lower choices. This produces a single actual cycle of price
\[
                   c(i,j)=b_i+F_j-F_i-u_i+a_j .                 \tag{2}
\]
This assertion concerns the pair when at least one genuine intermediate step is available, as in the use below. All the intermediate changes are independently usable on this same cycle. Equivalently one first lifts the upper cap through successive intermediate bodies, then closes by the true lower cap between its two ends. Formula (1) ensures
\[
                    c(i,j)\equiv F_i+a_i+F_j+a_j\pmod2.         \tag{3}
\]
Thus among three different indices some pair has even closing price.

Suppose there are more than \(1000Q\lceil\log_2(2n)\rceil\) nonplain steps. Mark their distinct integer coordinates \(F_i\) in \([0,F_k)\). Of the two subintervals of length the largest power through \(F_k\), one starting at zero and one ending at \(F_k\), one contains at least half these marks. Bisect it repeatedly, staying with the richer half until both halves contain at least \(100Q\) marks each. Each earlier division loses fewer than \(100Q\) marks. Since we cannot get to a unit interval with that many marks, some division succeeds.

Write the resulting interval as \([X,X+2D)\) where D is a power of two and \(D\ge100Q\). By the upper bound Q on the price of each step, there are indices with coordinates
\[
 \begin{aligned}
        X+12Q &\le F_i\le X+13Q,\\
        X+D+6Q &\le F_j\le X+D+7Q,\\
        X+2D-2Q &\le F_l\le X+2D-Q .
 \end{aligned}
\]
All three are step indices since even the last upper end is strictly before \(F_k\). Between any two of them there are at least \(80Q\) **strictly intermediate** nonplain steps, by the half counts and distinctness of integer coordinates. By (2) their respective deficits to D for the two consecutive pairs and to \(2D\) for the outer pair lie between \(3Q\) and \(16Q\). Indeed \(b_i-u_i+a_j\) changes a coordinate difference by between \(-Q\) and \(2Q\).

Choose the pair of even price by (3). Its deficit is even. The independent increments of one or two at the nonplain steps give every even sum through \(16Q\), by pairing equal unit increments and counting the twos separately. The resulting price is D or \(2D\), a forbidden physical cycle. This proves the uniform claim of §1, even when the advances are extremely uneven in their chain positions. The argument bounded the **reference** advance, without imposing a similar bound on its possible alternatives at other prices.

[Checks](shared_advances_check.py) and [receipt](shared_advances_check.txt) verify the dyadic placements, cap parities, closure deficits and independent changes.
