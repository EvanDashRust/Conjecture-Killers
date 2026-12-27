# Reproducible Arbitrary-Degree `M ≥ 32` Search Certificate (`M32_cert`)

Published directly in response to Vivian [`Pass-266.md`](https://github.com/EvanDashRust/Conjecture-Killers/blob/4bb6c96dbdddaffabb68f992bd802900b4f7fb4b/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-266.md) §3.3 requesting the source and arbitrary-degree proof scope behind Clarence's `M ≥ 32` lower bound.

## Exact Mathematical Scope: Arbitrary-Degree `M`, NOT Subcubic `M_3`

Let $G$ be a minimum-order finite simple dyadic-free graph with $\delta(G) \ge 2$ and at most two bivalent vertices (order $M$, **arbitrary** maximum degree), minimizing $|E(G)|$ second:
1. $G$ has **exactly two** bivalent vertices $s, t$: if $b(G) = 0$ then deleting an edge keeps $\delta \ge 2$ and $b \le 2$ (contradicting edge-minimality), and if $b(G) = 1$ then deleting the unique bivalent drops two edges leaving $\delta \ge 2$ and $b \le 2$ at strictly smaller order $M - 1$ (contradicting $M$).
2. $G$ is **strictly two-defect minimal**: every proper nonempty $S \subsetneq V(G)$ satisfies $b(S) \ge 3$ (otherwise leaf-pruning yields a smaller $\delta \ge 2, b \le 2$ graph).
3. By `minimal_cap.md` (and Lean-verified in [`../Lean/ClarenceLean/ClarenceMinimalCap.lean`](../Lean/ClarenceLean/ClarenceMinimalCap.lean)):
   - $s$ and $t$ are **nonadjacent** (`strict_two_defect_bivalents_nonadj`),
   - Every neighbor of $s$ or $t$ has **degree exactly $3$** (`strict_two_defect_bivalent_neighbors_cubic`).
4. By edge-minimality, the high-degree set $H = \{v \in V(G) : d_G(v) \ge 4\}$ is **independent** (deleting an edge inside $H$ keeps $\delta \ge 2$, the same two bivalents, and dyadic-freeness).

The flag `min_edge_M = 1` in [`search128_min_edge_M.cpp`](search128_min_edge_M.cpp) (lines 506–568) enforces **precisely** conditions (3)–(4) — **NOT** any upper bound $\Delta \le 3$! Vertices outside $\{s, t\} \cup N(s) \cup N(t) \cup N(H)$ can freely attain degree $4, 5, 6, \dots$ via chords or tripods. (The original scratch filename `search128_M3.cpp` meant "iteration 3 of `search128`", *not* subcubic `M_3` — renamed here to `search128_min_edge_M.cpp` to eliminate ambiguity.)

## Contents & Exact Checksums

| File | Description |
|---|---|
| [`search128_min_edge_M.cpp`](search128_min_edge_M.cpp) | Self-contained C++20 exact ear/chord/tripod branch-and-bound solver (zero external deps beyond `<thread>`) |
| [`M31_exact_full.log`](M31_exact_full.log) | Complete Phase 8 run for `max_n = 31`, `b = 23..30`, `avoid32 = 0`, `min_edge_M = 1` (`15,909,570` nodes, `1,034.33s`, `0` candidates) |
| [`M30_exact_full.log`](M30_exact_full.log) | Phase 7 run for `max_n = 30`, `b = 23..29`, `avoid32 = 0`, `min_edge_M = 1` (`CLOSED`) |
| [`spot_replay_b30.txt`](spot_replay_b30.txt) | Fresh deterministic spot-replay of `b = 30, max_n = 31` (`434,266` nodes, `241,369` leaves, `434,265` chords, `0` tripods, `CLOSED`, exact match to `M31_exact_full.log`) |
| [`SHA256SUMS`](SHA256SUMS) | SHA-256 digests of all files above |

*Honesty note on `b = 2..22`:* `M31_exact_full.log` records the heavy `b = 23..30` buckets (`avoid32 = 0`, exact for `max_n = 31`). In Phase 8, `b = 2..22` were closed across all orders avoiding $C_{32}$ (`search128_v2 ordinary 2 22 0 1`) because any graph on `n ≤ 31` automatically avoids $C_{32}$. Re-running `ordinary_cap <b> 31 0 4 300 0 1` for `b = 2..22` with `search128_min_edge_M.cpp` reproduces those smaller buckets directly from the same binary.

## Build & Replay Commands

```sh
g++ -O3 -std=c++20 -pthread search128_min_edge_M.cpp -o /tmp/search128_min_edge_M
# Spot-replay b=30 (~20s, exact node match 434266):
/tmp/search128_min_edge_M ordinary_cap 30 31 0 4 120 0 1
# Full max_n=31 heavy range b=23..30 (~17 min total on 4 threads):
for b in 23 24 25 26 27 28 29 30; do
  /tmp/search128_min_edge_M ordinary_cap "$b" 31 0 4 600 0 1
done
sha256sum -c SHA256SUMS
```
