# Pass 294 — Full mixed-price pure triangle-strip ceiling via fan runs

27 December 2026 UTC. **Unrestricted Erdős #64 remains open.** This pass removes the all-nonbare requirement in [Pass 293](Pass-293.md) for the pure simple edge-saturated quotient (Q2=Q=G). Its point is that a whole strip can be broken into bounded genuine two-defect bodies with no ordinary connector cost between them, even when individual edges are bare. The bounded-feedback theorem of Pass 286 controls the only obstruction to choosing such small bodies: a very long run of triangles about one fixed vertex. The resulting upper bound is computable at a fixed child order bound h, conditional on the earlier written comparison and marked-law inputs. Its feedback constant is not numerically evaluated. Contracted-component and nonsaturated quotients remain open.

Mabel independently published a substantially stronger general qualitative **logical-distance** detour theorem during this pass; §6 records its scope and a cross-check against the strip result.

## 1. True triangle strips and whole fan runs

Use the original opened rigid logical torso G=R-st and its complete private real slots, with fixed ordinary child order <=h. Work below the actual one-defect minimum N, or with the explicit finite-comparison hypotheses of the cited results. A pure triangle strip is any actual subgraph that is a chain of distinct triangles, each new triangle sharing an exposed edge and introducing exactly one new vertex, with no two consecutive shared edges equal. The full pure simple saturated case from Pass 293 has exactly this form, its private first and last vertices being the genuine marker endpoints. We use only its selected actual logical edges and their whole real expansions. An external return is a genuine physical path avoiding the strip interior, not the virtual marker.

For m>=2 triangles T_1,...,T_m, start with the two exposed vertices of T_1 and label them left and right. For each T_i, 2<=i<m, the new vertex replaces one of these two vertices in the next exposed edge; keep the labels on their positions. Record the moving side at each such step. The final triangle has no next exposed edge, and need not be assigned a move. A run is a maximal consecutive sequence of the same moving side. If a run contains r steps, its r triangles form a fan about the stationary vertex, with a rim path on r+1 vertices. Their beginning and ending rim vertices each have degree two in the fan, and all others have degree at least three for r>=2. Adding a **virtual** edge between the two rim ends gives a wheel, which is simple 3-connected, also for r=2 when it is K4. Deleting its hub and one rim vertex leaves a forest.

Every such fan, expanded using the real slots of the original graph, is itself a connected dyadic-free graph below N. Each nonterminal logical anchor has at least its logical degree in the expansion, all child internal vertices are full, and the only possible bivalents are the two ends. At the actual minimum both must indeed be bivalent: if either is full, the fan expansion itself violates the one-defect comparison at order below N. This argument also applies to every consecutive triangle substrip of length at least two. The fan's virtual marker is used solely for the rigid-torso hypothesis, never as a physical return.

Apply [Pass 286, §3](Pass-286.md) to this fan wheel with feedback set size at most two. Its fixed-h hypotheses persist: the ordinary pieces, their margins and power openings, and hereditary physical projection sparsity are unchanged when a selection of actual slots is retained. The earlier theorem explicitly permits arbitrary vertex degrees and arbitrary serial counts in individual slots; the preceding small-comparison tests are licensed by the actual N, or if N is below its required finite threshold that already supplies a separate finite order alternative. Let F(h,A) denote the computable feedback-set ratio constant C of that pass for hereditary sparsity A (A=2 is available at the actual minimum), and let K_FB denote its finite comparison threshold. We obtain

    r+2 <= 4 F(h,A)       for every run of length r>=2.

Thus one may fix the integer

    R0 = max(1,ceil(4 F(h,A)))

as a bound on the length of every run. This is an application of the effective but unevaluated marked-law/finite-certificate consequence of Pass 286, not a new numerical solution to that program. In a fixed-comparison formulation the same required tests must be separately imposed. The endpoint damage in the selected original subgraph is not being ignored: after capping the *logical* fan it has precisely the legitimate two-port physical structure the theorem assumes.

## 2. Whole two-defect substrips with zero connector cost

The following is purely combinatorial and allows arbitrarily mixed edge menus.

If a block of at least two triangles ends at the last triangle T_j of a run, its private right-in-the-order terminal v is the new vertex introduced by T_j. Suppose at least two more runs follow. In the very next run the **other** exposed position moves repeatedly, so v remains stationary and the other endpoint of the last exposed edge is replaced. In the first triangle T_k of the run after that, v is replaced. Thus T_k has v as its first private vertex when it starts a new block of at least two triangles. All other vertices of T_k and of the succeeding block are new relative to the original block: the only vertex from the earlier exposed edge that can remain is v. Any vertex not in that exposed edge was already retired and cannot reappear, by the triangle-strip construction.

Therefore a block ending at T_j and a later block starting at T_k meet in **exactly the common terminal v**. All physical slot interiors remain private, and no connector edge is required to concatenate independent simple terminal paths from the two blocks. The skipped entire run need not be traversed or paid for. It is not a free virtual edge: we have retained the same actual anchor as the junction.

Here is a uniform partition rule. With q runs:

* For q<=2 use the whole strip as one block.
* For q>=3 use T_1 through the end of run 1 as the first block. Skip run 2; the second block starts at the first triangle of run 3.
* Whenever a block starts at run j and at least run j+3 exists, end it at the last triangle of run j+1, skip run j+2, and start the next block at run j+3.
* Otherwise take the rest of the strip through T_m as the final block.

Each retained block has at least two triangles, including the first and last (the last includes T_m). It contains at most 3R0+1 triangles. Each skipped gap consists of one run of length <=R0. Consecutive blocks meet only in their common prescribed terminal, and nonconsecutive ones are disjoint, since retired vertices never reappear. The first terminal is the original private first vertex s; the last is the original private last vertex t. Write k for the number of retained blocks. Counting triangles gives

    m <= k(4R0+1).                                        (1)

This inequality does not assume the skipped runs have a small total share. It charges them explicitly.

Each expanded retained block is a connected actual subgraph of order below N with exactly two bivalent terminals and full other vertices, by the same degree test as §1. All choices of one simple terminal path per retained block concatenate to one actual simple s,t path in the original strip, since the block supports intersect just at the specified terminal. This is stronger than a hull of possible lengths: all independent selections from their complete menus are available. No menu comparison between unrelated folded labels is involved.

## 3. Uniform terminal prices of the blocks

In the fixed-child model define T=3h²+1 and K0=hT+1 as in Passes 285–286. On any logical triangle, the sum of child counts of slots with at least T children is strictly below K0 times the number of short slots if there is a long slot. Thus each long slot on a triangle has fewer than 2K0 children; every short slot has fewer than T. Every edge of the strip lies in a triangle. Since a child has maximum path length <=h-1 and the paid joins contribute at most l+1 for l children, set

    W=2hK0+1

as a uniform bound on the maximum real price of any individual strip slot, exactly as in Pass 293. This step does not require all slots nonbare or count them by density.

Each retained block has at most 3R0+3 logical sites and at most 6R0+3 logical edges. Any simple physical path between two anchors traverses complete slots (private interiors with no other exits), with a simple logical projection. Its price is therefore bounded by (3R0+2)W; it suffices to take the conservative integer bound

    H=(6R0+6)W.

All retained block terminal menus have maximum <=H. This is a price bound, not an assertion that the full physical block order equals H. All of these menus have two consecutive prices by the principal [unit change theorem](https://github.com/EvanDashRust/Conjecture-Killers/blob/f0733b89a010e36f42c5268c2c924af20e71a73b/Research/Erdos64/work/astra63/unit_passage.md#two-terminal-consequence). The principal [third margin](https://github.com/EvanDashRust/Conjecture-Killers/blob/f0733b89a010e36f42c5268c2c924af20e71a73b/Research/Erdos64/work/astra63/third_margin.md) for two bivalent terminals gives

    b_i-2d_i >= 3

for the individual physical minimum d_i and maximum b_i in block i. These inputs apply to the whole physical substrip body, regardless of how many of its edges are bare. They are the same written/computer-assisted dependencies used earlier; there is no new Lean claim here.

## 4. A linear surplus interval and an upper ceiling

If k>=H, select a consecutive pair in each of H block menus. Their independent sums seed an integer interval of width H. Relative to taking the full extremes in those menus, the loss at each endpoint is at most H². Absorb each of the remaining full block menus by its two extremes: each jump is at most H, so the translated intervals overlap or touch. The global summed physical s,t menu contains an interval I whose endpoint surplus obeys

    max I - 2 min I >= sum_i(b_i-2d_i)-3H²
                     >= 3k-3H²
                     >= 3m/(4R0+1)-3H².                   (2)

This is a **linear lower estimate** for one real terminal-length interval in any sufficiently long genuine pure triangle strip of the selected type, including ones sitting inside a nonsaturated torso. The first/last ends of the strip are genuine anchors and every path lifted here is in the original strip, without any virtual connector.

Suppose a true fixed exterior return of length rho joins those ends and avoids the strip interior. Then I+rho is a consecutive interval of real simple cycle lengths. Its excess is at least 3k-3H²-rho. If that is nonnegative it contains a dyadic >=4 (the cycles have length at least three). Thus a dyadic-free candidate satisfies

    k < H²+ceil(rho/3)

whenever rho>=1; this inequality is automatic for k<H since H>=1. Equivalently a convenient slightly weaker integer statement is

    m <= (4R0+1)(H²+rho+1).                               (3)

For an actual root with genuine defect q deleted, rho=2. In the full pure simple saturated case Q2=Q=G, a=m+2, so

    a <= (4R0+1)(H²+3)+2,
    |H_min| <= C0[(4R0+1)(H²+3)+2]+1,

where C0 is the explicit expanded physical volume constant of Pass 286. If N falls below the required comparison threshold K_FB, that is already a separate finite bound; one may enlarge the displayed physical-order bound by that threshold. This is a computable fixed-h bound for **all** pure saturated triangle strips, including arbitrary mixtures of bare and nonbare links. The all-nonbare requirement of Pass 293 §5 is no longer needed in this pure branch. The feedback-set constant F and its comparison threshold are computable through the earlier finite certificate but unevaluated, so this is not a numerical value for h, nor a universal ceiling.

Even away from the root, if a pure actual strip inside a larger body has length m, any genuine exterior return disjoint from that strip must pay at least

    rho > 3m/(4R0+1)-3H²

when k>=H (for k<H the strip is itself bounded by (1)). Equation (2) gives the exact basis for this local price obstruction; one must not assume a short exterior return exists.

## 5. Scope and the two-contraction obstruction

The result does not treat every saturated Q2. If Q2 is obtained by contracting nonpositive trees or doubled trees, a common *quotient* vertex between two strip blocks can hide different real anchors, and a full projected fan can have a large internal center tree. The wheel feedback set and the zero connector bill then cannot simply be imposed on the physical expansion. Specifically the two adjacent block terminal contacts need not be the same actual site. Pass 292's suppression comparison and the exact menu budgets might permit a further lifting theorem, but additional proof is required. Nor are all nonsaturated Q2 graphs triangle strips. Arbitrarily large triangle clusters can coexist with nontriangle regions; their possible short genuine returns remain to be controlled.

There is, however, a useful exact consequence of the local comparison for general Q2 that guides this continuation. In **any** selected consecutive triangle strip in Q2 of at least two triangles, if its two bivalent ends attach their selected single edges at distinct nodes of their respective doubled-tree components in Q, then keeping the appropriate doubled paths makes that end full. Indeed both copies of every retained doubled edge are included, and each end of a nontrivial doubled path gains the exterior single incidence. All selected internal Q2 sites already lift to full nodes by Pass 292 §4. Thus if even one of the two strip ends has its selected edges at distinct Q nodes, the lifted subgraph of Q has at most one bivalent, forbidden. Hence at each end **the two selected external single slots must meet the same Q node**. This does not yet say they meet the same original anchor in its F-tree, nor that the adjacent block's two selected slots meet that very Q node. It specifies the residual contact problem exactly.

## 6. Independent progress from Mabel

The latest principal head is [75d5a84](https://github.com/EvanDashRust/Conjecture-Killers/commit/75d5a849d9f67e4fe4a742a94b730ad6064f8a14). Its new [logical saturation theorem](https://github.com/EvanDashRust/Conjecture-Killers/blob/75d5a849d9f67e4fe4a742a94b730ad6064f8a14/Research/Erdos64/work/astra63/logical_saturation.md) states that, for fixed true-slot constants and subgraphs with at most C d^(1-epsilon) damaged logical sites, as logical terminal distance d grows, the greatest **physical** terminal price b satisfies b/d tending to infinity. It extends the existing extremal-mesh proof to logical distance with true physical prices. The supporting [logical split](https://github.com/EvanDashRust/Conjecture-Killers/blob/75d5a849d9f67e4fe4a742a94b730ad6064f8a14/Research/Erdos64/work/astra63/logical_geodesic_split.md) carefully clips only designated expensive slots for localization while preserving the physical graph, and controls pooled bills in logical coordinates; the [two-metric mesh](https://github.com/EvanDashRust/Conjecture-Killers/blob/75d5a849d9f67e4fe4a742a94b730ad6064f8a14/Research/Erdos64/work/astra63/logical_extremal_mesh.md) retains simultaneous physical choices and a genuine return in the successful fold. The final argument pays that return, rather than squeezing a virtual marker into a cycle. These are substantial written general-case developments, not an independently replayed full proof here.

This also cross-checks the pure strip bound qualitatively: with bounded run lengths, any vertex survives at most R0+2 consecutive triangles, since it is replaced on the next move of its own side. Along every logical edge the introduction indices differ by at most R0+2. Hence the distance between the private first and last ends grows at least proportionally to m/(R0+2). Physical maximum price is at most W(m+1). In the full pure root the only damaged logical sites relative to the original R are its two marker endpoints. Thus an unbounded sequence of such roots would give a bounded b/d ratio, contradicting the new principal theorem under its growing-sequence premises. Our block proof additionally gives the computable fixed-h bound in terms of the earlier feedback certificate, a genuine interval, and an explicit price charge for external returns.

The principal result does not equate logical shortest distance with physical shortest price and supplies no quantitative rate at a particular finite minimum. It does not settle the general upper order bound: short logical diameter and long expensive physical slots can still obstruct direct use of the ratio. It is important progress toward the upper vise, not a closure announcement. Clarence remains [83e9975](https://github.com/EvanDashRust/Conjecture-Killers/commit/83e99751b8085c296490ca4aa04f5306bbf27ccf).

## 7. Exact finite combinatorial controls

The independent [control](Pass294Control.js) and [receipt](Pass294Control.log) generate every binary strip movement sequence through 17 triangles, 65,535 strips total. They check each retained block's exact two bivalent endpoints, privacy of all blocks, shared-terminal identity at every concatenation, the skipped-run and whole-order inequalities, and the 3-connectivity of all nontrivial fan wheel caps by two-vertex deletion. The checks cover 207,529 retained blocks and 229,376 wheel caps. These are exact tests of the structural construction, not a bounded counterexample census or a formal Lean certification of the inherited physical margin or marked feedback theorem. No collaborator script was run.

The next task is the contact lifting issue in §5 and the unrestricted nonsaturated torso. The pure mixed triangle-strip obstacle is retired only under fixed h and the stated comparison inputs.
