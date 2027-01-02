# The entire physical diameter at both minima is subpower

2 January 2027 UTC. The short-detour conclusion applies initially only to pairs which were originally close. To reach arbitrary sites we bound the height of the ordinary decomposition itself. A long row of parallel steps has a polynomial-price opposite member. Use just one such member with a real interval, choosing the other end of the closing cycle **after** the location of the interval is known.

## 1. A strip of two unit paths

Let n bound the order of a physical 2-connected simple dyadic-free host of order through \(2N\) on the hypotheses of [the detour theorem](ap_turn.md#1-statement-and-guard) and [the exact interval theorem](radial_ap_interval.md#1-physical-statement-and-quantifiers). Take the host order as n, or suppose it is at least a fixed power of n so the exponent conventions agree. Use two disjoint unit paths \(a_0,\ldots,a_{l-1}\) and \(b_0,\ldots,b_{l-1}\). At every i use one column between \(a_i,b_i\), either a unit edge or a nonempty connected open part with full original stars there, **one incidence at each** of its two indicated ends and strict closed order below N. Different interiors are disjoint off the paths and miss both paths. The column uses only its actual interior and contact incidences. For the conclusion it suffices to have the interval theorem on these particular parts. The same result allows any full column for which one knows a power of at least four or both a price two and a price one above a power of at least four.

Then
\[
                                  l=n^{o(1)}.                    \tag{1}
\]
Indeed each nonunit column has minimum price through \(s=n^{o(1)}\), by the short cycle generator at one of its true boundary sites. The parity of its incidences there is nonzero on the cycle formed with another column, so also on one short generator, which gives a genuine crossing. In the two-lead case a common neighbor at both end incidences would make the rest of the column attach just there, contradicting strict comparison after possible leaf pruning, or leave the neighbor bivalent. Identifying the ends therefore gives a simple graph with one bivalent, strictly below N. A forced dyadic must use the merger and gives a proper power price of at least four.

Suppose \(l\ge n^a\) along a subsequence.

If all column maxima were below \(l/128\), take a power of two S between \(l/64\) and \(l/32\). All columns are eligible in [the mixed aligned count](../../astra63/mixed_aligned.md#counting-lemma) since each pair of choices at different indices closes on the two paths to a simple physical cycle of the tested price. With no omitted columns the result \(l\le13S+10\) is impossible. Thus at some i the maximum is at least \(l/128\). By the exact interval theorem at \(D=\lfloor l/128\rfloor\), the menu through D here contains \([u,v]\) of width at least a fixed positive power of n. There is only one true last label at this column. Choose a dyadic Q in \([l/4,l/2]\) and set
\[
                              j_0=\lceil(Q-v)/2\rceil .
\]
Take the column j at distance \(j_0\) from i toward the longer end of the strip. This is possible since \(1\le j_0\le l/4+1\). Give j its own minimum price d, through s after increasing s to include one. Now
\[
                          v-s-2\le Q-2j_0-d\le v .
\]
For large n this is in the integer interval at i. The selected crossings and two actual unit-path segments give a simple Q-cycle. This proves (1).

## 2. An actual ordinary body with exterior

Let H be 2-connected and dyadic-free with at most one site below degree three, of order \(n\le2N\) as in §1. Use the [advance calculation](shared_advances.md#1-physical-setting) and all its numerical, physical wave, short generation and two-path clock assumptions. With (1) of [the detour result](ap_turn.md#1-statement-and-guard) its deletion hypothesis holds. Consider **any** strict-order ordinary body with a genuine exterior in H, both body ports bivalent, all other stars full and retained. Use the ordinary [decomposition into bodies and slots](../../astra63/general_pole_geometry.md#physical-bodies-and-decomposition). Then the height of this derivation is \(n^{o(1)}\), uniformly over placements and choices.

In fact on every descending chain there are only \(n^{o(1)}\) nonplain steps, by [the advance result](shared_advances.md#4-three-nearby-phases-at-a-power-spacing). A plain step takes one child on one alternative of a parallel decision, with a genuine lead edge at each end. Any consecutive run of l such steps has the two disjoint paths of §1 along those leads and at each level the true opposing alternative. If nonbare, that alternative is a connected open two-contact component with one lead at each end, all open stars intact. The entire test including its two endpoints is within the original strict-order body. These are the actual parallel branches at distinct sets of poles, disjoint off their corresponding attachments. Thus (1) bounds **every** such run. The number of runs is at most one plus the number of nonplain steps. Taking a worst run and chain shows the height bound without any summation over orders of the branches.

This implies that every two sites of this body have H-distance \(n^{o(1)}\). At every rigid occurrence all skeleton sites have pairwise distance subpower in H by [the weighted diameter calculation](shared_advances.md#1-physical-setting) with a true exterior at the marker. The two sites at a parallel node are also close by short generation applied to that node. Within a slot every child port is at subpower distance from a slot end by taking all the serial terms at their minima. Their sum including the leads is the actual slot minimum. All these bounds are uniform in the original n, since any violation could choose a worst occurrence on a subsequence. For any original site follow its containing child until it is an anchor, a port or a site on a join. Joining back up to a root terminal takes at most the height plus one such charges up to a fixed factor. This last calculation bounds ambient distances by walks. No concatenation of potentially intersecting exterior bypasses has been charged as a simple cycle.

## 3. The two physical minima

First take a simple 2-connected dyadic-free G of order \(n\le2N\) with minimum degree at least three on these same inputs. We claim
\[
                           \boxed{\ \operatorname{diam}G
                                               = n^{o(1)}.\ }     \tag{2}
\]
For clarity, the following extra argument is needed because the whole graph need not be a strict-order body.

Use [the unrooted decomposition](shared_ordinary_cycle.md#2-a-tree-of-two-terminal-pieces), with the weighted tree center and dipole rule of [its order test](shared_ordinary_cycle.md#4-a-small-side-orientation-before-comparing-orders). At every 3-connected node all anchor distances in G are subpower. Apply [its weighted clock verification](shared_ordinary_cycle.md#3-no-large-circumference-at-a-3-connected-node) only through the diameter conclusion of the clock. Short finite distances after two vertex losses follow from [the detour result](ap_turn.md), replacing the subpower degree assumption there. There is no use here of the later assertion that a cycle of large order and small diameter would contradict a degree bound. At triangles and dipoles the subpower minimum on each occurrence, by short generation, suffices.

Through six edges from the center all nodes therefore have anchor sites close to a common anchor in the center. Indeed successive nodes share their two real poles and a bounded number of subpower distances add. Beyond a seventh tree edge the entire closed side entered there has order **strictly below** N. To recall this guard, the first open order is at most \(n/2\) and adjoining its two poles costs two. Each move at a node with at least three sites decreases closed order, and no two dipoles are consecutive. Thus the next six moves drop at least three.

In each such side each open component has full interior degrees and attaches to both boundary poles. Keep it with its two poles and only its own incident edges. Its exterior bypass from the other tree side is genuine, so the shortest through price on the component is subpower by the parity test. There are at most that many terms in its true block chain. No other attached piece can occur at one joint by the strict one-defect comparison, with leaf pruning if needed. On each nonbridge block both chain poles are bivalent and every nonpole star is full. Its actual exterior uses the remaining chain portions and the true exterior bypass. Thus §2 applies inside H equal to G. Every site of the component is at subpower G-distance from a boundary pole, since the chain of minima visits all the block ends and every site in a nonbridge block is close to its ends. All bounds are uniform even if there are many such sides. This proves (2).

Take the **least one-defect graph** H of order N. It is 2-connected. If there is no bivalent use (2). Otherwise let q be its bivalent. Its two neighbors have H-distance at most two and are connected in \(H-q\). By [the small deletion result](ap_turn.md) their distance in the deletion is subpower. Moreover \(H-q\) is a chain between them with all stars full off them, by the strict test and [the terminal decomposition](../../astra63/terminal_comparison.md#exact-reduction). There are at most \(N^{o(1)}\) chain blocks and bridges. Each nonbridge block is covered by §2, with real exterior via the complementary chain portions and q. This proves the same diameter conclusion for H.

At the **least ordinary order** n the guard is \(N\le n\le2N-1\) if finite. The 2-connected case was already proved. At a cutvertex there are [exactly two actual lobes](shared_ordinary_cycle.md#6-ordinary-minima-with-and-without-a-cutvertex), each of order N and a least one-defect graph. They meet in the cutvertex. The sum of their diameters bounds the ordinary diameter, giving (2) also in this case.

## 4. Consequences

Under the stated inputs, for the respective minimum X of order n,
\[
      |S|=n^{o(1)}
         \quad\Longrightarrow\quad
              \max_{W\ {\rm component\ of}\ X-S}
                            \operatorname{diam}_{W} W=n^{o(1)}.  \tag{3}
\]
Apply [the finite-distance result](ap_turn.md) to a worst surviving pair, now originally close by (2). At a cutvertex apply it in each lobe separately and join only when the cut site survives. Additional subpower edge deletions preserve (3). In any one component split a breadth-first tree at the deleted edges, then use a simple path of remaining tree pieces where a connection still exists. This multiplies the bound by at most one plus the number of deleted edges, up to additive connector costs. Consequently any feasible **fixed-rank** unpaired linkage in the surviving graph can be made at subpower total price by [the short-path branching argument](puncture_local.md#3-fixed-rank-demands-with-no-pairing-specified). No bound at polynomial rank follows by that argument.

A sequence with a region of polynomial intrinsic diameter after these deletions is excluded. Neither (2) nor (3) estimates the size of such a region. This is a change of the domain of the metric test, without a conclusion that the opposing expansion bound or an absolute ceiling holds.

[Controls](ap_diameter_check.py) and [receipt](ap_diameter_check.txt) check the arithmetic of the opposing position, the strict depth threshold and tree-piece distances. These do not evaluate the upstream thresholds.
