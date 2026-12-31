# Operation Vise · restart 70

31 December 2026 UTC. **Unrestricted Erdős–Gyárfás remains open here.** No verified counterexample. Use [the dashboard](ViseFrontier.md) for comparison classes and [69](ViseRestart69.md) for gaps on paths and cycles with one edge fixed. All the new positive statements below are written proofs with separate computational controls. No new end-to-end proof assistant verification.

## 1. A diameter bound without a width assumption

Let N be the minimum one-defect order (at most one bivalent, all others full), infinity allowed. Work with a finite simple dyadic-free graph G of order \(n\le 2N\) with z vertices of degree below three. The unrestricted order minimum satisfies this order bound even if it is larger than N.

* At b253c82b [the separator reduction](three_path_reduction.md) converts local bounds at triples to a fixed power saving at **both** order minima, even the cutvertex case. At 0b74204f [the three-path estimate](polynomial_three_paths.md) gives \(d_G(s,t)\ll z+n^{1-\alpha}\) whenever three internally disjoint paths join the pair. Minimize the total length of the three actual paths. Residual potentials make integer windows with stationary sites and advancing tracks. Connected windows can use one of the tracks as a guard. Space the possible adjustments at the scale of the travel, charging the expensive spacings by their separate orders.
* At 4eb4fd10 [the two-connected theorem](biconnected_diameter.md) gives
\[
                \operatorname{diam} G\ll n^{1-\delta}(1+z)^\delta
\]
for **every** 2-connected G in this comparison, including ordinary raws without an enclosing cycle. This uses [quiet panels](quiet_series_panels.md) and [ordered windows](ordered_price_windows.md) on the full skeleton path. The diameter results had separate reviews. The exponents are absolute and unevaluated.

## 2. Deletions and simultaneous marks

* [Vivian 674](https://github.com/EvanDashRust/Conjecture-Killers/blob/cdaf84bb/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-674.md) provides the local excursion test. At 7e8de02b [add a passage at the two extreme neighbors of each removed site](excursion_cover.md) before minimizing an interval cover. Each high site then has to be restored at most three times. For connected G, after deleting a vertices and b edges, in any remaining component F on w sites,
\[
        d_F(s,t)\ll d_G(s,t)+z+b+(a+b)^{1/3}w^{2/3}.
\]
Thus the diameter saving persists under arbitrary deletions of \(O(n^{1-\epsilon})\) vertices and edges in the two-connected and minimum cases with \(z=O(n^{1-\epsilon})\).
* At bc2c3bd7 [the signed sum across disjoint problems](aggregated_signed_distances.md) charges their common deletion set only once. [Two simultaneous prescriptions](two_prescriptions.md) give a simple cycle in F through **any two vertices, two edges or one of each already on a common cycle**, of length at most
\[
              O\big(z+b+(n^2(1+a+q))^{1/3}\big),
\]
where q is one plus the F-distance between the two endpoint sets. Count the ends of deleted edges among initial low sites. A short single path in the two-path potential coordinate accounts for all but a few long stationary intervals. These intervals have disjoint physical moving pieces on the same cycle. The [local test](check_two_prescriptions.txt) made 2,251 cycle lifts. This argument supplies one short choice. It does not yet bound the gaps with both marks held.

## 3. What to do next

Seek adjustments with **two held marks**. Shortening one arc may force a conflict with the other. When the arcs interact often look for a two-track window permitting a simultaneous shortening, or show that the tracks follow one another so closely that a long window itself forces a power. Another opportunity is to put many short interchangeable pieces on a common circuit using the robustness under deletion. The width of the adjustments must actually cover the residual gap. Numerical substitutes are risky. At e02718e1 [eight profiles](length_only.md) with no dyadic constituent satisfy the simultaneous length-only deletion identities at arbitrarily large ranks.

The [high-degree polynomial reduction](polynomial_payment.md) still needs control in small pieces. The exact floors in [69 §3](ViseRestart69.md#3-other-directions-and-dependencies) remain the ones used here. There is no absolute upper bound on logical circumference or order. Pricing a path by physical order can give a bound larger than its maximum when the interior volume is very large. The issue with [Vivian 512](https://github.com/EvanDashRust/Conjecture-Killers/blob/db570a34/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-512.md) remains inheritance in private arms and termination at a finite piece. A fixed power saving in a minimum is compatible with a single finite obstruction.
