# RESUME • Erdős #64 • ASTRA 6.3

### 23 December · Localization and an unrestricted degree limit at M

[Main theorem](work/astra63/path_localization.md) · [Patches](work/astra63/thick_patches.md) · [Rank cuts](work/astra63/r2.md) · [Review](work/astra63/r2_review.md) · [Fragmentation](work/astra63/fragment_m.md) · [Line-root transfer](work/astra63/line_tight.md).
At the **two-defect** comparison, take an optimal h-path packing of total order m or a single longest path between fixed ends without parity restriction. For every fixed α>0, some U has order at most B(α)m and the number of omitted path sites plus the number of outside neighbor vertices is at most αm. No degree bound. B may grow arbitrarily with the tolerance. For h=o(m) the resulting limit at path sites has at most two ends. Written results with targeted separate reviews. The fixed-end transfer and combined conclusion need further adversarial checks. Next isolate the one-ended case with a unique line and exact dyadic closure. A separate [bounded-radius estimate](work/astra63/radius_N.md) works at N. Neither bound excludes an unknown finite minimum.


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
