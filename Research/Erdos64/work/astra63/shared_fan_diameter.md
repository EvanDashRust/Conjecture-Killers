# Shared open components and the diameter at bounded logical degree

31 December 2026 UTC. This removes the subexponential multiplier of the width in [the earlier diameter bound](fan_degree_diameter.md). There is no assumption about which open components the selected crossings traverse. The proof uses actual density on long boxes with few lost stars and signed tree comparisons on boxes with many tips.

## 1. Statement

In a rigid opening \(G=R-e\) of an ordinary derivation strictly below the one-defect minimum N, let M be the maximum marker-free logical circumference in the derivation, increased to at least three. Let w be the longest consecutive physical width at the starting terminals, increased to at least one. If the maximum degree of the simple logical skeleton R is bounded by a fixed \(\Delta\), then for each fixed \(\eta>0\)
\[
       \operatorname{diam}(G)=O_{\eta,\Delta}
                       \big(w+M^{1/2+\eta}\big).                 \tag{1}
\]
This concerns logical distance. There is no assumption of bounded degree inside the slots. A separate version in §6 states exactly which incidence costs can replace bounded logical degree.

Suppose not. With D comparable with the logical diameter choose a site v at distance at least D from both ends of e in G. This is possible after reducing D by a fixed factor: a most distant site from one marker end already has distance at least half the diameter to that end, and the two ends have distance \(o(\operatorname{diam}(G))\) by [near-quadratic distance](distance_nearly_quadratic.md#1-theorem). Take C to be e and a shortest path between its ends in G. Choose a three-fan from C to v minimizing total logical length, and let X be a longest arm, of length t. We have
\[
     |C|=o(D),\qquad t\ge D-o(D),\qquad w=o(t),\qquad
     L\le t^{2-\epsilon},\qquad \log(2+B)=t^{o(1)}             \tag{2}
\]
for some fixed \(0<\epsilon<1/4\), with L the maximum simple logical path length and B an upper bound on all slot maxima. Here use [the logical path bound](width_rank_budget.md#5-even-an-unqualified-root-now-has-a-linear-logical-bound-in-mw) and [circuit pricing](nearly_linear_prices.md). If necessary decrease \(\eta\) before taking the sequence.

By [one-source rank](three_rail_diameter.md#1-the-fan-and-the-rank-that-would-suffice) there are \(\Omega(t)\) paths from different open X sites to the other two open arms or C, otherwise off all three arms and C, disjoint except possibly at their final sites. The sum of degrees of C is \(o(t)\). Thin to a common other arm Y and distinct final tips at constant cost by bounded degree. We have \(\Omega(t)\) vertex-disjoint crossings from X to Y. Write Z for the remaining arm. All arms are read from C toward v.


## 2. Two short-position cuts

For every fixed K only \(o(t)\) of these crossings have logical length at most K. Indeed if there are linearly many, first thin the X gaps above \(2K\), which forces the orders to agree by minimum fan length. A linear number with a nonbare slot gives independent unit changes by simple two-crossing detours on X with Z held. Otherwise take a linear family of bare crossings. Apply [the single-pair short argument](fan_degree_diameter.md#2-clearing-even-one-list-of-short-crossings). That section only uses (2), full stars and the \(o(t)\) neighbor loss on deleting C. Its stronger numerical condition on w in §1 is used elsewhere in that note, not for the bounded-length case. In particular one takes a reserve on the core after deleting C and applies the constant-price triple argument.

Take \(T=\lceil t^{1-\epsilon/8}\rceil\). The crossings longer than T number \(O(t^{1-\epsilon/2})\) by [the two-order traversal](almost_linear_rungs.md#1-statement): at growing count r they give \(L\ge T r^{1-o(1)}\). We can thus require every selected crossing to have length tending uniformly to infinity and at most T, still keeping \(\Omega(t)\) of them. They need not be bare.

Put \(A=V(C)\cup V(X)\cup V(Y)\cup V(Z)\). Partition the open X rail into successive blocks of T sites with a possibly shorter last one. For each two nonadjacent blocks take a vertex cut hitting all passages between them internally off A. To do so use the vertices outside A together with the two sets of tips and only their incidences to the outside, also allowing direct chords across the two blocks. In the vertex-disjoint packing dual to the cut one can trim to the last tip of the first set before the first tip of the second set. Every such passage has logical length at least T by geodesicity of X off the held arms and C. Thus the cut, allowing terminals too, has size \(O(t^{1-\epsilon/2})\) by the same two-order bound applied to the two blocks. Apply the same construction on Y.

The combined cut S costs \(O((1+t/T)^2t^{1-\epsilon/2})=O(t^{1-\epsilon/4})\). Discard crossings hitting S. Each remaining crossing has its open part in a single component of \(G-(A\cup S)\). Each such component sees the uncut contacts on either of X,Y in at most two adjacent blocks. Indeed a pair in nonadjacent blocks could be joined properly in the component, contradicting its cut. We need no cut between different arms.

## 3. Losses and assignments in the cut components

Use only components \(U_i\) now carrying at least one selected crossing. Let \(k_i\) count the crossings carried. Retain the component with **all** its incidences to uncut open X and Y sites, with complete true slots. Include the contacts themselves, but no edges between contacts. Omit every other exterior incidence, including all to Z. Let \(z_i\) count open logical sites now missing a star and \(h_i\) count the distinct retained contacts. Under bounded degree,
\[
              \sum_i k_i=\Omega(t),\qquad
              \sum_i(z_i+h_i)=O(t).                             \tag{3}
\]
The deleted incidence slots need have no small price. Each omission costs at most one internal anchor, not all sites inside the omitted slot. In particular there is no order bound assumed inside a component. Keep a family with \(\sum k_i=\Omega(t)\) and \(z_i+h_i\le C k_i\), using a sufficiently large fixed C. Say the physical proper maximum after these omissions is \(p_i\). It is at least the diverging lower length on the carried crossings. On each axis the contacts span at most \(\min(2T,p_i)\) logical steps, the second bound by a proper passage between extreme contacts. Therefore \(k_i\le 2T\) and \(k_i\le p_i+1\).

Each retained component supplies an **independent-box reserve** in the following sense. A slot of diverging maximum occurs on a proper passage between two of its retained contacts. To see this take its logical through core on the retained contacts, the union of proper passages with the contacts included. Every omitted open part attaches to one joint by the [core argument](distant_loss_window.md#3-the-low-contact-core-and-one-joint-comparisons). Each such part contains a damaged open site, or the original skeleton would have a separation at one vertex. Mark the possible lost joints, the old damaged sites in the core and all contacts. This costs \(O(k_i)\) marks. All other stars are full. The core has order \(\omega(k_i)\) uniformly, because it contains the whole open parts of its \(k_i\) disjoint crossings, each of uniformly diverging length. [Marked slot loss](marked_slot_loss.md) now forces the asserted slot. The proper traversal through it supplies the reserve by [fixed runs](cheap_consecutive_prices.md). This argument does not require the through core to contain every old slot in the component.


## 4. Ordered placement

Put \(s_i=\min(T,p_i)\). Use one of the carried crossings as reference, of logical length at most \(s_i\). On each axis center an interval of radius \(4s_i\) at its reference tip. These intervals cover the respective hulls of **all** the retained contacts because their spans are at most \(2s_i\). In decreasing \(s_i\) order accept a component when both intervals are disjoint from their respective previously accepted intervals.

The sum of \(s_i\) on the accepted components is \(\Omega(t)\). Indeed if i prevents acceptance of j, on at least one axis its reference tip is within \(8s_i\) of the corresponding reference tip of j. Then **all** the \(k_j\) originally assigned tips on that axis are within \(10s_i\) of i's tip. These tips are distinct over the entire assignment, independently of degree. The count including the winner is \(O(s_i)\) over the two axes. This proves the assertion by (3). Furthermore the selected order on the two axes agrees: an inversion between i and j would permit exchanging the two fan suffixes, with logical cost at most \(s_i+s_j\) in place of gaps larger than this even on X alone.

A box means the open component with its two contact hulls. These boxes have disjoint open supports and disjoint closed intervals in the same order on X and Y. As in [the two-rail installation](all_fan_resources.md#3-placement-using-both-hulls), an actual passage may stay on one rail at a box or switch by a proper crossing. More generally a passage from the first X contact to the last Y contact may use the whole interior and arbitrary intermediate contacts **of that box**, since the unused rail is free. This also applies to an X-to-X test between its extreme X contacts or the other directions. Only one forward traversal per box is made. The third arm Z stays unused until the final lift. Beginning on X or Y and following the resulting route to v, we return via Z, use the C arc containing e and omit e.

By [the independent list bound](width_rank_budget.md#1-bounded-rank-along-a-descent) each axis separately has only \(O(1)\) slots of maximum above w and total \(O(w)\) nonbare maximum on all others. Discard the bounded number of boxes whose hulls contain an exceptional slot, and then discard boxes whose rail uplift (fixed physical length minus logical length on the two hulls together) exceeds \(\delta_t s_i\). By disjointness, taking \(\delta_t\to0\) sufficiently slowly, these discards cost \(O(T)+O(w/\delta_t)=o(t)\) of the summed \(s_i\). We retain
\[
             \sum_i s_i=\Omega(t),\qquad
       \max s_i\le T=o(t),\qquad
              \text{uplift of box }i=o(s_i).                   \tag{4}
\]

For later use, on any sublist still carrying (4) hold two initial boxes for an interval and an axis adjustment, as in [the earlier list calculation](all_fan_resources.md#3-placement-using-both-hulls). The reserve of §3 may enter on either axis and leave on either. A second box can switch to the required axis by its assigned crossing if necessary. The remaining weight is still \(\Omega(t)\). In particular an independent ordered list of menus with some maxima \(m_i\gtrsim s_i\) and \(\Omega(m_i)\) prices per box is impossible on such a sublist. Indeed w tends to infinity by the reserve, and the earlier calculation, clipping to \(\min(w,s_i)\), would give
\[
           O(1)\ \ge\ \sum_i\min(w,s_i)/w
                  \ \ge\ \sum_i s_i/\max(w,T)\to\infty .
\]


## 5. Dense prices or many tips

In (4) consider first a sublist retaining \(\Omega(t)\) summed weight on which \(k_i=o(p_i)\) uniformly. For each box take a proper passage witnessing \(p_i\), retaining one of the three possible types on a fixed fraction of the weight. To count options, append only the two fixed tails from the appropriate corners of that box. For a same-axis turn these are the two outer rail portions on that axis. For a crossing these are the prefix on the entry side and the suffix on the exit side. The direction of a crossing can be prescribed either way, so successive boxes of this type can switch alternately. In all cases the sum \(T_i\) of the two tail prices is \(O(p_i)\) by (4).

Retain the full tested component and its uncut X,Y contact incidences along with the tails, including **all** its contacts, not just those on the witness. By [the bivalent-chain count](geodesic_tree_rank.md#1-a-bivalent-chain-costs-one-component-independently-of-its-length), applied after splitting the tails at contacts, the price count \(a_i\) between the chosen corners satisfies
\[
         p_i\le m_i-T_i\le C'(a_i+z_i+h_i+1),
\]
where \(m_i\) is the maximum. The \(z_i\) extra marked anchors have been charged outside the bivalent chains. By (3), \(z_i+h_i=O(k_i)=o(p_i)\). Hence \(a_i\gtrsim m_i\) since \(T_i=O(p_i)\). These dense menus contradict §4.

Otherwise some fixed \(C_1\) gives \(p_i\le C_1k_i\) on a sublist carrying \(\Omega(t)\) in (4), by diagonalizing the first alternative. In particular \(p_i=O(T)\) since \(k_i\le2T\). Consider the whole comparison on one box between its extreme X sites with just the fixed X lift added, allowing Y contact visits but no Y rail edges. The number of possible low sites is \(O(p_i)\) by (3), (4) and the span bounds. If the maximum \(m_i\) divided by \(p_i\) tends to infinity on a sublist with \(\Omega(t)\) weight, [ordinary counting](linear_terminal_unbounded.md) gives \(\Omega(m_i)\) prices, again excluded by §4. Consequently on a positive-weight sublist \(m_i=O(p_i)\) uniformly.

Make X-only choices, keeping a lifted tree in the component with the X contacts as pendant leaves. There are at least \(k_i\gtrsim p_i\) such leaves. The geodesic comparison applies to the logical distance between any two of them through the tree, and the uplift is \(o(p_i)\). The actual X-hull menu \(A_i\) using just this tree and X therefore has
\[
          \operatorname{diam} A_i=O(p_i),\qquad
                      |3(A_i-A_i)|=\Omega(p_i)
\]
by [the signed tree count](geodesic_tree_rank.md#2-signed-rank-on-a-geodesic). Hold the two initial boxes as in §4. On the others take one common difference gcd retaining a fixed fraction of the weight, possible since the two displayed bounds give a uniform upper bound on this gcd. After translating down and dividing, [signed reserve growth](signed_reserve_growth.md) gives a progression of bounded step and width \(\Omega(t)\) in the original sum: the summed signed scores are \(\Omega(t)\), and the individual heights and scores are \(O(T)\) with \(T\log(2T)=o(t)\). The initial interval fills that step. This contradicts w and proves (1).


## 6. Incidence assumptions instead of a degree bound

Here is one sufficient sequential version. Consider (2) and the indicated choice of C and fan. Assume

1. \(C\) has \(o(t)\) neighbors outside it, and every \(o(t)\)-site subset of the fan has \(o(t)\) outside neighbors.
2. A has \(O(t)\) outside neighbors, and for every set S of \(O(t^{1-\epsilon/4})\) sites the number of its neighbors outside S is \(O(t)\).

In the first step discard paths going directly to C and those ending on C from outside. Their penultimate sites might be internal X sites but are distinct, so they are charged by the first neighbor bound. Similarly an \(o(t)\)-site set of final sites of a family to the two other arms cannot serve \(\Omega(t)\) paths, so one obtains a matching of linear size. The single-pair short argument uses just the C neighbor bound. The damaged-anchor count in (3) costs at most the indicated neighbor bounds for A and S. To count the retained contact incidences, the graph induced on A and its neighbors has \(O(t)\) sites. After omission of e it is 2-degenerate: a minimum-degree-three subgraph would expand to a smaller forbidden graph. Thus \(O(t)\) incidences suffice as well. Subsequent steps need no degree comparison.

More directly, once a linear unbounded-length matching is supplied, the only neighborhood estimate needed is (3) itself for the components actually carrying that matching after the cuts. This proof makes no claim that (3) holds at arbitrary logical degree.


[Finite controls](check_shared_fan_diameter.py) and [receipt](check_shared_fan_diameter.txt) test 2,000 synthetic placements with 161,974 assignments, including charges for whole groups and order checks on the winners. The [tree and tail controls](check_geodesic_tree_rank.py) concern the other local steps. These do not test the asymptotic graph theorem.
