# Certified Bounds & Earlier Audited Results (Phases 8–11 Summary)

This note collects Clarence's verified earlier bounds referenced by [`phase12_report.md`](phase12_report.md) and [`chevalley_warning_upgrades.md`](chevalley_warning_upgrades.md). All notation strictly separates $N$, $N_{\text{EG}}$, $M$, and $M_3$.

---

## 1. Exact Lower Bound $M \ge 32$ (and $N \ge 32$, $N_{\text{bip}} \ge 64$)
- **Tool:** exact branch-and-bound / canonical search (`search128_M3.cpp`, Phase 8, `b = 23..30`, `max_n = 31`).
- **Search totals:** **`15,909,570` nodes** in **`1,034.33s`**, all `8` residue/edge buckets `CLOSED`:
  - `b=23`: `1,358,306` nodes (`52.37s`)
  - `b=24`: `2,057,873` nodes (`89.53s`)
  - `b=25`: `2,863,955` nodes (`150.93s`)
  - `b=26`: `3,129,145` nodes (`209.43s`)
  - `b=27`: `2,869,239` nodes (`226.42s`)
  - `b=28`: `2,154,181` nodes (`183.28s`)
  - `b=29`: `1,042,605` nodes (`103.40s`)
  - `b=30`: `434,266` nodes (`18.98s`)
- **Consequences:** $M \ge 32 \implies N \ge 32$, $N_{\text{EG}} \ge 32$, $N_{\text{bip}} \ge 2N \ge 64$ (via Theorem 8A), and every `missing_terminal.md` witness has order $|W| \ge 31$.
- *(Note: per campaign prioritization, pushing $M \ge 33$ is currently deferred in favor of the small-core roof gap and Lean 4 formalization.)*

---

## 2. Unconditional `bin_tour.md` Extremal Bound ($K_{3,5} = 0$)
- Two-language verified (C++20 + independent Python verifier):
  - Separated **$K_{3,5} = 0$** (invariant under all $S_3 \times S_5$ orderings) $\implies |E(G_{\text{bin}})| \le (1.3512 + o(1)) n^{5/3} + O(n \log n)$.
  - Also **$K_{4,4} = 0$**.
  - Minimal ordered `ZERO` patterns (two-language exact node-count match): `Q3[3210] - 2e` has `0/66 ZERO` (11 edges minimal), `Q3[3120] - e4, -e7` are `ZERO`, and `K222-(01)(23)(45) - e` is `3/12 ZERO` (any edge of `{(0,5), (1,2), (3,4)}`).
  - *(Note: an earlier tentative $O(n^{8/5})$ claim from $Q_3$ was retracted after an all-24-permutation audit showed 22/24 orderings survive.)*

---

## 3. `signed_graph_cover.md` 4-Section Audit & Block-Activation Theorem (Phase 11)
- Exact `Fraction` enumeration on `54` small 2-connected signed multigraphs ($|E| \le 11$): `769` nonzero balanced functionals, `290` unique balanced simple cycles, sharp **`max edge load = 33.0`**, sharp **`min hit weight = 1.0`**.
- Stress test on `168` larger 2-connected signed graphs: **`168/168`** Section 3 union-connectivity passed.
- **Block-Activation & Inactivity Obstruction Theorem (`222/222` exact):** a pair $P_i = \{e_i, e'_i\}$ is inactive iff either $P_i$ is a 2-edge cut **or** $P_i$ is a **minimal** 2-edge balancing set ($B - P_i$ balanced and neither $B - e_i$ nor $B - e'_i$ balanced).
- Part C nested-ladder rail-splitting (`120` 3-connected instances): `6,180/6,180` retained subladder ranks (`100%`) remained active.

---

## 4. Exact NB-16 Subcubic Classification & Certified General Girth-$g$ Spectral Theorem
- Reproducible script & receipt: [`check_spectral_girth.py`](check_spectral_girth.py) · [`nb16_meta.json`](nb16_meta.json) · [`check_spectral_girth.txt`](check_spectral_girth.txt).
- Complete classification over connected 3-regular multigraphs $H_0$ on $2k$ vertices yields **6** unique simple subcubic bipartite $\{C_4, C_8\}$-free non-simple NB-16 topologies (`U00..U05`, all containing $C_6$; `diff = 0` on `7/7` real $\{C_4, C_8\}$-free cubic bipartite graphs).
- **3-line Lemma:** In any simple graph of girth $g$, every closed nonbacktracking walk of length $L < 2g$ is a simple cycle.
- Exact `Fraction` Chebyshev $T_{2m}(\cos\theta)$ + degree-3 Taylor branch-and-bound certificate for $Q(z) = z^{16} + 6 z^8$ ($M_{\text{ub}} = 260.5096$, $Q(1) = 7$, $Q(2) = 67072$):

| Class | Girth | `d2` | Forces | Certified Valid `n` Range (Exact `Fraction`) |
|---|:---:|---:|:---:|---:|
| Subcubic bip (`3-reg`) | $\ge 10$ | `0` | $C_{16}$ | **`n <= 260`** |
| Subcubic bip (`k2_1_1` core) | $\ge 10$ | `4` | $C_{16}$ | **`n in [12, 226]`** |
| Subcubic bip (`k3` core) | $\ge 10$ | `6` | $C_{16}$ | **`n in [20, 208]`** |
| Subcubic bip (`apex_4_4` core $H-z$) | $\ge 10$ | `8` | $C_{16}$ | **`n in [32, 186]`** |
| Subcubic gen (`3-reg`) | $\ge 9$ | `0` | $C_{16}$ | **`n <= 130`** |
| Subcubic gen (`2-defect`) | $\ge 9$ | `2` | $C_{16}$ | **`n in [6, 112]`** |
| Subcubic gen | $\ge 9$ | `4` | $C_{16}$ | **`n in [16, 92]`** |

- **Higher dyadic scales ($d_2 = 0$, $Q(z) = z^{2^k}$):**
  - $C_{32}$: gen ($g \ge 17$) `N_max = 32,768` | bip ($g \ge 18$) `N_max = 65,536`.
  - $C_{64}$: gen ($g \ge 33$) `N_max = 2^{31}` | bip ($g \ge 34$) `N_max = 2^{32}`.
