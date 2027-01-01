# A forbidden range of receiver orders on a maximal series ring

1 January 2027 UTC. This develops the escape identified in [Vivian 816](https://github.com/EvanDashRust/Conjecture-Killers/blob/58e94800/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-816.md). We compare **every sublist at every price cluster**, including the block carrying the defect. At low minimum this forces a relative gap and an independent direction in the block's own binary cycle space. At high minimum the [protected frames](ratio_frames.md) force a large volume directly. This localizes a superquadratic bill to **each** sufficiently expensive receiver. It does not exclude a single enormous receiver.

## 1. Results

Let H be 2-connected and attain the actual minimum order N with at most one bivalent and every other degree at least three, or the actual minimum order n with minimum degree three. A cutvertex ordinary minimum has two [one-defect lobes](../../astra63/unrestricted_anchor.md#an-unrestricted-minimum-with-a-cutvertex) to which the first version applies separately. Use one maximal series class of \(k\ge4\) actual edges. These are edges occurring in exactly the same simple cycles. Take **all nonbridge blocks** of the graph after deleting these k edges. Use each as a two-terminal passage, including the possible defective block. An individual block has order \(w_i\), minimum \(d_i\) and maximum \(p_i\) between its ports. Denote its adjusted price menu by \(T_i=1+{\cal L}_i\), with ends \(a_i,b_i\). A singleton defect is handled separately.

Fix any ordinary two-terminal donor of order v, with adjusted extremes \(a_0,b_0\) (subscript 0 denotes the donor). It is simple and dyadic-free with two bivalent ports and all other sites full. If there is an ordinary block of order below N, the [bare leaf test](../../astra63/ratio_donors.md#fix-the-donor-before-the-gap-threshold) allows v bounded independently of H. Let \(\mathcal B\) be a bank of m ordinary blocks of strict order below N with \(p_i\le D\) for a fixed integer D, and let m be large in terms of D,v. Write
\[
                   x=\sum_{\mathcal B}a_i,\quad
                   y=\sum_{\mathcal B}b_i,\quad
                   C=D^2,\qquad W=y-x-2C.
\]
In particular \(W\ge m\) eventually. For any nonempty list I of other blocks put \(T_I=\sum_I T_i\). A cluster means a maximal successive segment of the ordered prices in this sum, separated internally by gaps at most \(W+1\). Then every cluster of extremes \(\ell,u\) satisfies
\[
                    \boxed{u\le v\left\lceil
                                     (\ell+C)/a_0\right\rceil+C .}       \tag{1}
\]
One can use \(b_0\) instead of v when the strict saving of order specified in §2 holds. This tests even prices tiny compared with an individual maximum. The entire bank stays in the calculation. The sublist I need not be consecutive.

For the next assertion let \(0<\delta\le1/4\) be a uniform all-scale exponent and put \(p=1/(1-\delta),\ q=1+p>2\). Use the hypotheses of [the ratio estimate](ratio_frames.md#1-statement). There are fixed \(V_*,c_*>0\) such that every block, including a block with the original defect, satisfies
\[
         \boxed{\displaystyle w_i\le V_* \quad\text{or}\quad
                    w_i\ge c_*\frac{m^q}{\log^{2p}(2m)} .}      \tag{2}
\]
The finite cluster test and the alternative between a large minimum and a lower-end gap do not need any path exponent. The large-minimum implication and the bounded range \(V_*\) in (2) additionally use the [arbitrary-terminal fixed-ratio detour](radial_uniform_detour.md). At low minimum the second bound improves to \(c_*m^q/\log^p(2m)\) for blocks above the cap. The global order cannot subsidize that charge at an individual block.

For large m at least one block is above \(V_*\). The number of such blocks is \(O(1+\log |H|)\). There are at most D identifications **on the whole ring**. The thresholds are unevaluated. If desired take one fixed D large enough depending on the fixed-ratio test and the bounded leaf donor, before seeing the class. Then either \(k=O(1+\log |H|)\) or one can take \(m\ge k/2\).

## 2. The actual ring and all legal substitutions

Use [the maximal-class decomposition](https://github.com/EvanDashRust/Conjecture-Killers/blob/58e94800/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-816.md#1-exact-maximal-series-ring-and-reassembly). On contracting the remaining components one gets a single cycle. A circuit omitting any class edge while using another would lift to a contradiction, since each visited component is used once. Inside a component there is no bridge, since it either separates its two exits and belongs to the class, or would be a bridge in H. Any articulation separates the exits into two sides, since an additional side is impossible by 2-connectivity of H. Thus there is a series of nonbridge blocks with identified joins. A singleton component is the unique possible bivalent of H.

Let \(e=1\) when there is such a singleton and zero otherwise. Write f for the total number of identified joins and t for the total number of nonbridge blocks. The relations are
\[
                  t=k-e+f,\qquad
       {\cal L}_{\rm ring}= e-f+\sum_i T_i,\qquad
                       |H|=e-f+\sum_i w_i.                       \tag{3}
\]
All nonports are full except possibly the one defect and the two ports of any block supply at least two incidences each. For the N minimum there is at most one block containing the defect internally and every other block is ordinary by strict comparison. For the n minimum, \(n\le2N-1\) gives at most one block reaching order N. Indeed two such blocks meet in at most one site, and there is a further disjoint site on the ring. Every other block is ordinary. We keep this distinction even in the proofs at unbounded prices.

In (3) one may rearrange all nonbridge blocks, reverse them, and redistribute the f identifications. The remaining joins are single edges, except one two-edge join with its own bivalent if \(e=1\). Use at least three blocks and at least one paid join for all comparisons here. Each port then has its required outside incidence, the graph is simple and all nontrivial cycles either lie in one constituent or go around the whole ring. This last assertion follows by passing to consecutive ports on a simple cycle. No port can be used twice. It remains true when an internal degree above two at a port is lowered to two in a new body. All new ambient port degrees remain at least three. An internal defect removed at the N minimum need not be replaced.

One has \(f\le d_i\) for **every** block once a bank of size at least four is available. Otherwise omit i, redistribute \(f-a_i\) identifications among the others, and preserve e. The new number of paid joins increases by \(d_i\), including room for the singleton if required. The new order drops by \(w_i-a_i>0\), since a 2-connected block has a shorter terminal route than a spanning path. The resulting ring prices are obtained by fixing i at its minimum in (3). This contradicts minimality by a real smaller graph in the original class. In particular \(f\le D\). This is the internal reallocation of [the serial proof](radial_uniform_serial.md#1-whose-minimality-is-used), also valid through the remaining exceptional block.

For \(m\ge D\), [the ordinary unit pairs](../../astra63/spare_unit.md) on D bank blocks supply an interval of width D. The other bank menus add their full spans by overlapping translates, so
\[
                          [x+C,y-C]\subseteq \sum_{\mathcal B}T_i .
\]
The [finite additive margin](../../astra63/full_third.md) gives \(b_i\ge2a_i+2\) on each bank term, so \(W\ge m\) at large m. Consecutive translates of this bank interval by the members of a cluster have no integer gap. Thus the old bank and I jointly supply \([x+C+\ell,y-C+u]\).

Put \(j=\lceil(\ell+C)/a_0\rceil\). If \(j v\ge\sum_I w_i\), (1) follows already from \(u\le\sum_I b_i\le\sum_I w_i\). Otherwise replace the whole sublist I by j fresh donors. Keep e,f and all remaining blocks, possible since \(m>D+3\). If \(u\ge j b_0+C\), the new price on the bank and I lies between \(x+j a_0\) and \(y+j b_0\), inside the old joint interval. This covers **every** new assignment, even the outermost fringe of the retained bank. Fix the remaining through prices unchanged. By (3) each new crossing cycle has its length on an old simple cycle. There is no internal dyadic. The strict order decrease contradicts minimality. Hence in this case \(u<j b_0+C\), proving (1) since \(b_0\le v\).

## 3. Every large receiver has its own order bill

For any off-bank block consider the cluster of \(T_i\) beginning at \(a_i\). By (1) its high end U satisfies
\[
                 U\le v(a_i+C+1)+C\le K(d_i+1)
\]
at fixed \(K=2(v+1)(C+2)\). If this is not the whole menu, its next price is at least \(U+W+2\), giving a true internal price gap of size at least \(W+2\), with preceding actual price at most \(K(d_i+1)-1\).

Now consider an individual block of strict order. Its number of bivalents is at most three, including its contacts. By (1) of [the frame estimate](ratio_frames.md#1-statement) at \(F=4K\), and the [order bound at bounded maximum](radial_uniform_logical.md#1-a-hereditary-class-with-no-minimum-order-parameter) or the elementary argument just below, there is a fixed \(V_*\) such that \(w_i>V_*\) implies \(b_i>K(d_i+1)\). Enlarge the same cap to include all bank blocks. Here is a direct check of the order assertion. At bounded \(p_i\) every cycle has length at most \(2p_i\) by linking the two ports disjointly to it. The component count off any set S is at most \(2|S|+3\) by the [earliest-site calculation](shared_pairing.md#5-any-cut-including-weak-sides-well-below-the-minimum) and strict 2-degeneracy. Indeed every earliest vertex in a remaining component is low or has a neighbor earlier in S. A treedepth bound by circumference and level counting as in [the order calculation](../transfer.md#1-a-logical-order-bound-before-expanding-any-slot) give an order bound in terms of \(p_i\). This applies also to the block carrying the defect.

For \(w_i>V_*\) there are two alternatives.

* If \(d_i+1\le m/(8K)\), the gap just found has lower price at most \(m/8\) and size at least m. By [the central-site obstruction](gap_direction.md) there is a nonzero binary star test **in this block** annihilating all cycles there of length at most \(m+1\). The [rank-one upper bound](ratio_frames.md#2-a-short-generator-protects-a-point-even-after-restricting-the-graph) in the block gives \(w_i\gtrsim m^q/\log^p(2m)\).
* Otherwise \(d_i\gtrsim_K m\). Apply [the private block substitution](ratio_frames.md#5-actual-substitutions-at-an-order-minimum) in H to get \(w_i\gtrsim_{D,v} m^q/\log^{2p}(2m)\). A large interval ratio on this block would allow a strictly smaller graph by a donor chain of its own. No price on the other blocks is needed for this case.

If \(w_i\ge N\) at the ordinary minimum, do not apply the strict-order detour test to the whole block. Its order is at least \(|H|/2\). In H the parity functional of any one class edge is nonzero, since H is 2-connected, and every simple witnessing cycle has length at least k. As \(m\le t\le k+D\), the same rank-one bound now applied to H gives \(w_i\gtrsim m^q/\log^p(2m)\). This is the only case in which the local charge uses the whole ambient order, and here the actual block already occupies at least half of it. The asserted (2) follows.

Thus the escape by mixing one very large receiver with a number of intermediate ones is restricted. Nothing requires the large blocks to be the same size. Their costs in (2) add within this ring, since consecutive blocks share at most their joining sites and the total identification charge is bounded.

## 4. How many large blocks, and what is forced near the first gap

If all blocks have order at most \(V_*\), reserve \(V_*\) ordinary unit changes on the bank, rounding the cap up to an integer. Include every other constituent by overlapping translates, since their diameters are bounded by that same integer. The two endpoint losses are at most \(V_*^2\) each. Each ordinary adjusted price pays at least two in maximum minus twice minimum, and the one possible exceptional term costs at most \(2V_*\). The offset \(e-f\) costs at most one in this test. For large m the ring interval reaches at least twice its lower endpoint, impossible. This proves existence of a large block.

For the count, fix an absolute cap \(D_0\) large enough that every strict ordinary block of price \(p_i>D_0\) has \(p_i\ge16v(d_i+1)\). This is the [fixed-ratio result](radial_uniform_detour.md). With a bank already fixed, increase \(V_*\) to include all ordinary blocks through \(D_0\). There are boundedly many ordinary blocks of price in any doubling band above \(D_0\), by [the joint donor charge](serial_neighborhood.md#1-the-two-charges). To make explicit the use of this step even **before** finding a bank, replace a sublist of r such terms in a single band with the indicated central donors. Select the same number of identifications and preserve e. Each replacement inserts at least two terms, so there is room for every old identification. The old sublist supplies its joint interval with losses at most \(C' \max p_i\) at each end by linear cardinality, unit changes and [uneven interpolation](../../astra63/uneven_sumsets.md#an-uneven-sumset-test). The new sublist stays at least \(\sum p_i/(4v)\) inside both old extremes, and its order is strictly smaller. Thus \(r<8vC'\) by minimality. There is at most one other exceptional term. Consequently the total above this cap is \(O(1+\log |H|)\), independent of whether these terms are adjacent in the original ring. Taking \(D=D_0\) initially and using \(t\ge k-1\) gives the last assertion of §1.

For distinct orders with \(k/\log(2+|H|)\to\infty\) in this comparison, all but \(O(1+\log |H|)\) of the constituents therefore lie in a **fixed** bounded list, and every remaining one above \(V_*\) costs at least \(c k^q/\log^{2p}(2k)\) sites. They can be rearranged so that all bounded ordinary terms are consecutive with all joins in that run ordinary except possibly D of them. When rearranging in this conclusion use the same-order proof of (3), with the same offset. It yields another minimizer, not a simultaneous claim about every layout.

The stronger price test (1) applies to every sublist of the remaining blocks. In particular all its cluster gaps are measured against the same untouched bank of width W. If the minimum of that sublist is \(o(m)\), then every member below \(W+1\) lies in its first cluster, hence is \(o(m)\). This is more than just the existence of some high missing interval. For a single low-minimum block of large order this explains why the rank test can be brought down to the bottom of its actual terminal spectrum.

## 5. Scope

The bank can also be a genuinely localized collection. For example, the bounded ordinary sequence obtained in a [linear thin ball](radial_uniform_catalogue.md#6-a-full-bounded-word-in-each-linear-thin-ball) has consecutive paid bridge edges around its internal constituents. All those edges belong to the same ambient series class. After taking the maximal class, every internal block of the sequence bordered by two such bridges is one whole block of the decomposition in §1. An edge strictly internal to it cannot be in the same class since it has its own cycle there missing the bridges. Thus \(m\gtrsim R\) at the thin radius R and (2) is an order gap for every single block in the entire associated ring, far away as well as in the ball. At the ordinary cutvertex use this conclusion within a lobe when applying the thin-ball argument there.

The price alternatives still allow one arbitrarily large exceptional block, and (1) does not fill a price hole. This does not give a uniform class length, unrestricted expansion lower bound, or absolute vertex ceiling.

## 6. Further localization and controls

At a gap with lower price negligible against m, [each escaping component](low_exits.md) pays its own superquadratic bill per distinct contact. The controls in [check_ratio_frames.py](check_ratio_frames.py) compare order and price reallocation, actual interval inclusions and gaps, true star-parity directions and the retention of the central block across a minimum cut. [Receipt](check_ratio_frames.txt). These finite controls on component arguments and arithmetic include fixtures with dyadics and do not test the large-order input theorems.
