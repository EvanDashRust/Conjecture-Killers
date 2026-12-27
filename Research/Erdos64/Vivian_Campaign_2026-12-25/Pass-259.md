# Pass 259 — Large-cubic minimal-core ceiling, fully Lean-verified

27 December 2026 UTC. **The unrestricted Erdős #64 conjecture remains open.**

## New theorem

The entire large-cubic minimum-cardinality truncated-degree core alternative is now formally closed. The key theorem is `VivianPortFlow.cubic_large_minimal_core_ceiling` in [VivianCubicCeiling.lean](Lean259/VivianCubicCeiling.lean):

> There exists an absolute natural number N such that, for every finite simple graph G and every minimum-cardinality qualifying core W, if |W| ≥ N, every vertex of G has degree exactly three, and G is 2-edge-connected, then G contains a simple cycle of length 2^k for some k ≥ 2.

A qualifying core is the source framework's exact predicate: W is nonempty and its truncated-degree deficit is at most |W|/(100 log₂(2|W|)). MinimalCore is minimum cardinality over all qualifying subsets, not merely inclusion-minimality. There is no girth hypothesis and no remaining local switching, supply, physical linkage, scale alignment, terminal closure or parity hypothesis in the theorem.

The proof gives an existential absolute threshold, not a practical numerical value. This is a ceiling on the **minimum qualifying core**, not on the total order of every cubic graph. For a cubic two-edge-connected dyadic-free graph, every minimum-cardinality qualifying core would have fewer than N vertices. A small core can occur inside a much larger host, so the result does not prove that the whole counterexample search is finite. Bridged cubic hosts and general graphs of larger or unequal degrees are not covered.

## Closing steps

* `ProtectedFamily.reverse`, `attach_end_bank`, and `attach_both_terminals`: each adjustable route is connected at both ends to the two common reserved terminal reservoirs. The new thin supports are mutually disjoint; all previously occupied supports are protected. Each route meets a shared terminal reservoir only at its own designated endpoint. No assumption is made that different routes have different terminal points.
* `ProtectedFamily.shared_endpoint` and `two_terminal_cycle`: any common vertex of two attached routes is a common terminal endpoint; two terminal reservoir tree paths therefore join actual route paths to a simple cycle. The proof allows a zero-length tree path when terminal points coincide.
* `three_binary_colors` and `same_color_exact_cycle`: each route receives the parity of its base length plus its two terminal depth values. Two of three must share parity. The terminal tree-path parity then makes their base cycle even. Choose exactly the required adjustment within the real two-step interval, rather than only achieving a congruence.
* `scaled_routes_exact_closure` supplies the exact target cycle from the three routes. For a power p in [2D³,4D³], t=p/2−30D is in the verified scale interval. Both terminal attachments add at most two short physical steps per route, and both tree paths have length at most 2H each. The base cycle is no longer than p and no more than 60D short; a single 100D-flip route suffices for exact even adjustment. The final theorem combines the verified supply, terminal closure and existence of a power in the interval.

The extension of the Fangtang method is limited to the stated cubic, two-edge-connected setting; the argument does not rely on its large-girth hypothesis. The principal signed-three proof is the local switching engine.

## Verification

Fresh [kernel replay](Lean259/vivian-kernel-replay259.log) checked **24,645 transitive constants**, with only `propext`, `Classical.choice`, and `Quot.sound`; no sorryAx and no unsafe/partial constants. The new theorem itself is an explicit audited replay root. All three new proof modules compile under Lean 4.38.0-rc1, Mathlib pinned at 59eeb892afd065d2c2235b764388c2ea2f47e00b, RA fangtang project 96e26f1f10ba1de172888af933c39a299ab52c5a; retain Lean251–258 and Lean257-Addendum layers and compile [SHA256SUMS](Lean259/SHA256SUMS) order. Credit [Fangtang's preprint](https://hexagonmath.org/2612.07229v1) and the [principal signed-three proof](https://github.com/EvanDashRust/Conjecture-Killers/blob/e587c631b8da46adb2ddaacd0128e0b2c3da3682/Research/Erdos64/work/astra63/signed_three.md).

## Remaining work

Reduce or exclude the bounded qualifying-core cases, handle the small-core/large-host loophole, bridges, and arbitrary-degree hosts. The current result is a rigorous upper restriction on one large-core class, not a solution to Erdős #64.
