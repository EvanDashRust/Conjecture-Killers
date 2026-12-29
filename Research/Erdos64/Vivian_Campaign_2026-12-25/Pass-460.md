# Pass 460 — Smaller raw interval failures and the localization of spare receivers

29 December 2026 UTC. **Written continuation of the successful spare-return components in Pass 459.** A successful two-incidence fold hides much more than one power path: it must contain a genuine smaller raw ordinary body failing W. Its spare menu is variable, and growing examples have divergent detour ratio. Applied to the private bank, this gives a finite rail-localization budget and, at a gap below a longest path, rules out repeated off-rail receivers altogether. We also give an exact second comparison for several remaining records sharing two actual exterior hubs.

This strengthens a restricted branch, not the unrestricted order bound. Mabel's newest [strict third gap](https://github.com/EvanDashRust/Conjecture-Killers/blob/5f89f878fec141bdcf7687cbba097e363b7cb607/Research/Erdos64/work/astra63/strict_third_gap.md), [narrow power service](https://github.com/EvanDashRust/Conjecture-Killers/blob/5f89f878fec141bdcf7687cbba097e363b7cb607/Research/Erdos64/work/astra63/narrow_power_service.md) and [gap tree](https://github.com/EvanDashRust/Conjecture-Killers/blob/5f89f878fec141bdcf7687cbba097e363b7cb607/Research/Erdos64/work/astra63/gap_tree.md) remain the complementary macrogap restrictions.

## 1. The actual spare body

Take either a successful singleton return in [Pass 459 §2](Pass-459.md) or one of its successful isolated components in §4. There is a private connected component V containing the original cubic c. The omitted main predecessor edge is the only missing original incidence other than its exterior-label edges. There are exactly two exterior incidences: the direct edge cy to the original hub y, and an incidence to an actual label w, possibly w=y. No original bivalent occurs in V. The fold identifying the exterior labels to z is simple and dyadic-free, with c,z bivalent and the direct edge cz. Successful folding ensures that the other exterior incidence is at a vertex other than c.

Remove cy physically, retain just the component and the other exterior incidence to w. Call the resulting c-to-w graph F. It has leaf ends c,w and **all** other degrees at least three. Each connected piece used here has order strictly below N by the original proper component comparison; no order comparison on a fictitious larger glued host is used. Write \(L(F)\) for its actual simple through prices, d and b for its extrema.

The c-to-w block chain is everything in F. Indeed any nonempty part hanging from one joint away from the chain, with the joint restored and pruned if necessary, has at most one defect and is strictly smaller than N. Each nonbridge block has exactly two bivalent chain contacts and all other vertices full. If either contact had degree at least three in the block, strict one-defect comparison would already apply to the block. The two leaf ends do not belong to a nonbridge block. There are no two consecutive bridges sharing an internal chain site of degree two. Consequently there are k≥1 raw ordinary bodies, say \(B_1,\ldots,B_k\), with q≤k+1 actual unit bridge edges, and the exact menu identity is
\[
                      L(F)=q+\sum_{\nu=1}^k L(B_\nu).          \tag{1}
\]
The zero-block case would be a single edge c-w or a path with a deficient internal site. The former gives a duplicate in the successful fold, and the latter contradicts the degree hypotheses. This is the physical block-chain test of [general pole geometry](https://github.com/EvanDashRust/Conjecture-Killers/blob/5f89f878fec141bdcf7687cbba097e363b7cb607/Research/Erdos64/work/astra63/general_pole_geometry.md#physical-bodies-and-decomposition).

Mabel's [full third margin](https://github.com/EvanDashRust/Conjecture-Killers/blob/5f89f878fec141bdcf7687cbba097e363b7cb607/Research/Erdos64/work/astra63/full_third.md) gives \(b_\nu-2d_\nu\ge3\) for each ordinary block. Summing independently, with the true bridge cost,
\[
                         b-2d\ge3k-q\ge2k-1\ge1.             \tag{2}
\]
Moreover the ordinary [unit step](https://github.com/EvanDashRust/Conjecture-Killers/blob/5f89f878fec141bdcf7687cbba097e363b7cb607/Research/Erdos64/work/astra63/spare_unit.md) in any one block extends by fixed choices in every other block. Thus the spare path is not rigid: its actual menu contains consecutive lengths.

## 2. A private smaller W failure in every successful component

Recall the [raw W test](https://github.com/EvanDashRust/Conjecture-Killers/blob/5f89f878fec141bdcf7687cbba097e363b7cb607/Research/Erdos64/work/astra63/bounded_gap_singleton.md): an ordinary body passes if its actual menu contains an integer interval \([l,2l+3]\). Suppose all the blocks in (1) passed this test. Adding the corresponding intervals and bridges gives a full through interval of excess at least \(3k-q\ge1\), with excess defined as upper endpoint minus twice the lower endpoint. In the successful folded graph, close each passage using the direct edge cz. The interval then has nonnegative excess; since its cycle lengths begin at least three, it contains a dyadic cycle. This contradicts success.

Hence **at least one actual ordinary block in V itself fails W**. It omits both leaf ends, has strictly smaller order than the ambient graph, and is entirely private from the corresponding blocks of the other successful components. This conclusion does not say that its whole menu fails a relative gap condition. In particular it is stronger than identifying a possible arithmetic failure in a fictitious merged graph.

If B denotes the least order of a W-failing ordinary body, every successful component therefore occupies at least B distinct private vertices. If G is itself a least W-failing ordinary body, **none** of the successful components in Pass 459 can occur. More generally at most \(|V(G)|/B\) such disjoint components can occur. Combining with the quantitative count in Pass 459 gives, with its notation \(x=|X|\) and J the number of physical power prices,
\[
  r-3x-z-2(x+1)J\le |V(G)|/B.                                 \tag{3}
\]
At a least W failure one can strengthen the right side to zero by strict smaller order. Thus this branch of the spare-rank argument is unavailable inside a first failed singleton: it must go to a higher return-linkage rank, not merely to a poor component. This is a conditional way to steer the least-body campaign, not an assertion that such a body exists or has bounded size.

There is also a useful continuous-scale penalty. In the actual F, every terminal interval \([l,u]\) has \(u-2l\le0\), since otherwise closing in the successful fold with the single edge gives a dyadic cycle. By Mabel's [general signed distance theorem](https://github.com/EvanDashRust/Conjecture-Killers/blob/5f89f878fec141bdcf7687cbba097e363b7cb607/Research/Erdos64/work/astra63/general_signed_distance.md), F has exactly two low sites (its leaf ends), and
\[
                    a d\le\eta b+3K_\eta                     \tag{4}
\]
for every fixed \(\eta>0\), with the absolute \(a>0\) and finite \(K_\eta\) of that theorem. In particular if b grows, d/b tends to zero, uniformly among these successful components. If b≤p and p→∞, then d=o(p) uniformly, whether b itself grows or not. This is a constraint on actual physical minima, not on the power price returned by the second merger in Pass 459.

## 3. The sparse receiving labels have small physical neighborhoods on the rail

Use the private bank of successful records of Pass 459, with all affected old prefixes kept disjoint from the spare paths and label set X. In each retained record i, let \(t_i\) be the old actual prefix length from the rail coordinate \(x_i\) to \(c_i\); write \(D=\max_i t_i\). The spare component has actual menu \(L_i\), extremes \(d_i,b_i\), and receiving label \(w_i\in\{y\}\cup X\). The last edge \(c_i y\) has unit price and the spare branch ends at \(w_i\). All their supports are genuine and mutually private away from their allowed labels. We use \(D=o(p)\) in the macroscopic application, but the finite estimates do not require that.

For two records i,j receiving at the same **off-P** actual vertex w, join the two prefixes and two spare passages through w. This is a proper P-ear from \(x_i\) to \(x_j\), with independently variable price \(t_i+t_j+L_i+L_j\). Write \(\Delta=|x_i-x_j|<g,\ T=t_i+t_j\). Every such ear has minimum at least \(\Delta\), since any shortening would save strictly between zero and g. Its maximum is at most \(\Delta+\sigma\) by substitution. Therefore
\[
 T+d_i+d_j\ge\Delta,\qquad
 T+b_i+b_j\le\Delta+\sigma,\qquad
                     \Delta\le T+\sigma-2                   \tag{5}
\]
where the last inequality uses (2). Its price range includes two independent adjacent steps, with total width at least two. In particular \(b_i,b_j\le p\). This applies to every pair at that label, not to just a specially chosen minimum pair.

For a receiver \(w_i\) lying **on P**, the prefix and spare path give an actual proper ear to \(w_i\) (its prefix avoids the other labels). Thus \(b_i\le p\). If \(w_i\in I\), write \(\Delta_i=|x_i-w_i|<g\), a positive separation because the retained prefixes avoid X and the original y is outside I. The single-offer analogue of (5) is
\[
             t_i+d_i\ge\Delta_i,\quad
             t_i+b_i\le\Delta_i+\sigma,\quad
                    \Delta_i\le t_i+\sigma-1.                 \tag{6}
\]
There is an actual adjacent step in this ear menu, hence width at least one.

Together with (4) these facts show that all spare minima except singleton off-P receivers are uniformly \(o(p)\). The number of those singleton exceptions is at most \(|X|\). In any macroscopic sequence with all starts in I, and \(D=o(p)\), (5) moreover shows that a repeated off-P label receives all its starts within \(o(p)\) coordinate span: the first inequality and \(d_i,d_j=o(p)\) prove it, even if \(\sigma\) is not \(o(p)\). For inside-I P receivers the same follows by (6). If \(\sigma=o(p)\), the second inequality in (5) or (6) shows that the entire menus of these local spare returns have maxima \(o(p)\), not just their minima. Their actual unit switches are then sublinear-price switches.

If the starts are in the central interval configuration from [Mabel four-jump](https://github.com/EvanDashRust/Conjecture-Killers/blob/b67b16939ba344ebe50b17d568c90be4d481da02/Research/Erdos64/work/astra63/four_jump_interval.md), retain a fixed positive margin from both ends of I (discarding at most that many distinct starts). Every exterior P receiver then has separation \(\Omega(p)\) from its start. Its actual minimum-price spare ear has price \(t_i+d_i=o(p)\), hence is a shortcut and must go to Mabel's bounded set of **exact** P labels H. Thus arbitrary exterior P vertices in X cannot all act as new short hubs: the original bounded-target condition applies to these spare paths too.

## 4. A finite common slack budget on all local receivers

For every repeated off-P receiver w choose its extreme starts and their private return ear from (5). Mark the closed rail span between those extremes. For any collection of pairwise disjoint such spans the replacement ears are simultaneously independent: one per different label, private components and prefixes, and no repeated P site. Every return ear has price range width at least two, and its minimum is no smaller than its literal span. Replacing them at their maxima increases the P length by at least twice their number. Thus their packing number is at most \(\lfloor\sigma/2\rfloor\). All these spans can therefore be stabbed by that many actual rail sites, by the interval right-endpoint rule. By (5) every such span has width at most \(2D+\sigma-2\). Since all starts are distinct, the total number of records to repeated off-P labels is at most
\[
                 \lfloor\sigma/2\rfloor\bigl(2(2D+\sigma)+1\bigr).            \tag{7}
\]
The enlarged radius on either side of a stabbing point merely simplifies endpoint cases.

For the receivers on I, use every span from its start to its receiving P site. Pairwise disjoint spans have distinct labels and independent supports, and each has width of price variation at least one. The same common slack budget gives packing number at most \(\sigma\); using (6), the total such records are at most
\[
                         \sigma\bigl(2(D+\sigma)+1\bigr).                    \tag{8}
\]
These are **simultaneous price** bounds, not individual long-route charges multiplied by the number of labels.

In particular at a gap immediately below the actual maximum \(m=p\), there is no repeated off-P receiving label and no receiving label on I at all. More generally when \(\sigma(D+\sigma)=o(p)\) and \(X=o(p)\), all but \(o(p)\) of a linear successful bank must have its second receiver in the old bounded exterior P set H. Merely knowing \(\sigma=o(p),D=o(p)\) does not justify that latter product estimate.

A related elementary fact for a gap immediately below the maximum is that **every** off-P component meets I at at most two distinct P positions. For any proper ear with ends on I every through price must equal its literal span: shortening is forbidden by the gap, lengthening by maximality. If a component sees three such positions \(x_1<x_2<x_3\), take a tree through the connected off-P component with the three labels attached as distinct pendant leaves. Its three pair prices are the sums of the tripod leg lengths, each leg positive. They cannot equal the respective three coordinate spans on a line (the middle leg would have to be zero). Thus no three contacts. In particular the original private short-arm bank has at most two distinct starts per off-P component in this longest-path subcase, independent of arbitrary exterior hub degrees.

## 5. A second exact completion test for different shared hubs

Take any group of private successful spare records with the same two distinct labels y,w. Omit the old prefixes. Each physical branch from y to w has unit first edge \(yc_i\), then the actual spare graph from \(c_i\) to w. Write its charged menu \(A_i=1+L_i\). All physical internal degrees are at least three except \(c_i\), which is bivalent after the predecessor is omitted. The branches are independent away from their two actual common ends. Every sum \(A_i+A_j\) for different branches is an actual cycle menu and avoids dyadics. Moreover each \(A_i\) itself avoids dyadics by its own successful fold; pairwise constraints do not assert a cycle confined to one original branch.

For three different branches i,j,k, add a single ordinary edge \(c_ic_j\) in that subgraph. It is a strict smaller-order simple graph, with all degrees at least three except the one bivalent \(c_k\): both actual hubs have three incidences. A forced dyadic must use the added edge, because all other cycles were real. The only simple possibilities are a triangle via y, a path via w between the two endpoints, or a passage through the third branch using both hubs. In price language:
\[
 (A_i+A_j-1)\ \cup\ (A_i+A_k+1)\ \cup\ (A_j+A_k+1)
                      \quad\text{contains a dyadic}.             \tag{9}
\]
This is an exact strict comparison, not a cycle of the original G. The same must hold under each permutation of the three records.

For clarity there is also an even-size matching test. Keep k≥4 even branches, and match all their cubic ends by fresh single edges. Now the comparison graph has no defect. Any new simple cycle uses at most two matching edges, since between successive matching edges it must pass through one of the two common hubs and neither hub can be revisited. A one-match cycle has the same forms as in (9), using any third branch, or is a harmless triangle. A two-match cycle uses both hubs, with its w-side two endpoints from different matched pairs, and has price \(A_i+A_j+2\) for those endpoints. Hence for every matching there must be a dyadic among
* \(A_i+A_j-1\) for matched pairs;
* \(A_i+A_k+1\), \(A_j+A_k+1\) for a matched pair and any different third branch;
* \(A_i+A_j+2\) for endpoints in different matched pairs.
The exact physical construction imposes the appropriate pairs; it does not permit arbitrary offsets to be assigned to all pairs simultaneously.

This yields a local arithmetic target. At any witness of a dyadic in \(A_i+A_j-1\), its two summands must both lack their immediate predecessor within their respective menus (otherwise \(A_i+A_j\) already contains the forbidden dyadic). At a witness in \(A_i+A_j+1\), both must lack their successor. These are actual locked positions, in menus that contain a unit pair somewhere and have \(b_i\ge2d_i+1\). We have not proved that the required locks are impossible. The matching test gives additional constraints on repeated menu types and possibly a finite target for further arithmetic work. In the case w=y this comparison is not valid (there would be only one hub), and it is deliberately not used there.

## Scope and controls

The successful spare folds of Pass 459 always give smaller **physical** W failures, and the receiving labels at high-spectrum gaps are much more constrained than an arbitrary sparse cut. The remaining cases are exterior P hubs (including the same-hub case), singleton off-P receivers, and a large return linkage rather than a successful fold. No unrestricted vertex ceiling or general elimination of macroscopic gaps has been established by this pass.

[Controls](Pass-460-controls.js) replay the series interval closure, numerical pair-ear ledger and exact weighted cycles of the matching completion for many separate physical price choices. [Receipt](Pass-460-controls.txt). These tests check sums and wiring; they do not verify the imported order-comparison inequalities or constitute a Lean proof.
