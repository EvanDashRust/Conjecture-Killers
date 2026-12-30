# Pass 527 — Proportional quotas and a second target bank inside rank-one regions

30 December 2026 UTC. Mabel's new [shared boundary theorem](https://github.com/EvanDashRust/Conjecture-Killers/blob/7868be9db3f3d0d49ded008fea8b1ced0653d616/Research/Erdos64/work/astra63/shared_boundary.md) removes the repeated-boundary charge left in Pass 525. Her [occupied hubs](https://github.com/EvanDashRust/Conjecture-Killers/blob/7868be9db3f3d0d49ded008fea8b1ced0653d616/Research/Erdos64/work/astra63/occupied_hubs.md) also converts the matching-of-adjustable-returns alternative into repeated occupied-site receivers, with the separated-component geometry in its §§2–4. We strengthen the access quotas specifically in that geometry, then address the low-access-rank escape: a target that can only be linked once to the arm forces another layer of actual targets behind its one-vertex gate, unless the external label budget is large. No general upper ceiling follows yet.

## 1. Arbitrary-price records living in separate physical regions

Use the dyadic-free graph G of order at most the one-defect minimum and the actual full-star cut assumptions of shared_boundary. Let B be a nonempty protected set containing all deficient sites and let \(h=|B|\). Fix \(L\ge4\), a global maximum-cardinality cycle packing at threshold L in \(G-X\), where X⊆B contains all deficiencies, and the constants \(R=4D(L)(K+1)\), \(B(L)\) in Mabel's theorem. The packing stays fixed throughout this section. Call its members of length at most R short.

Allow the following **separate-region geometry**, which includes the distinct components of occupied_hubs. For record i choose a private set \(C_i\) of gate sites outside B, and a component \(U_i\) of \(G-(B\cup C_i)\). The units \(U_i\cup C_i\) are pairwise disjoint. The original record \(P_i\) is a simple path of length \(p_i\ge T\) with distinct ends in B and open interior in \(U_i\cup C_i\). All its non-gate open sites lie in U_i. Each gate is charged once. The special case \(C_i=\varnothing\) is a separate component of \(G-B\) with one long arm. We allow **some gates to be internally traversed** by the original record. They will be retained as actual path sites, not identified with a free label at someone else's position.

Choose in each unit an arbitrary reserve \(D_i\subseteq U_i\), including permission to reserve original record sites. Write \(d_i=|D_i|\), \(c_i=|C_i|\). In \(U_i-D_i\), take the surviving sites of \(P_i\) there as source, and the short packing members wholly in \(U_i-D_i\) as capacity-one targets. Let \(f_i\) be the maximum number of vertex-disjoint accesses from these sources to different targets. Targets can meet the source. The accesses may be trivial; otherwise they have no internal hits on the source or any of the target cycles. In the vertex-split flow, prohibit entering a source and leaving a target, with capacity one per site and target group. No access in one unit can intersect another unit's access. All reserves are avoided, and no external B label is used as an interior or shortcut.

**Proportional quota theorem.** With a constant \(\Lambda(L)=2^{O(L^a)}\) and the absolute positive margin \(\eta\) from the shared-boundary price theorem, partition B into disjoint parts of size at most \(\lfloor\eta T/4\rfloor\), each either a singleton or a consecutive part of an actual available source path (after separating all reused labels, protected X sites and path breaks). All record endpoints are in these parts; except for singleton reused labels they are distinct. Let \(\pi\) be the number of parts. Assume T large enough that this bin size is positive.

Then
\[
 \#\left\{i:1+c_i+d_i+R f_i\le\frac{\eta p_i}{4\Lambda(L)}\right\}
       \ \le\ \pi+\frac{4\Lambda(L)h}{\eta T}.                    \tag{1}
\]
In particular on the units satisfying \(1+c_i+d_i\le\eta p_i/(8\Lambda(L))\), all but the stated number satisfy
\[
                         f_i>\frac{\eta p_i}{8\Lambda(L) R}.    \tag{2}
\]
This is one simultaneous family of **individual quotas proportional to the actual length of each record**, however unequal the lengths are. It does not need a dyadic price decomposition or a ratio between the largest and smallest arm price. The crucial separation assumption is explicit; (2) does not follow merely from disjoint record interiors in a common off-B component.

If B consists of an original source A of length m, t actual path/cycle fragments and additional protected/reused labels as in occupied_hubs, the singleton and bin partition gives \(\pi=O(m/T+s_0)\) with \(s_0=t+|X|+|Y|\) as in Pass 525. If every label is to be protected, simply use \(\pi=h\). Unused B labels are allowed.

## 2. Proof: separate minima, one boundary bill

For each i a minimum access cut pays f_i either in individual vertices or in target groups. Delete the former and every site of the latter (at most R per cut group), obtaining \(Q_i\subset U_i-D_i\) of size at most \(R f_i\). In the surviving graph every component touching a remaining open path site misses every original short packing member wholly in that component. Indeed the latter would have been an available target before the cut, and a path to it can be trimmed at the first target and the last actual source before that, contradicting the minimum cut. This argument covers a trivial access at a shared source/target site. A target intersecting one of the enlarged cut's sites is not counted as a whole member in a component. No global target deletion is silently made.

For **any subfamily I** enlarge the cut just by its own gates, reserves, and minimum cuts:
\[
     B_I=B\cup\bigcup_{i\in I}(C_i\cup D_i\cup Q_i).
\]
Use the union of components off \(B_I\) that meet the original open records of I. They lie in the selected \(U_i\)'s, and contain zero whole short members. Cut each original path at all encountered sites of \(B_I\), reserving its singleton sites and fixed incident edges. At most \(\sum_{i\in I}(c_i+d_i+Rf_i)\) additional pieces and twice that many fixed-edge contributions occur, up to the constant initial terminal cost per record. By shared_boundary §2 at the enlarged cut, simultaneous local pricing followed by concatenation gives actual length intervals with signed cost
\[
   2l_i-u_i\le-\eta p_i+e_i,\qquad
   \sum_{i\in I}e_i\le
      \Lambda(L)\left[h+\sum_{i\in I}(1+c_i+d_i+R f_i)\right].  \tag{3}
\]
Increase the absolute constant in \(\Lambda\) to cover those fragments and retained edges. The cut theorem is applied in the actual graph and never assigns a price to an artificial joining edge. Each new path retains its original ends, stays in the same separate unit, does not hit B internally, and preserves cut sites as specified. Gate sites are used only in their own record.

Ordinarily the intervals obtained from a shared cut might depend on the family. Here independence of the separate units lets us eliminate that dependence entirely. For each i define \(\epsilon_i\) to be the smallest possible nonnegative error \( \max(0,2l-u+\eta p_i)\) for an actual attainable interval at the original ends in its own unit. We may additionally require the fixed cut-site passages above, since those are local and do not depend on the subfamily. The minimum exists in the finite graph (the original path as a singleton interval suffices). Minima can be realized simultaneously because the units are disjoint off B.

Thus (3) holds for these **same individual numbers** for every subfamily I. Put
\[
     w_i=\epsilon_i-\Lambda(L)(1+c_i+d_i+R f_i).
\]
Take the subfamily of positive \(w_i\). We obtain
\[
                        \sum_i (w_i)_+\le\Lambda(L)h.           \tag{4}
\]
The records with \(w_i>\eta p_i/4\) have total original length at most \(4\Lambda(L)h/\eta\), so at most the second term of (1) have \(p_i\ge T\). Every other under-served record in (1) has error at most \(\eta p_i/2\) and hence an actual interval of signed cost at most \(-\eta p_i/2\).

Project these under-served records onto the chosen parts of B. Any simple projected circuit, including a loop or pair of parallel edges, uses one actual path turn of length at most \(\lfloor\eta T/4\rfloor\) in each visited nonsingleton part and a zero turn in a singleton. Its distinct private intervals have total negative signed cost after adding these turns. The interval is realized by one simple actual cycle and contains a power of two at least four (its least realizable length is at least three). This is impossible. Thus the projected multigraph is a forest, and the remaining under-served count is at most \(\pi\). This proves (1) and (2).

Equation (4) is the extra point: the positive residual price errors of the **whole separated bank** have just one boundary bill. The possible large prices themselves no longer force a shared error to be allocated unfairly to small arms. It is specific to separate units, and we do not interchange minima across interacting components.

## 3. Robust late contacts, with the old short options reserved

For the original distinct-component occupied arms set \(C_i=\varnothing\). Suppose \(p_i\) is one of their designated long actual choices. In addition to arbitrary forbidden supports, reserve their first and last \(r_i=\lfloor\eta p_i/(64\Lambda(L))\rfloor\) open sites on this choice. If the union of the open supports of the two old short switch choices has at most \(\eta p_i/(32\Lambda(L))\) sites, reserve those as well. For sufficiently large \(p_i\) the total reserve plus one is below the allowance in (2). This is precisely the regime of a sufficiently large separation between the long option and the original short supports; we do not assert it for all records.

Consequently for all but \(O(m/T+s_0+\Lambda(L)h/T)\) such arms, the target quota holds with every target and access missing **both old short switch supports** and the two protected end portions. The target may meet the remaining middle sites of the prescribed long choice. Each individual target accessed this way admits an approach from either original end, of length at least \(r_i\): concatenate the corresponding initial or final path portion with the access, truncating at its first hit of the target. The target avoids the reserved end portions, and the access avoids every original path site except for its indicated source. Both end approaches are statements of availability; they need not be private from each other, since the same access may be shared.

There is a useful exact distinction for the next step. In a unit, let the *contact rank* of an accessed target be its maximum number of disjoint vertex-to-vertex links to the surviving original path sites, with all reserves and external B removed. If it has rank at least two, choose two disjoint links and trim to their first target contact and last source contact. Any link whose target contact lies on the original path can be replaced by the trivial contact without losing disjointness. Thus nontrivial links have other ends off the path. Start one approach from the first original end up to the earlier source tip, and the other from the last end back to the later source tip. Stop either at an earlier first target contact if necessary. These path portions are disjoint, both of length at least \(r_i\) before the access completes, and the target endpoints are different. The two actual target arcs between those endpoints are both valid passages; in particular the longer yields a return of length at least \(2r_i+|T_i|/2\) between the old ends. These two approaches and arc concatenation remain valid when a target has additional old contacts, since each approach stops on its first target hit. A target with opposite contacts in an even cycle need not give a unit or two-unit switch; we do not claim that it does.

Selecting **one** such rank-at-least-two target per unit gives simultaneous two-sided physical witnesses in those separate units. Thus the high-rank alternative really provides two-contact routing, not just a contact count. We do not use these choices simultaneously with the following low-rank constructions in the same unit.

## 4. Rank-one targets force separate regions and long different-label returns

Take any family of the jointly disjoint accessed short targets supplied in (2), in the original separated component setting. Let \(B'=B\cup\bigcup D_i\). For this section also use the actual 3-connected host assumption of occupied_hubs: all sites of G losing host incidences belong to B. In particular complete-star continuation in G is valid until reaching a protected label, and the host minus one vertex is 2-connected. Assume at least two distinct labels in B'. This is automatic with the original distinct arm endpoints.

For each accessed target \(T_j\) of contact rank one in its own unit in \(G-B'\) to the surviving original path sites, choose a minimum separator consisting of one vertex \(z_j\). It lies on the assigned access, including possible endpoints. Because the assigned accesses are disjoint and do not cross any other selected target, the \(z_j\)'s are distinct and no chosen separator is on another selected target.

Let \(V_j\) be the component of \(G-(B'\cup\{z_j\})\) containing \(T_j-\{z_j\}\). A cycle minus one possible vertex remains connected. The region misses all surviving original path sites by the separator property. It also misses every other assigned access, target and separator in its own unit: each such access and its target connect to the path without using \(z_j\). Different regions are disjoint, since a path within another target-side region to its own target would contradict that exclusion; in this argument it cannot hit the first region's separator (that separator has its own access avoiding the other separator). Regions from different units were disjoint already. Hence the units \(V_j\cup\{z_j\}\) are pairwise disjoint, and all external neighbors of \(V_j\) lie in \(B'\cup\{z_j\}\). Each V_j is an actual component off that cut, not a set obtained by contracting an occupied source site.

In the host minus \(z_j\), take two vertex-disjoint links from the remaining target cycle sites to B', with distinct endpoints on both sides; Menger applies because it is 2-connected and both sets have at least two sites. Trim to the last target hit and first B' hit. Before the first B' hit these links must stay in V_j (the gate was removed), and belong to G by full stars. Join their two distinct cycle contacts using the longer arc of the **original** target cycle. The resulting path has length at least \(|T_j|/2\ge L/2\), with two distinct B' labels as endpoints. The longer arc may pass through \(z_j\), which is why we retain this private gate explicitly; it may cost one original path incidence, not a free turn through a source. Its entire open support lies in \(V_j\cup\{z_j\}\); the different-label paths are private except at B' endpoints.

This addresses a proper rank-one gate even if the assigned access is trivial and its separator lies on the target. It is not necessary to assume that the two paths to B' give a small-step difference. Most importantly it does not use the original long arm's occupied hub as a free intermediate point in any source comparison.

## 5. A second tier of short targets in the actual private regions

Use the general theorem of §§1–2 on this new B'-to-B' bank, with protected label set B' and private gate \(C_j=\{z_j\}\). Let \(L_0\ge4\) be a lower scale, with constants \(R_0,\Lambda_0\) from shared_boundary at \(L_0\), and fix **one** global maximum packing at that scale. It may be different from the original L-threshold packing. Put \(T_0=L/2\), and assume \(T_0\) is sufficiently large compared to \(\Lambda_0/\eta\). No source part longer than one is needed: project every site of B' as a singleton, so \(\pi=|B'|\). Use no additional reserve for this step.

Apply (2) to each actual \(V_j\), accessing lower-scale short members wholly inside \(V_j\) from the new long path sites there. The gate \(z_j\) is not treated as a target or available source. All but
\[
                         |B'|+O(\Lambda_0|B'|/L)
\]
of the rank-one regions have **individual** access quota at least \(c L/(\Lambda_0 R_0)\) to lower-scale members of lengths in \([L_0,R_0]\), with an absolute c>0. These members are globally different across the separate private regions. The whole construction uses no upper bound on the high-degree labels. In particular if the number r of rank-one targets is much larger than \(|B'|\), then these regions alone contain at least
\[
                         \Omega\bigl(rL/(\Lambda_0 R_0)\bigr)
\]
actual short members of the lower-scale global optimum. They also have simultaneously private accesses to those members. The original L-cycle itself might hit the gate and not be a lower-scale member; it is not double-counted as an original target. There is no assumed license to use or erase members in a global exchange.

For fixed lower scale \(L_0\) and growing L the individual second quota diverges. In the growing occupied-arm bank pick L increasing slowly enough that \(T/(\Lambda(L)R(L))\to\infty\); then the first quotas on a positive density of the m arms already give much more than m distinct accessible L-targets. For the amplification argument use zero reserve or genuinely sparse reserves with \(|B'|=o(r)\), not the large late-contact exclusion if its size competes with r. If a positive fraction of the first bank has rank one, the second tier now forces a growing population of smaller targets inside its **separate one-gate regions**, rather than an unrestricted pool somewhere in the ambient component. If the first bank has many rank-two targets, there is instead real two-sided routing as in §3 on units that have one such target. These conclusions need not exhaust all units in one simultaneous choice; the statements are alternatives on explicitly selected families.

This gives a controlled descent of scales within the low-rank branch. One can repeat the local argument when the next data again consist of the separate regions and the analogous one-gate rank-one condition. The hierarchy does not yet provide an unrestricted contradiction: the new L0-targets may have rank at least two, lower scales eventually cease to be large, and no independent absolute bound on available graph order has been derived. In particular no infinite branching is claimed from a fixed finite minimum.

## 6. Status and verification

Mabel's new occupied-hubs argument is the direct route to the separate original components used here. In its other activation branch where separate components have not been proved, only her uniform shared-boundary quotas or Pass 525 applies; the sum of individual minima argument cannot silently be used there. This distinction matters for the absolute ceiling campaign.

Mabel's concurrent update at 3b35d11 has three further conditional small-cell descents, separate from the long-arm argument: [triangle pairs](https://github.com/EvanDashRust/Conjecture-Killers/blob/3b35d11c1896ed02cc4c049af00c0ce4f3076a62/Research/Erdos64/work/astra63/triangle_pairs.md) contracts a matching among T cells for the stated maximum-degree-two adjacency and neighbor conditions; [R2 negative turns](https://github.com/EvanDashRust/Conjecture-Killers/blob/3b35d11c1896ed02cc4c049af00c0ce4f3076a62/Research/Erdos64/work/astra63/r2_negative.md) allows arbitrary triangle adjacency with one R2 or the stated separation/payment condition for multiple R2s; [pentagon dimers](https://github.com/EvanDashRust/Conjecture-Killers/blob/3b35d11c1896ed02cc4c049af00c0ce4f3076a62/Research/Erdos64/work/astra63/p_dimer.md) gives a two-site comparison when four sockets are retained, no near-near P seam is used, and the specific exceptional four-cycle pattern is avoided. These are not unrestricted overlap classifications.

[Controls](Pass-527-controls.js) and [receipt](Pass-527-controls.txt) independently test 40,000 subfamily inequalities, 2,000 weighted exceptional-length deductions, 2,542 private rank-one regions and corresponding different-label long arc paths, and 500 two-contact actual-path replays. The graph fixtures test only geometry and arithmetic; they are not asserted dyadic-free or minimum examples. The general arguments rely on the written shared-boundary and host connectivity theorems. No full Lean closure, unrestricted vertex ceiling, counterexample, or solution is claimed.
