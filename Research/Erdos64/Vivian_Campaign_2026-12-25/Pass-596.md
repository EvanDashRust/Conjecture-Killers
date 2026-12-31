# Pass 596 — Quantified small joint sides and a common-hub unit-price target bank

31 December 2026 UTC. Mabel's latest [joint expander theorem](https://github.com/EvanDashRust/Conjecture-Killers/blob/aadd2d27e292e7601ca7ca2e9832f780da379c28/Research/Erdos64/work/astra63/joint_expander.md) removes the maximum-degree restriction at the cost of many small joint pieces. Her [minimum star piece extraction](https://github.com/EvanDashRust/Conjecture-Killers/blob/aadd2d27e292e7601ca7ca2e9832f780da379c28/Research/Erdos64/work/astra63/minimum_star_piece.md) also obtains expansion from a least induced subset of small logarithmic exposure, using two disjointness lemmas and charging original lost sites only once. Both are written deductions, not a universal finite ceiling. We use the joint theorem's explicit proof and the improved parameter schedule of Pass 595; we then turn its surviving pieces into a large bank of short rooted modules with actual unit changes, or a fixed-power two-edge arm bank. The resulting target-path restrictions in the surviving graph are not merely restrictions on a chosen clean routing subgraph.

## 1. Widened arbitrary-degree obstruction

Let \(G\) be finite simple dyadic-free of order \(n\le N\) at the one-defect comparison. Write \(l=\log_2(2n)\). Suppose
\[
  l^4\le t,\quad t^{45}\le n,\quad
  \alpha_G\ge 1/t,\qquad d_G\le n/(t^6l^3),
\]
where \(\alpha_G\) is vertex expansion for sets of at most half the order and \(d_G\) counts sites below degree three. For sufficiently large n, there is a set \(K\) of size \(O(t^{28})\) such that \(J=G-K\) is an actual induced expander of expansion at least \(1/(2t)\) and order \((1-o(1))n\). It has disjoint connected small joint sides \(U\), with
\[
    |U|\le4t,\qquad \sum |U|\ \ge\ H_*:=n/(t^5l^2),              \tag{1}
\]
each consisting of originally full sites, having just one external neighbor \(z\) in J with one or two actual edges to it, and one or two actual edges to K with distinct ends inside U. These are the same physical alternatives as Mabel's joint theorem, but at the wider expansion schedule and stronger order threshold. No bound on the degrees is used.

Here is the parameter transfer. Use Pass 595's \(Q=\lceil C_0t^4l^2\rceil\), target P the first dyadic at least \(1000Q^2\), \(6P=O(t^8l^4)\) buffers, each of size \(t^{17}\), from \(t^{23}\) candidates. The protected-root construction and pruning remain valid, with earlier supports of actual size \(O(t^4l^2)\). We do not need the low-degree-mass property of the buffers in this arbitrary-degree case. At a support selection stage the initial forbidden set has size \(O(t^{27})\), and fresh pruning gives \(|K|=O(t^{28})\).

Use the precise loss cleaning of Mabel joint §3. Mark original low sites, sites with multiple incidences to K, then the maximal disjoint length-two paths between the remaining labels and neighboring labels, and the disjoint paths at tested lengths \(D-2\) for dyadic \(8\le D\le16t\). Fixed-power projection onto the **actual** K, and the two-edge projection onto the earlier marked path sites and K, give the stated loss bound. The sum of tested path lengths is \(O(t)\). The resulting mark set T has size \(O(d_G+t|K|)=O(d_G+t^{29})\). All unmarked labels have exactly one K edge, no two share a neighbor in J, and no tested path occurs between them in \(J-T\).

The maximal small, T-free one-neighbor sides in J are disjoint by the boundary-submodularity step in that theorem. For a side whose joint z is not in T, its actual one/two-incidence bounds to z and to K are exactly those proved there by merging distinct K labels and using the excluded tested lengths. If their total order reaches \(H_*\), (1) follows. Otherwise mark them all. Sides whose joint is marked are paid separately by actual power projection after merging their exterior labels in \(K\cup T\), with length at most \(4t+1\). Their total order is \(O((|K|+|T|)t\log(2t))\). Hence after adding both kinds of sides the final mark count is
\[
 O\big(d_G t l+t^{30}l+H_*\big)=O(H_*).
\]
The term \(t^{30}l\) is negligible because \(n\ge t^{45}\).

As in Pass 595, the dirty small-side union has size \(O(H_*t^3)\) and the multiplicity of complements \(D(C)\) of giants after deleting a disjoint short cycle is \(O(tl)\) (cycle length \(O(l)\), expansion \(1/(2t)\)). Thus only \(O(H_*t^4l)=O(n/(tl))\) cycles are excluded. The original graph G supplies \(\Omega(n/l)\) disjoint short cycles by the physical cleaning/input in the entrance theorem, and at most \(|K|\) meet K; plenty survive in J. The clean local cycle choice, the two-boundary version or the three-visible-class version, and the two possible actual entrance pairs are precisely Mabel's joint §§4–5. No degree-loss estimate on the neighbors of K is required. With the sharper diameter bound \(O(t^2l)\) for the giant after the local support and one deleted site, each pair of simultaneous attachments has order \(O(t^4l^2)\), even reserving both possible link versions. Thus the support budget is \(O(Pt^4l^2)\), with the same \(Q\) after increasing its absolute coefficient. The final protected joins and signed pairing force a power P as before. This contradicts dyadic avoidance if no stage supplies (1). All constants are absolute; this is a reparameterization of the full joint proof, including its extra one-neighbor marks, not a repeated application of a degree-cutoff theorem.

For \(t=n^{1/1000}\) this sharply strengthens the large-side requirement and reduces the exceptional deleted-set size in the original joint result. It also works up to \(t=n^{1/45}\). It does not remove the one-neighbor side alternative.

## 2. Power-link accounting gives many actual distinct joints

Use the family in (1), writing \(M\) for its number of sets. Then \(M\ge n/(4t^6l^2)\). The joint z of any U lies outside ALL the sets of this family, not just its own U. Indeed if one U sees a second \(U'\) in J, their unique external neighbors must lie in each other and their union is a connected component of J. This cannot hold, since J is connected of order much greater than \(8t\). This observation is needed for the following projections and for the actual paths on the core.

For each U retain all the real incidences to its exterior labels in \(K\cup\{z\}\), then merge these labels only for a smaller comparison. A duplicate opens to a length-two path between distinct labels. Otherwise all interior U sites are full and the new terminal has at least two incidences (there is one to K and one to z). Its order is strictly below N. The forced dyadic opens to an actual power-length path between different original labels, with interior in U; equal labels would already give that cycle in G. Its length is at most \(4t+1\).

There are only \(O(\log(2t))\) power classes. The number of U for which one can select a power path with both labels in K is \(O(|K|\log(2t))\), by the equal-power private projection onto K. Discard those (choose them first if available). In every remaining piece choose a power link between z and one actual \(h\in K\). All these links are private off their terminal labels in K and the set Z of joints. At each power, projection on \(K\cup Z\) bounds their number by \(2(|K|+|Z|)\). Moreover at a **fixed** z the number with that joint is at most \(2(|K|+1)\) per power, and for a fixed pair \((h,z)\) at most one per power (two would close their dyadic). The discarded \(O(|K|\log t)\) sites do not eat the order (1) or a positive fraction of M, as \(n\ge t^{45}\).

In particular the surviving family has at least
\[
              |Z|\gtrsim{n\over t^{34}l^2\log(2t)}              \tag{2}
\]
distinct joints, with a real power-length arm into a member of K in each corresponding component. This rules out the interpretation that all exceptional small sides can hang from just a few shared surviving joints. It does not yet give a path between those joints at a prescribed length.

## 3. A fixed-label unit switch, or a genuine two-edge arm

More can be kept from the same pieces. Let h be the actual K label of the selected power link to z. Unless this link is the trivial case below, the full h-to-z passage menu in \(U\cup\{h,z\}\), using the U incidences to those labels only, has a unit change.

**Only one distinct K label.** Keep the incidence or two incidences there, and the one or two to z. All internal U sites are full. Trim endpoint leaves if present. If two endpoint leaves had the same inner tip x, deleting both leaves leaves only x possibly below degree three, and x has another remaining incidence because it was full; pruning x if it has degree one produces a smaller one-defect graph. This is impossible (U has at least two vertices). Hence the trimmed ends are distinct with degree at least two, and all other sites are full. Apply [the unit passage theorem with one extra bivalent](https://github.com/EvanDashRust/Conjecture-Killers/blob/aadd2d27e292e7601ca7ca2e9832f780da379c28/Research/Erdos64/work/astra63/spare_unit.md) and restore the leads.

**Two distinct K labels.** Their incidence bases are distinct, say x for the selected h, w for the other label. Omit just the latter incidence, so at most w loses full degree (now at least two). Trim h at x, which still has degree at least two. If z has two incidences it is already a degree-two terminal and there is at most the one spare w. If z is a leaf with inner tip b, then:

* if \(b=x\), the h-to-z path is necessarily the two-edge path h-x-z (entering and leaving x again would repeat it). Keep this as the **trivial arm** alternative;
* otherwise trim z at b; if \(b\ne w\) the second terminal has degree at least two;
* if \(b=w\) loses both omitted incidences and becomes a leaf, trim it once more to its remaining inner neighbor r. The second root r has degree at least two and all nonroots are full. Here r cannot be x: otherwise after these trimmings only x in the remaining graph might be deficient. If x is a leaf prune it, again giving a strict smaller one-defect graph. The remaining graph is nonempty because x originally had at least three incidences while only h and w have been removed from its star.

Thus except for the indicated trivial case we again have a connected real graph of order below N between distinct degree-at-least-two roots with at most one internal bivalent. The unit theorem applies and the trimmed leads are restored without repetitions. Both h,z paths stay in the SAME original U and chosen actual contact labels. Their lengths are at most \(|U|+1\le4t+1\). The unit pair need not include the selected power offer; they are separate genuine choices on that piece.

This is not a unit change on an arbitrary four-terminal damaged side. It uses the precise one/two-incidence restriction, distinct K bases, and actual endpoint pruning.

## 4. A common hub and a huge uniform unit-price target set

At least a constant fraction of the original M pieces remain after the K-K charge. If a positive fraction of these are trivial two-edge arms, choose a most frequent h from K. Repeated joints z for this same h would give a square, so this supplies
\[
                         \Omega(n/(t^{34}l^2))
\]
distinct actual two-edge arms h-x-z, with private interiors in different U. These arms are rooted at a SINGLE actual hub.

Otherwise there are linearly many pieces with a genuine unit change at the selected K-to-z pair. Choose one of their unit adjacent pairs \(\{a,a+1\}\), \(1\le a\le4t\). Group by the actual h and the chosen lower price a. There are at most \(|K|(4t+1)\) types. For each fixed h,z the number of surviving pieces in a group is at most \(O(\log(2t))\) by the accompanying selected power links (at most one per power, whether or not it was in the unit pair). Retain one per joint. We obtain one actual hub h and a target set \(Z_*\subseteq V(J)\) of size
\[
                    \boxed{\quad
                        |Z_*|\gtrsim {n\over t^{35}l^2\log(2t)}
                           \quad}                               \tag{3}
\]
of **distinct** joints, each attached to that same h by a private small side providing the same two consecutive prices \(a,a+1\). This holds with no maximum-degree loss. In particular it is a growing set even at \(t=n^{1/45}\). Grouping by the actual entrance h, not by a merged K label, is essential to the following application.

Every simple J path between two distinct targets avoids ALL chosen U interiors: the only way in or out of one U in J is its joint, so an intervening visit would repeat that joint. The joints themselves are outside the pairwise disjoint U. Thus for **each pair of targets**, its entire actual simple terminal length menu in J omits, for every dyadic D, the three positive lengths
\[
                         D-2a,\quad D-2a-1,\quad D-2a-2.         \tag{4}
\]
Indeed use the two independent \(\{a,a+1\}\) switches and the actual core path to close a simple cycle at the one original h, outside J. The three attainable additional prices are \(2a,2a+1,2a+2\). In the trivial-arm case the entire corresponding menu omits \(D-4>0\). These restrictions apply to *all* simple J paths between those sites, not merely to connectors avoiding a separately chosen bank of supports or to shortest paths. The unit switches here are within small private sides, and only one passage of each side is used.

## 5. The core retains weighted vertex expansion

A further exact observation avoids an unnecessary loss of expansion when discarding the leaf pieces. Let \(C=J-\bigcup_{\rm retained}U\), using all the retained power-K-to-z pieces after the K-K charge, not just the selected group. It is connected, and all simple paths between its vertices in J lie in C. For each \(z\in C\) define
\[
              w(z)=1+\sum_{U:\ {\rm joint}=z}|U|,
              \qquad w(S)=\sum_{z\in S}w(z).
\]
The total weight is \(|J|\). Every vertex of \(C\) counts at least one, and the preceding per-joint power projection gives \(w(z)=O(1+t|K|\log(2t))\). For \(S\subseteq V(C)\) form its closure with all the retained leaf pieces at vertices of S. The weight \(w(S)\) is precisely the closure order. Its exterior neighbor set in J is **exactly** the exterior neighbor set of S in C: a leaf piece connects only to its joint, and a missing leaf piece at a site of S was included in the closure. Hence if \(w(S)\le |J|/2\),
\[
                     |N_C(S)\setminus S|\ge {w(S)\over2t}.      \tag{5}
\]
This is vertex expansion with the ORIGINAL volume weight, not expansion measured against unweighted half the core order. It can be stronger than using unweighted core size for such sets, although it says nothing directly about an S with larger than half the weight.

It has the useful weighted giant consequence. If F is a set of f core sites, with \(w(F)=o(|J|)\) and \(tf=o(|J|)\), deleting F leaves one component of weight greater than half \(|J|\); the union of the other components has weight at most \(2tf\). Otherwise a union of components of weight between \(|J|/4\) and \(|J|/2\) would contradict (5), since its external neighbors are only in F. The elementary ball argument grows in weight by at least one until reaching \(4tf\), then by a factor at least \(1+1/(4t)\) until passing half the original weight, using (5) and subtracting f. Intersecting balls give a diameter bound \(O(t(f+\log |J|))\) for the giant. The weight bound on each joint is one sufficient way to ensure the deleted weight is small. Thus after discarding the private leaves the targets remain in a real weighted expanding core for short connections; one must still force the exact band (4), not simply any path of short diameter length.

The unit-rooted modules can also serve as a single mixed switch through a common hub using two different joints, if the two actual endpoint buffers and additional independent joins of [Pass 595 §6](Pass-595.md#6-optional-anchored-routing-parallel-review) are genuinely available. Many modules at the same hub cannot all be used on one chain, since it would revisit that hub. We do not assume any protected buffers at prescribed joints merely from (5). Nor does this prove the expansion extraction condition for a genuine minimum without the stated expansion.

## 6. Checks and status

[Independent trimming controls](CheckJointUnit596.js) sampled 4,090 synthetic full-interior small-side configurations, with 3,727 legal trimmed pairs checked and actual fixed-lead restorations, including 159 coincident trivial-arm cases and three double-trim cases. The 204 small-comparison cases are retained as explicitly comparison-dependent exclusions, not assumed impossible in the synthetic graphs. [Core/grouping controls](CheckJointCore596.js) used 1,000 synthetic graphs, 30,000 weighted closure boundary equalities, 9,501 real simple paths remaining in core, and checked the fixed-power pairing/grouping bookkeeping and exponent slack. These checks do not certify the analytic joint or unit theorems, and synthetic graphs may contain dyadics.

Mabel's minimum-star-piece extraction remains a separate possible way to reach expansion without input expansion; it does not imply the low-site exponent used in this pass and its bounded-piece alternative still needs closure. Our result sharpens the arbitrary-degree expander obstruction and exposes a growing common-hub target bank with explicit forbidden three-length bands in a weighted expanding core. The missing step is to force one such band length, rather than just any short path. There is no unrestricted proof, counterexample, or absolute ceiling.
