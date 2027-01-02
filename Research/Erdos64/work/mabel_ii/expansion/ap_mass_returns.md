# Almost a full exponent of disjoint, genuinely bare returns

2 January 2027 UTC. Work at [the terminal occurrence](ap_terminal.md), with \(D\ge n^a\) after a fixed loss in the positive exponent a. The ordinary host of the occurrence has strict order below N. Use the short signed and geometric inputs there, including \(J=\lfloor D/(8R)\rfloor\), \(R=n^{o(1)}\), and fewer than \(h=6k=n^{o(1)}\) nonbare links on **any** simple path in T through \(J/2\) edges. We call a nonbare link other than e marked. The true expansions of different links are private. Use also the calculations in [the half-exit proof](ap_half_exits.md) and [the many-path image bound](ap_mass_images.md).

## 1. Every sparse cut

Let q be an integer from 1 through n. In \(T-e\) take disjoint bare paths called rails with at most \(J/(20h)\) edges each, avoiding the marker ends. Suppose there are at most \(qD^{o(1)}\) rails, of total order \(m=qD^{1+o(1)}\). Write A for their union of sites. For **any** B of at most \(qD^{1-\epsilon}\) sites of T, with \(\epsilon>0\) fixed, add both marker ends. At most
\[
                         (2/3+o(1))m                             \tag{1}
\]
internal sites of the rails outside B have either an off-rail link to B or a neighboring component of \(T-(A\cup B)\) with no other contact outside B. In particular, even after the deletion of B, at least \((1/3-o(1))m\) sites have a proper return to another surviving rail site. This permits a chord or a connection to a **different** rail. Return interiors must avoid all of A, and none of these paths uses a rail edge. We have not assumed \(T-B\) is 3-connected.

At each counted site x choose one test, taking a direct link first. Use [the restoration and projection](ap_half_exits.md#2-obtaining-true-power-arms-through-the-specified-prices) on the whole disjoint family. The joint x has two outside rail incidences, and a component has at least two different contacts in B by original 3-connectivity. The failure cost for individual folds is \(O(|B|\ln(2n))=o(m)\). The witness openings are private off B because every selected component has only its one x outside B among its exterior contacts, x is different across tests, and none is open in another test. A successful folded label has exactly two actual incidences at different names.

By [the terminal maximum bound](ap_terminal.md#3-a-power-saving-for-the-whole-price-of-almost-every-such-part) with \(\rho=1/2\), after \(O(1+D^{1/2})\) omissions the entire test at each position is capped at \(D^{1-\nu}\) for some fixed \(\nu>0\). This cost is across the entire family. The test on a three-contact component needs just a private interior, its two individual final contacts and two outside neighbors at x. The external linkage proof in that bound uses neither the fixed route Q nor designated positions of the final contacts away from the rails. The same is true at a direct slot. Choose one true power arm to one actual label at each remaining site. These arms satisfy the physical privacy in the image bound.

## 2. Why the high label list is short enough globally

For the absolute K of [the marked-route argument](ap_half_exits.md#5-some-of-the-labels-can-be-on-q), associate to every selected arm costing above K a logical route to its **same actual label**, with at least one mark and price at minima at most \(D^{1-\eta}\) for fixed \(\eta>0\). This auxiliary route stays in the slot or three-contact part and misses every rail and every label internally. We do not require it to realize the selected power. The price bound uses only constantly many losses for the interior rank test, irrespective of the order of B.

For a label on its own source rail take one of these marked routes per label on that rail. The chosen returns are disjoint at both ends too since starts avoid all labels. By [the interval and monotone packing](puncture_rigid.md#4-every-short-marked-return) there are \(O(h^3)\) such labels per rail. Each hypothetical path of h marked returns uses at most \(J/(20h)+hD^{1-\eta}<J/2\) links.

For all other uses form the simple bipartite graph with the source rails on one side and receiving labels on the other. It has at most
\[
                  4h\big(\#\{\text{rails}\}+|B|\big)
\]
edges. Retain each rail independently with probability one half. Keep edges from retained rails to labels off all retained rails. Each edge survives with probability at least one quarter. If the bound fails, some realization has a simple h-edge path by pruning degrees below h. On every visited rail join the corresponding starts by the rail portion between them and for every incidence use one marked route. Where two starts are used on a rail they differ since only one label was chosen per site. Distinct rail names, distinct labels, and the random exclusion ensure a genuine simple path. Its length is at most \(h(J/(20h)+D^{1-\eta})<J/2\), with h marks.

On each rail, consider just these other uses and apply [the earliest repeated label calculation](puncture_prices.md#5-repetition-on-individual-rails). There are at most h selected labels per rail, with at most \(h(t+1)\) omitted starts if there are t different such labels on that rail. Indeed the disjoint replacements use at most \(2hD^{1-\eta}\) extra links, and each uses distinct marked arms through a label off this rail. The summed omission count is therefore
\[
       O\big(h^2(\#\{\text{rails}\}+|B|)\big)=o(m).
\]
This proves that all remaining high powers land on a union of \(qD^{o(1)}\) labels. We can use [the family image bound](ap_mass_images.md#1-statement-and-couplings) with any fixed \(0<\alpha<\min(\epsilon,\nu)\), proving (1). Every uncounted internal site outside B has a third incidence. If it does not reach a distinct surviving rail site immediately, its outside component has such a second contact by failure of the counted test. This proves the return assertion. All of (1) is uniform at fixed loss exponent by choosing a worst sequence first.

## 3. Select the packing and its geometric price together

Put
\[
         \ell=\min\{\lfloor J/(20h)\rfloor,\ p(T)-1\},
              \qquad p(T)=\operatorname{circ}(T).
\]
Then \(\ell=D^{1-o(1)}\). Let q be the **maximum** number of vertex-disjoint paths of exactly \(\ell\) links in T. Take such a family. Discard the marker ends and the ends of all nonbare links on these paths, putting the discarded sites into Y. This uses at most \(2+2qh\) sites. Keep every remaining portion as a rail, including singleton portions. They have total order \(m=qD^{1-o(1)}\). One may also use [the small transversal for all marked returns](expander_ap_gallai.md#2-long-consecutive-bare-pieces) in Y, getting the same counts. The following proof does not need this extra deletion.

For each fixed \(\epsilon>0\), allow an arbitrary further loss of at most \(qD^{1-\epsilon}\) sites, still requiring the open part of each return to miss **the entire original family**. There are
\[
                   \boxed{qD^{1-o(1)}\ \text{vertex-disjoint
                            proper bare returns}}                \tag{2}
\]
surviving. More precisely their number divided by q has lower exponent at least one in D, and at most one by rail order.

To see this, delete Y and the specified losses and remove all rail edges. Work with the surviving rail sites as terminals. Every transversal of all proper paths between two distinct terminals has size at least \(qD^{1-o(1)}\), since otherwise adding it to the deletion and applying §1 at a smaller fixed exponent still supplies \((1/3-o(1))m\) starts. The elementary [subcubic forest proof](ap_half_exits.md#7-short-access-and-a-separately-proved-disjoint-packing) with all terminals of one type gives at least a fourth as many vertex-disjoint paths. None uses either old marker end or any other lost rail site.

In this packing the number of marked members is at most \(q+2qh^3\) by [the short and long count](expander_ap_gallai.md#1-finite-calculation) applied to the original q paths, since \(2h\ell\le J/2\). A return cannot be an edge of one of the original paths because it avoids Y and the surviving edges have been removed. Omitting the marked members proves (2). All remaining links are actual unit edges. This also proves the conclusion with any \(qD^{o(1)}\) extra rail sites lost when initially defining the rails.

For every such packing, the [two moments](expander_ap_returns.md#2-same-rail-moments) and maximality of q show that the sum of squared lengths of same-rail members is at most \(qD^{2+o(1)}\). No member can have more than \(\ell+1\) edges since its interior would give a further disjoint path. Cross-rail members have **total** length at most \(qD^{1+o(1)}\) by [the first-moment calculation](expander_ap_returns.md#1-path-budgets), so they too fit this square sum. Hence in (2) one may retain only lengths through \(D^{1/2+o(1)}\), dropping a vanishing fraction on a slow diagonal. If there are \(qD^{1-o(1)}\) cross-rail members then one may instead attain (2) at lengths \(D^{o(1)}\) using them alone.

Moreover fix a subsequence and make [the path count choice](expander_ap_returns.md#3-a-power-below-the-square-root) **before** §3. With some fixed \(0<\lambda<1/8\) it decreases \(\ell\) by a subpower factor, defining q anew. The proof of (2) is unchanged. At most \(qD^{1-\lambda/2+o(1)}\) same-rail members cost at least \(D^{1/2-\lambda/4}\), and the cross-rail bound immediately controls the same tail. Thus the same packing exponent is available **strictly below** the square-root length. This positive margin depends on the selected path-count profile. The [nested examples](expander_ap_nested.md) warn against a purely geometric step all the way to subpower lengths.

All members of (2) are actual disjoint paths between rail sites. This argument gives no prescribed pairing, fixed positive fraction of m in (2), or common cycle through the members. In particular a proof ruling out the simultaneous disjoint packing does not have to rule out all the individual short connections of §1 separately.

[Finite controls](ap_mass_check.py) and [receipt](ap_mass_check.txt) check the numerical projections, packing deletion accounting and the two types of label incidence.
