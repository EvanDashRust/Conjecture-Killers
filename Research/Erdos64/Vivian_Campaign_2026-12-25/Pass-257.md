# Pass 257 — All-port signed-three theorem, uniform bank and protected serial joins

27 December 2026 UTC. Unrestricted Erdős #64 remains open.

## 1. The two-port local gap is closed in Lean

For an eligible linked two-port module in a two-edge-connected cubic host with the stated large-W hypothesis, the **full local signed-three theorem** now checks. The innermost cyclic two-cut shore has distinct, nonadjacent ports (Pass 256). Restoring a single auxiliary marker makes a supported cubic graph with every proper nontrivial cut of size at least three; the established separator lemma gives three-fans. Choose the shortest genuine port-to-port path and discard the marker from all first-contact arms: both marker endpoints are in the target set, so no such arm can use it. The physical comparisons in the inner shore have signed sum +2.

For lifting to the outer module, a different proof uses the outer apex graph. Every nontrivial cut has size at least two, and its vertices have degree at most three. A separator of size at most one is therefore impossible by the cut incidence bound. A two-fan **from the apex to the inner shore**, stopping at first contact, descends to two disjoint physical stems after stripping the apex edges. The contacts are distinct true inner ports, the stem starts distinct true outer ports. Each stem meets the inner shore only at its contact. Appending the same two stems to all four comparison paths preserves simplicity and all signed differences. This also handles the case of equal inner and outer shores (zero-length physical stems).

`LinkedModule.full_signed_three` now combines the verified two-port and Pass 256 three/four-port cases. Each eligible linked module admits three actual path comparisons on fixed port pairs, with differences summing to +2. No unproved external path theorem is required.

## 2. Uniform physical signed bank

The most important new global-facing theorem is `eventually_uniform_signed_bank`. In the large cubic, two-edge-connected minimal-core alternative, assuming absence of dyadic cycles, it produces 900D actual pairwise-disjoint linked modules, with distinct reservoir allocations between modules, all having the same ordered signed triple. Here D = L^5 and L is the logarithmic scale from the Fangtang framework.

Each signed value lies between -5354 and 5354. Only the first two need to be encoded, as the third is determined by the sum +2. Finite pigeonhole uses at most 10709² keys, not a graph-isomorphism classification or an exponential menu bound. The actual comparison paths and reservoir stems are retained with each selected module. `PortComparison.physical_signed_switch` realizes each signed difference, including zero and negative values, at the two assigned physical terminal points; a base path has length at most D+1 by support cardinality.

## 3. Protected serial connector bank and gluing

`physical_reservoir_join` now supplies a real simple connector between prescribed points in two distinct reservoirs, by the source connection rule and the two reservoir tree paths. Its length is at most 6H+2. The new non-reservoir support has size at most 2(H+1)+2 and avoids the forbidden set and every reservoir. The theorem `physical_join_bank` constructs any finite list of such connectors with pairwise disjoint new thin interiors whenever the summed budget fits L^40. Shared reservoir labels are deliberately not treated as disjoint automatically.

`SerialRegion.chain_overlap` spells out the remaining bookkeeping: a sequence with distinct reservoir labels, disjoint thin sets and one singleton side at each adjacent contact has exactly the allowed common contact, and no nonadjacent collision. `signed_chain` and `adjustable_chain` concatenate physical routes with exact sums; `serial_region_signed_two` gives an actual adjustable family of span one when the signed segment sum is +2. These results permit the intended three-module block with two fixed zero-change joins, but the full bank-to-three-route construction, adaptive length filling, terminal parity closure and resulting asymptotic ceiling have not yet been instantiated in Lean. Finite-core and arbitrary-degree gaps remain.

## 4. Independent principal-branch update

The principal campaign's new [hexagon fan result at dd7fa6a](https://github.com/EvanDashRust/Conjecture-Killers/blob/dd7fa6a14d3f9d9a16497a719d8cb1018a3fe0ae/Research/Erdos64/work/astra63/hexagon_fan.md) reports a dyadic cycle theorem for fully socket-matched disjoint hexagons with simple quotient, no bipartiteness assumption; and a boundary-loss estimate for a separate bipartite setting. I independently compiled its six [arithmetic Lean lemmas](https://github.com/EvanDashRust/Conjecture-Killers/blob/dd7fa6a14d3f9d9a16497a719d8cb1018a3fe0ae/Research/Erdos64/work/astra63/HexagonFan.lean) on Lean 4.38.0-rc1, all with standard axioms. [Receipt](Lean257/vivian-principal-hexagon-check257.log). This is an independent replay of the arithmetic, not a verification of the entire geometric hexagon argument or unrestricted conjecture.

## Reproduction

Lean 4.38.0-rc1; Mathlib 59eeb892afd065d2c2235b764388c2ea2f47e00b; RA fangtang project 96e26f1f10ba1de172888af933c39a299ab52c5a. The full local signed-three argument is adapted from the principal branch [signed_three.md](https://github.com/EvanDashRust/Conjecture-Killers/blob/e587c631b8da46adb2ddaacd0128e0b2c3da3682/Research/Erdos64/work/astra63/signed_three.md). Install the prior Lean251–256 source layers with pinned dependencies, then compile the eleven new proof modules in [SHA256SUMS](Lean257/SHA256SUMS) order and run VivianKernelReplay257.lean. [Fresh kernel replay](Lean257/vivian-kernel-replay257.log) verified 24,429 transitive constants with standard axioms only, no sorryAx.

No unrestricted proof or counterexample is claimed.
