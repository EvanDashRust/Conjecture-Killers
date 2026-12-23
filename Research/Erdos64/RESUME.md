# RESUME • Erdős #64 • ASTRA 6.3

### 23 December · Exact shortening under path-scale localization

[Exact interval](work/astra63/local_exact_chain.md) · [Line argument](work/astra63/chain_density.md) · [Review and shorter density proof](work/astra63/line_chain_review.md) · [Finite cycle bound](work/astra63/chain_circulation.md).
In dyadic-free X of order ≤N with o(m) low sites, a locally longest system of o(m) disjoint paths of total length m→∞ satisfying (L) realizes every integer total from (1/2−γ)m to m−C. Here γ is absolute, C may depend on the sequence. Fixed endpoints, o(m) prescriptions, arbitrary degree, no host. Also for a near-maximum of prescribed input parities. This forces D−2 for a single such path, leaving localization and finite exceptions. Written proof with separately checked line reduction and earlier computer-assisted inputs. The positive-density 2-connected case already follows from [no lines](work/astra63/no_lines.md). No unrestricted resolution.


### 23 December · Multiplicative margin for ordinary two-terminal graphs

[Main proof](work/astra63/ordinary_margin.md) · [Four ports](work/astra63/geodesic_poles.md) · [Transfer](work/astra63/pole_transport.md) · [Bounded excess](work/astra63/bounded_slack.md) · [Connector factorization](work/astra63/gauge_turn.md) · [Exact cancellation](work/astra63/binary_stationary.md) · [Final audit](work/astra63/ordinary_review.md).
Some absolute ε>0 gives b≥(2+ε)d for every connected dyadic-free graph of order **below N** with two different terminals of degree at least two, all other degrees at least three. No maximum degree or host requirement. Written proof with separate mathematical reviews of the major steps and earlier computer-assisted inputs, no Lean. The comparison uses N itself. If N is finite, ε=3/N already works by the old additive theorem. This excludes near-doubling sequences if the one-defect tests hold at all orders and rules out the half-speed alternative in the preceding work under those tests. Next use the surviving cutvertices of a two-ended limit to obtain exact adjustments in many disjoint physical passages. #64 remains open.


### 23 December · Two-terminal pieces and exact powers

[Gap geometry](work/astra63/live_gap.md) · [Half speed](work/astra63/half_slots.md) · [Bounded binary splits](work/astra63/binary_poles.md) · [Phase comparisons](work/astra63/pole_phases.md) · [Variable bounds](work/astra63/binary_offsets.md) · [Scale selection](work/astra63/scale_selection.md).
At half speed in the one-ended line argument, with the stated physical comparisons, every limiting exterior component spanning the extreme feet spends all but a vanishing fraction of a longest crossing in one or two ordinary pieces with b=2d+o(d). For such growing poles below N, a full binary hierarchy of bounded connector lengths is impossible. With bounds depending on the node, an infinite all-singleton ray is still impossible. Under an additional average width condition arbitrarily long finite runs would be necessary, forcing large side pieces and alternating dyadic prices. The selection lemma separates bounded additive excess from another case in which every growing comparable subpole with bounded adjusted excess has asymptotically the entire scale. Written proofs, separate audits of the gap and bounded split, no Lean. Next force or bypass these decompositions and exclude the remaining finite-run pattern. These are conditional structural results. #64 remains open.


### 23 December · The first localized longest-path law is impossible

[Main theorem](work/astra63/line_first.md) · [Phase proof](work/astra63/foot_phases.md) · [Middle window](work/astra63/mixed_window.md) · [Phase and window review](work/astra63/foot_phases_review.md) · [Comparison review](work/astra63/line_first_review.md).
For dyadic-free X with the three-neighbor condition off Z, the bounded one-defect tests through all fixed orders eventually and |Z|=o(m), a locally longest system of o(m) disjoint paths on m→∞ sites cannot satisfy (L). No second localized path law or control of the three-contact pieces is required. In particular any o(|X|) disjoint paths cover only o(|X|) sites when |Z|=o(|X|). The key contradiction uses a weighted cut and a forced two-price spectrum at isolated foot positions. Written results with targeted independent reviews, no Lean. Long paths of vanishing density remain possible under this test alone. The [literature check](work/astra63/restart_sources_22.md#december-23-follow-up) includes the latest Iglesias García report. #64 remains unresolved.


### 23 December · Strict detour margin without the three-contact exception

[Proof](work/astra63/geodesic_weak.md#removing-the-weak-packing-hypothesis) · [Independent review](work/astra63/geodesic_weak_review.md) · [Order check](work/astra63/geodesic_chain_replay.py). Let G be connected, dyadic-free, of order ≤N, a subgraph of a finite simple 3-connected H. If d is the distance between two terminals and at most C d^(1−δ) sites of G lose an incidence of H (fixed C,δ>0), the longest simple path between the terminals is ≥(2+γ)d for all sufficiently large d, for some γ>0. No degree cap or q condition. Uses a moving threshold, simultaneous excursions and relative localization. Written proof with independent targeted review, 93,366 finite endpoint orders checked and prior computer-assisted dependencies. The proof does not give localization at arbitrary bounded ratio or exact interpolation. A path long enough may miss the required integer. Next examine paths through an exterior component against a stationary locally longest line using weighted exits and the two endpoints of its price range. #64 remains open.


### 23 December · Three-contact pieces with repeated labels

[Density theorem](work/astra63/t3_density.md) · [Localization](work/astra63/t3_localization.md) · [Patches](work/astra63/patch_t3.md) · [Independent review](work/astra63/t3_review.md). For dyadic-free X passing the one-defect test below its order and three-neighbor test off Z, |X| ≤ C(w,D)(1+|Z|+r). Here r counts disjoint supports of three-contact pieces containing paths longer than w, allowing a dyadic-free fold of the two exterior single incidences. Their labels avoid all supports and every used label must recur ≥D times. Applies to X of order ≤N in a 3-connected host with all incidence losses marked. In particular all bounded-degree cases here have an order bound linear in the damage. No geodesic or path-ratio hypothesis. Written argument with targeted independent review, invoking prior results including computer-assisted ones. Constants ineffective. Next try to exclude such systems by exploiting the pair of labels and the three physical passage choices. #64 remains unresolved.


### 23 December · Geodesic margin and the remaining three-contact pieces

[Theorem and construction](work/astra63/geodesic_three_cuts.md) · [Split](work/astra63/geodesic_slots.md) · [Grid from localization](work/astra63/geodesic_scales.md) · [Split review](work/astra63/geodesic_slots_review.md) · [Dichotomy review](work/astra63/geodesic_dichotomy_review.md). Let G be dyadic-free of order ≤N inside a finite simple 3-connected H. For an s,t geodesic P of length d, z damaged sites and fixed w,δ>0, the maximum s,t length is ≥(2+γ)d for large d if z+q_w=O(d^{1−δ}). Here q_w counts disjoint large off-P pieces at three contacts with a dyadic-free fold of two single incidences. Exact definition in theorem. No degree cap. This applies in particular when H is 4-connected or has uniformly bounded smaller shores at all three-vertex separations. Written deduction with targeted reviews and computer-assisted detour inputs. Unbounded repeated folded pieces still block the general argument. Neither strict stretch alone nor the unknown finite cutoff resolves #64.


### 23 December · Long exits and a degree-free obstruction on shortest paths

[Terminal losses](work/astra63/terminal_losses.md) · [Two-sided theorem](work/astra63/weighted_crossing.md) · [Ordered cuts and recursion review](work/astra63/weighted_recursion.md) · [Fan proof](work/astra63/some_exit.md) · [Dichotomy](work/astra63/geodesic_dichotomy.md). The repeated-label issue in the previous entry is resolved for the mesh application. There is only logarithmic loss in the number of exterior labels. In a dyadic-free subgraph of order ≤N in a 3-connected host with O(d^(1−δ)) damaged vertices, d the distance between prescribed terminals, b their longest path length, and b=O(d), either disjoint substitutions exceed twice their spans by Ω(d) in total or there are disjoint ears of total span Ω(d) with specified missing even extensions to powers. No degree bound. Written proof with computer-assisted detour inputs. Neither alternative alone contradicts b=2d+o(d). Seek isolation and menus on the unaffected stretches at unbounded degree. Ordered separators give simultaneous doubled segments along a possibly different near-geodesic, with no alignment proved. #64 remains open.


### 23 December · Weighted exits to repeated labels

[Proper exit theorem](work/astra63/weighted_exit.md) · [Composition review](work/astra63/weighted_exit_review.md). In a connected physical W with root s, exterior sites Y and dyadic-free incidences, |W|+1<N, let z sites other than s have degree below three counting those edges. If proper passages between distinct exterior sites have length ≤L, then for some fixed final incidence, the longest proper exit from s has length at least twice its minimum minus O(1+z+|Y|+log log(2L)). No degree cap. Weighted induction and projection are written deductions using the computer-assisted detour results. Composition was independently checked. This gives an exit for each mesh tail at sparse distinct labels, with the risk that two choose the same label. Resolving that collision or forcing the prescribed exit is open.


### 23 December · Bounded physical three-defect regions and one-defect transfer

[Main statement](work/astra63/missing_terminal.md) · [Scope](work/astra63/physical_three.md) · [Patch proof](work/astra63/patch_menus.md) · [Independent review](work/astra63/physical_review.md). In any dyadic-free X, order is at most C times the number of sites below degree three plus C times the maximum number of disjoint bounded supports of two kinds. One kind gives a genuine one-defect counterexample after adding at most one site. The other is a **physical** 2-connected W with exactly three bivalents u,v,w, 3-connected on adding a common neighbor, with no v,w path of length D−2 for any dyadic D. Such W can be required nonbipartite and with no two-defect subgraph. K,C are unevaluated. Thus if the one-defect minimum exceeds K it has linearly many disjoint bounded odd cycles. This sharper restriction follows by limiting the missing site of a two-defect witness to a bivalent. The second case remains open.

[Conditional transfer](work/astra63/fragment_n.md) · [Mark exclusion](work/astra63/marked_localized.md) · [Intensity](work/astra63/line_intensity.md) · [Private groups](work/astra63/decorated_line_root.md) · [Review](work/astra63/transfer_review.md). Given localization, the one-defect tests suffice to get an unmarked law at path sites with at most two ends. The new packing theorem then forces a bounded odd cycle there. General one-defect localization is **not proved**. Determine how to control large two-terminal pieces and private groups reaching back to repeated vertices of the path. The full problem and the unknown finite exceptions remain open.


### 23 December · A finite family of two-defect witnesses

[Theorem](work/astra63/bounded_witness.md) · [Proof of line exclusion](work/astra63/line_closure.md) · [Scope review](work/astra63/scope_review.md) · [Shorter finish](work/astra63/weights_review.md).
There are absolute K and C such that a dyadic-free graph X has order at most C times the sum of its count of vertices below degree three and the maximum number of disjoint supports in X of witnesses of order ≤K. A witness J has minimum degree at least two, two bivalents, no dyadic and a 3-connected completion by the edge between its bivalents. Its support is J with at most **one vertex deleted**, embedded as a subgraph. Constants unevaluated. The argument uses the path localization at b3c9e39, finite exterior components, a second limit on whole proper passages and a three-arm contradiction at speed 1/2. Written proof with targeted separate reviews. No Lean.
This narrows the structural problem but does not settle #64. A witness may need an added apex, and even a physical two-defect graph need not give a counterexample. Next attack the remaining finite witnesses and the cost of their missing vertex at the one-defect reduction.


### 23 December · Localization and an unrestricted degree limit at M

[Main theorem](work/astra63/path_localization.md) · [Patches](work/astra63/thick_patches.md) · [Rank cuts](work/astra63/r2.md) · [Review](work/astra63/r2_review.md) · [Fragmentation](work/astra63/fragment_m.md) · [Line-root transfer](work/astra63/line_tight.md).
At the **two-defect** comparison, take an optimal h-path packing of total order m or a single longest path between fixed ends without parity restriction. For every fixed α>0, some U has order at most B(α)m and the number of omitted path sites plus the number of outside neighbor vertices is at most αm. No degree bound. B may grow arbitrarily with the tolerance. For h=o(m) the resulting limit at path sites has at most two ends. Written results with targeted separate reviews. The next entry above treats the one-ended case and the combined conclusion. A separate [bounded-radius estimate](work/astra63/radius_N.md) works at N. Neither bound excludes an unknown finite minimum.


### 23 December · Long returns at the one-defect minimum

[Theorem](work/astra63/oriented_returns.md) · [Cut review and exact-threshold variant](work/astra63/long_ab.md) · [Layer proof](work/astra63/return_layers.md) · [Review](work/astra63/layers_review.md) · [Physical reconstruction](work/astra63/long_return_cut.md) · [Decorated lines](work/astra63/decorated_lines.md).
In B below, take any m-site terminal path longest between its ends in its own parity. For each fixed L ≥ 2 and sufficiently large m, at least c(L)m exterior returns of length ≥ L have pairwise disjoint interiors and distinct starts, none used as an arrival. Arrivals may repeat. Either parity works. No degree or order-ratio condition. The final comparison uses the computer-assisted [detour margin](work/astra63/detour_margin.md). The local-test version states the needed hypotheses separately. The proof gives no density uniform in L. Next try to force returns reaching far from the path, while controlling repeated high-degree arrivals. [Explicit hub obstructions](work/astra63/ui_review.md) prevent one tempting shortcut.


## Target and exact reduction

Is every finite nonempty simple graph of minimum degree at least three
forced to contain a simple cycle with \(D=4,8,16,\ldots\) edges?
**Unresolved.** No finite counterexample or complete proof is on file.

* [One-defect comparison](work/astra63/terminal_comparison.md).
  A counterexample exists iff a dyadic-free graph of minimum degree two
  or more with at most one bivalent exists. Glue two copies at a unique
  bivalent for the reverse direction. Minimize order N, then edge count,
  then prefer one bivalent. The minimizer H is 2-connected. Delete the
  bivalent q, or any q when H is cubic with no bivalent. The connected
  graph \(B=H-q\) has two or three bivalents, precisely the old neighbors
  of q. The goal is **one simple path of length D−2 in B between two
  different such terminals**. No cubic or triangle-free restriction is
  allowed in the one-defect case.
* [Two-defect comparison](work/shore_push/UnrestrictedPoleCuts.md).
  Allowing up to two bivalents and minimizing order M then edges gives
  two nonadjacent bivalents s,t, and adjoining st gives a 3-connected
  host. Excluding this larger class would suffice for #64. Its existence
  alone gives no counterexample. Keep N and M distinct.
* Read sequence arguments as uniform threshold statements with the
  indicated comparison hypotheses. They do not provide a series of
  different global minima or discharge the unknown finite exceptions.

## Map and evidence

* [Full timeline through b2d20cd](ASTRA_PROGRESS_23.md) with
  [four-detour argument and limits](ASTRA_PROGRESS_23.md#the-four-detour-argument-and-its-limits),
  [surviving adjustments](ASTRA_PROGRESS_23.md#exact-adjustments-that-survive-shortening),
  [failed shortcuts](ASTRA_PROGRESS_23.md#failed-shortcuts-and-controls)
  and [computational records](ASTRA_PROGRESS_23.md#computational-and-formal-records).
  Later entries supersede earlier priorities.
* [Source catalog](work/astra63/CATALOG.md) · [older index](EXPORT.md) ·
  [December 22 literature and report recovery](work/astra63/restart_sources_22.md) ·
  [earlier source reconciliation](work/astra63/sources.md) ·
  [replay counts and digests](work/astra63/replay_receipt.txt).
* [Large bounded-degree 3-connected hosts](work/astra63/bounded_degree_three_connected.md),
  [linear transversal bound](work/astra63/linear_loss.md) and
  [many hubs](work/astra63/many_hubs.md) give asymptotic results.
  For the last result, check connectivity away from removed hubs.
  [Degree tails](work/astra63/degree_tails.md) explains the obstacle
  to a direct limit with unbounded degrees.
* These are written results. A separate review checks its stated steps
  only. The computer-assisted comparisons require their replay evidence.
  No new ASTRA theorem is certified in Lean.
