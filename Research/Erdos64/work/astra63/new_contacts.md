# Direct contacts to an arbitrary later set of high vertices

Use the [embedded packing assumptions](long_private_returns.md), original cut C and original bare core G on T. A W at w is an original successful hanging component with its actual entry and two label edges. Its size parameter M here is its **longest internal path length**, not its order. Fix K.

Consider a 2-connected induced patch B of order at most K in \(G-T\), with \(v,w\in B,\ v\ne w\), a W at w and a designated edge yv in G. Require that the only G edge at v leaving B is yv. For each other possible entry u (any other site of B having a G edge leaving B), require at least two simple u,v prices and the [access residue condition](access_residues.md) using w. Call an opening a path starting with yv, continuing inside B to w and using the W arm to one of its actual labels in C, of total power-of-two length.

**Theorem.** There are thresholds \(r_i\to\infty\) as slowly as needed and a deletion S of \(o(m)\) sites of G. Let U consist of components of \(G-S\) meeting the surviving T. For **every** later set Y of vertices of G, take any collection of vertex-disjoint patches as above with
\[
                 B\subseteq U-(T\cup Y),\qquad y\in Y,
\]
each having an opening. Repetition of y is allowed. The number of patches with \(M\ge r_i\) is at most \(4|Y|\). Including the smaller W's the total bound is
\[
                  4|Y|+O_K((|Y|+|C|)\log(2+r_i)).                    \tag{1}
\]
All degrees, exit conditions, components W and menus refer to the original core and its attachments. The later set can include T and any of the deleted sites of G. No bound on degrees into Y is needed. This is a bound on disjoint witnesses, not on all individual edges at an arbitrary vertex.

## The initial cut and the sites it removes

Fix first any diverging thresholds. Use the [two-contraction cut](two_contractions.md#one-cut-for-all-bounded-obstructions) for those thresholds to get \(S_0\) with surviving region \(U_0\). In \(U_0\) a center of X-degree at least five cannot have two disjoint qualifying large patches. This holds even without testing for openings. A center of degree at most four has at most four disjoint patches by their different designated neighbors. But none of this pays yet for edges to the removed centers of \(S_0\).

We show that among the patches in \(U_0-T\) with \(y\in S_0\) and an opening, the maximum number of disjoint patches jointly linkable in \(U_0\) to T is \(o(m)\). The argument works regardless of M. Suppose the contrary. Trim the links at their last surviving T sites, then stop at their first subsequent hits of any selected patch, preserving a fixed fraction by bounded patch order as in [bounded entry](bounded_entry.md#proof). No link uses \(S_0\). The entry is different from v by the sole-edge condition. The old W's are disjoint from all patches, approaches and \(S_0\), since their open interiors are off G. Put \(C^*=C\cup S_0\) for the **labels only**. The actual W's and full-star hypotheses do not change.

Here are the checks for applying the [direct-edge opening proof](bounded_entry.md#proof) with \(C^*\). A bounded approach is handled by the [common fold](bounded_patterns.md#a-common-fold-on-an-arbitrary-bounded-pattern) including that approach, B, the direct edge to y and the W. It is immaterial that y used to be a core site. At any bounded price the openings are charged on \(C^*\) by fixed-price projection. Thus take the opening prices \(P_0\to\infty\) and approaches of diverging length, and orient at each power with private tails. If Q is the larger spare-to-label maximum in W then
\[
                         P_0\le Q+K+2 .
\]
The two W labels are on A apart from a negligible family by the private arm bound. A W tail is excluded by the unit and the other W label as in the direct-edge proof. Hence retain y private per power. In this application \(S_0\cap C=\varnothing\), so y cannot be either old W label.

The main prices go along the private stem to u, then along any u,v passage, then to y. The same reference convention as in [fixed differences](fixed_gate_restriction.md#reference-and-physical-alternatives) takes an off-A y to a packing tip using one cheapest reserved route at y, across all powers. It sacrifices at most \(|S_0|\) records. Use x for the source and t for the resulting other main tip. The main maximum p including a possible reference diverges and is at most twice its pre-reference value. Take a common fixed positive difference f. Both tips reach the spare by an access of price \(O(p)\), including alternative paths from the corresponding entry u or v to w. A path inside B from w to its first hit of a longest main passage gives the two side prices with sum at least p and the same translated spare spectrum. The maximal W target is separated from x by at least Q in packing order.

The [main and transition argument](fixed_gate_restriction.md#the-main-and-transition-scales) therefore applies with \(P_0\le Q+K+2\). Within each opening power the t tips are private, and across powers they lie in the same sparse set consisting of the actual on-packing y's and the designated reference tips. In particular the light and outer-bin sums use \(p\gtrsim P_0^{1/3}\) in the polynomial range. The inner-bin overlay uses the actual sparse tip set on the t side and the separation from x on the source side. The high-price proof there uses one fixed reference per off-A endpoint and \(O(\log D)\) occurrences at long scale D, as here. These applications do not assume a successful fold of a new component after removing \(S_0\). They use the selected opening, bounded bare patch, W, private stems and labels only.

Thus on any remaining positive family, at \(P=2^{\lfloor\log_2 p\rfloor}\), \(L=\log_2(2P)\), the prices are nearly neutral as in (2) of [the access proof](access_residues.md#the-two-prices-that-may-be-far-apart), the smaller W maximum dominates P, and \(\log_2 Q=O(L^3)\). There are \(O(L^3)\) opening powers at this scale. Split by them. Each class now has private main tips and private supports, including references. Use [the end-access correction](access_residues.md#correcting-the-end-accesses). From the t side the optional reference and the designated edge merely translate all v,w prices, with t as the only packing visit. From x they are translated u,w prices. Thus condition (1) there applies in its original form, whichever side supplies the changes. Neither use must coexist with its own main rung. The bound \(m/L^7\) per class sums to \(o(m)\) over the dyadic tail even with this extra factor. This proves the asserted rank estimate.

## One further cut suffices

Apply the bounded-footprint argument in \(U_0\) to the **patches alone**, with y omitted. Delete \(o(m)\) further sites \(S_1\) so no tested patch reaching T survives in its entirety. Take \(S=S_0\cup S_1\). A subsequent patch in U has \(y\in S_0\) or \(y\in U_0\), by its designated edge. The first case is excluded by \(S_1\). In the second case use the original star test in \(U_0\), **even when y belongs to \(S_1\)**. Thus at most four disjoint patches of the indicated large size can be charged to any later y. There is no iteration of new exposed boundaries.

For the remaining small W's choose one opening per patch. These have length at most \(K+r_i+3\), since the hanging portion uses the body and its entry and exit edges. Interiors are private off \(Y\cup C\). At each power, two openings on the same pair would close a doubled power. Every cycle of the simple projected graph lifts by that fixed factor. Hereditary linear sparsity therefore costs \(O(|Y|+|C|)\) patches at each power, giving (1).

For example, if a volume scale n with \(n/m\to\infty\) and an upper bound \(s_i=o(n)\) on the later set are given before the construction, choose \(r_i\) so slowly that \((s_i+|C|)\log(2+r_i)=o(n)\). Then the entire count is \(o(n)\). One should not choose these rates from a later, possibly much smaller, region without a uniform lower bound on its order.

## Spending a fixed fraction before taking any local limits

A useful stronger order of choices avoids all rate restrictions on Y. For every fixed \(\eta>0\) one can take a single S of size at most \(\eta m\) so that for every fixed K the total bound in its region U is
\[
                            O_{\eta,K}(|Y|+|C|)                       \tag{2}
\]
eventually, **uniformly over all later sets Y**, including all later cuts. The constants here may depend on the sequence. Only the old stars and the old W's are tested.

Indeed for fixed K and budget \(\eta 2^{-K}\) some *fixed* threshold suffices eventually for the large-body bound simultaneously in Y. If not, take successively larger indices at which the bound is impossible with thresholds \(1,2,\ldots\) and that budget. On this subsequence the diverging-threshold theorem supplies an \(o(m)\) deletion for those very thresholds, a contradiction. This step uses the entire two-cut conclusion. It does not treat a set of size \(\eta m\) as a sparse label set in the opening proof. Use the small-body projection at the fixed threshold. Take the union of the deletions over all K whose starting indices have passed, increasing those indices strictly with K. The budget sums as claimed. The surviving set can only shrink and the estimate for each K was already uniform in Y.

On a [nonlocalizing subsequence](bare_localization.md) with tolerance \(\alpha>0\), take \(\eta<\alpha/4\). Further cuts of \(o(m)\) sites of G are allowed. The resulting accessible region in G still has order \(n\gg m\) in the sense \(n/m\to\infty\), since the missed T and outside boundary together cost at most \(2\eta m+o(m)\). Thus every later choice \(|Y|=o(n)\) pays only \(o(n)\) disjoint violations of any fixed order. In particular a degree cutoff may be chosen **after** this region is known. With uniformly integrable degrees on a retained graph, this also removes the violations locally: take a maximal disjoint family of footprints in that graph. Its union has order \(o(n)\), meets every other such footprint, and each fixed-radius neighborhood of the union still has order \(o(n)\). For transfer to a root uniform in a retained graph of order \(n'\), take \(n'=\Omega(n)\) or reapply (2) with \(|Y|+|C|=o(n')\). The entire bounded connected footprint must be in the retained graph. Neither y nor the W interior needs to be there.

## The remaining restrictions

There is a change-of-entry issue. The test from a specified entry u does not imply the test from every other possible entry. In particular a length-six cycle with an entrance opposite v has no change there. Nor is there a claim about a W *at* v or a failed original component. These are separate from removed high centers. This proof relies on the earlier asymptotic and computational inputs, not a formal proof of the graph assertions.
