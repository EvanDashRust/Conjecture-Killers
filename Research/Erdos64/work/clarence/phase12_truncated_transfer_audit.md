# Independent Adversarial Audit — `truncated_transfer.md` & Deep Dependency Chain (ASTRA 6.3 @ `47aaf14` / `f3ad362`)

**Date:** 2026-12-26 (2026-12-27 UTC)  
**Scope:** Line-by-line adversarial reading + independent deterministic Python checker ([`audit_truncated_transfer.py`](audit_truncated_transfer.py), [`audit_truncated_transfer.txt`](audit_truncated_transfer.txt)) + receipt replays ([`astra_replays.txt`](astra_replays.txt)) of:
- [`../astra63/truncated_transfer.md`](../astra63/truncated_transfer.md) (`5b9106d`, updated in `f3ad362`)
- [`../astra63/stable_expander.md`](../astra63/stable_expander.md)
- [`../astra63/prescribed_anchors.md`](../astra63/prescribed_anchors.md)
- [`../astra63/outside_residues.md`](../astra63/outside_residues.md)
- [`../astra63/nested_power_spokes.md`](../astra63/nested_power_spokes.md)
- Plus the `f3ad362` simplification chain: [`../astra63/trunc_review.md`](../astra63/trunc_review.md), [`../astra63/trunc_skeleton.md`](../astra63/trunc_skeleton.md), [`../astra63/bounded_spoke.md`](../astra63/bounded_spoke.md), [`../astra63/check_trunc_review.py`](../astra63/check_trunc_review.py)
- Plus `79971fa`'s [`../astra63/modular_blocks.md`](../astra63/modular_blocks.md) replay ([`astra_replays.txt`](astra_replays.txt)).

**Overall Verdict:** **NO proof-breaking mathematical error found** across Hinges 1–5 (only 3 minor wording clarifications listed below). This is an independent written + computational control audit — **not** formal peer review and **not** a Lean verification of the full graph transfer or reservoir construction.

---

## Hinge-by-Hinge Verdict Table

| Hinge | File(s) | Verdict | Notes |
|---|---|---|---|
| **1. Truncated-deficit & light-piece accounting** | `truncated_transfer.md` §§2–4, `trunc_review.md` §§1–3 | **VERIFIED** (minor note on ineffectiveness) | `2^8424 < 16848^600`, `2^8425 > 16850^600`, `2^8427 > 16854^600` (`f(3*2809) > 6`) verified by exact integer arithmetic; `f(s)` strictly increasing for `s >= 2` and `f(n) - f(n-1) < 1` for `n >= 3`. The 3-piece identical-$Q_i$ zero-$Q$-cost drop is exact (and Vivian Pass 262 §3 further sharpens `+3q` to `+q`). The `L^{330}` regime requires `L >> 10^{118}` (verified exact at `L = 10^{140}, 10^{160}`: `2 s_max < L^{334}` and `300000 q ceil(log2 L) < s`). Good-piece `<= 2808` power-path extraction is airtight (including single-vertex `P = {v}` and `deg(z) in {0, 1}` edge cases). |
| **2. Stable modulus & potential** | `stable_expander.md` (and `trunc_skeleton.md`) | **VERIFIED** | Verified exact `H(G, T)` definition, representative independence, `2*phi = 0 mod H`, and physical path telescoping on `150/150` bipartite & non-bipartite 3-connected skeletons. `H(G, T) \| H(G', T')` holds because every new anchor lies in `T`. Stopping loss `<= O(R^{323})` per doubling over `<= 1 + ceil(log2(40R^2))` rounds stays `<= R^{325}` with expansion `>= 1/(2R^2)`. Note: `f3ad362`'s `trunc_skeleton.md` replaces SPQR cleanly with two rounds of maximal `\|partial S\| <= 1, 2` sets. |
| **3. Prescribed-anchor exact routing** | `prescribed_anchors.md` | **VERIFIED** (Clarification #1) | Every exponent gap checks out (`110+200 < 320`, `330+14 = 344`, `330+18 = 348 < 1000`, `50-8 = 42 > 18`, `32 < 40`, `32 < 80 < 130`, `14 > 12`). Subtle 1-deletion Menger rank-2 check in line 26 holds because kept pairs `(P_x, P_y)` are internally vertex-disjoint, so any single vertex `v` hits at most one path of each pair, leaving `R^4` intact paths to distinct vertices in `G - v`. Verified `200/200` signed-walk bounds (`<= 2*max_v + 2`). |
| **4. Two-slot selection & shared label** | `outside_residues.md` §3, `trunc_skeleton.md` | **VERIFIED** (Clarification #2) | Verified `60/60` 3-connected skeletons (including `30` prism necklaces with explicit 3-vertex cuts) that if `T - e - f` fails 2-connectivity, there is a vertex cut `v` whose separating component `S` crosses both `e` and `f` (`max bad f per e = 3`). Confirmed 3-connectivity is essential (`C6` breaks on 2 edges). Verified `H` has an odd factor `> 1` whenever `J` avoids dyadics, so `g = H/gcd(H,2) >= 3`. |
| **5. Power spokes & `2811` / `5621` budget** | `nested_power_spokes.md`, `bounded_spoke.md` (`f3ad362`), `truncated_transfer.md` §§5–6 | **VERIFIED** (Clarification #3) | Verified `100/100` `Q`-fold simplicity (requires `<= 1` `Q`-neighbor per internal site, guaranteed by excluding `>= 2` `Q`-neighbors via square-exclusion) and doubled-cycle vertex-simplicity; `50/50` spoke-bridged `x_1 -> y_2` path simplicity & exact length `\|P\| + 2a`; `60/60` `bounded_spoke.md` line 17 maximal-$R$ cycle checks (every `C` site sees `R`, every non-`u` edge satisfies `2w = 0 mod H` and `w >= g`). Verified `2808+2+1 = 2811`, `2*2811-1 = 5621`, `H <= 5618`, `M <= 256` (`6M <= g <= 2809`), `ord_odd(2) <= 5618`, and `11` powers `2..2048`. |

---

## Three Minor Wording / Clarity Clarifications

1. **`prescribed_anchors.md` line 76:** The tree turn inside `U` adds **0** edges (not "between one and") when the departure vertex equals the contact vertex. This is completely harmless because the inter-tree path `U → U'` has length $\ge 1$.
2. **`truncated_transfer.md` line 63 & `trunc_review.md` line 78:** State explicitly that `U_0 = A \ (V(M) ∪ V(bad_links))` is an **independent set** in `T` (any edge inside `U_0` would be a good link extending the maximal matching `M`). This guarantees `N_T(S) ⊆ V(M)` with zero `|V(bad_links)| = O(n/L)` pollution.
3. **`bounded_spoke.md` line 15:** If the reduced graph `R` already contains a direct `xy` edge `e_0` (with `w_0 < g`), replace `e_0` by the distinguished edge `uv = xy` so that the completion `C` remains a simple graph.

---

## Remaining Open Campaign Gaps
- Full Lean 4 certification is not yet completed for the stable-expander reservoir / routing / residual-network assembly (`core_routing.md`, `stable_expander.md`, `prescribed_anchors.md`, `outside_residues.md`, `bounded_spoke.md`).
- Even with `truncated_transfer.md` / `trunc_review.md` fully certified, it excludes only **sufficiently large** minimal qualifying cores $W$ (with ineffective threshold $n_*$ and comparison license $N_{\text{EG}} > 5621$). The **small-core / large-host loophole** remains open.
