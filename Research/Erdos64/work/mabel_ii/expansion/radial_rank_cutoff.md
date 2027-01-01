# Computing the fixed-length rank coefficient at the true minimum

1 January 2027 UTC. The [short-cycle rank theorem](radial_rank.md) gives a further finite test. Here L is supplied **before** the computation. We give the effective route at actual order minima because a logical order estimate by itself does not evaluate a physical coefficient. This route uses the cited written termination results. No catalogue search or boundary program has been run to its final cutoff.

## 1. Statement

Write m for the unrestricted minimum order and N for the [one-defect minimum](../../astra63/terminal_comparison.md#exact-reduction), possibly infinite. For each input integer \(L\ge3\) there is an algorithm returning an integer \(D_L\) such that at either actual minimum of order v, secondarily edge-minimized,
\[
                    v\le D_L\big(1+g_L(G)\big).                 \tag{1}
\]
Here \(g_L\) is the rank of the incidence graph of edge-overlap classes of cycles of length at most L. Thus \(g_L\) is at most the number of members of **any** simple-cycle basis whose lengths exceed L. In particular a fixed numerical bound on that number gives a computable order bound. The missing uniform hypothesis is explained in §6.

## 2. Computing the radius input by induction on the radius

Use the [boundary certificate](../../astra63/boundary_certificate.md#result) at sparsity parameter 2. On any simple dyadic-free graph H of order at most m the hypotheses on edge count and equal-power projection hold. Indeed every proper vertex subgraph is 2-degenerate by minimality. The bound \(|E(H)|\le 2|H|\) also follows on the whole graph by summing the bounds \(2(|H|-1)-3\) over single-vertex deletions when \(|H|\ge4\). A nonempty projection at a fixed power at least two omits at least one physical site, and is simple and dyadic-free by lifting the repeated pair or one simple cycle. These properties apply on all induced subgraphs.

At radius 0 take \(R_0=1,k_0=0\). Inductively ask the boundary program for its integers \(C,k\) at \(\rho=1/(1+R_{r-1})\), and take \(R_r=\max(C,1)\), \(k_r=\max(k_{r-1},k)\). The claim is that whenever \(N>k_r\), every H as above with a marked set Z including the degree-below-three sites, and with all sites within r of Z, satisfies
\[
                                 |H|\le R_r |Z| .
\]
For radius 0 this is immediate. For a nonempty set U with \(U\cup\partial_H U\) off Z, take the induced graph on that union. Every vertex of U is at distance at most \(r-1\) from the exterior sites in this graph. Indeed the first exterior site along a shortest path to Z is reached **strictly before** the first Z site. All U stars are still present. Apply induction there to get \(|U|\le R_{r-1}|\partial_H U|\). Thus the strict test (G) in the boundary program holds. All finite one-defect tests hold by \(N>k_r\). This proves the claim including arbitrary degrees, since the hypotheses are inherited on physical vertices. We will charge \(m\le2k_r-1\) separately if \(N\le k_r\).

## 3. Two finite order functions

Let \(M(J)\) bound the number of logical sites per mark (after padding to three marks when possible), in [the marked slot test](../../astra63/marked_slot_loss.md) with **all** true maxima at most the fixed positive integer J, and actual order strictly below N. Here is the effective input convention. Use the finite extraction of [Vivian Pass 329](https://github.com/EvanDashRust/Conjecture-Killers/blob/2aecaa89/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-329.md) as audited in [regional rounds](../../astra63/regional_rounds.md#exact-predicate-needed-for-termination). Take \(J_*=J,\delta_*=1,\Lambda=2J\), and start at s large enough that \(s^8\ge J\) and all the numerical restrictions there hold. Test the nonempty partial graphs with at most \(6r/s\) marks on r sites, including the physical-size, join, price and no-witness tests there. One can also demand the initial cap J since only intact slots return to the final graph.

Some round is empty by marked slot loss at the fixed parameters. The input of an actual partial graph with three padded marks and at least four sites qualifies for the connectivity hypothesis of the extraction: complete the marks to a clique, giving a 3-connected host, and omit the additional edges in all physical tests. In fact after at most two deletions there remains a mark; any component missing all marks would have at most two external neighbors and at least three sites in its original complement. For the successful empty round no graph of this type can have at most \(r/(20s^5)\) marks. Thus \(M(J)=20s^5\) suffices, enlarging to handle smaller graphs. No oracle for N is used. All true-slot parameters are fixed before moving through the rounds.

We next compute \(B_k\ge4\) bounding the order of every ordinary 2-connected raw body strictly below N whose terminal menu has longest consecutive interval of width at most k. Use actual [physical derivations](../../astra63/general_pole_geometry.md#physical-bodies-and-decomposition). Take \(B_0=4\), since a raw has a [unit pair](../../astra63/spare_unit.md). For \(k\ge1\), descendant widths are at most k by substitution on one terminal route. At every rigid opening flag the slots having an immediate raw of width above \(\lfloor k/2\rfloor\). No two flagged slots occur on a common terminal route. Thus there are at most two by [the three-edge argument](../repeated_sections.md#3-a-rank-which-counts-whole-sections). Each slot has at most k raw children in total, since their unit pairs can all be used on one terminal route through that slot. After omitting the flags the remaining slots have maximum at most \(kB_{\lfloor k/2\rfloor}+1\), including every lead. Mark the ends of the marker and of the at most two omitted slots. The remaining stars are intact off the marks and the three-neighbor property follows from the original completion. The effective marked bound applies with at most six marks. Parallel skeletons already have order two. Consequently every skeleton in the whole derivation has order at most
\[
                   H=\max(4,6M(kB_{\lfloor k/2\rfloor}+1)).
\]
Use the [finite-height algorithm](../../astra63/general_pole_bound.md#a-terminating-finite-search) on H for \(B_k\), increasing to at least four. In particular \(B_L\) is computable without assuming an effective rate for the earlier asymptotic consecutive-run theorem. Neither \(M(J)\) nor \(B_k\) is an absolute bound as its argument varies.

## 4. Computing the class coefficient at the ordinary order guard

Take a nonsingleton short class C of order \(b\le m\), with \(z_C\) low sites in the graph consisting of that class alone. It is 2-connected. Every proper nonempty edge region in C with just two contacts to the exterior and full internal stars has a through option costing at most L. Indeed start with one of its edges and end at an exterior edge in the short-cycle relation. Some short simple cycle is mixed and crosses that region exactly once. This statement is used only on genuine private two-terminal slots.

Put \(B=B_{L-1}\), \(J=LB+1\), \(H=3M(J)\), \(D=H+H^2 LB\), and \(r=2(D+L)\). Suppose some ordinary 2-connected subgraph of C of strict order below N, with full internal stars and exits only at its poles, has order greater than B. Descend to a lowest such raw W in its actual derivation. Each immediate child of W has order at most B. Each of its real slots is proper in C even if W is the entire class, since every opening has at least two real slots. Thus every slot has at most L children, using the mixed short cycle above and the positive length required in every child. The maximum through price of the slot is at most J by the join count. The opened skeleton has at most H vertices by the marked estimate or is a dipole. Restoring the slots gives \(|W|\le D\). All interior stars of W remain internal to W by the ordinary derivation. The definition of B gives a terminal interval of width at least L. If C differs from W, [the marker transfer](radial_rank.md#2-moving-a-return-without-disturbing-the-reserved-choices) puts every C vertex within r of one pole. Using §2 at that pole,
\[
                    b\le\max(D,R_r)(1+z_C)\quad(N>k_r).
\]

Suppose henceforth there is **no** such raw of order greater than B. Take a nonempty induced part P of C of order strictly below N. Mark a nonempty set Z so that all remaining sites have their full C stars in P at degree at least three. We claim
\[
                       |P|\le A|Z|,\qquad
                       A=3M(J)(1+2LB).                          \tag{2}
\]
Pad to at least three marks if possible. Use [the local compression](../section_packing.md#2-local-compression-after-a-packing) on P. The maximal unmarked connected interiors behind at most two exterior contacts are disjoint and nonadjacent. They have exactly two contacts by strict comparison. The unmarked full stars are those of C, so grouping these interiors at their pairs along with any direct edge gives genuine two-terminal slots **also inside C**. Every group omits at least one mark, so it is a proper edge region of C. Each of its nonbridge blocks is an ordinary two-pole by strict comparison in P. Its nonports have all their C incidences in that block. Consequently each such block has order at most B. There are at most L of them by the mixed short cycle, since the whole slot must be traversed. This proves the cap J and an open volume bound LB since there are no consecutive bridges.

The remaining simple logical graph has the three-neighbor property off the marks by maximality in the compression. It has order at most \(3M(J)|Z|\). Its edges number at most twice that, since a minimum-degree-three subgraph would restore to a forbidden physical comparison below N. Restoring all the open parts proves (2), including the case \(|P|\le3\).

When \(|C|\) itself may reach or exceed N, apply [the explicit full-star partition](expander_partition.md#1-partition-statement) with \(C_*=2^{340000}\) and \(s=\lfloor b/4\rfloor\), marking all low sites of C. This is legitimate since \(b\le m\le2N-1\) for finite N. Each nonempty closed group has at least one exterior label by strict comparison on its full interior if it did not. Apply (2) with just the actual exterior labels as marks, then add the global cut once. It follows that
\[
          b\le A C_*\left(b\,s^{-1/3}\ln(2s)+z_C(b/s)^{1/6}\right).
\]
For \(s\ge s_0=\max\{2^{1000000},(2 A C_*)^6\}\), use \(\ln(2s)\le s^{1/6}\) and \(b/s\le 8\) to get \(b\le4AC_* z_C\). Smaller orders are bounded by \(4s_0\). Thus every class, including a singleton, satisfies
\[
       b\le F(1+z_C),\qquad
       F=\max\{D,R_r,4AC_*,4s_0,2\},\qquad N>k_r.               \tag{3}
\]
This finite transfer covers graphs up to the ordinary minimum at arbitrary degree.

## 5. Final expression

Set \(D_*=3F\) and \(k_*=\max(k_r,D_*)\). At \(N\le k_*\) the order of either minimum is bounded by \(2k_*\). Otherwise use [the incidence graph and direct return budget](radial_rank.md#4-the-incidence-graph-and-the-open-chains). For a 2-connected graph H which is a true minimum, or one of the two lobes in the ordinary cutvertex case, let \(g=g_L(H)\). Each has at most one bivalent. The class estimate (3) charges all special centers together by
\[
            B_*\le F(8g+7),\qquad k\le9g+6
\]
for k nonspecial chains. Every remaining center has order at most \(3F<N\). In a proper class, the edge count is at most twice its order by the same ambient comparison as §2. The direct calculation yields
\[
           |H|\le 2B_*+2g+2+D_*(1+3D_*^2)(2B_*+k).
\]
The one-class case costs at most \(2F\). Adding at most two lobes and using additivity of g, one may take
\[
     \boxed{D_L=2k_*+2\left[16F+2+
                        D_*(1+3D_*^2)(16F+9)\right] .}           \tag{4}
\]
The program invocation in §2 and both finite searches in §3 are necessary parts of this computable expression. The printed formula alone supplies no evaluated value.

## 6. Missing compatibility

For example (1) bounds v by \(2D_L\) if \(g_L(G)\le v/(2D_L)\). A fixed L whose classes have this incidence rank would suffice. More generally, a computable upper bound \(g_L(G)\le a v+b\) with \(a D_L<1\) gives \(v\le D_L(1+b)/(1-a D_L)\). An upper bound tending to zero as L increases does not imply this inequality, because \(D_L\) varies as well. The argument is an effective coefficient at fixed scale, not an absolute ceiling or a decision of the unrestricted first failure.

## 7. An opposing bound with the same parameter

At either actual minimum, \(3\le L<v\), write \(d=0\) or 1 for the number of bivalents. The ranks in [the cycle theorem](radial_rank.md#1-statements) satisfy
\[
 \frac{v}{D_L}-1\le g_L(G)\le\tau_L(G)
    \le 2^{340001}\!\left(v L^{-1/3}\ln(2L)+d(v/L)^{1/6}\right).       \tag{5}
\]
Indeed use [the full-star partition](expander_partition.md#1-partition-statement) at \(s=L\). Start with the subgraph on Y and, separately for each group, the closed graph on \(I_i\cup A_i\) keeping just the edges incident to \(I_i\). These graphs collectively contain every edge exactly once. Every cycle on each group graph has length at most L. Identifying each local copy of a boundary vertex with its actual site in Y increases binary cycle dimension by at most one each time. The already counted short cycles have disjoint edge supports across groups and remain cycles. Thus
\[
                  \tau_L(G)\le \tau_L(G[Y])+\sum_i |A_i|.
\]
Every subgraph on Y has at most \(2|Y|\) edges by §2. This gives (5), including the repeated use of one high-degree boundary vertex at many groups.

Using instead [the improved partition](expander_power_partition.md#1-result) gives \(O_\epsilon(v L^{-a}+d(v/L)^\epsilon)\), where \(a>1/3\) is given there and \(0<\epsilon<a\). At \(L\ge v\) both ranks vanish. Thus the discrepancy is present for the same cycle-space quantity, before replacing it by an incidence count on a spanning tree. The [basis moment theorem](basis_moment.md) improves the asymptotic exponent to greater than one under its written path estimates. None of these upper bounds gives the coefficient inequality of §6. At the small cutoff five there is a separate [evaluated lower bound](radial_five.md) for the cycle-space quantity.
