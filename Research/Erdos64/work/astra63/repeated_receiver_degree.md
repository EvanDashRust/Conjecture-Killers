# A width failure forces degree superlinear in the logical circumference

31 December 2026 UTC. Written result under [the marked-linkage estimates](ViseRestart58.md) and the [three-contact stopping argument](macro_receiver_stopping.md). The main new step is to remove finitely many real destinations and repeat the price count without losing a factor at each stage. [Many choices](many_distant_choices.md) shows why the resulting lists cannot occur.

## 1. The claim

Consider a sequence of ordinary derivations strictly below the one-defect minimum N. Assume the maximum opened logical circumference M tends to infinity and the longest consecutive interval in the root terminal menu has width \(w=o(M)\). For the [lowest macroscopic opening](width_rank_budget.md#4-consequence-for-a-hypothetical-width-failure), let R denote the simple 3-connected marker completion. Then
\[
                             \frac{\Delta(R)}{M}\ \longrightarrow\ \infty .
\]
In particular no such sequence has maximum logical degree \(O(M)\) at all macroscopic openings. We will in fact obtain an obstruction in the *multiplicity of incidences into one label inside many private components*. This does not bound degree in the original unrestricted minimum.

Suppose first \(\Delta(R)=o(M^2)\) on a subsequence. Otherwise a subsequence with \(\Delta(R)=O(M)\) is already impossible if this alternative is unavailable. Choose [a stopping linkage](macro_receiver_stopping.md) with a true reserve g of maximum tending to infinity. We work in its designated rail interval I of \(n=\Theta(M)\) sites, with \(S,Z,H=S\cup Z\) and the bin conclusions of [sparse systems](sparse_linkage_bins.md). At a stop inside U the three boundary contacts are included in S or Z. Only boundedly many host components from I can use any one of the at most four boundary incidences, and we omit those touching the exterior. Thin the ends of I by \(o(M)\) sites whenever a slowly vanishing localization radius is used. At the top step there is no U boundary.

Use direct assignments and component assignments covering \(n-o(n)\) sites as in [long private service](long_private_service.md). There are at most four assignments at each W. After \(o(n)\) losses every assigned W has \(b_W=o(M)\) uniformly, with b the largest proper price between two distinct contacts. W is connected off the rails and Z. Its full open part has degree at least three on restoration of every incident slot with its actual contact. Each component assignment has a distinct fresh rail site x.

For any set T of **boundedly many** labels in H put
\[
     d_T(x)=\max_{v\notin T,\ v\ne x} b_{xv}, \qquad
     j_T(W)=\#\{\text{logical incidences from W to T}\},
\]
using only actual contacts, zero on an empty maximum. We will show that there must be such a T, constants \(\eta,\alpha>0\), and a sublist on a subsequence of at least \(\alpha n\) distinct assigned W with
\[
                    d_T(x)\to\infty,\qquad
                    j_T(W)\ge\eta d_T(x)                          \tag{1}
\]
uniformly. This implies the degree result. One label in T receives at least a fixed fraction of the indicated incidence count at each of a linear number of different W. These are different logical edges to a single vertex. To deduce \(\Delta(R)/M\to\infty\) in full generality one can simply start with any contrary bounded-ratio subsequence, which satisfies the stopping hypothesis and cannot meet (1).

## 2. No bounded list can exhaust the high choices

For every such T and every fixed integer B, including when T varies with the graph subject to a fixed cardinality bound, we have
\[
   \#\{\text{direct}\}
       +\tfrac34 \#\{\text{component assignments with }d_T(x)\le B\}
                                      \le n/2+o(n).              \tag{2}
\]

Use [second-price service §§2,4](second_price_service.md) with the following changes. Keep one qualifying x per W temporarily. Every proper passage between contacts outside T costs at most \(2B\) by attaching x to a first internal hit, or by the definition if x is one endpoint. In particular the fresh pairs have this bound. For every other H contact outside T choose a price at most B from x. As in that proof, up to any fixed small loss, **all** these H contacts are in a bounded list. Indeed a diffuse choice could be thinned to one price, implying both sign injectivities. Off-track and separated occupied choices are excluded. For a short same-flank span use bounded changes, and for equal cost and span count only \(O(B|H|)\) possible starts. A maximal allocation with a small fixed fractional capacity per destination gives the bounded list simultaneously. The [lexicographic transfer](large_three_socket_descent.md#4-transfer-of-the-linkage-estimates) applies with the original rails still present.

Restore the true W including T. Its H contacts now lie in a bounded common list since T itself is bounded. The stopping property already supplies \(b_W=o(M)\). Thus the fresh sites reduce to one or an exact pair at gap at most \(2B\) apart from negligible losses. Any failed fold opens a power of price at most \(3b_W\), allowing internal visits to the fresh sites. Color the bounded multiplicity of overlapping fresh sets as in [the fold test](long_private_service.md#2-fold-one-short-component-at-a-time). At most \(O(\log M)\) witnesses remain on the fixed bounded label list in each color. The successful folds supply the same images as in [second-price service](second_price_service.md#4-service-and-images) using **all** qualifying assignments on each W, with any displacement bounded by \(2B\). The uniform bound on powers is \(o(M)\), including direct choices after negligible losses. Apply the image calculation just on I with a fixed tolerance and then send it to zero. This proves (2). In particular at least \(n/3-o(n)\) assignments have \(d_T(x)>B\).

## 3. Delete labels only in the counting comparison

Assume no (1) on any subsequence for any bounded T. Fix T. On any list with \(d_T(x)\to\infty\), uniformly except for \(o(n)\) records,
\[
                               j_T(W)=o(d_T(x)).
\]
Indeed at fixed positive relative threshold a contrary linear list would give one record per W at loss at most four, and a slow diagonal suffices. This hypothesis on incidences holds directly when \(\Delta(R)=O(M)\) by summing them over different W.

For each prescribed tolerance \(\epsilon>0\) there are a fixed large B, a bounded list \(T'\subset H-T\) on the two rails and constants \(c',\lambda'>0\) such that, **apart from at most \(\epsilon n\) assignments**,
\[
 d_T(x)>B \quad\Longrightarrow\quad
 \exists v\in T':\quad |A_{xv}|\ge c'd_T(x)
\]
with v on the opposite track or separated from x by at least \(\lambda'M\) logical steps on this track. Constants here can depend on the bounded T sequence and on the tolerance. For the proof first take any subfamily with \(d_T(x)\to\infty\) uniformly and one assignment per W.

Remove the incidences to T in each record, including the entire slots ending at those labels. The open interior stays connected, retaining its logical W and all internal and other contact slots. It has at most \(j_T(W)\) low sites because a removed contact slot meets the remainder only at its W pole. All proper price menus from x to the remaining labels are unchanged. Let b be the new largest proper price over pairs, so \(d_T(x)\le b\le 2d_T(x)\) by first hit. Thus the new damage is \(o(b)\).

Now apply [distant price receivers §§2–5](distant_price_receiver.md#2-many-tagged-prices-at-each-assigned-entrance) with that damage. Here are all the changes.

* In its estimates (2) and (3) use the [prescribed entrance count](proper_terminal_count.md#1-statement) with the additional number of damaged sites. They cost \(o(b)\) even in (3), where an initial defect may be anywhere, and the losses due to further dropped labels are still charged by the approaches from the chosen proper path. The exceptional powers are proper original passages between the remaining labels, bounded by the **new** b. Thus their band sum works at this new scale.
* All fresh contacts are still present. For rebinning on a slowly vanishing radius restrict the starts to I, omitting an end strip at each side longer than that radius and the original bin length, of \(o(n)\) total size. In a comparison inside U use just subintervals of I. Every local replacement stays in U, hence is score bounded by local maximality, and the number and width arguments are unchanged. All sparse contacts reintroduced for this test are genuine retained contacts. The original linkage and skeleton, with the same two marks, are used for every exposure and sign comparison.
* Off-track labels on the resulting bounded list pay only \(o(n)\) assignments. Indeed use [the score test](forced_occupied_receiver.md#1-the-simultaneous-bound) on I. The two arms and the rail gap between their starts are all inside U if applicable, by the omission of host components touching its external contacts. A strict improvement would improve the first lexicographic score. Each available score lower bound \(\min(w,c'b)\) diverges. Hence a single off-track label can receive only sublinearly many such assignments on the fixed flank.

This establishes the bounded-list conclusion at every fixed tolerance for any uniformly diverging list. Apply to at most four lists to cover multiple assignments to W, dividing the tolerance. To see that some fixed B is sufficient, otherwise take a sequence of violations on \(d_T(x)>j\) with allowed list size j and both requested constants \(1/j\), for \(j\to\infty\). These are precisely a diverging list on which the fixed positive constants and fixed size just obtained would suffice. This proves §3.

## 4. Iteration without multiplying the losses

Take \(T_0=\varnothing\). At stage j, starting at one, apply §3 to all the original assignments with \(T=T_{j-1}\) and tolerance \(2^{-j}/100\). Enlarge T by its new bounded list, obtaining \(T_j\). Choose a witnessing label per covered assignment and keep the **whole original** x-to-label price menu. At every fixed stage all lists and thresholds are bounded independently of the graph index. Thresholds \(B_j\) can be made nondecreasing, and a record failing the threshold can be left without a choice. No width or degree hypothesis is being asserted for the comparison with the deleted contact slots.

After any fixed j, at least \(n/3-o(n)\) assignments have \(d_{T_j}(x)>B_j\) by (2). By monotonicity they passed every earlier threshold. Even after omitting all failures on those stages, at least \(n/4\) assignments have the first j choices for late graphs. The labels of a single such station are different since every earlier label was excluded from later lists. At stage i its menu has at least \(c_i d_{T_{i-1}}(x)\) prices with fixed \(c_i>0\). This is at least \(c_i\) times that menu's own maximum. All those maxima are \(o(M)\) by stopping. Only the first few selected coefficients will be needed uniformly.

For clarity, take a uniform station of I, recording at each stage either failure (including a direct or unassigned site), or the index in the new bounded list and one of three directions. The directions are before x or after x on its own track, or on the other track. Each stage has a finite alphabet, padded if necessary. Pass to a diagonal subsequence with convergent frequencies for every finite prefix, also preserving any subsequences used for finitely many previous steps. The consistent prefix probabilities define a law on strings, for example by subdividing a unit interval successively according to the child probabilities of each prefix. No independence is asserted.

With probability at least \(1/4\) there is never a failure, by continuity from above. One direction therefore occurs infinitely often on a positive-probability set of failure-free strings. On a subset of fixed positive probability \(\beta\), fix four stage numbers and four actual list indices witnessing that direction, by countable choice among the possibilities for the first four such occurrences. For every fixed \(r\ge4\), some finite prefix shows those four choices and at least r occurrences of the direction on probability at least \(\beta/2\). Thus for late graphs at least \(\beta n/3\) records have the four common labels and r choices in that direction. Keep one per W at cost at most four. The four labels are the same **within a graph** over these records. Their density coefficients have a fixed positive minimum independent of r. The finite prefix gives the required separation on the source rail when relevant; its positive lower coefficient may depend on r. The number of possible labels for this prefix is likewise allowed to depend on r.

Use the held actual lifts in [the label test](signed_occupied_rank.md#1-scope). Each selected transit is a proper path in a different W, or an alternative in that record, avoiding all other contacts. These are precisely [the impossible conditions of many distant choices](many_distant_choices.md#1-setting). This proves (1) and the claim.

## 5. Precise remaining case

In (1) T can be taken to consist of occupied labels only, because only these entered the iteration. Some single one of them has at least \(\eta d_T(x)/|T|\) neighbors inside each of a linear list of distinct W. One can omit a sufficiently small fixed fractional neighborhood of each of the boundedly many T labels on the source flank, preserving a linear list. Besides the concentrated contact bill, the surviving W's still have true passages of diverging price from x to labels outside T. This is a stronger requirement than total degree alone.

The proof does not show \(j_T(W)\gtrsim b_W\) at the original price before deleting these labels. The price \(d_T(x)\) may diverge much more slowly. If maximum degree is already comparable with \(M^2\), the use of [the stated stopping choice](macro_receiver_stopping.md) needs its separate quadratic-degree analysis. None of this proves an absolute ceiling on M.
