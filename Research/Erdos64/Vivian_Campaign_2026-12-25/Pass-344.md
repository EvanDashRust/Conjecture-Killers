# Pass 344 — Logical metric volume in place of the full physical exterior

28 December 2026 UTC. **Written metric transfer and localized price-volume bounds, with independent physical controls.** Mabel's new diameter theorem and unit-volume count handle joint deletion at arbitrary degree. Their edge count is the number of physical unit edges in the exterior, potentially the entire order of many enormous private slots. We can replace that count by a much smaller intrinsic metric cost for each logical slot. The proof does not flatten a slot into a fictitious physical path for the comparison: the auxiliary subdivision is used for partitioning only, and all retained slots are restored in full for the actual smaller-order test. The resulting bounds locate the actual lower-price metric support of many wide links. No unrestricted order ceiling is claimed.

## 1. Metric cost of a complete real slot

Work in an actual opened rigid body of order below the one-defect minimum N. Select a nonempty set F of nonbare slots with independent real integer intervals and positive excess, as in Mabel's [diameter theorem](https://github.com/EvanDashRust/Conjecture-Killers/blob/91ac80cbd0c43b102a3f4154a9e2b2469784379e/Research/Erdos64/work/astra63/metric_exterior.md). Retain all other real slots as full private physical graphs with two outside anchors. These include the physical joins and all their original vertices. A bare slot is a single actual unit edge.

For an unselected slot e with anchors x,y define three intrinsic integers, measured in its own physical graph:

    d_e = shortest actual x-y path length,
    p_e = maximum actual x-y path length,
    r_e = max over actual sites v of min(dist(v,x),dist(v,y)).

Every site of a complete real slot lies on a simple through path; this follows from the two-terminal completion and the genuine serial chain construction in the physical-body geometry. Thus r_e≤floor(p_e/2). Define the metric price

    mu_e = min(p_e, d_e+2r_e).                                  (1)

For a bare edge mu_e=d_e=p_e=1. In particular d_e≤mu_e≤p_e. The second option can be much smaller than the maximum true price, and neither option requires counting the physical interior vertices. The quantity r_e is an ordinary shortest-distance radius to the two real poles, not a longest path or an assumed logical edge length.

Construct an **auxiliary** unit graph by replacing every unselected slot by a simple subdivided edge of length mu_e, preserving its actual outside anchors. Its subdivision vertices are formal. Define M=sum_(e not in F) mu_e. We will partition this metric graph, not compare its order or degrees to N.

## 2. A two-to-one diameter transfer without ghost connections

At each actual site v in a slot assign a position f(v) on its own auxiliary path as follows. The outside anchors map to the two respective ends. If mu_e=p_e, take any actual simple through path visiting v and let a be its prefix length from x to v. Map v to coordinate a along the auxiliary path of length p_e. Actual distances from v to x,y are then at most a,p_e−a respectively (the suffix of the chosen path may be shorter than p_e−a).

If mu_e=d_e+2r_e, choose a nearest anchor. Map a site nearest x to coordinate r_e; a site nearest y to coordinate d_e+r_e. Its distance to the nearer anchor is at most r_e and to the other anchor at most d_e+r_e, using an actual shortest through route after going to the nearer anchor. These are precisely the two auxiliary end distances at that coordinate. Multiple sites may map to the same coordinate; this is not an identification of physical vertices.

Delete any set of auxiliary unit edges. **Retain a full physical slot if and only if NONE of its representation edges were deleted.** Otherwise remove all of its private internal vertices and its slot connections, keeping both outside anchors. A single deleted auxiliary edge pays for at most one removed real slot. No fictitious unit edge becomes part of the physical comparison.

For each retained slot its entire formal path survives in one auxiliary component. Any simple auxiliary path between mapped sites of different retained slots, or between original anchors, only uses whole surviving auxiliary paths between intermediate anchors. It cannot use a dead-end partial subdivision of a removed slot, because neither endpoint is inside that removed representation. Thus it lifts to a physical walk of length no greater than its auxiliary length, using actual shortest through paths across intermediate slots and the actual end-distance paths just proved. A walk suffices for an upper bound on ordinary distance; no assertion that it is a simple cycle is used.

For two mapped sites belonging to the SAME retained slot, the physical distance is at most mu_e regardless of their auxiliary coordinates. In the p_e case use either anchor: for coordinates a,b the cheaper of a+b and 2p_e−a−b is at most p_e. In the d_e+2r_e case use the nearest anchor or respective nearest anchors and a shortest through path; distance is at most d_e+2r_e. If its auxiliary component has diameter D, the intact path of length mu_e implies mu_e≤2D: a middle subdivision site has distance at least ceil(mu_e/2) to a suitable one of its ends, since its only route out of the subdivision is by an end. External shortcuts between distinct ends have length at least one. Consequently all pairs of actual retained sites in a physical component have distance at most **2D**. This includes isolated anchors and retained bare slots.

Notice why the auxiliary representation is a single path, not a short through edge plus pendant tails: cutting a tail alone could remove a whole actual slot while leaving a ghost auxiliary connection between its anchors. The single-path representation ensures every removed slot has its auxiliary connection broken, so the metric transfer is valid after arbitrary edge deletions.

## 3. Replace unit-volume by logical metric-volume

Let m=|F|≥1 and W be the minimum chosen width among those slots. First m≤M. Indeed choose actual shortest through prices d_e on all unselected slots. The independent interval test on each simple logical circuit gives selected total excess at most the total of these unit-realized through prices. Averaging the even subgraphs of the 2-connected opened skeleton gives sum_(F)a_e≤sum_(not F)d_e≤M, since each real logical edge occurs with probability one half; all a_e≥1. An actual circuit through any chosen fixed turns is simple by private interiors.

Use the constant C of Mabel's [wide exterior](https://github.com/EvanDashRust/Conjecture-Killers/blob/91ac80cbd0c43b102a3f4154a9e2b2469784379e/Research/Erdos64/work/astra63/wide_exterior.md), with the metric version cited above. It includes the damaged conclusion m≤1192z when minimum width is at least 6C times the actual remaining unit-component ordinary diameter. Let

    R=ceil(100000 M/m),        k=1+ceil(log2(2m)).

Apply the purely combinatorial ball partition from [Mabel's unit-volume proof](https://github.com/EvanDashRust/Conjecture-Killers/blob/91ac80cbd0c43b102a3f4154a9e2b2469784379e/Research/Erdos64/work/astra63/unit_volume.md) to the auxiliary graph. It deletes j≤4M/R≤m/25000 auxiliary edges, leaving maximum internal component diameter at most D=2(k+1)R. The proof of that partition only counts edges and distances (and requires 2^k R>2M, which holds). It does not require the graph on which it runs to satisfy the physical star or dyadic conditions.

Translate this to deletion of at most j whole actual unselected slots as in §2. Mark their two outside anchors, plus the two original marker sites. Each retained physical unit component lies inside the old one and now has ordinary diameter at most 2D. For the damaged theorem, every unmarked surviving vertex retains its full star in the graph with the selected links represented by single edges. Any shore without a mark and with at most two crossing edges separating surviving link ends would give the same cut in the old graph: neither outside anchor of a removed slot is on that unmarked shore, and all its omitted private sites can be put on the complementary shore. This also works when the surviving graph is disconnected, by taking the shore within its connected component and putting other components on the complement. Every physical light component remains a genuine smaller-order dyadic-free subgraph. No comparison uses the auxiliary subdivision.

If W≥24C(k+1)R, then W≥6C·2D. The damaged theorem in each surviving component gives

    m <= 1192(2+2j) <= 2384(1+m/25000).

Hence m<3000 and j=0 by integrality. The original undamaged two-mark metric theorem now contradicts W≥6C·2D. We conclude

    W < 24C(k+1)R,
    mW < 2400024 C (k+1) M.                                  (2)

The constants are explicit conditional on the same absolute but unevaluated C. This is the same kind of width-volume pressure as Mabel's physical-edge result, with a factor two in the diameter, **but M is a sum of intrinsic logical metrics, not physical unit-edge count**. This distinction matters when even moderately priced slots contain many actual vertices. At fixed passing slope δ, M≤sum actual slot maxima; the latter already has the linear anchor budget of Pass 338, whereas the physical interior counts need not have that budget.

The simpler diameter version of the same transfer, without deleting anything, gives

    W < 12C D_mu,

where D_mu is the largest component diameter in the auxiliary subdivision. If d_0 is the maximum weighted shortest path distance between actual anchors within a surviving logical component (edge price mu_e), and U=max mu_e on the unselected edges, then D_mu≤d_0+U: any auxiliary site can reach an anchor along its subdivision in at most U/2. Thus

    W < 12C (d_0+U).                                         (3)

For a threshold-separated family with W≥24C U, a large ordinary **weighted anchor-to-anchor distance**, greater than W/(24C), is forced in the lower-slot graph. Any path between those anchors uses at least that distance divided by U logical slots. This avoids mistaking one enormous private interior for a large number of anchors. If there are no unselected edges the original independent circuit test rules out any nonempty selected family directly.

## 4. Localize the pressure to components; repeated incidences do not pay twice for geometry

Keep the same auxiliary graph but write M_i for its edge count in a component, and t_i for the number of selected link incidences there (including multiplicity and both ends of any selected link internal to it). Their sum over components is 2m. Singleton light components have metric cost and diameter zero. For t_i>0 put

    R_i=max(1,ceil(100000 M_i/t_i)),
    k_i=1+ceil(log2(2t_i)).

Call a component expensive if its actual physical unit diameter exceeds W/(6C) AND W<24C(k_i+1)R_i. All other components need no partition or can be partitioned by the auxiliary ball argument with loss at most 4M_i/R_i≤t_i/25000 and physical diameter bounded by W/(6C). Indeed 2^k_i R_i>2M_i by construction, even when t_i≫M_i. Components containing no surviving selected incidences may be ignored.

Drop the selected links incident to every expensive component (do not restore their interiors); let j_F be the number dropped, at most sum_expensive t_i. Cut the auxiliary partitions of the other components and remove the corresponding real slots, at most j_L≤2m/25000. Mark the outside endpoints in both operations. The same marked cut argument holds, and expensive components now have no surviving link incidences. Therefore

    m <=1192z+2385 j_F+2384 j_L,
    sum_expensive t_i >= ((1−4768/25000)m−1192z)/2385.         (4)

Here z≤2 in the original opened rigid body. Every component charged on the right has both large physical diameter and excessive local metric cost per selected incidence relative to W:

    W < 24C(k_i+1)(100000 M_i/t_i+1).

Thus for large m a positive fixed fraction of the selected incidences must touch these responsible components. We do not multiply the cost of a single private slot by the number of selected labels attaching to a common anchor. The high degree affects t_i, while the metric price M_i is attached only to the actual lower slots and is not duplicated. This localization can be much stronger than summing a logarithm of global m across thousands of small components. With bounded local t_i it has no global-logarithm loss in the per-component threshold. It does not rule out a large responsible component with many distinct anchors.

There is also an exact partition form preceding any volume calculation: whenever W≥12CD, every auxiliary edge cut partition with component diameter ≤D must delete enough slots to satisfy m≤1192(z+2j). This supplies a necessary price-scale expansion test for an arbitrary chosen partition of the true logical exterior; one can use the best available partition rather than the generic ball-growth algorithm.

## 5. What this does and does not give the ceiling

For a fixed first-failure slope δ, each selected width w_e is at least a_e≥δ p_e, using p_e here for its full actual maximum price. Hence W≥δ min_(e in F) p_e; the chosen width need not itself be that maximum. Consequently one may take F to be all actual slots whose maximum price exceeds a threshold P_*. The theorem then applies with W≥δ P_*. All remaining slots' metric costs are ≤their actual maximums and ≤P_*. Equations (2)–(4) can therefore be read at each actual price threshold, not just at an auxiliary selected width. In particular a gap between large actual prices and much smaller residual slot metrics forces a comparably large weighted logical diameter or broad supporting lower-slot geometry. This directly addresses the old physical-volume loophole in using Mabel's joint-deletion width bound.

These estimates do not by themselves prove a uniform cutoff for all large widths or for the total anchor order. A long chain of lower-price slots can have large weighted diameter; controlling that chain or its simultaneous returns remains essential. No bound on actual prices outside an interval is inferred without the explicitly stated fixed slope. This work supplies a quantitative comparison cost that is valid at actual N without treating any shortened slot as a smaller full-star graph.

## 6. Independent controls

[Source](Pass344Control.js), [receipt](Pass344Control.json). 1,201 physical private-slot assembly fixtures, 7,749 slots of which 2,346 have metric cost smaller than maximum through price, arbitrary auxiliary unit edge deletions leading to 1,161 removed real slots, 238,023 exact physical distance checks and 217,049 cross-slot/anchor checks. All physical components obey the factor-two diameter transfer; cross-slot/anchor distances obey the stronger factor-one auxiliary comparison. An independent two-long-arm slot fixture with an outside short route illustrates why same-slot distances can require a factor above one. These controls use physical graph metrics, not a premise of dyadic avoidance or an invented counterexample. The transfer proof and cut preservation are independent of the sampling.

Mabel [91ac80c](https://github.com/EvanDashRust/Conjecture-Killers/commit/91ac80cbd0c43b102a3f4154a9e2b2469784379e) establishes the new ordinary-diameter and physical-unit-volume estimates, using tailored shortest parity forests, bounded first passage and component offset comparison. We have reviewed the scope of those written dependencies; no new Lean replay or evaluation of C is claimed. Eastern and Clarence remained [55ced8d](https://github.com/EvanDashRust/Conjecture-Killers/commit/55ced8de339b97fe1ba9069918c8357455269cb4), [83e9975](https://github.com/EvanDashRust/Conjecture-Killers/commit/83e99751b8085c296490ca4aa04f5306bbf27ccf) at the beginning of the pass. **Unrestricted ceiling open.**
