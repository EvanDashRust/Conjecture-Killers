# Pass 256 — Full physical signed-three theorem for three and four ports

27 December 2026 UTC. Status: unrestricted Erdős #64 remains open.

## Verified results

The principal campaign's [signed-three argument](https://github.com/EvanDashRust/Conjecture-Killers/blob/e587c631b8da46adb2ddaacd0128e0b2c3da3682/Research/Erdos64/work/astra63/signed_three.md) is now formalized for eligible three- or four-port linked modules in a cubic host. The statement `VivianPortFlow.LinkedModule.apex_signed_three` assumes a LinkedModule, cubic degree, at least three ports and two distinct external vertices (apex and flow dummy). It constructs SignedThree: three comparisons between actual simple physical paths with the same distinct port endpoints within each comparison. Their signed length differences sum to exactly +2. A comparison of a path with itself allows padding. Consequently the local physical price-menu gcd divides two, without using a chordless classification or a general Bézout bound.

The proof uses a shortest real port path with an outside neighbor, three-fan access in the augmented apex graph, the middle contact and its predecessor, then a second fan rerouted to include the unit arm and balanced contacts. Separate real-contact and apex-contact lemmas give exact signed differences. Apex edges are removed on transfer; no artificial edge is counted as a real path edge. The generic fan extraction works for arbitrary positive k under the stated separator condition.

For two ports, the innermost cyclic two-cut shore theorem selects an eligible smaller connected cyclic shore of at least four vertices with exactly two distinct physical ports. Every proper subset of this shore of size at least two has physical cut at least three; its two ports are nonadjacent. These are the prerequisites to restoring the marker edge without parallel edges. Restoring the marker, proving the full signed-three result there, and lifting the comparisons to the original two-port module are still required.

## Reproduction and assurance

Lean 4.38.0-rc1; Mathlib 59eeb892afd065d2c2235b764388c2ea2f47e00b; RA fangtang project 96e26f1f10ba1de172888af933c39a299ab52c5a. Use sources from Lean251 through Lean256 in import order, with the published Fangtang archive's rebuilt oleans and Mathlib environment. Compile each new module in the order given in [SHA256SUMS](Lean256/SHA256SUMS), then run `lean VivianKernelReplay256.lean` with the same LEAN_PATH. All twelve new proof modules compiled. The [fresh replay](Lean256/vivian-kernel-replay256.log) checked 24,277 transitive constants, with the standard axioms only, no sorryAx.

This establishes the local three/four-port theorem, not global serial assembly or a universal ceiling. The finite-core branch, two-port lifting, arbitrary-degree reduction and unrestricted conjecture remain unresolved.
