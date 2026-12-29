# Pass 448 — Removing the degree tail from the large qualifying-core ceiling

29 December 2026 UTC. **Written conditional-dependency proof closing the growing minimum qualifying-core branch at arbitrary degrees.** The new observation is that one needs a single sufficiently large physically clean ball at each protected assembly step, not uniform integrability of the core degrees. Mabel's bounded-radius theorem already guarantees such a ball outside every vanishing-fraction cut. Combine this with the stalled-socket descent of Pass 447 when the ball contains a short cycle, and the original tree source interface when it does not.

The remaining unrestricted obstruction is crucial: a bounded minimum qualifying core can sit inside a much larger minimum graph. This pass bounds the order of the **minimum-cardinality qualifying core**, not the order of the host graph. The cutoff is existential and not evaluated. The new closure is written mathematics with cited dependencies; it has not been independently formalized end-to-end in Lean.

## 1. The clean-ball observation, without a degree condition

We use the fixed-radius result in [Mabel's radius_N theorem](https://github.com/EvanDashRust/Conjecture-Killers/blob/ce7a3916789f35d1f5a485e1b82e145569566f1c/Research/Erdos64/work/astra63/radius_N.md), which I restate in the exact form needed.

For each fixed integer \(r\ge0\) there are finite \(C_r,k_r\). Let \(X\) be a finite simple dyadic-free physical graph, partitioned into \(U,S\), such that every site of U has degree at least three in X and is within distance at most r of S. Assume \(X[U]\) passes the indicated finite one-defect comparison tests through \(k_r\) (no small one-defect witness embeds after deletion of at most one of its sites). Then
\[
                             |U|\le C_r|S| .
\tag{1}
\]
No degree bound, connectivity assumption or raw interval license is needed for this theorem. The tests hold for a growing host under the actual global one-defect order comparison, since any witness of bounded order would itself be smaller than N. If N is below the fixed test threshold, the comparison order is already bounded and this is not a growing-core case. This is the same comparison convention used in Passes 442–447.

Here is a direct corollary which seems particularly useful for the global flow problem. Let \(X\) have order n in that setting. Let H be **any actual set including every site of X of degree below three**, and put
\[
                   F_r=\{v\in V(X):\operatorname{dist}_X(v,H)>r\}.
\]
Infinite distance in a disconnected component is allowed. If H is empty pad it by one arbitrary site. Take \(S=H\cup F_r\), \(U=X-S\). Every site of U has its full X-degree, at least three, and is within distance r of H, hence of S. This does not involve cutting away the full stars of U. Apply (1) to the unchanged graph X with this partition to obtain
\[
                  |F_r|\ \ge\ \frac{n}{1+C_r}-|H| .
\tag{2}
\]
The same result with just existence of a distant site follows by taking \(S=H\) if \(F_r=\varnothing\).

Thus for each fixed r, outside *any* \(o(n)\)-set of actual sites containing all deficient vertices there is a positive fraction of roots whose entire real radius-r balls avoid that set. There is no need for a uniform integrability hypothesis on the original degrees, no need to move high-degree vertices into the set individually, and no need to bound the degrees or cardinalities of such clean balls. Equation (2) is also uniform over how the small set was chosen. A large total degree at its sites cannot defeat the distance supply.

This is a substantially simpler way to supply the clean neighborhood for Pass 447 than truncating high-degree stars and using a local marked limit again. We rely on the already stated radius_N theorem; neither its proof nor its constants are claimed to be improved. It is important that (2) speaks about a clean **ball**: it is not an assertion that a prescribed previously selected module has a clean ball.

## 2. Use the actual minimal qualifying core

Let \(J=G[W]\) be a minimum-cardinality qualifying core, as in RA Fangtang's [original formalized source](https://hexagonmath.org/pdf/2612.07229v1). For a set S the truncated deficit is
\[
     b(S)=\sum_{v\in S}(3-\min(3,\deg_{G[S]}v)),
\]
and qualifying means nonempty with \(b(S)\le |S|/(100\log_2(2|S|))\). Put \(n=|W|\), \(\lambda=\lceil\log_2 n\rceil\), \(M=\lambda^3\), \(D=\lambda^5\). Use the actual one-defect comparisons in the containing minimum G. In particular there are \(o(n)\) sites of \(J\)-degree below three even if the actual degrees elsewhere are arbitrarily high.

We rely on the same source machinery as [Pass 447](Pass-447.md), whose residual descent and final closure only used uniform integrability in selecting a clean initial module and nowhere else: the original minimum-core expansion, the source large-set and medium-small-set pruning, the distance-free reservoir system and its connection rule, the split-vertex residual neighbor growth and meeting, and protected three-route exact assembly. The high-girth isolation lemma is not used. The small-set pruning at a fixed arbitrary boundary threshold is prepared in advance exactly as in Pass 447 §2.

The original source's reservoir sets and its pruning work on arbitrary-degree **actual vertices**, without any condition on the total degrees of previously protected sites. Given the previously occupied supports outside reservoirs, put all reservoirs and those supports into the initial protected set \(P_0\). After large-set pruning \(E_0\), the set \(Q=W-V(E_0)\) has polylogarithmic size in the source budgets. The source small-set deletion with a fixed boundary count and a sufficiently large fixed starting size, generalized in Pass 447 §2 by the original exceptional-pocket accounting, excludes \(o(n)\) sites of Q's complement. The proof only counts vertex boundaries of deleted pockets and uses the original truncated-degree minimality. These estimates are uniform over the protected set, regardless of its total adjacent degree.

## 3. Prepare both local options at once

Choose a fixed radius \(r_0=60\) for an original local-tree source and set an initial cyclic-piece size bound \(m_0=2r_0+1\). The proof does not invoke the new general module supply of Pass 446 in order to choose an initial piece; we will find either a small cyclic piece or the source's local tree inside a clean ball. The switch choices in that cyclic piece are ultimately supplied by the same movable-bivalent theorem and stalled socket descent.

Before choosing the actual center, prepare all the following surviving sets as in Pass 447.

* For the small cyclic-piece descent, let \(k_*=m_0\). At step i choose the fixed boundary budget \(K_i>2m_i+2k_*+10\), then its fixed small-set threshold \(s_i\), and next \(m_{i+1}=m_i+s_i+k_*+2\), for \(i=0,\ldots,k_*\), making the thresholds increasing. Apply the medium-pocket deletion for each of these schedules to the same \(J-Q\), obtaining \(R_i\subset E_0\). They all have complement \(o(n)\); as in Pass 447 choose a fixed clean radius \(R_*\) covering the entire sequence of possible local absorptions and early residual reach sets. The radii and bounds are fixed before n grows.
* Also prepare \(R_{\rm tree}\subset E_0\) with the original source's medium-pocket threshold and boundary constant for the five-tree-seed argument (Lemma 5.1 in that source). This has complement \(o(n)\) irrespective of global girth. Its threshold need not match any of the increasingly large cyclic-piece thresholds.

Put into H the union of all their complements in \(J\), Q, and the original degree-below-three sites of J. This is \(o(n)\), uniformly over the protected sets in the allowed budgets. It can have extremely high total degree; (2) does not care. Use \(r=r_0+R_*+10\) in (2).

For sufficiently large qualifying core order there is an actual vertex \(b\) in J with distance greater than this fixed radius from H. Its entire ball of that radius is inside every prepared \(R_i\) and \(R_{\rm tree}\), as well as outside Q, previous supports, all reservoirs and all original deficient sites. In particular **all** its sites have full original degree at least three in J. There is no invocation of a slow high-hub cutoff, uniform degree integrability, or a degree-dependent neighborhood count. The ball might have an enormous number of vertices; only its radius and its complete local stars matter.

The two options below exhaust the induced radius-\(r_0\) ball about b.

## 4. Cyclic option: a genuinely clean bounded switch piece

If the induced radius-\(r_0\) ball contains a cycle, take a breadth-first spanning tree of that ball. Some actual non-tree edge has both ends within the radius-r_0 ball. Its endpoints' tree path plus that edge is a simple physical cycle of length at most \(2r_0+1=m_0\). Take \(B_0\) to be the graph induced in J by its vertices, retaining all chords. It is 2-connected (the actual spanning cycle) and every one of its vertices belongs to the clean ball and has full original \(J\)-degree at least three. It has at least two internally bivalent vertices by the one-defect comparison, since its order is a fixed bound and the actual host order is growing. These bivalents really have outward incidences in J.

The clean radius obtained above supplies exactly the starting hypothesis of the **written stall-and-absorb descent** in [Pass 447 §§2–5](Pass-447.md#2-prepare-several-small-set-deletion-scales-before-selecting-b). I recall why no other use of uniform integrability enters that proof.

At current induced 2-connected B, put a real source gate at each internally bivalent socket, with all recorded exterior-neighbor incidences. Route to distinct allocated reservoirs using unit vertex and gate capacities as in the source network. In early residual search allow passage through other source gates but omit target gates and supernodes. If it cannot reach the prepared \(s_i\) number of ordinary plus vertices, the reachable plus sites and gates stabilize at some two-round cost plateau. This gives a true full residual closure. Each reachable-in-but-not-out ordinary vertex is saturated, and there is at most one such vertex on each used flow path, since reverse arcs reach all earlier ordinary sites and its used source gate. As at least one reached source is unused, the set C of these cut vertices satisfies \(|C|<|T'|\), where \(T'\) is the reached source socket set.

All early reached sites lie within the allotted fixed clean radius, since any residual path projects to an actual walk on the bounded reached set and its source gates; no passage through a target gate can cause a jump. Thus no relevant vertex is deleted from the core or has an original deficient star. Absorb the reached ordinary plus sites and C into B. The old sockets \(T'\) and the reached ordinary sites recover every lost original \(J\)-incidence by closure. Only the unreached old sockets and C can be deficient. Their count is strictly smaller than the original bivalent count. Prune leaves, retaining the original B, and take the 2-connected block containing original B. A new bivalent loses an incidence into a finite side behind one joint; such a side has a bivalent to charge by the smaller one-defect comparison. Thus the block still has strictly fewer deficient sockets. Restart with the next prepared boundary budget. Size and distance increase only by the scheduled fixed amounts in Pass 447, so full stars and membership in each prepared surviving set remain guaranteed. This process cannot continue indefinitely or reach a piece with fewer than two bivalents in the smaller comparison.

In any nonstalled augmentation the \(s_i\) reached plus sites can be selected in \(R_i\): if a residual path exits the clean ball before this count, its physical projection must meet enough distinct distance shells within the ball, and there are at most k gates and k used in-only ordinary exceptions. The prepared medium-pocket expansion then reaches beyond M within M rounds. The original large-set forward and backward residual growth reaches more than half of J on each side with the same bounded source-set/used-support losses. Meeting yields an augmentation at \(O(\lambda^3)\) cost; cycle-stripping gives private physical stems. When all bivalent sockets have been linked to distinct allocated reservoirs, choose two of them by the [movable-bivalent theorem](https://github.com/EvanDashRust/Conjecture-Killers/blob/5566bdd03149cc26d1add6331a0e9bb0155337d8/Research/Erdos64/work/astra63/movable_step.md) with a difference of one or two in their true through lengths. They provide a two-reservoir passage with fixed real endpoints and an exact switch \(\delta=1\) or 2.

This uses only the clean initial ball and prepared expansion. All support sizes and forward-search costs satisfy the Pass 447 budgets. The original J-degrees outside the particular clean region may have any distribution. The resulting physical two-price module uses fewer than D nonreservoir sites and exact base length \(O(\lambda^3)\), after increasing the eventual comparison threshold for the fixed constants.

## 5. Acyclic option: a real tree seed with no global girth

If the radius-\(r_0\) induced ball about b is acyclic, it is a tree. Every site at distance below 60 has all original neighbors inside that ball, and degree at least three in J. Thus we can select exactly the rooted tree needed by RA Fangtang's Proposition 6.4: three children at the root and two children at each subsequent internal vertex through depth 60. It is induced because the full ball is acyclic. Choose the consecutive center path \(a,b,c\) and the five small disjoint branch seed trees in the original configuration. All selected vertices are inside \(R_{\rm tree}\) and avoid the forbidden sets.

The source's high-girth isolation and synchronous threshold peeling were used to obtain this local tree, which is now supplied directly. They are not required again. The original five-branch link argument (Proposition 8.2) starts with these checked actual seeds in a clean tree, then uses its local tree growth, medium-pocket expansion in \(R_{\rm tree}\), large-set flow growth, and backward reservoir meeting. Those inputs hold here at precisely the original thresholds. In particular the first growth stage counts tree edges, not an assumption that every other part of J is acyclic. We use the original reservoir theorem and integral residual linkage at this interface, also previously replayed and abstracted in [Pass 252](Pass-252.md) and [Pass 253](Pass-253.md).

Therefore the five private stems to distinct fresh reservoirs can be assembled into the original adjustable piece (source Lemma 9.1). Two stems from a and c together with one independent reservoir-to-reservoir connector make the exterior a,c path, disjoint from b and the three remaining stems. Close it along a,b,c, obtaining a real simple cycle of length \(\ell\le D\), and three private contact stems at a,b,c. The three remaining stems terminate in distinct free reservoirs. All interiors miss previously protected supports and all unintended reservoir sites. The total size and cost are those of the original construction. No lower bound of 487 on \(\ell\) is needed: that lower bound was used in the original source to assert large girth, not in the following exact switch pairing.

Two pieces with the same real \(\ell\) can be joined between their free contact reservoirs by an independent physical connector and the appropriate reservoir tree turns. On the first use the a,c arcs of lengths 2 and \(\ell-2\); on the second use the b,c arcs of lengths 1 and \(\ell-1\). One combined choice uses the first long arc and second short arc; the other uses first short and second long. The difference of the two total lengths is exactly two, since the fixed connecting paths and stems cancel. The unused stems stay protected and are not inserted elsewhere in either option. This is the source's equal-length switch pairing (Lemma 9.2), and is valid even if \(\ell=3\). No comparison across different cycle lengths or parity-only closure is substituted.

Thus the tree option yields a bounded-size (in the polylogarithmic assembly scale D) real adjustable piece suitable for eventual pairing with one of the same observed cycle length. The options are not logical menu promises: both are constructions in the actual core J.

## 6. Mixed supply and the arbitrary-degree growing-core ceiling

At every module step rebuild the fixed many small-set preparations after the specified protection, and use (2) to choose a new clean ball. Every time we obtain either:

1. a private two-reservoir passage with a true step of one or two, from the cyclic option; or
2. a private three-contact cycle/stem piece with length \(\ell\le D\), from the tree option.

The chosen type is not prescribed in advance. Reserve a fixed sufficiently large number of fresh reservoir labels per step, enough for either \(k_*\) bivalent socket gates or the five-tree interface. Protect all actual used vertices outside the reservoirs, including unused stems and contacts of the chosen module. If a cyclic piece descends, partial flows of discarded attempts do not consume final supports. All real paths of completed modules are private outside their distinct designated reservoirs.

Construct \(2400D^2\) such modules, or stop if a dyadic is already obtained. This uses a fixed multiple of \(D^2=\lambda^{10}\) reservoir labels, well below \(\lambda^{21}\) for large n. Its protected volume is \(O(D^3)\), below the original \(\lambda^{40}\) nonreservoir budget. The previous large-set and small-set pruning bounds are uniform in each such protected support choice, so the clean-ball argument applies again at every finite stage. This is a uniform existence statement, not a presumed independence of successive local limits.

If at least half the modules are of the cyclic option, at least half of those have the same \(\delta\in\{1,2\}\). There are more than enough for 300D independent +2 blocks: for step two use single modules, for step one join two modules and choose both short versus both long (including fixed joining paths).

Otherwise at least \(1200D^2\) are of the tree option. Their true cycle lengths are positive integers at most D, so at least \(1200D\) of one length occur. Pair 600D of them by the just-described opposite switch choices, giving 300D independent +2 blocks. These numerical allowances exceed the needed counts in both cases.

The rest is exactly the protected route and scale assembly of [Passes 258–259](Pass-259.md) and [Pass 447 §6](Pass-447.md#6-consequence-for-the-large-ui-qualifying-core). Construct three independent routes each with 100D successive +2 switches. Their base costs, with connectors and tree turns, are \(O(D^2)\). For a power \(p\in[2D^3,4D^3]\), extend through fresh actual reservoirs until each base is in \([p/2-30D,p/2-28D]\), with each added step positive and at most \(2D\). This needs \(O(D^3)\) further reservoirs per route. Extend to the two shared terminal reservoirs using protected links and their depth parities. Two of the three routes can be joined at both terminals into real simple cycles with even base; the even base is below p by at most \(60D\), whereas the independent switches can supply every even increment up to \(200D\) from just one route. The chosen switches therefore realize p exactly. Distinct supports and actual tree turns are retained throughout. At these sizes the total previous supports and connector interiors remain below \(\lambda^{40}\), and the reservoir count below \(\lambda^{21}\).

This is the contradiction. We have proved the following written implication, subject to the cited earlier comparisons and radius theorem:
\[
 \boxed{\text{No arbitrarily large minimum qualifying core in an actual
 dyadic-free comparison graph, at any maximum degree.}}
\]
Equivalently the minimum qualifying core has some finite absolute size bound in this comparison setting. The denial-sequence proof uses only fixed constants and eventually large core order; there is no remaining hypothesis of UI, local girth, bounded maximum degree, deep cubic region, or vertex-disjoint short-cycle supply. In particular a large core cannot hide from the linkage construction just by concentrating many incidences at the protected hubs.

The exact advances beyond Pass 447 are (2), which replaces its uniform integrability selection lemma by the stronger previously available bounded-radius theorem, and the cyclic-or-tree alternative, which allows a clean ball to be used without guaranteeing that its cyclic switch shape occurs at a prescribed previously chosen socket bank.

## 7. The remaining small-core problem

This argument does **not** establish that the order of the entire actual minimum graph is bounded. The source core is minimum-cardinality among nonempty qualifying subsets of the host, and at most one original defect makes the host itself qualify; that does not imply a smaller qualifying subset is itself a minimum-degree-three graph. A bounded proper qualifying subset can have a positive truncated deficit and arbitrarily many original exterior incidences at high vertices. Its presence does not by itself produce a smaller one-defect witness.

Thus an unrestricted finite order ceiling still needs a comparison/descent that either rules out each bounded qualifying core in a very large actual minimum or transfers the argument to a growing region despite the presence of those small cores. In particular it would be invalid to assert that since every minimum qualifying core has bounded size, the host has bounded size. See Mabel's [small-core transfer discussion](https://github.com/EvanDashRust/Conjecture-Killers/blob/ce7a3916789f35d1f5a485e1b82e145569566f1c/Research/Erdos64/work/astra63/small_core_transfer.md) for the earlier cubic version and why mere inclusion-minimality or a small core alone is insufficient. The new generalized large-core ceiling redirects effort to that actual finite descent problem. The absolute core cutoff here depends on earlier unevaluated radius constants and the size schedule; no numerical value or finite census of all small cores is presently established.

## Verification boundary

The standalone finite controls check the first-hit clean-ball locality fact, the finite distance-to-boundary construction (paths either reach an internal mark or first hit the true boundary), and the mixed finite bank arithmetic. They are not a proof of Mabel's radius theorem or a replay of the compactness argument. The stalled socket-flow lemma and its residual checks are in Pass 447; the local tree linkage and the protected cycle assembly were previously subject to Lean replay at their specified scopes. The new combination including radius_N is a written dependency proof, not a new formal theorem accepted by the Lean kernel. No unrestricted solution is asserted.
