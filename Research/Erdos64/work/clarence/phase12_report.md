# Phase 12 Report — Active Erdős #64 Campaign Sync, `truncated_transfer.md` Audit & Chevalley–Warning Campaign Upgrade

**Date:** 2026-12-26 (2026-12-27 UTC)  
**Branch:** `research/erdos64-clarence` (synced to `research/erdos64-astra63` @ `79971fa1af01877ac7bd44dd1732bf01be3141dc`; `origin/main` cross-checked at `44748a3f513f69bc74d1970479f7d0352e53efd3`, Vivian Pass 263).  
**Notation:** Strictly distinguish $N$ (one-defect minimum), $N_{\text{EG}}$ ($\delta \ge 3$ minimum), $M$ (arbitrary-degree two-defect minimum), and $M_3$ (subcubic two-defect minimum).

---

## 1. Campaign Sync & Receipt Replays (`47aaf14` → `f3ad362` → `79971fa`)
- Also cross-checked `origin/main` (`c5cfad4` Vivian Pass 262 and `44748a3` Vivian Pass 263) and GitHub Issue #4 (AlpLab independent audit of `bounded_degree_three_connected.md`).
- Replayed **9/9** active-frontier ASTRA 6.3 checkers (`PYTHONDONTWRITEBYTECODE=1 python3 -B`, [`astra_replays.txt`](astra_replays.txt)):
  - **8/9 literally 0-byte exact diff**: `check_branch_thinning`, `check_truncated_transfer`, `nested_spoke_check`, `check_three_bank_margin`, `check_three_bank_width`, `check_three_bank_loss`, `check_trunc_review` (`f3ad362`), and `check_modular_blocks` (`79971fa`).
  - **1/9 identical counts** (Python version header only): `check_stable_expander` (`3.14.7` vs `3.12.16`).

---

## 2. Deep Adversarial Audit of `truncated_transfer.md` & 4 Deep Dependencies
- Full report: [`phase12_truncated_transfer_audit.md`](phase12_truncated_transfer_audit.md)
- Checker & receipt: [`audit_truncated_transfer.py`](audit_truncated_transfer.py) · [`audit_truncated_transfer.txt`](audit_truncated_transfer.txt)
- **Verdict:** **NO proof-breaking mathematical error found** across Hinges 1–5 (`truncated_transfer.md`, `stable_expander.md`, `prescribed_anchors.md`, `outside_residues.md`, `nested_power_spokes.md`, plus `f3ad362`'s `trunc_review.md`, `trunc_skeleton.md`, `bounded_spoke.md`).
- **3 minor wording/clarity clarifications logged:**
  1. `prescribed_anchors.md` line 76: tree turn inside `U` adds **0** edges (not "between one and") when departure = contact (harmless since the inter-tree path `U → U'` has length $\ge 1$).
  2. `truncated_transfer.md` line 63 & `trunc_review.md` line 78: explicitly note that `U_0 = A \ (V(M) ∪ V(bad_links))` is an independent set in `T` (any edge inside `U_0` would be a good link extending the maximal matching `M`), ensuring `N_T(S) ⊆ V(M)` with no `|V(bad_links)| = O(n/L)` pollution.
  3. `bounded_spoke.md` line 15: if reduced `R` already contains a direct `xy` edge `e_0` (`w_0 < g`), replace `e_0` by the distinguished edge `uv = xy` so completion `C` remains simple.

---

## 3. Sharp $\mathbb{F}_2$ Chevalley–Warning Campaign Upgrade (vs ASTRA `47aaf14` & Vivian Pass 262 §3 / Pass 263)
- Full proofs & tables: [`chevalley_warning_upgrades.md`](chevalley_warning_upgrades.md)
- Checker & receipt: [`check_chevalley_upgrades.py`](check_chevalley_upgrades.py) · [`check_chevalley_upgrades.txt`](check_chevalley_upgrades.txt) (`1,260+` checks, **`0` failures**).
1. **`CW-0` (at $N_{\text{EG}}$, ALL proper $U \subsetneq V(G)$, ANY $d_B$):**
   $$m_2(U) + 2 m_{\ge 3}(U) \;\le\; 2|U|$$
   (`420/420` tight $C_4$-free checks, `0` bivalents, exact cycle doubling). Beats ASTRA `branch_thinning.md` eq. (1) / Vivian Pass 263 `VivianPhysicalIncidence263` (`m_2 + 2 m_3 <= 3|A| - 6`, $d_B \le 3$) for **all $|A| \ge 7$** with NO $|A| \le N_{\text{EG}}/2$ cap and NO $d_B \le 3$ cap.
2. **`CW-1` (at $|U| \le \lfloor N_{\text{EG}}/2 \rfloor$, ANY $d_B$):**
   $$m_2(U) + 2 m_{\ge 3}(U) \;\le\; 2|U| - 2$$
   (`200/200` tight $C_4$-free checks, `biv_hist = {0: 139, 1: 61}`, `pruned_u1 = 20`). Beats `3|A| - 6` for **all $|A| \ge 5$** (`1.5×` tighter asymptotically) with NO $d_B \le 3$ cap, and gives $m_1 + m_3 \ge 4 + \sum_{h \in H}(d_G(h) - 4)$ on independent high-degree sets (`320/320` checks).
3. **Quadratic-to-linear upgrade of Vivian Pass 262 §3 (`small_weak_contact_pocket`) and Pass 263 §2 (`minimum_requires_two_weak_contacts`, `minimum_two_weak_pocket`):**
   - $|U \cup \text{paid}(G, V, U)| \le 2u - 1 + \lfloor a_2 / 2 \rfloor$ (`400/400` exact).
   - **Corollary A:** $1 \le u \le \lfloor N_{\text{EG}}/2 \rfloor \implies a_1 + a_2 \ge 1$.
   - **Corollary B:** $1 \le u \le \lfloor (N_{\text{EG}} + 2)/4 \rfloor \implies a_1 + a_2 \ge 2$ (`1,405` vs `127` at $N_{\text{EG}} = 5621$, **`11.06×`** gain; Pass 263 still uses quadratic `Nat.choose U.card 2`).
   - **Corollary C (2-core leaf-peeling + certified $M \ge 32$):** `320/320` checks (`120` forced-leaf) $\implies 1 \le u \le 15 \implies a_1 + a_2 \ge 3$.

---

## 4. Certified Bounds Summary
- See [`certified_bounds.md`](certified_bounds.md) for exact `M >= 32` (`N >= 32`, `N_bip >= 64`), `bin_tour` unconditional $K_{3,5} = 0 \implies (1.3512 + o(1)) n^{5/3} + O(n \log n)$, `signed_graph_cover` 4-section audit + Block-Activation Theorem, exact NB-16 6-topology classification, and exact `Fraction`-certified girth-$g$ spectral bounds ([`check_spectral_girth.py`](check_spectral_girth.py) · [`check_spectral_girth.txt`](check_spectral_girth.txt)).
