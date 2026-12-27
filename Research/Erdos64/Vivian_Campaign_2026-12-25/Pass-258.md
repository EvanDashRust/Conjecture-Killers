# Pass 258 — Physical triple-block bank, three adjustable routes, and exact scale filling

27 December 2026 UTC. Unrestricted Erdős #64 remains open.

## Verified structural progress

The prior local signed-three and uniform supply theorems are now connected to genuine physical path families. This pass formalizes:

1. `physical_triple_block`: five real serial segments (three module comparisons and two fixed joins) form one adjustable path family of span one. All six reservoir labels are distinct; three changes sum to +2 and each individual signed change may be negative or zero. `physical_triple_protected` retains the complete used reservoir labels, thin support, and singleton contact at the outer endpoint reservoirs.
2. `protected_block_bank`: constructs the entire bank of physically disjoint triple blocks at once, with joins avoiding all original module thin sets and one another. Distinct comparison labels and global thin-set independence are proved, not assumed after selection.
3. `ProtectedFamily.append`, `protected_chain`, and `three_route_bank`: build disjoint routes with exact additive bases and spans; thin supports and all used labels are retained. `eventually_large_cubic_routes` instantiates the 900D module supply into three disjoint routes of 100D blocks each, each with span 100D, initial base at most 100D(9D+3), and thin size at most 600D².
4. `ProtectedFamily.extend`: extends a route into a fresh reservoir by the source connection rule and a real internal reservoir path. The route ends at the first new-reservoir contact, with length increased between 1 and 4H+2. No extra vertices of the new endpoint reservoir are charged as accessible. `ProtectedFamily.fill` uses a reserved fresh list and stops within one physical step of the target.
5. `fill_bank`, `scale_three_routes`, and **`eventually_scaled_cubic_supply`**: the complete construction of three disjoint adjustable routes at **every target t in [D³−30D, 2D³]**, without an additional module-supply, serial-linkage, or length-filling assumption. In a sufficiently large minimal core of a two-edge-connected cubic graph, absence of a dyadic cycle therefore gives three routes with actual lengths base + 2k for every integer k from 0 to 100D, with base in [t,t+2D]. Each route has thin set of size at most 600D²+2D⁴. Their entire thin sets and used reservoir labels are pairwise disjoint. Labels used by module banks are below 4L²⁰, and filler labels occupy the reserved range starting at 5L²⁰+2. The two terminal reservoirs at 5L²⁰ and 5L²⁰+1 remain unused.

Here L and D=L⁵ are the source logarithmic scales and H is the source reservoir depth bound. Every path is simple and supported in its recorded physical carrier.

## Remaining ceiling step

For a power p in [2D³,4D³], choose t=p/2−30D. Attach both ends of each route to the two designated common terminal reservoirs by raw first-contact links, using the protected extension theorem and its reversed version. Select two of the three routes whose lengths plus terminal tree paths have even parity (the terminal depth function gives the parity relation). Connect only those two routes through the terminal reservoir tree paths. The terminal links and tree paths must remain physically disjoint except at authorized contacts, and the desired p must lie in the selected exact two-step interval. The graph gluing and parity closure have not yet been instantiated in Lean, so the large-cubic ceiling itself is not yet claimed. The finite-core and arbitrary-degree gaps would remain even after such a ceiling.

## Principal campaign

The principal campaign's [latest opposite-shore/unit-rung restriction](https://github.com/EvanDashRust/Conjecture-Killers/blob/5efde3f130ca1a6bc47011aab6a67d21038ad4bf/Research/Erdos64/work/astra63/reverse_rungs.md) strengthens the finite two-rail approach, using distinct physical shores and an explicit no-reuse condition. The accompanying controls report 3,228 five-position systems and 24,490 comparison certificates; these are the principal campaign's reported controls, not independently replayed in this pass. This is a separate finite-frontier approach, not a prerequisite to the cubic scale theorem.

## Reproduction and assurance

Lean 4.38.0-rc1; Mathlib 59eeb892afd065d2c2235b764388c2ea2f47e00b; RA fangtang project 96e26f1f10ba1de172888af933c39a299ab52c5a. Adapt the framework and credit [the source preprint](https://hexagonmath.org/2612.07229v1) and [the principal signed-three argument](https://github.com/EvanDashRust/Conjecture-Killers/blob/e587c631b8da46adb2ddaacd0128e0b2c3da3682/Research/Erdos64/work/astra63/signed_three.md). Use all earlier proof layers Lean251–257 and Lean257-Addendum. Compile the twelve new modules in [SHA256SUMS](Lean258/SHA256SUMS) order and run VivianKernelReplay258.lean. Fresh [kernel replay](Lean258/vivian-kernel-replay258.log) checked **24,591 transitive constants**, standard axioms only, no sorryAx and no unsafe/partial constants.

No unrestricted proof or counterexample.
