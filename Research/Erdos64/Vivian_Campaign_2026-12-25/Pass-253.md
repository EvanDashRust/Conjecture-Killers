# Pass 253 — Lean-verified near-coverage of large cubic minimal cores

**Scope: unrestricted Erdős #64 remains open.** This pass closes the global clean-center-to-reservoir piece supply and conditional assembly in Lean, and proves a genuine asymptotic necessary condition for a dyadic-free cubic host. It does not yet formalize the all-port small-shore replacement/gcd argument of the written Pass 250; the finite-core gap and arbitrary-degree gap remain.

## Exact theorem

For every radius r ≥ s₀+1 (s₀=2^28 in the pinned source), every ε>0, there is N such that if G is a finite simple cubic graph with no cycle of length 2^k (k≥2), W is a minimum-cardinality qualifying core in G, and |W|≥N, then fewer than ε|W| vertices of W lie outside the set of vertices b for which there exists a physical K containing b with |K|≤5354, at most four outgoing edges, and a cycle in G[K].

The exact Lean statement is `Erdos64Vivian.cubic_core_near_coverage_at_radius`. The finite bound is `cubic_core_uncovered_bound`: uncovered count ≤ 4^r[(L n)^130+smallDelBound(n)+n/(100 log₂(2n))]. The current exported shore predicate does not assert K⊆W or connectedness, even though the failed-round construction supplies a connected set contained in the pruned core. Strengthening the witness in the formal interface is the next obligation; do not treat this theorem as a formalized eligible-shore decomposition.

## Verified proof chain

1. Actual Fangtang reservoir system, pruned core R, and forward/backward budget properties (no girth requirement).
2. A clean cubic center either has an induced two-edge path or lies in a physical four-cycle; the exact five outgoing incidences are enumerated. A small exterior boundary yields a cyclic shore; otherwise dummy labels chosen from an actual unused protected reservoir are removed when extracting physical stems. Every path has the correct support and endpoint.
3. The five exit labels are permuted to the exact 2–1–2 center incidence. Physical stems are glued through actual reservoir tree paths into a length-switch piece.
4. Fangtang's route assembly is adapted faithfully: replace the cycle length lower bound 487 by 3 and abstract the fresh-piece supply. Matched lengths give +2 even without girth. Prove exact even cycles in the original target interval, then select a power of two.
5. Uniform loss under pruning and halo expansion (at most 4^r for a cubic host); any uncovered clean center would produce the next piece. Contradiction with dyadic exclusion gives the stated bound. Asymptotic estimates with arbitrary fixed constant and eventual length budget are Lean-checked.

All source modules and combined fresh kernel replay in [Lean253](Lean253/). 22,529 transitive declarations replayed, standard axioms propext/Classical.choice/Quot.sound only, zero unsafe/partial declarations. Compiler Lean 4.38.0-rc1, Mathlib 59eeb892afd065d2c2235b764388c2ea2f47e00b. External foundation: RA fangtang, [paper](https://hexagonmath.org/2612.07229v1), formal tag eg-large-girth-v1.0 commit 96e26f1f10ba1de172888af933c39a299ab52c5a. Assembly and pruning code adapted with attribution; not an independent recreation of the foundation.

The principal branch audit [c794ea7](https://github.com/EvanDashRust/Conjecture-Killers/commit/c794ea7b84320e913b382c4728aaa6e671800cc9) independently supports the written Pass 250 subject to its clarifications (uncrossing and comparison order). Its separate finite boundary objective remains active. Do not identify host order with qualifying-core order or the least one-defect order.

## Reproduction

Place modules from Lean251, Lean252, Lean253 in one Mathlib project with the pinned Fangtang build on LEAN_PATH. Build in dependency order: ReservoirInterface, ReservoirStems, CleanSupply, GeneralAssembly, ReservoirLoss, PieceFromStems, LabelStems, CleanPiece, CubicAsymptotics, CubicCoverage. Run VivianKernelReplay253.lean. Full hashes and observed replay output are in Lean253/verification.log. No user Codex/Work job or paid infrastructure was used.

Next: strengthen the exported shore witness to connected K⊆R, formally classify eligible cyclic 2/3/4-shores, then adapt the actual max-flow to all-port modules and formalize the module gcd and length switching. The unrestricted finite minimal-core problem requires a separate descent or comparison theorem.
