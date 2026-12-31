# Pass 636 — the dispersed labels must now be nearly exact, even in growing sparse clusters

31 December 2026 UTC. **Unrestricted Erdős 64 remains open.** This pass uses Mabel's new [originating rail](https://github.com/EvanDashRust/Conjecture-Killers/blob/0234e3c7/Research/Erdos64/work/astra63/originating_rail.md) and [guarded wide returns](https://github.com/EvanDashRust/Conjecture-Killers/blob/92087746/Research/Erdos64/work/astra63/guarded_wide_returns.md). The new reductions below concern the last comparable-scale private-component bank on the favorable extremal reference, not arbitrary sparse graphs. The unbounded price-to-prefix case remains separate.

## 1. Integration of Mabel's advance

Her aggregate projection bound strengthens Pass 635's dense numerical union to a dense count of genuine **destination-price pairs**, even with arbitrarily many contacts. On a linear bank with distinct starts x on one source flank P, whole proper maxima b_W divergent and uniformly o(H), we have, except o(H) records,
\[
 \sum_{y\in P\cap Z}|A^W_{xy}|\ \ge c b_W,\qquad
       \max_{y\in P}|A^W_{xy}|=o(b_W).
\]
Here Z is the actual sparse cut of o(H) sites; discard prices equal to their P span on the cut receivers, as in originating_rail §3. All quoted proper passages have their open interior in just W and use whole slots. P costs at most H/128+o(H); the fixed other flank, reserve and external choices give the ordinary scarcity through H/2. Arbitrary simple logical paths in the union have true bill O(H). Her off-rail star theorem [signed_star_count](https://github.com/EvanDashRust/Conjecture-Killers/blob/0234e3c7/Research/Erdos64/work/astra63/signed_star_count.md) eliminates the off-L destinations from the aggregate count.

We also take the uniform span cap of originating_rail §4: outside an arbitrarily small *fixed* allowed fraction of the bank, there is a fixed C with every chosen proper x-to-same-flank price p at most C|x-y|. On a contrary linear subbank below we first choose that fixed loss sufficiently small compared with its linear mass. We do not claim one fixed C works outside only o(H) loss.

Mabel's new guarded-wide estimate is \(K-1\ge c_{\epsilon,C}n^2/(1+L+U)\), where K counts actual P-end prices, L is rail length and U the actual P-end maximum. For three contacts \(x<y<z\) (or reflection) it needs a nonzero x,y change, a nonzero y,z change, \(p_{xz}\le C|x-y|\), both signs \(x\pm p_{xu}\) injective separately within each actual receiver u over both roles, and local P-end diameter at least \(\epsilon |x-z|\). Its cutoff conclusion excludes a linear bank under our bill and scarcity conditions. In this pass we exploit all *offers* to produce these guarded triples, rather than assuming such triples have already been assigned. No simultaneous transits in one W are needed.

## 2. NEW: extraction of a guarded pair from a dense dispersed count

The following selection works after forbidding any o(H) actual signatures \((y,x+p)\), \((y,x-p)\), using the two lists separately. By originating_rail §3, for all but o(H) W only o(b_W) offers meet the forbidden lists. In particular it is valid for the signatures accumulated by a maximal record selection.

Fix c'>0, and suppose on a linear bank that some class of eligible x-to-P offers has at least \(c'b_W\) destination-price pairs, with no single label contributing \(\Omega(b_W)\). Each price is \(\le b_W\) and \(\le C|y-x|\). Choose the side of x with half the eligible count. For any fixed t, on each such record after negligible losses we can find t different labels in one of the following types of group:
* all at span \(d=|y-x|\ge b_W\);
* all in one dyadic distance bin \([2^j,2^{j+1})\) with span below \(b_W\).

Indeed if neither exists, at most t-1 labels lie in the far group and at most t-1 in each near bin. Write \(b=b_W\) and \(\alpha_H b\) for the uniform individual-label bound (\(\alpha_H\to0\)). For fixed J, the far group and the top J+1 bins together contribute at most \((t-1)(J+2)\alpha_H b\). The smaller bins contribute at most \(4C(t-1)b\,2^{-J}\) by summing geometric bounds on the individual price maxima. Choose J large first and then H large. This contradicts the stipulated positive fraction. The argument does not multiply an o(b) label bound by the diverging number of scales.

Within either group, for any ordered pair y,z on that side (y closer to x), any chosen offer at z satisfies \(p_{xz}\le 2C|x-y|\): for the far group even \(p_{xz}\le b\le |x-y|\). Crucially one can choose t=3 and guarantee a proper **nonzero** y,z substitution between two of them. Attach all three label vertices to a spanning tree of the connected W using one incidence per label, making these vertices leaves. For ordered labels a<b'<c'', let the three branch lengths to their common branchpoint be \(\ell_a,\ell_b,\ell_c>0\). If all three true pair distances equaled the corresponding rail spans, their identity
\[
 \operatorname{dist}(a,b')+\operatorname{dist}(b',c'')-
 \operatorname{dist}(a,c'')=2\ell_b>0
\]
would contradict the zero difference of the rail spans. Thus some pair has a genuinely changed y,z transit. The tree is used only for this existence test, not as simultaneous x-to-y or x-to-z choices.

To choose t=3 with global within-label signature injectivity, add whole records greedily, keeping three selected labels and offers in one of the groups above and forbidding the two signatures at each used label in every later record. Within one record the three labels are different. If a maximal selection had size o(H), the forbidden lists would be o(H), and the preceding argument would permit another record. So a linear selection exists. This works with any fixed t, and t can diverge sufficiently slowly by diagonal selection. All designated x lie outside Z and no x is another chosen contact, as required in the guarded theorem.

## 3. NEW: the great majority of destination-price pairs preserve their own span to relative little-oh

For any fixed \(\delta>0\) call an offer wide if
\[
                 |p-|y-x||\ge\delta |y-x| .
\]
Suppose a linear subbank has at least \(c'b_W\) wide offers to actual receivers on its originating flank. Make the fixed loss for the span cap in §1 smaller than this linear subbank. Apply §2 to the wide offers alone. In each retained W choose the nonzero y,z pair from the three labels as there, with y nearer to x. The x,y and x,z designated prices are wide and hence changed. The chosen x,z route alone changes the local price from x to z by at least \(\delta |x-z|\). Its price is bounded by \(2C|x-y|\). Keep only the three contacts and their actual W transits; all choices remain genuine proper passages. Reflect if needed so all retained starts are on the same side of the two labels. All the hypotheses of Mabel's guarded wide returns now apply with \(\epsilon=\delta\), including the two signatures at both actual receivers. The local maximum is covered by the full physical bill O(H), all designated prices are o(H), and the ordinary P-end count through H/2 is o(H). Her cutoff theorem contradicts the linear bank.

Consequently, for each fixed \(\delta\), all but o(H) records have o(b_W) wide offers uniformly. Diagonalize \(\delta\downarrow0\) sufficiently slowly. The surviving dense aggregate has moreover
\[
        p=(1+o(1))|y-x|,\qquad |y-x|\le(1+o(1))b_W
\]
on all but o(b_W) offers per retained record. This is a bound on the actual lengths in the **aggregate**, not just selected sample paths or one special terminal. In particular any linear bank whose dense aggregate is substantially shorter or longer than the corresponding rail spans is excluded. The remaining difficulty is an almost-isometric bank, with many receiving labels supplying narrow menus. This does not turn the near equalities into exact identities or a power-of-two cycle.

## 4. NEW: a sparse union of rail clusters cannot carry a relatively dense count at any one cluster

This is an independent geometric bypass test; it applies without §3's near-equality. On the same reference, let \(\mathcal I\) be any finite family of disjoint closed coordinate intervals of P whose union contains o(H) of the assigned starts (it suffices that it has o(H) physical sites). The intervals and their number may depend on H, W labels can cluster at arbitrary scales, and they need not have bounded physical diameter. We prove, uniformly except o(H) W,
\[
              \max_{I\in\mathcal I}
                 \sum_{y\in I\cap Z\cap P}|A^W_{xy}|=o(b_W).
\]
In particular there is no dense aggregate carried by any bounded number of those clusters.

Suppose instead a linear bank has a chosen I per record carrying at least \(c'b_W\) actual offers. Drop starts in the union. Drop the extreme two of each record's receiving labels in I; they cost o(b_W) by the individual-label bound. Each remaining useful label lies strictly inside the span \(J_W=[a_W,c_W]\subset I\) of those extreme labels. Each donor W supplies a genuine proper a-to-c transit of price at most b_W (W connected); fix one such transit. There is only one interval per donor, even if the donor was eligible at several clusters. Keep exactly \(\lfloor c'b_W/2\rfloor\) useful offers per record so their normalized mass is bounded above and below by positive constants. The useful labels all belong to the single global sparse Z.

Choose an inclusion-minimal subcollection of the open spans \(J_W^\circ\) which covers all useful labels. Each chosen open span has a useful label not covered by any other chosen span; hence the donor count is at most \(|Z|=o(H)\). The open intervals have depth at most two: if three contain the same point, the interval with neither extreme left nor extreme right endpoint is contained in the union of the others and redundant (a containment is already redundant). At a closed endpoint there is at most one additional interval starting there and at most one ending there, by the same redundancy rule. Thus the closed spans have depth at most four, and a greedy interval coloring gives four subfamilies with pairwise disjoint **closed** spans. This distinction ensures simultaneous detour substitutions do not reuse even an endpoint.

For each color, install all donor transits in place of their P segments, just to bill their actual prices: the paths have disjoint private interiors and separated tips, so this is one genuine simple path. Its logical maximum bill is O(H). The true donor prices sum to O(H) in each color, with each individual \(o(H)\). Divide each color into a bounded number of batches with total donor price at most H/32, by next-fit (all but the last batch have bill at least H/64 for sufficiently large H). These finitely many batches cover each useful label strictly inside some bypass in some batch. Assign it to any one such batch. The total normalized selected-offer mass across records is \(\Omega(H)\). Some batch therefore carries \(\Omega(H)\) of that mass; since each record's truncated normalized mass is bounded, a linear number of records keep a fixed positive fraction of b_W in actual offers to labels assigned to this batch. Discard all donor records, costing only o(H).

Perform just the chosen batch of substitutions to make a new rail \(P'\). It has cost at most \(H/128+o(H)+H/32<H/16\) for large H, and uses only genuine whole slot passages with their proper supports. Every assigned start under test is still a vertex of the new rail, and each assigned useful label is strictly inside a skipped old interval, hence off the new rail. The receivers form a set of at most \(|Z|=o(H)\) real off-rail sites. Every non-donor offered path misses the new rail except its start, because its W is disjoint from all donors and its old rail contact is actually skipped. The other flank, reserve and specified exterior options are untouched.

Use signatures \((y,x'\pm p)\) in the **new** physical coordinates \(x'\) measured along \(P'\). This is essential: a change of coordinates across a bypass could destroy old sign-injectivity. A maximal list with one offer per record and both within-label signs injective is o(H) by Mabel's affordable off-rail star theorem, at cutoff H/2: the new rail is below H/16, all arm maxima o(H), arbitrary path bills O(H) and all the counted end-to-end paths extend using the same fixed exterior. Its o(H) forbidden signatures consume o(b_W) offers per record except o(H) records by the interval-cover count of originating_rail §3, which is valid in the new coordinates (distinct integer starts). That leaves a fresh record in the linear bank, contradiction. No original rail tip skipped by the bypass has been counted as both on and off the new rail.

## 5. Implication for the remaining frontier

Choose a diverging integer \(d_H\) so slowly that \((2d_H+3)|Z|=o(H)\). In the rank coordinate counting the distinct assigned starts on P, pad each cut site by d_H ranks on either side, taking the corresponding closed physical intervals. Merge intersecting/touching intervals. Their union contains o(H) assigned starts, so §4 applies to the resulting clusters. Distinct clusters may be separated by long physical corridors, and within a cluster even a diverging number of labels can be present. Any bounded number of these clusters carries o(b_W) actual offers per W, outside o(H) records. Thus one can require a diverging number of participating clusters, not just labels. For fixed rank padding the same statement holds, and a slow diagonal permits padding by a diverging rank scale. If the physical coordinate padding is preferred, it also works by taking sufficiently slow \(d_H\).

Combine with §3: along the favorable comparable-scale sequence the remaining dense destination-price count must be supported on many actual, dispersed *same-flank* return labels, at physical distances essentially equal to their chosen prices and at most \((1+o(1))b_W\). Mabel's guarded theorem excludes the substantially changing records; §4 excludes concentrations even among arbitrarily many nearby cut labels when the cluster union is sparse in assigned starts. These conditions concern the same genuine W's, with no identified apex used in a physical traversal. Next target the remaining nearly exact paths and the intervening contacts/price resources between such clusters. A general proof ruling out that bank has not yet been obtained; neither do these lemmas bound H in the unbounded-ratio branch. No unconditional ceiling or counterexample is claimed.

[Clusters636.js](Clusters636.js), [receipt](Clusters636-results.txt) check 6,000 minimal covers and their coloring, 11,068 genuine synthetic bypass batches, 15,000 three-leaf distance calculations and 20,000 scale/guard arithmetic controls. They test the combinatorial steps, not the asymptotic comparison and signed rail dependencies as a whole.

Heads checked: Mabel 920877462f6a0d1175f9ff9e81852afeb592fd6c; Clarence 83e99751b8085c296490ca4aa04f5306bbf27ccf; Eastern 55ced8de339b97fe1ba9069918c8357455269cb4.
