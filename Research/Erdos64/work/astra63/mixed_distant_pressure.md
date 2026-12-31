# Signed price pressure in a mixed piece with distant lost contacts

31 December 2026 UTC. The open piece below can have arbitrarily many uncharged incidence losses to a sparse set of **distant** contacts, even when these contacts are not on any rail. It can have arbitrarily many other contacts on the rails themselves. This is a local test for [the mixed fan construction](three_arm_boxes.md). The terminal comparisons use the actual marker in R, independently of how the measured local choices may later be placed.

## 1. Setting and conclusion

Take \(G=R-e\) with the genuine slots of a rigid opening strictly below the one-defect minimum N. Write w for an upper bound on consecutive width at the two marker ends s,t, L for an upper bound on the length of every simple logical path in G and B for an upper bound on the individual slot maxima. At a growing integer scale H assume
\[
             0<\epsilon<1/4,\qquad
             L\le H^{2-\epsilon},\quad w=O(H),\quad
                            \log(2+B)=H^{o(1)}.
\]

Use a connected nonempty open part W disjoint from s,t with a set A of actual contacts partitioned among a bounded number of mutually disjoint ordered rails. The open W misses the rails. Keep the incidences to A with their actual slots. The remaining contacts may include a set T disjoint from A and W with \(|T|\le H^{1-\epsilon/3}\). All interior stars must be intact on restoring T with their actual slots, except for \(o(H)\) damaged logical sites in W. There is no cost per T incidence.

Fix one real lift of each rail and one integer translation per ordered pair of rails, integers of either sign allowed. For a proper passage through W, from a contact on the first rail to a contact on the second, add the fixed initial portion of the first rail and the fixed terminal portion of the second, measured from and to the respective outside corners. The passage avoids all other contacts. For the same rail twice use only forward passages. Add the translation of that ordered pair and let K be the union of these sets of costs. All use of K below is for differences. The translations can account for different guards placed elsewhere.

Suppose there is a proper passage between x and y on **different** rails of physical length at least
\[
                         d=\lceil H\log^2(2H)\rceil
\]
and a height f, 1-Lipschitz on W and all its incidence edges in the logical skeleton, with
\[
                            |f(b)-f(x)|\ge d\qquad(b\in T).
\]
One may use distance in the restored graph of W and its contacts. There is no Lipschitz hypothesis between neighboring rail contacts outside W. Then, for every choice of the translations,
\[
                    \sup_t |4(K-K)\cap[t,t+H]|\gtrsim H.        \tag{1}
\]
One may decrease the coefficients of the d bounds by any fixed positive factor. The assertion concerns a **union of modes**. It does not say that a signed expression is itself a traversal.

## 2. The ordinary terminal test from a hanging part

We record why either terminal use is available in the one-joint comparisons below. Suppose a connected open part D misses s,t, and has just three exterior neighbors \(u,b,c\) in R, each with at least two different neighbors outside D. Then \(R-D\) is 2-connected. Indeed after deleting any one further site each component of the exterior must have a surviving contact. If it has just one, either removing that contact together with the first deletion would separate its other sites from D, or the component is a singleton, impossible by the two outside neighbors. Two disjoint components each containing at least two contacts are impossible.

Consequently Menger gives two disjoint approaches outside D from s,t to u,b in either pairing. No approach can use e since its ends are different starts. Thus every proper u,b passage through D avoiding c lifts up to a common translation to the prescribed terminal menu. A visit to c on a fixed approach is allowed. When the c incidence consists of just one slot, the test through D omitting c has at most three damaged sites, the two ends and the inner pole of that slot. Therefore the u,b distance in this test is \(o(H)\) by [near-quadratic distance](distance_nearly_quadratic.md). This conclusion applies to each placement individually.

## 3. Charging every additional rail exit

Assume a contrary sequence on which the left side of (1) is \(o(H)\). In the logical W with only x and y contacts restored, use a physically longest x,y passage Q of length m. Each such price enters K with the same translation, so the signed sparsity holds for this terminal problem. All the nonbare Q slots together cost \(o(H)\) at maxima. Otherwise a single maximum of order H or more gives a dense H-window by ordinary slot counting, or one takes an independent list of smaller slots totaling a small positive fraction of H. This argument also applies to any proper Q-ear of the logical W with x,y restored, by actual substitution. In particular \(d\le m\le L+o(H)\).

Consider a physical bin of H successive Q sites. At a logical internal station of coordinate j suppose there is a passage to an additional \(z\in A-\{x,y\}\), missing Q otherwise and all other contacts, at cost q. In each bin the number of such stations is \(o(H)\), even counting **all** possible exit routes. Indeed the two proper passages to z have prices \(j+q\) and \(m-j+q\). As in [the mixed box comparison §2](three_arm_boxes.md#2-comparing-two-actual-choices-inside-one-component), take them in the following orientations.

* If z is on neither specified rail, use both passages ending at z. If z is after x on the x rail, or after y on the y rail, again end both at z.
* If z is before x on the x rail, or before y on the y rail, start both at z.

The same-rail traversal, where required, is forward. The variable outside portion at z cancels in taking the difference, giving \(2j\) up to sign and translation. The contribution from x,y and the fixed mode translations is constant in each displayed role with the rail names fixed. The \(O(1)\) roles therefore count only \(o(H)\) different j per bin by (1)'s denial, since any window of length \(2H\) can be split into two H-windows. No price bound on q is used.

## 4. Count only stations without those exits

Take the bins of Q of H successive physical sites. The source-bin selection in [distant loss §6](distant_loss_window.md#6-a-simple-way-to-obtain-the-source-bins) applies near the height of x. Concretely the bins with a logical site at height distance at most \(d/8\) from x include a full one. Increase the radius in steps of \(22H\) until the number of such full bins at most doubles in the next step. This happens before \(d/2\), since m is polynomial in H whereas the number of steps available exceeds a constant times \(\log^2(2H)\). Use these bins as sources. All source sites are at height distance at least \(50H\) from T, and only a bounded multiple of the source-bin count is needed to cover all heights within \(20H\) of the source sites.

Repeat [distant loss §§2–5](distant_loss_window.md#2-per-bin-bookkeeping) on W with x,y and the T restoration, with the following modification for the **arbitrary** incidences lost to \(A-\{x,y\}\). Ignore the \(o(H)\) stations per bin counted in §3. At every station still used, no direct incidence to a dropped A contact is possible. More importantly **no open component off Q reached from such a station can have a dropped A incidence**. If it did, take any simple path inside that connected component to that incidence and exit there. It witnesses precisely a charge in §3. This removes all extra missing incidences in the actual open supports being tested, without charging the number of such incidences or the degree of any dropped contact.

For precision, every further estimate in that argument uses the following data.

* The ordinary price and tree counts are on the real reduced graph of W with x,y. Q is longest there. Damaged components containing one of the \(o(H)\) old missing sites cost \(o(H)\) stations per source bin by its tree count. We omit the whole of each such component. Other skipped Q sites may still be used as contacts. The count of lost starts in §3 already includes every station with an exit through a skipped component of the other kind.

* The large Q destinations cost \(O(H^{1-\epsilon/2})\) in the matching cut since every passage counted there has logical length greater than \(3H\) by the nonbare bound. The one-joint folds have only these destinations and T at their exterior, besides the joint. Their failure bill is \(o(H)\) per bin by the stated size and logarithmic hypotheses. A joint which lies on Q need not have a full star for the comparison.
* At success, the surviving one-joint piece in [distant loss §4](distant_loss_window.md#4-a-quantitative-last-passage) has both its labels in T, each with one actual incidence, or else does not account for a surviving component seeing T. In the former case its joint has two neighbors outside the open piece. For a Q station use its Q neighbors. For a joint internal to the low-contact core use a proper passage through it in that core. The labels also have two different outside neighbors by minimum logical degree and their single incidences. Thus §2 applies. The two labels are each at f-distance at least \(46H\) from the joint by the short approach. Either restored comparison contradicts its \(o(H)\) distance.
* All remaining assigned components are full with just Q contacts, so [distant loss §5](distant_loss_window.md#5-full-components-cannot-pay-the-bill) gives \(o(nH)\) assignments in n source bins. Its short-turn, cap and tree tests take their ordinary costs in the reduced x,y graph and their stars only on the retained open components after restoration. No use of a dropped contact as a traversal in that graph is made.

The remaining count contradicts the \(nH-o(nH)\) required sites, proving (1).

In this proof all contacts on the rails other than x,y are **excluded** from the longest-path measurement itself. The only use of those contacts in the signed test is as final endpoints with the indicated extensions. If several copies of the argument are applied, to use positive interpolation one must still place real options with independent supports and compatible corner approaches.

## 5. Obtaining an independent run

Suppose additionally that the A sites are reachable from the marker outside W, and
\[
                  |A|+|T|=o(H)
\]
while the number of internal damaged sites is \(o(H)\) as in §1. Then some slot of diverging maximum occurs on a proper passage between two different A sites. This passage can be on either the same or different rails. It gives a separate reserve of diverging consecutive width for one legal local mode by [fixed runs](cheap_consecutive_prices.md).

We first need the intrinsic form of [the one-contact bound](geodesic_activation.md#2-one-ordinary-contact-with-arbitrarily-many-other-exits). Let D be a nonempty connected open part in W, with **all** its original incidences retained on restoring its exterior neighbors. Suppose its only exterior sites are u and a subset of T. Suppose u is accessible outside D from s or t. In the graph with only D and its contact incidences, the distance of u to the nearest other contact is \(o(H)\), provided the contact count is \(o(H)\).

To verify this, in \(R-D\) there are disjoint approaches from s,t to two different contacts, by Menger in R and trimming at the first hits. We can require one end to be u. Start with one flow unit to u in \(R-D\) via the promised access, splitting vertices with unit capacity, adding a common source to s,t and a common sink with unit arcs from the contacts. Permit intermediate visits to contacts. Augment by a simple residual path. It cannot cancel the already used sink arc at u. Thus there are disjoint approaches to u and another contact b, missing e since they start at its two different ends.

Keep just D and all its contact incidences plus the approaches. In this graph use a shortest u,b path avoiding the approaches except at its ends. There is such a path through D, and the minimizing path may also use other contacts. Suppose the specified distance of u to the nearest other contact were \(d_0\gtrsim H\). At step \(\lfloor d_0/2\rfloor\) from u the path would have a site at distance at least that large from both ends and the approaches. Indeed to leave D one first reaches u or another contact along the graph of D, and up to the first contact the initial segment is shortest. This contradicts [thinness §8](fan_thinness.md#8-sparse-damage-and-auxiliary-terminals), taking the two approaches minus the ends as exterior with arbitrary missing stars. The remaining damage is \(o(H)\), and the numerical hypotheses apply because the entire tested graph uses the actual marker ends and is a subgraph of G.

For the reserve require the A sites accessible from the marker outside the open W, as holds on a fan. Use the core on A in W with the A incidences, splitting at A visits. Any part attached at a single core joint u can contain a damaged site, but there are only \(o(H)\) such joints. Every other such part has only u and T as neighbors in R. Its joint is reachable from the marker by the core and the promised exterior approach. Thus near x in f this case is impossible by the intrinsic test. Indeed if \(|f(u)-f(x)|<d/2\), all the labels in T are intrinsically at distance at least \(d/2\) from u. Direct losses into T also cannot occur this close to x.

If all slots of this core were bounded by fixed J, its ball of logical radius H about x would contain at least H sites for large H, by the prescribed long proper passage. For radii H through \(2H\), all incomplete stars are at the contacts, old damaged sites or omitted joints just counted, hence number \(o(H)\). Mark also the next layer and apply [marked slot loss](marked_slot_loss.md). There is exponential growth by a fixed factor through these radii, since the ball size absorbs the \(o(H)\) term. This is impossible by [log volume](unrestricted_log_volume.md), giving \(\log |G|=o(H)\) from \(L\le H^{2-\epsilon}\) and \(\log(2+B)=H^{o(1)}\). Thus some slot in the actual core has diverging maximum. It lies on an A passage by definition, proving the reserve assertion.

## 6. Arbitrarily many distant contacts on rails

For **the signed conclusion (1)** the number of contacts in A was unrestricted. We may also drop the bound on \(|T|\) for the portion of T covered by a bounded number of logical paths missing the interior of Q, the physically longest proper x,y passage of §3. Keep the original numerical bound for the rest. It suffices that the terminal portion of each covering path can serve as a rail for the two-order traversal from each source bin. For example it works for all T sites on the fan arms and C in the application, since the open Q is off those arms and C. No part of a covering path is added as a *physical* link. The contacts can be on those paths in arbitrary order.

Here is the modification to §4. In each source bin separately, take the source **logical** stations as one terminal set, omitting the ends of Q. For each covering path use its distant labels as the other set. Cut all paths between the two sets internally off Q and all contacts. These are in W up to the allowable final incidence. Use Menger on the open graph without Q and contacts, with only the respective allowed incidence edges restored at the terminal sets, including direct links. Any terminal linkage in this test can be trimmed to such paths. The source segment of Q and the covering rail are disjoint after trimming Q to the first and last tested stations. If the covering rail meets the source segment, the same argument requires separate disjoint subrails. In the stated mixed application no such meeting occurs.

Every such path costs at least \(50H\) in logical steps by the f separation **inside W with its restored incidences**. Thus the [two-order traversal](almost_linear_rungs.md#1-statement) on the two actual rails bounds each cut by \(O(H^{1-\epsilon/2})\) sites. It does not require heights on the covering rail. Drop the cut source sites. Drop also all assignments in any open component off Q and contacts containing a cut site, at cost \(o(H)\) in this source bin by its tree count. The total loss is still \(o(H)\), and none of the other Q sites has been deleted from the price test itself.

At all surviving assignments of this bin, every incident T site on the covering rails belongs to the cut. Indeed a contact outside that cut can be reached through the assigned open component from the uncut source, contradicting the cut. Thus **all** T labels of these components together fit within the previous allowance up to a bounded multiplier. The failure estimates from §4 remain \(o(H)\). The cut is only used for this per-bin calculation. A component meeting a cut in another bin need not be discarded, since every retained assignment uses the original W comparison. This proves (1) under the extended hypothesis.

This argument does not claim a run reserve for an unbounded set of contacts in a single piece. The reserve for an **ordered list** of fan boxes is supplied outside this calculation by [the core reserve](fan_core_reserve.md).
