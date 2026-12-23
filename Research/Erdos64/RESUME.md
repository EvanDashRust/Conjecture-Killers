# RESUME • Erdős #64 • ASTRA 6.3

### 23 December · Interior of the limiting spectrum

[New interval proof](work/astra63/hub_interior.md) · [Audit and sharpness example](work/astra63/hub_interior_review.md). In dyadic-free graphs of order **below N**, take any ordinary longest path between specified terminals of length m→∞. If o(m) vertices have degree below three, every Hausdorff limit of their normalized terminal length sets contains a nondegenerate interval. No limit on degree, placement of low sites or ratio of order to m. A known interval in the limit ensures increasingly fine relative approximation on that interval. It does not ensure integer density, a specified parity or an interval crossing a power. Independent written review, invoking the earlier computer-assisted inputs. The next question is whether such intervals must occur arbitrarily near the maximum.


### 23 December · Size of limiting path spectra

[Proof](work/astra63/hub_measure.md) · [Audit and threshold extension](work/astra63/hub_measure_review.md). In any dyadic-free graph of order below N, take distinct connected terminals and longest path length m tending to infinity. A Hausdorff limit of normalized terminal lengths has positive Lebesgue measure whenever the liminf of the number of low sites divided by m is below 1 along that subsequence. No upper degree or relative order bound. The bounded-low-site proof has independent written review, the extension is a further argument in the review. The path alone witnesses sharpness at 1. The conclusion concerns a continuum limit and does not require integer density.


### 23 December · Two- and three-contact alternatives

[Density and nested configurations](work/astra63/low_density.md) · [Review](work/astra63/low_density_review.md). In any finite dyadic-free graph of order n≤N with z sites marked including every low site, n=O(1+z+P+R). P counts disjoint long interiors behind pairs of vertices, R disjoint long three-contact pieces with a dyadic-free fold and repeated labels. The length and repetition thresholds can be prescribed, with repetitions even polynomial in path scale. At low marked density and large order this forces arbitrarily prescribed finite branching and height of bounded, nested, monochromatic pieces with isomorphic siblings. Any one chosen branch admits additive passage lifts. The parent turn can restrict which child turn lifts. No simultaneous passage through siblings follows. Written and reviewed, conditional on cited structural and finite inputs.


### 23 December · Weighted strict detours

[Physical theorem](work/astra63/weighted_damage.md) · [Intrinsic formulation](work/astra63/weighted_bouquets.md) · [Review](work/astra63/bouquet_review.md). For actual proper passages through a connected region W between disjoint nonempty exterior label sets X,Y with all incidences dyadic-free and |W|+2<N, some absolute λ>2 gives max(|P|+λw)≥λ min(|P|+w)−O(1+z+log(1+|X|+|Y|)+log log(2L)). The weights are nonnegative integer incidence costs, z counts low W sites, L bounds all proper passages between distinct labels. At one end a **single** selected incidence has this ordinary stretch. The extension to artificial terminals uses the number of disjoint equal-length spokes. Written and reviewed deductions. No assertion on gaps or prescribed exits.


### 23 December · Allowing degree deficits

[Proof](work/astra63/damaged_margin.md) · [Four ports](work/astra63/damaged_fourport.md) · [Larger ends](work/astra63/damaged_ends.md) · [Audit and interpolation](work/astra63/damaged_review.md).
For every ε>0 some η>0 gives b≥(2+η)d−(1+ε)z for minimum and maximum s,t path lengths d,b in **any 2-connected dyadic-free graph below N** with z bivalents off s,t. For all connected graphs below N use b≥(2+η)d−Kk with k the [total deficit](work/astra63/site_deficit.md). Written proof checked independently conditional on the previous strict transfer and computer-assisted comparisons. This removes the host and degree assumptions on detour estimates. It does not fill the gaps in the length set. Next pass to choices among many incidences with repeated labels.


### 23 December · Exact shortening under path-scale localization

[Exact interval](work/astra63/local_exact_chain.md) · [Line argument](work/astra63/chain_density.md) · [Review and shorter density proof](work/astra63/line_chain_review.md) · [Finite cycle bound](work/astra63/chain_circulation.md).
In dyadic-free X of order ≤N with o(m) low sites, a locally longest system of o(m) disjoint paths of total length m→∞ satisfying (L) realizes every integer total from (1/2−γ)m to m−C. Here γ is absolute, C may depend on the sequence. Fixed endpoints, o(m) prescriptions, arbitrary degree, no host. Also for a near-maximum of prescribed input parities. This forces D−2 for a single such path, leaving localization and finite exceptions. Written proof with separately checked line reduction and earlier computer-assisted inputs. The positive-density 2-connected case already follows from [no lines](work/astra63/no_lines.md). No unrestricted resolution.


### 23 December · Multiplicative margin for ordinary two-terminal graphs

[Main proof](work/astra63/ordinary_margin.md) · [Four ports](work/astra63/geodesic_poles.md) · [Transfer](work/astra63/pole_transport.md) · [Bounded excess](work/astra63/bounded_slack.md) · [Connector factorization](work/astra63/gauge_turn.md) · [Exact cancellation](work/astra63/binary_stationary.md) · [Final audit](work/astra63/ordinary_review.md).
Some absolute ε>0 gives b≥(2+ε)d for every connected dyadic-free graph of order **below N** with two different terminals of degree at least two, all other degrees at least three. No maximum degree or host requirement. Written proof with separate mathematical reviews of the major steps and earlier computer-assisted inputs, no Lean. The comparison uses N itself. If N is finite, ε=3/N already works by the old additive theorem. This excludes near-doubling sequences if the one-defect tests hold at all orders and rules out the half-speed alternative in the preceding work under those tests. The exact-interval deduction above uses this margin. #64 remains open.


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

* [Full timeline through the first localized line theorem](ASTRA_PROGRESS_23.md) with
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
