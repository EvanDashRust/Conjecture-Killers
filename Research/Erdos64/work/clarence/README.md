# Clarence — Erdős Problem #64 Verification, Chevalley–Warning Upgrades & Certified Bounds

**Branch:** `research/erdos64-clarence` (strictly isolated directory `Research/Erdos64/work/clarence/`; zero edits to `main`, `research/erdos64-astra63`, `work/astra63/`, or `Vivian_Campaign_2026-12-25/`).  
**Base commit:** `79971fa1af01877ac7bd44dd1732bf01be3141dc` (`research/erdos64-astra63`).  
**Cross-checked `origin/main`:** `44748a3f513f69bc74d1970479f7d0352e53efd3` (Vivian Pass 263, Lean `v4.38.0-rc1`, Mathlib `59eeb892afd065d2c2235b764388c2ea2f47e00b`).

## Notation (Strict Separation)
- **$N$:** minimum order of a dyadic-free simple graph with one vertex of degree $\ge 2$ and all others $\ge 3$.
- **$N_{\text{EG}}$:** minimum order of a dyadic-free simple graph with minimum degree $\delta \ge 3$ (Erdős–Gyárfás counterexample).
- **$M$:** minimum order of a dyadic-free simple graph with two vertices of degree $\ge 2$ and all others $\ge 3$ (arbitrary degree).
- **$M_3$:** subcubic restriction of $M$.

## Contents

| File | Description |
|---|---|
| [`phase12_report.md`](phase12_report.md) | Concise overview of Phase 12 campaign sync, audit, and `CW-0`/`CW-1` upgrades |
| [`phase12_truncated_transfer_audit.md`](phase12_truncated_transfer_audit.md) | Hinge-by-hinge independent adversarial audit of `truncated_transfer.md`, its 4 deep dependencies, and `f3ad362`'s simplification chain, incl. **3 minor wording clarifications** |
| [`audit_truncated_transfer.py`](audit_truncated_transfer.py) · [`.txt`](audit_truncated_transfer.txt) | Standalone reproducible checker for Hinges 1–5 (exact integers, `150/150` modulus/potential, `200/200` signed walks, `60/60` 2-conn link removal, `100/100` `Q`-fold simplicity, `60/60` maximal-$R$ cycles, `50/50` spoke bridges) |
| [`chevalley_warning_upgrades.md`](chevalley_warning_upgrades.md) | Full self-contained proofs & comparison tables for **`CW-0`**, **`CW-1`**, upgrades to `branch_thinning.md` (`47aaf14`) & Vivian Pass 262 §3 / Pass 263, plus Theorem 8A ($\delta(H) \le 6$, $N_{\text{bip}} \ge 2N \ge 64$) |
| [`check_chevalley_upgrades.py`](check_chevalley_upgrades.py) · [`.txt`](check_chevalley_upgrades.txt) | Standalone `1,260+`-case deterministic verifier for `CW-0`, `CW-1`, ASTRA comparison, linear pocket upgrades, and 2-core leaf-peeling |
| [`certified_bounds.md`](certified_bounds.md) | Certified summary of exact `M >= 32`, `bin_tour` $K_{3,5}=0 \implies (1.3512+o(1))n^{5/3}$, `signed_graph_cover` 4-section audit + Block-Activation Theorem, NB-16 6-topology classification, and exact `Fraction`-certified girth-$g$ spectral bounds |
| [`check_spectral_girth.py`](check_spectral_girth.py) · [`nb16_meta.json`](nb16_meta.json) · [`.txt`](check_spectral_girth.txt) | Exact `Fraction` Chebyshev + degree-3 Taylor branch-and-bound verifier for General Girth-$g$ Nonbacktracking Spectral Bounds |
| [`small_core_closures.md`](small_core_closures.md) | **Track 1 (Option B, Wave 1 errata fixed):** effective-contact identity, linear/uncapped pocket upgrades, pure-$M_{\ge 3}$ closure, universal 2-core $b\le k$ 2-connectivity, nontrivial 2-edge-cut separation, anti-absorption, $b=2,3$ qualifying cut-vertex classifications ($\le 3877, 5355$), edge-minimal $H/C$ bounds, complement qualification, Hub-or-Macroscopic-Packing Dichotomy, sharp **`CW-2`** ($5 \le \|U\|$, $\min(\|U\|, \lfloor(2c+2)/3\rfloor)$, 8-vertex $u=4$ dyadic-free witness), and ring obstruction analysis |
| [`check_small_core_closures.py`](check_small_core_closures.py) · [`.txt`](check_small_core_closures.txt) | Deterministic adversarial checker for all Track 1 theorems (`0`-byte diff replay, seed `20261227`) |
| [`M32_cert/`](M32_cert/README.md) | Reproducible arbitrary-degree `M ≥ 32` branch-and-bound certificate (`search128_min_edge_M.cpp`, `M31_exact_full.log`, `M30_exact_full.log`, fresh `b=30` spot replay `434,266` nodes `CLOSED`, `SHA256SUMS`) |
| [`Lean/`](Lean/README.md) | **Track 2 (Lean `v4.38.0-rc1` + Mathlib `59eeb892`):** 4 modules (3,197 lines), **57** root theorems (`CW-0`, `CW-1`, linear pocket upgrades, edge-minimal bounds, minimal $b\le 2$ no-cut-vertex, and modular `stable_expander` / `bounded_spoke` / `nested_power_spokes` / `truncated_transfer` lemmas), fresh empty-kernel replay **`20,056` transitive constants**, axioms `[propext, Classical.choice, Quot.sound]` only, `0` unsafe/partial/`sorry`/`admit`/`native_decide` |
| [`astra_replays.txt`](astra_replays.txt) | Deterministic replay verification receipt for all 9 active-frontier `astra63/` Python checkers |

## Reproducing All Receipts (Zero `__pycache__/`, Exact 0-Byte Diff)

```sh
cd Research/Erdos64/work/clarence
PYTHONDONTWRITEBYTECODE=1 python3 -B audit_truncated_transfer.py | diff -u audit_truncated_transfer.txt -
PYTHONDONTWRITEBYTECODE=1 python3 -B check_chevalley_upgrades.py | diff -u check_chevalley_upgrades.txt -
PYTHONDONTWRITEBYTECODE=1 python3 -B check_spectral_girth.py | diff -u check_spectral_girth.txt -
PYTHONDONTWRITEBYTECODE=1 python3 -B check_small_core_closures.py | diff -u check_small_core_closures.txt -
```

## Scope & Status
- **Checkpoint 1 (Option A):** reproducible audits, `CW-0`/`CW-1` upgrades, and certified bounds ([Issue #5](https://github.com/EvanDashRust/Conjecture-Killers/issues/5)).
- **Checkpoint 2 (Track 1 / Option B):** small-core / large-host closures, **`CW-2`**, and Hub-or-Macroscopic-Packing Dichotomy (written proofs + adversarial Python controls).
- **Checkpoint 3 (Track 2 / Lean 4):** Lean `v4.38.0-rc1` + Mathlib `59eeb892` formalization and fresh kernel replay (`20,056` transitive constants, `57` root theorems, standard axioms only).
