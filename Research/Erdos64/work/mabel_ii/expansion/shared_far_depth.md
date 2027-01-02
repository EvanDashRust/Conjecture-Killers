# A long excursion at low terminal width forces a long physical ladder

2 January 2027 UTC. We apply this to [the common-label groups](shared_far_fold.md). A single such group with terminal width below \(h^{0.76}\), terminal maximum at most \(h^{1.05}\) and an interior site at distance \(\Omega(h^{0.8})\) from its two poles requires an actual **simple path of length at least \(h^{1.6-o(1)}\)**. We will also locate \(h^{0.8-o(1)}\) different opposing passages on it. This uses no bound on disjoint paths in terms of the volume of the ambient graph.

## 1. Data and a common rank bound

Take the surviving groups and all physical hypotheses of [the compact-attachment conclusion](shared_far_fold.md#3-the-high-contact-case-at-compact-attachment-sites). Use \(D=h^{0.8}\) and \(w=\lceil h^{0.76}\rceil\). Here we choose the s of the [short-pair argument](shared_far_fold.md#2-the-cheap-prices-retain-their-own-physical-labels) at \(h^{o(1)}\), still with \(\tau_s(K)=o(h)\). Indeed every fixed positive power gives this last estimate and the other costs needed there for all sufficiently small fixed powers, so take a sufficiently slow diagonal sequence. On every connected folded graph B we then have the following.

* B is dyadic-free of strict order below N. Its poles x and y have degree one or two, its internal sites are full, the poles have distance at most \(2s\), and some site is at B distance at least \(D-o(D)\) from the set of poles.
* Every simple x,y path in B has length at most p, the circumference bound of the ambient K. Upon fixing the y incidence such a path restores to its own actual Q label. Every actual label menu has width less than w. There are at most two labels at y.

Use the [physical decomposition](../../astra63/general_pole_geometry.md#physical-bodies-and-decomposition), [ordinary width budget](../../astra63/width_rank_budget.md#1-bounded-rank-along-a-descent), [short unit argument](radial_affordable_rigid.md#2-two-cheap-prices-on-every-genuine-ordinary-piece) and [geodesic marking](radial_geodesic_marks.md#2-a-geodesic-collects-marks), including their fixed finite and local inputs.

The entire B is its x,y chain of nonbridge blocks and single edges. An off-chain piece with its sole joint would violate the strict comparison after possible pruning of a leaf. No two bridges are consecutive by fullness, and at a nonbridge block the two transit sites are bivalent there by the same comparison. Thus each such block is an ordinary raw body. Use the [short-rank hierarchy](restart_power.md#3-a-hierarchy-of-rank-bounds-with-a-direct-start) on **each raw itself**, with just two low sites. Enlarge a common bound \(s_0=h^{o(1)}\) to at least \(2s+3\) so all their short ranks are full through \(s_0\). This includes the descendants in their physical derivations. For orders smaller than the scale use all cycles. For larger orders the bounds are uniform by the same fixed-power estimates with orders at most \(n=h^{O(1)}\).

Each top block has port distance at most \(2s\) since its minimum contributes to that of B. Each nonbare slot, parallel branch and descendant body has minimum at most \(s_0\). In the parent raw it has a true bypass outside its open sites and edges. Count parity at one port of its own incident edges, using a cycle formed by the bypass and a traversal. A short generator with odd count traverses the piece properly. In particular this use for one slot can be made before testing any of its own child bodies. The same short unit argument in the parent raw at either parallel alternative that is not a direct edge gives a unit pair at price at most \(R=h^{o(1)}\), counting both leads and all internal costs. Increase R so \(R\to\infty\). This assertion is used only on real parallel branches having full open stars and an opposing alternative.

## 2. Short distances in every rigid opening

In every completed rigid 3-connected skeleton T mark the nonbare slots other than its incoming marker e. Give each actual slot its minimum passage price, and e the minimum terminal price of the corresponding raw. All these weights are at most \(s_0\). Any walk in T between skeleton sites lifts to a walk of this cost in the raw, even if a marker use overlaps some real edges on the lift. We only use that direction of the distance comparison.

Short rank in T is full through \(s_0+1\) logical edges. For cycles avoiding e, lift them and project the short-generator expressions in the raw, using parity at one end of each slot. A simple cycle inside one slot has zero projection. Any projected passage between two different skeleton sites uses its whole slot, giving the usual logical cycle with length at most the original length. One short marker cycle from a shortest terminal passage and e supplies the remaining dimension.

A simple terminal path of T avoiding e has at most \(w+1\) marked edges. On a chosen physical lift, keep the slot entering y fixed if y belongs to this raw. A proper descendant of the top block at y cannot contain y, since a parallel passage begins with a unit lead and a rigid passage uses a genuine lead on any nonbare slot incident to its bivalent outer pole. All other marked edges permit a unit change independently, by ordinary unit variation in one raw of each such slot. Extend to B through fixed ancestor passages and any remaining top blocks. The label at y stays fixed on this extension. This proves the bound by the width hypothesis.

Consequently every simple path of T has \(O(w)\) marks, by [the ten-cycle cover and two approaches](../../astra63/width_rank_budget.md#2-a-uniform-logical-path-consequence-without-enclosing-the-root). For cycles through e just remove it. For a cycle off e the two disjoint approaches from its ends to distinct cycle sites can be taken off e and each arc can be retained separately. The weight used for this covering count is the indicator of a mark.

It follows that the weighted T diameter is
\[
                    O\big((1+w)s_0^2\ln(2n)\big)
                             =w h^{o(1)} .                      \tag{1}
\]
Indeed apply the [geodesic marking argument](radial_geodesic_marks.md#2-a-geodesic-collects-marks) along a contrary geodesic, taking the requested number of marks larger than the just proved \(O(w)\) cap. Its extraction itself has no subpower restriction on the number requested. It uses windows at price \(O(s_0^2\ln(2n))\), separated on the geodesic, with one local growth per window. The short cycle tests use the projected rank just proved.
 A wave not yet hitting a mark or e is literally bare, with all unmarked stars at sites missing no T incidence. Its order is strict, so the same embedded loss estimate applies. Each short cycle adds at most \((s_0+1)s_0\) in the chosen weights. Thus the window supports and the marked path argument are unchanged. No bound on the cost of completing this marked path to a terminal passage is needed because we have the cap on **all** simple paths.

## 3. Travel to a deep site

Take a site v of B at distance at least \(D-o(D)\) from its poles. If necessary the top block containing it can be entered at a cost at most \(2s\), and both its poles are within that cost of the original poles by a minimum terminal route in B. A bridge or a top joint cannot contain v at that distance. Follow a descent of raw bodies to v, stopping when it is a skeleton site. At an identification one can use any child containing v if it has not already been reached. All other transition sites are lead ends or child poles.

At a nonplain step write t for the maximum price of the entire movement outside the chosen child, conditional on traversing it. Both child poles can be reached from the parent pair at added distance at most t by the two flanks along a genuine transit. They can also be reached at added distance \(w h^{o(1)}\), by (1) to a slot end and the slot minimum to reach any pole inside its series. At a parallel node the branch minimum suffices. A plain step costs one edge on each side. The last skeleton costs at most \(w h^{o(1)}\) by (1) or the two parallel poles themselves.

Except possibly for the first step at the top block, the rest of the descent starts in a raw with width at most w. In fact any such child menu can be translated by fixed exterior choices to B with a fixed y incidence. Use [the clipped movement count](../../astra63/width_rank_budget.md#1-bounded-rank-along-a-descent) there to obtain
\[
                  \sum_{\rm nonplain}\min(t,w)=O(w).
\]
If that raw has smaller width \(w'\), use \(\min(t,w)\le(w/w')\min(t,w')\), with \(w'\ge1\) by the unit theorem.
 Thus nonplain steps with \(t\le w\) contribute \(O(w)\) in distance and those with \(t>w\) are bounded in number, each contributing \(w h^{o(1)}\). The same distance bound suffices at the possible first step without charging it. All these costs together are \(o(D)\). Consequently there must be \(\Omega(D)\) plain steps.

Drop the first step and cut at all nonplain steps with \(t>w\), omitting those steps. There are only a bounded number of segments. In one segment the number m of plain steps is \(\Omega(D)\), and the sum of all other maximum advances on it is \(O(w)\). All sites in this segment are inside a genuine body of the **original** K without either folded pole. In particular interior poles and sibling arms encountered here do not rely on identifying Q labels. Every arm has the same upper price p by nested extension to B.

## 4. Expensive opposing branches despite odd interruptions

Use [the interrupted image argument](../../astra63/plain_parity_images.md#2-nearly-full-images). We record a quantitative version that only needs to test **one** even power and **one** cheap odd price on a nonunit branch. The upper bound on the full opposing maximum in the earlier test is replaced by the cheap odd prices of §1.

At each plain station i use its entire opposing branch. These are between actual poles on two disjoint rails obtained by following one fixed sequence of through choices toward the innermost raw. At a nonplain movement select any even advance if possible, and otherwise the larger of two odd options differing by two, available by [the nonplain step](../../astra63/general_pole_geometry.md#nonplain-steps-and-the-possible-third-edge). Write B' for the sum of these nonplain advances, \(O(w)\). Write \(x_i\) for the cumulative advance up to but excluding station i, with plain advance two. Thus
\[
          0\le x_i\le 2m+B',\qquad x_{i+1}-x_i\ge2 .
\]
The sum of the two opposing prices at i and j plus \(x_j-x_i\) is a real simple cycle price whenever \(i<j\). Indeed use the entire corresponding branch at j, lift out through each selected ancestor movement and close by the opposite branch at i.
 If the interval contains a forced odd movement this price can additionally be reduced by two on an alternative such cycle. This includes every odd displacement.

Let \(H\) be the largest power of two at most \(D/R^2\). Mark as expensive every nonunit station with no even power price below H. Write f for their number. Every nonunit opposing branch does have an even power at least four, by the [fresh bivalent comparison](../../astra63/general_pole_geometry.md#a-maximizing-descent) with the two outer poles omitted. We claim
\[
                        f\gtrsim m/R .                          \tag{2}
\]
Suppose \(f=o(m/R)\). Split at forced odd movements. Inside any one block the \(x_i\) occupy one parity, and among the possible positions of that parity the skipped count is at most \(B'\). At a unit station U take price one. At any other nonexpensive station E choose a power \(P_i<H\), even and at least four. These choices alone pass the pair test of [mixed alignment](../../astra63/mixed_aligned.md#counting-lemma) in the block, after dividing position differences by two. Thus every block span is \(O(f+B'+H+1)\). Indeed in the lemma there are at most \(f+B'\) missing positions in each block. Take a dyadic S above twice H and all these spans, of order \(O(f+B'+H+1)=o(m/R)\).

Use the two images
\[
                 x_i-1,\ x_i+1\quad\text{on U},\qquad
                 x_i+P_i,\ x_i-P_i+S\quad\text{on E}.
\]
All are distinct. For two powers an equality gives twice the larger power or S on the corresponding cycle. With a unit and a power a collision gives the same possibilities or an excess two, in the latter case correctible since the displacement is odd. Two units colliding give four. These primary images leave \(O(f+B'+S+1)=o(m/R)\) holes in the integer interval from \(-1\) through \(2m+B'+S+1\).

Each U has an extra image \(x_i-1+S\), necessarily a hole. Against an E collision gives S or twice the E power. Against another U the price is S or \(S+2\), with a displacement S in the latter case. That displacement cannot fit in one block, so the reduction by two is available. The extra images on U are distinct. Thus only \(o(m/R)\) stations are U, and deleting their primary images still leaves \(o(m/R)\) holes.

Every E now offers some odd \(a_i\le R\) by §1. Except for the \(O((1+B')R)=o(m)\) stations within R of a block end, \(x_i+a_i\) is a hole of this last list.

* Equality to \(x_j-P_j+S\) puts j earlier and gives the dyadic S.
* Equality to \(x_j+P_j\) at an earlier j gives \(2P_j\). For j at or after i the position difference would be odd and at most R, impossible in this block.

These \(m-o(m)\) last images have multiplicity at most R, since their offsets are integers in \([1,R]\) at different positions. This contradicts the hole count and proves (2).

## 5. A physical path, and the remaining distinction

At each of the f expensive stations take the power passage of price at least \(H>D/(2R^2)\). All these opposing branches are private, since each lies outside the selected continuing child. Along the two rails their positions are in the same strict order when read toward the inner raw. Consecutive plain steps advance by a unit lead on **each** side, and the two tracks of every intervening chosen movement are disjoint, allowing a zero cost on one side. Thus traverse the f passages successively, joining between them along the rail just reached. The used rail portions on each side are disjoint, and neither enters another selected branch internally. This is a single simple path in the original open group with length at least
\[
                            fH\ \ge\ h^{1.6-o(1)} .             \tag{3}
\]
In particular the R in the quantitative loss need only be subpower. The passage costs here are genuine selected powers, without a formal edge closing the path.

With \(\Omega(h)\) groups in the [compact case](shared_far_fold.md#3-the-high-contact-case-at-compact-attachment-sites), the paths (3) are pairwise disjoint. In particular
\[
                              n\ \ge\ h^{2.6-o(1)}
\]
without applying a path exponent at the full order. The terminal path budget \(p^{3/2+o(1)}\le h^{1.575+o(1)}\) of [the cycle construction](width_cycle.md#1-the-terminal-and-path-assertions) does **not** apply to (3). The paths have unspecified ends in their groups. The gap between a large open path and a long route between the two actual terminals is why this result leaves an escape. Nor has the presence of the common deleted labels been ruled out.

[Checks](shared_far_depth_check.py) and [receipt](shared_far_depth_check.txt) test the sparse clock collisions and a long zigzag on separated assignments.
