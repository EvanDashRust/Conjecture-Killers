# Pass 260 — Deep cubic regions in arbitrary hosts and a large-core internal high-degree obstruction

27 December 2026 UTC. **Unrestricted Erdős #64 remains open.**

## 1. The large-core argument is no longer restricted to cubic hosts

Let R* = 4·5354 + (s₀+5354+1), a fixed radius from the previous linkage-scale definitions. A deep cubic center of radius r has every vertex reachable by a walk of length ≤r inside W and of degree exactly three in the graph being considered. The rest of the graph may have arbitrarily large degree.

The newly verified theorem `deep_cubic_large_core_ceiling_full` states: for every ε>0, an absolute N(ε) exists such that a finite simple graph G with a minimum-cardinality qualifying core W of order at least N(ε), at least ε|W| deep cubic centers at radius R*, and no small cyclic shore of cut zero or one whose vertices all have full degree at least three, contains a dyadic simple cycle. There is no ambient maximum-degree, global cubicity, girth or 2-edge-connectivity assumption.

The proof maintains genuinely local degree hypotheses throughout:
- `cubicRegionGraph` restricts the halo to the induced degree-three region. The bounded 4^r expansion count is independent of the ambient degrees. Deep centers are lost only within this halo of the original pruning loss, not within an unrestricted host halo.
- `deep_cubic_near_coverage` maps almost all deep cubic centers to real connected small cyclic shores. Eligible-shore descent costs at most 4·5354 physical edges; every witness stays within the deep degree-three region. `eventually_deep_eligible_population` yields a large eligible population uniformly over the forbidden thin set.
- All physical two-, three- and four-port signed-three proofs are localized to degree exactly three **on the module itself**, not on the host. For the innermost two-shore, eligibility is inherited from the outer two-port module. The low-cut exclusion is needed only for small shores all of whose vertices have full degree at least three.
- `eventually_deep_linked_module_bank_full` and the following supply layer retain actual distinct port stems and local degree certificates. The fully formalized Pass 257–259 protected three-route assembly and exact parity closure require no global cubicity and are reused unchanged.

## 2. A low-cut exception yields an explicit small counterexample

The truncated-degree deficit of a shore of minimum full degree at least three is bounded above by the physical cut. The one-cut threshold therefore remains at most 1111 vertices for a proper small shore inside a sufficiently large minimum qualifying core. A cut-0 or cut-1 shore with all its full degrees at least three can be induced or doubled through the unique port, respectively. The bridge creates no simple cycles. The constructed graph has minimum degree at least three and order at most 2222. If the original graph is order-minimal among unrestricted counterexamples of order >2222, this construction is forbidden by minimality. `minimum_no_full_low_shore` proves that elimination, requiring full degree ≥3 only on the shore itself.

## 3. A substantive restriction on arbitrary-degree minimum counterexamples

The strongest new conclusion is `eventual_internal_high_incidence`. It is about **internal degrees in the qualifying core**, not just high degree in the full host.

Consider a finite, order-minimum unrestricted dyadic-free graph of order >2222, with its minimum-cardinality qualifying core W. Work in the supported induced-core host J = subG G W. The proof checks that W is still minimum qualifying in J, and that a dyadic cycle in J maps to one in G. A full-minimum-degree low-cut shore in J would imply a smaller actual counterexample in the same way.

For arbitrarily small fixed ε>0, sufficiently large W therefore has fewer than ε|W| deep cubic vertices **in J**. Low-degree core defects number at most the truncated deficit, and their cubic contacts at most twice that number. Cubic vertices which are not deep must lie in a restricted cubic halo of those low contacts or of high-degree internal contacts. Counting these gives, for sufficiently large W, the strict inequalities

```
|W|/2 < |X| + 4^R* |C|
|W|/2 < |X| + 4^R* sum_{v in X} deg_W(v)
```

where X is the set of vertices of internal degree at least four and C is the set of degree-three vertices in J adjacent in J to X. Here `4^R*` means 4 raised to the fixed exponent R*, not an operation on the adjacent symbol. Thus the sum of genuine internal degrees at high-degree vertices is at least a positive fixed multiple of |W|. If internal maximum degree is bounded by Δ, `eventual_internal_bounded_degree_high_density` gives
`|X| > |W| / (2(1+4^R*·Δ))`.

In particular `eventual_minimum_core_not_subcubic` excludes sufficiently large subcubic minimum qualifying cores even in an ambient graph of unrestricted degrees. No reliance on high-degree edges leaving W remains.

These results do **not** exclude a minimum core rich in internally high-degree vertices or a small qualifying core inside a large minimum graph. They identify the remaining high-degree obstruction rather than closing it.

## Principal branch

The principal branch [small-core transfer](https://github.com/EvanDashRust/Conjecture-Killers/blob/488ca778edb4a351192cbd0a57e1d2ed3b5c53df/Research/Erdos64/work/astra63/small_core_transfer.md) and [restart map](https://github.com/EvanDashRust/Conjecture-Killers/blob/488ca778edb4a351192cbd0a57e1d2ed3b5c53df/Research/Erdos64/work/astra63/ViseHandoff.md#two-edge-descents-and-finite-route-tests) separately develop exact local replacements, conditional cubic pocket recursion, nested two-edge shores and genuine branching. Those are complementary to the high-degree restriction. Their finite comparison conditions have not been independently formalized in this pass.

## Verification

All fourteen new modules compile. [Fresh Lean kernel replay](Lean260/vivian-kernel-replay260.log) checks **25,367** transitive constants, using only standard axioms, no sorryAx and no unsafe/partial constants. It also includes the previously standalone sharp numerical sparse-threshold addendum. Build the earlier layers, including Lean259-Addendum and Lean259-Numerical, then compile new modules in [SHA256SUMS](Lean260/SHA256SUMS) order and run the replay. Lean 4.38.0-rc1, Mathlib 59eeb892afd065d2c2235b764388c2ea2f47e00b, RA fangtang 96e26f1f10ba1de172888af933c39a299ab52c5a. Credit [Fangtang's source](https://hexagonmath.org/2612.07229v1) and [principal Pass 250 independent generalization](https://github.com/EvanDashRust/Conjecture-Killers/blob/488ca778edb4a351192cbd0a57e1d2ed3b5c53df/Research/Erdos64/work/astra63/pass250_independent.md); the restriction to induced internal high degrees is made explicit in the new formal proof.

The unrestricted problem remains open.
