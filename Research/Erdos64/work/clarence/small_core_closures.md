# Small-Core / Large-Host Loophole Closures (Track 1, Option B)

**Verified by:** [`check_small_core_closures.py`](check_small_core_closures.py) · [`check_small_core_closures.txt`](check_small_core_closures.txt) (`0`-byte diff on replay, zero `__pycache__/`, deterministic seed `20261227`).  
**Foundations cited:**
- Clarence [`chevalley_warning_upgrades.md`](chevalley_warning_upgrades.md) (`CW-0`, `CW-1`, linear pocket Corollaries A/B/B+/C).
- Clarence [`certified_bounds.md`](certified_bounds.md) §1 (certified $M \ge 32$, hence $N \ge 32$, $N_{\text{EG}} \ge 32$).
- ASTRA [`../astra63/truncated_transfer.md`](../astra63/truncated_transfer.md), [`../astra63/pass250_review.md`](../astra63/pass250_review.md), and [`../astra63/fixed_two_spare_step.md`](../astra63/fixed_two_spare_step.md).
- Vivian Pass 262 (`c5cfad4`, `origin/main`): `optimized_deficit_union`, `small_weak_contact_pocket`.
- Vivian Pass 263 (`44748a3`, `origin/main`): `one_defect_wedge`, `small_deficit_comparison`, `minimum_requires_two_weak_contacts`, `leaf_prune_deficit`, `minimum_two_deficit_classification`, `minimum_two_weak_pocket`.

*Note:* All proofs below are complete written arguments with independent deterministic adversarial Python verification; Lean 4 certification is tracked separately on this branch.

---

## Notation (Strict Separation)

All graphs are finite, simple, and (unless explicitly noted) **dyadic-free** (containing no simple cycle of length $2^r$ for any integer $r \ge 2$; in particular $C_4$-free, so any two distinct vertices share at most one common neighbor).

- **$N$:** minimum order of a nonempty dyadic-free graph with $\delta \ge 2$ and at most one bivalent vertex ($b(V) \le 1$).
- **$N_{\text{EG}}$:** minimum order of a nonempty dyadic-free graph with $\delta \ge 3$ ($b(V) = 0$).
- **$M$:** minimum order of a nonempty dyadic-free graph with $\delta \ge 2$ and at most two bivalent vertices ($b(V) \le 2$; arbitrary degree). Under this definition $M \le N \le N_{\text{EG}}$ and $N_{\text{EG}} \le 2N - 1$ (via `one_defect_wedge`).
- **$M_3$:** subcubic restriction of $M$.

For a graph $G = (V, E)$ and $S \subseteq V$, define the truncated-degree deficit and qualification threshold (from [`truncated_transfer.md`](../astra63/truncated_transfer.md)):
$$b(S) = \sum_{v \in S} (3 - d_{G[S]}(v))_+, \qquad f(s) = \frac{s}{100\log_2(2s)}.$$
A nonempty subset $W \subseteq V$ **qualifies** if $b(W) \le f(|W|)$, and is an **inclusion-minimal qualifying core** if additionally $b(S) > f(|S|)$ for every proper nonempty $S \subsetneq W$.

For $U \subseteq V$, write $u = |U|$ and partition $V \setminus U$ by $d_U(w) = |N_G(w) \cap U|$:
$$A_i(U) = \{w \in V \setminus U : d_U(w) = i\} \;\;(i = 0, 1, 2), \qquad M_{\ge 3}(U) = \{w \in V \setminus U : d_U(w) \ge 3\},$$
with sizes $a_i = |A_i(U)|$ (also written $m_2(U) = a_2$), $a_3 = m_{\ge 3}(U) = |M_{\ge 3}(U)|$, $\mathrm{paid}(U) = A_2(U) \cup M_{\ge 3}(U)$, and $X = U \cup \mathrm{paid}(U)$.

---

## Summary of Results & Escape Classes Closed

| Result | Status | Scope / Sharp Condition |
|---|---|---|
| **Closure 1** (Thms 1.1–1.5) | **Proved & verified** (`2,100` checks) | Linearized Pass 263 pockets; exact $b(X) = a_1^{\text{eff}} + a_2^{\text{eff}}$; arbitrary-$a_1$ and uncapped-$(a_1,a_2)$ pockets; pure-$M_{\ge 3}$ closure $\|Y\| \le 2\|U\| - 1$; closes $a_1 + a_2 \le 2$ for $1 \le u \le 15$ (with $u = 16$ isolated to $(a_1,a_2,a_3)=(0,2,14)$ under `CW-1`) |
| **Closure 2** (Thms 2.1–2.4) | **Proved & verified** (`577+` graph/cut checks + exact big-int + exhaustive splits) | Universal 2-core $b \le k$ 2-connectivity; **nontrivial** 2-edge-cut 6-vertex separation & no adjacent bivalents on minimal $b \le 2$; exterior anti-absorption (i)–(iv); cut-vertex classifications for minimal qualifying $b=2$ (`2` families, $\le 3877$) and $b=3$ (`6` families, $\le 5355$; no erroneous $b=3$ lower bound `32`) |
| **Closure 3** (Thms 3.1–3.3) | **Proved & verified** (`1,072+` checks + exact constants) | Edge-minimal $H/C$ bounds ($m_1(S)$, $\|C\|$, $\|H\| \le \lfloor(N_{\text{EG}}-2)/3\rfloor$, $\|E(G)\| \le 2N_{\text{EG}}-\|H\|-1-\lceil m_0/2\rceil$ for $H \neq \emptyset$); complement qualification via `CW-1` (incl. $-m_{\ge 3}(U)$); Hub-or-Macroscopic-Packing Dichotomy (closes bounded $t$ when $\Delta = o(N_{\text{EG}}/(n_*\log N_{\text{EG}}))$, low-hub cores, and all $\Delta \le 7$ stops) |
| **Stretch A: `CW-2`** (Thm 4.1) | **Kept, upgraded & Lean-tracked** (`5 \le \|U\|`, `160/160` solves + $u=4$ dyadic-free witness) | For $5 \le \|U\|$: either $m_2 + 2 m_{\ge 3} \le 2\|U\| - 4$ or 2-defect comparison on $\le \min(\|U\|, \lfloor(2c+2)/3\rfloor)$ sites (corrects $u=4$ via 8-vertex dyadic-free `w=5>4` witness). Combined with `M32_cert` ($M \ge 32$), closes all $a_1+a_2\le 2$ pockets through $u=16$ |
| **Stretch B: Rings of $b=2$ cores** | **Honest obstruction** (verified spectra) | `fixed_two_spare_step.md` closes special cases (e.g. $\ell_i = 1, r = 2^m$ or $\ell_i = 1$, all $\delta_i = 2$) but **cannot** close general rings ($L_0 \gg 2r$ or odd $L_0$ with all $\delta_i = 2$) |

---

## 1. Closure 1 — Linear Effective-Contact Pocket & Pure-$M_{\ge 3}$ Absorption Theorem

### Theorem 1.1 (Linearized Pass 263 `minimum_requires_two_weak_contacts`)
Let $G$ be a minimum-order dyadic-free graph with $\delta(G) \ge 3$ (order $N_{\text{EG}}$). For every $U \subseteq V(G)$ with $1 \le u \le \lfloor (N_{\text{EG}} + 2)/4 \rfloor$, we have $a_1(U) + a_2(U) \ge 2$.

**Proof.** Note that $u \ge 1$ is essential (for $u = 0$, $a_1 = a_2 = 0$). For all $N_{\text{EG}} \ge 2$, $\lfloor (N_{\text{EG}} + 2)/4 \rfloor \le \lfloor N_{\text{EG}}/2 \rfloor$ (since $N_{\text{EG}} + 2 \le 2 N_{\text{EG}}$). Hence `CW-1` ([`chevalley_warning_upgrades.md`](chevalley_warning_upgrades.md) §2) yields $a_2 + 2 a_3 \le 2u - 2$, so
$$|X| = u + a_2 + a_3 \;\le\; 2u - 1 + \lfloor a_2/2 \rfloor.$$
If $a_1 + a_2 \le 1$, then $a_2 \le 1$ so $|X| \le 2u - 1$, and Pass 262 `optimized_deficit_union` gives $b(X) \le a_1 + a_2 \le 1$. Since $u \le \lfloor (N_{\text{EG}} + 2)/4 \rfloor \iff 4u - 3 < N_{\text{EG}}$, we have $2|X| - 1 \le 4u - 3 < N_{\text{EG}}$, contradicting Pass 263 `small_deficit_comparison` (via `one_defect_wedge`). $\square$

### Theorem 1.2 (Linearized Pass 263 `minimum_two_weak_pocket` + Zero Slack)
Let $G$ be a minimum-order dyadic-free graph with $\delta(G) \ge 3$ (order $N_{\text{EG}}$). If $U \subseteq V(G)$ satisfies $1 \le u \le \lfloor N_{\text{EG}}/4 \rfloor$ and $a_1(U) + a_2(U) \le 2$, then:
1. $a_1(U) + a_2(U) = 2$,
2. $\delta(G[X]) \ge 2$, $b(X) = 2$, and $X$ has exactly two bivalent vertices (all others of degree $\ge 3$ in $G[X]$),
3. **Zero absorption slack:** $a_1^{\text{eff}}(U) = a_1(U)$ and $a_2^{\text{eff}}(U) = a_2(U)$ (in the notation of Theorem 1.3), meaning every $v \in U$ adjacent to $A_1(U)$ has $d_G(v) = 3$, and every $w \in A_2(U)$ has $N_G(w) \cap \mathrm{paid}(U) = \emptyset$.

**Proof.** Here $a_2 \le 2 \implies \lfloor a_2/2 \rfloor \le 1 \implies |X| \le 2u$, so $2|X| - 1 \le 4u - 1 < N_{\text{EG}}$ (since $u \le \lfloor N_{\text{EG}}/4 \rfloor$). Thus $b(X) \le a_1 + a_2 \le 2$, and `small_deficit_comparison` rules out $b(X) \le 1$. If $X$ had a vertex of degree $0$ in $G[X]$, then $b(X) \ge 3$; if it had a vertex of degree $1$, Pass 263 `leaf_prune_deficit` leaves a nonempty $X'$ with $b(X') \le 1$ and $2|X'| - 1 < 2|X| - 1 < N_{\text{EG}}$, again impossible. Thus $\delta(G[X]) \ge 2$ and $b(X) = 2$ (Pass 263 `minimum_two_deficit_classification`), forcing exact two bivalents and $2 = b(X) = a_1^{\text{eff}} + a_2^{\text{eff}} \le a_1 + a_2 \le 2$ (by Theorem 1.3 below), which forces $a_1^{\text{eff}} = a_1$ and $a_2^{\text{eff}} = a_2$. $\square$

### Theorem 1.3 (Exact Effective-Contact Deficit Identity)
Let $G = (V, E)$ be **any** finite simple graph (dyadic-freeness and minimality are not needed), let $U \subseteq V$, and set $X = U \cup \mathrm{paid}(U) = U \sqcup A_2(U) \sqcup M_{\ge 3}(U)$. Define:
$$a_1^{\text{eff}}(U) := \sum_{v \in U} \big(d_{A_1(U)}(v) - (d_G(v) - 3)\big)_+, \qquad a_2^{\text{eff}}(U) := \big|\{w \in A_2(U) : d_{\mathrm{paid}(U)}(w) = 0\}\big|.$$
Then **identically**:
$$b(X) = a_1^{\text{eff}}(U) + a_2^{\text{eff}}(U).$$
Moreover, if $\delta(G) \ge 3$, then $d_G(v) - 3 \ge 0$ for all $v \in U$, so $0 \le a_1^{\text{eff}}(U) \le a_1(U)$, $0 \le a_2^{\text{eff}}(U) \le a_2(U)$, $b(X) \le a_1(U) + a_2(U)$, and $a_1^{\text{eff}}(U) \le b(U)$.

**Proof.** Partition the sum $b(X) = \sum_{v \in X} (3 - d_{G[X]}(v))_+$ across $X = U \sqcup A_2(U) \sqcup M_{\ge 3}(U)$:
- For $w \in M_{\ge 3}(U)$: $d_{G[X]}(w) \ge d_U(w) \ge 3$, so $(3 - d_{G[X]}(w))_+ = 0$.
- For $w \in A_2(U)$: $d_{G[X]}(w) = d_U(w) + d_{\mathrm{paid}(U)}(w) = 2 + d_{\mathrm{paid}(U)}(w)$, so $(3 - d_{G[X]}(w))_+ = \mathbf{1}[d_{\mathrm{paid}(U)}(w) = 0]$. Summing over $A_2(U)$ yields exactly $a_2^{\text{eff}}(U)$.
- For $v \in U$: since $V \setminus X = A_0(U) \sqcup A_1(U)$ and $v$ has no neighbors in $A_0(U)$, the **only** neighbors of $v$ outside $X$ lie in $A_1(U)$. Thus $d_{G[X]}(v) = d_G(v) - d_{A_1(U)}(v)$, so
  $$(3 - d_{G[X]}(v))_+ = \big(3 - d_G(v) + d_{A_1(U)}(v)\big)_+ = \big(d_{A_1(U)}(v) - (d_G(v) - 3)\big)_+.$$
  Summing over $U$ yields exactly $a_1^{\text{eff}}(U)$.

When $\delta(G) \ge 3$, each term satisfies $(d_{A_1(U)}(v) - (d_G(v)-3))_+ \le d_{A_1(U)}(v)$, and $\sum_{v \in U} d_{A_1(U)}(v) = a_1(U)$ (since each $w \in A_1(U)$ has exactly one neighbor in $U$). Also $X \supseteq U \implies d_{G[X]}(v) \ge d_{G[U]}(v) \implies a_1^{\text{eff}}(U) \le b(U)$. Finally, any vertex of $G[X]$ of degree $\le 1$ must lie in $U$ (since vertices in $\mathrm{paid}(U)$ have $d_{G[X]} \ge d_U \ge 2$). $\square$

> **Edge-case caveats (verified adversarially in `check_small_core_closures.py` §1A):**
> 1. If $\delta(G) < 3$, the equality $b(X) = a_1^{\text{eff}} + a_2^{\text{eff}}$ still holds, but $a_1^{\text{eff}} \le a_1$ can fail (control: $P_5$, $U = \{0, 2\}$ gives $a_1 = 1, a_2 = 1, a_1^{\text{eff}} = 4, b(X) = 5$).
> 2. $a_2^{\text{eff}}(U)$ must test $d_{\mathrm{paid}(U)}(w) = 0$ (neighbors in **both** $A_2(U)$ and $M_{\ge 3}(U)$), not merely $d_{A_2(U)}(w) = 0$ (8-vertex $\delta \ge 3$ control has $w \in A_2$ adjacent only to $M_{\ge 3}$, giving $a_2^{\text{eff}} = 0$ vs naive $1$).

### Theorem 1.4 (Effective-Contact Pocket Upgrades — Arbitrary $a_1$ and Uncapped $a_2$)
Let $G$ be a minimum-order dyadic-free graph with $\delta(G) \ge 3$ (order $N_{\text{EG}}$), let $U \subseteq V(G)$ have $1 \le u \le \lfloor N_{\text{EG}}/2 \rfloor$, and put $q = \lfloor a_2(U)/2 \rfloor$. By `CW-1`, $q \le u - 1$ and $|X| \le 2u - 1 + q \le 3u - 2$ (with **no** dependence on $a_1(U)$). Combining with Theorem 1.3 and Pass 263 gives:

- **Corollary A-eff:** If $2u - 1 + q < N_{\text{EG}}$ (in particular, for **all** $1 \le u \le \lfloor (N_{\text{EG}} + 1)/3 \rfloor$ with **no cap on $a_1$ or $a_2$**), then $a_1^{\text{eff}}(U) + a_2^{\text{eff}}(U) \ge 1$.
- **Corollary B-eff:** If $4u + 2q - 3 < N_{\text{EG}}$, then $a_1^{\text{eff}}(U) + a_2^{\text{eff}}(U) \ge 2$. In particular:
  - For $a_2(U) \le 1$ and **arbitrary $a_1(U)$**, $1 \le u \le \lfloor (N_{\text{EG}} + 2)/4 \rfloor \implies a_1^{\text{eff}}(U) + a_2^{\text{eff}}(U) \ge 2$ (so $a_2 = 0 \implies a_1^{\text{eff}}(U) \ge 2$).
  - With **no cap on $a_1$ or $a_2$**, $1 \le u \le \lfloor (N_{\text{EG}} + 4)/6 \rfloor \implies a_1^{\text{eff}}(U) + a_2^{\text{eff}}(U) \ge 2$ (since $q \le u - 1 \implies 4u + 2q - 3 \le 6u - 5 < N_{\text{EG}}$).
- **Corollary B+-eff:** If $4u + 2q - 3 < N_{\text{EG}}$ and $a_1^{\text{eff}}(U) + a_2^{\text{eff}}(U) \le 2$, then $a_1^{\text{eff}}(U) + a_2^{\text{eff}}(U) = 2$, $\delta(G[X]) \ge 2$, $b(X) = 2$, and $X$ has exactly two bivalents (covers $a_2 \le 2$, arbitrary $a_1$ for $1 \le u \le \lfloor N_{\text{EG}}/4 \rfloor$; and uncapped $a_1, a_2$ for $1 \le u \le \lfloor (N_{\text{EG}} + 4)/6 \rfloor$).
- **Corollary C-eff (using certified $M \ge 32$ from [`certified_bounds.md`](certified_bounds.md) §1):** Since $N_{\text{EG}} \ge N \ge M \ge 32$, every $1 \le u \le 16$ satisfies $u \le \lfloor N_{\text{EG}}/2 \rfloor$, so `CW-1` applies. If $1 \le u \le 16$ and $a_2(U) \le 65 - 4u$ (**arbitrary $a_1(U)$**), then $q \le 32 - 2u$, so $|X| \le 31 < 32 \le M$ and $a_1^{\text{eff}}(U) + a_2^{\text{eff}}(U) \ge 3$. (Proof: if $b(X) \le 2$, either $\delta(G[X]) \ge 2$ contradicting $M \ge 32$ / $N \ge 32$ / $N_{\text{EG}} \ge 32$, or $G[X]$ has a degree-$1$ vertex whose deletion leaves nonempty $X'$ with $b(X') \le 1$ — hence automatically $\delta(G[X']) \ge 2$ — and $|X'| \le 30 < 32 \le N$, contradiction.) Special cases:
  - **$1 \le u \le 15$, $a_2(U) \le 2$, arbitrary $a_1(U)$:** $|X| \le 2u \le 30 < 32 \implies a_1^{\text{eff}} + a_2^{\text{eff}} \ge 3$ (closes **all** $a_1 + a_2 \le 2$ pockets with $1 \le u \le 15$).
  - **$1 \le u \le 11$, uncapped $a_1, a_2$:** `CW-1` forces $a_2 \le 2u - 2 \le 20 < 65 - 44 = 21 \implies |X| \le 3u - 2 \le 31 < 32 \implies a_1^{\text{eff}} + a_2^{\text{eff}} \ge 3$.
  - **$u = 16$, $a_1 + a_2 \le 2$ (using `CW-1` alone):** $|X| \le 31 + \lfloor a_2/2 \rfloor \le 32$. For $a_2 \le 1$ or $a_3 \le 13$, $|X| \le 31 < 32$, impossible. Equality $|X| = 32$ forces $a_2 = 2, a_3 = 14$ (and $a_1 = 0$ if $a_1 + a_2 \le 2$; allowing $a_1 > 0$ under $a_1^{\text{eff}} + a_2^{\text{eff}} \le 2$): yielding either $b(X) = 0$ ($N_{\text{EG}} = 32$, $X = V(G)$), $b(X) = 1$ ($N = 32$, $N_{\text{EG}} \ge 33$), or $b(X) = 2$ with $\delta(G[X]) \ge 2$ (an exact 2-bivalent $M = 32$ candidate, with bivalents equal to $A_2(U)$ when $a_1 = 0$). **Theorem 4.1 (`CW-2`) below eliminates $a_2 + 2a_3 = 30 > 28$ unconditionally, closing $u = 16$ completely for all $a_2 \le 3$!**

*Proof check:* For B-eff, $2|X| - 1 \le 2(2u - 1 + q) - 1 = 4u + 2q - 3 < N_{\text{EG}}$ gives contradiction when $b(X) \le 1$, and $2(|X|-1) - 1 < 2|X| - 1 < N_{\text{EG}}$ handles leaf pruning for B+-eff. For C-eff, $|X| = 1$ or $2$ gives $b(X) \ge 3 > 2$, so a degree-$1$ vertex guarantees $|X'| = |X| - 1 \ge 2$ (nonempty). Note that `CW-1` applies to $u = 16$ even if $N_{\text{EG}} = 32$ since $16 = \lfloor 32/2 \rfloor$ and $2(16) - 1 = 31 < 32$. $\square$

### Theorem 1.5 (Pure-$M_{\ge 3}$ Closure Bound)
Let $G$ be a finite simple graph, $U \subseteq V(G)$, and define the **one-step** pure-$M_{\ge 3}$ closure $Y = U \cup M_{\ge 3}(U)$.
1. **Deficit monotonicity (any graph $G$):** $b(Y) \le b(U)$, with **strict** inequality $b(Y) < b(U)$ if and only if some $w \in M_{\ge 3}(U)$ is adjacent to a deficit vertex of $G[U]$ (i.e., some $v \in U$ with $d_{G[U]}(v) \le 2$).
2. **Linear order bound (at $N_{\text{EG}}$):** If $G$ is a minimum-order dyadic-free graph with $\delta(G) \ge 3$ (order $N_{\text{EG}}$) and $1 \le |U| \le \lfloor N_{\text{EG}}/2 \rfloor$, then (independently of $a_1, a_2$!):
   $$|Y| = |U| + a_3(U) \;\le\; 2|U| - 1 \;<\; N_{\text{EG}}.$$
   In particular, $b(U) \ge 1$ for all $1 \le |U| \le \lfloor N_{\text{EG}}/2 \rfloor$; and if $1 \le |U| \le \lfloor (N_{\text{EG}} + 2)/4 \rfloor$ and $b(U) = 2$, then **no** $w \in M_{\ge 3}(U)$ is adjacent to either deficit vertex of $G[U]$ (since otherwise $b(Y) \le 1$ and $2|Y| - 1 \le 4|U| - 3 < N_{\text{EG}}$, contradicting `small_deficit_comparison`).

**Proof.** For (1), every $w \in M_{\ge 3}(U)$ has $d_{G[Y]}(w) \ge d_U(w) \ge 3$ (deficit $0$), while every $v \in U$ has $d_{G[Y]}(v) = d_{G[U]}(v) + d_{M_{\ge 3}(U)}(v) \ge d_{G[U]}(v)$, so $(3 - d_{G[Y]}(v))_+ \le (3 - d_{G[U]}(v))_+$, with strict drop iff $d_{M_{\ge 3}(U)}(v) \ge 1$ and $d_{G[U]}(v) \le 2$. For (2), `CW-1` gives $2 a_3(U) \le a_2(U) + 2 a_3(U) \le 2|U| - 2$, so $a_3(U) \le |U| - 1$ and $|Y| \le 2|U| - 1 < N_{\text{EG}}$. *(Note: this $|Y| \le 2|U| - 1$ bound applies to the one-step closure $Y$; iterating $Y_{i+1} = Y_i \cup M_{\ge 3}(Y_i)$ multiplies the bound by $\le 2$ per step while $|Y_i| \le \lfloor N_{\text{EG}}/2 \rfloor$.)* $\square$

---

## 2. Closure 2 — 2-Connectivity, 2-Edge-Cuts, Exterior Anti-Absorption & Cut-Vertex Classification

### Crucial Distinction: Inclusion-Minimal $b \le k$ vs. Inclusion-Minimal Qualifying Core
- An **inclusion-minimal $b \le k$ set** satisfies $b(W) \le k$ and $b(S) \ge k + 1$ for every proper nonempty $S \subsetneq W$. Note a subtle trap for $k \ge 3$: every singleton $\{v\}$ has $b(\{v\}) = 3 \le k$, so unrestricted inclusion-minimal $b \le k$ sets for $k \ge 3$ are trivially singletons! The right non-vacuous condition for all $k \ge 1$ is minimality among **2-core** sets ($\delta(G[S]) \ge 2$ and $b(S) \le k$). For $k \in \{1, 2\}$, the two notions coincide identically (since $d = 0$ costs $3 > k$ and deleting a degree-$1$ vertex drops $b$ by $\ge 1$).
- An **inclusion-minimal qualifying core** for $f(s) = s/(100\log_2(2s))$ satisfies $b(W) \le f(|W|)$ and $b(S) > f(|S|)$ for every proper nonempty $S \subsetneq W$. Because $f(s) < 2$ for $s \le 2451$ and $f(s) < 3$ for $s \le 3876$, a minimal qualifying core with $b(W) = 2$ (resp. $3$) **can** contain proper subsets with $b = 2$ (order $\le 2451$) or $b = 3$ (order $\le 3876$), and therefore need **not** be 2-connected! We classify every possible cut-vertex split explicitly in Theorem 2.4.

Exact big-integer verification of [`pass250_review.md`](../astra63/pass250_review.md) ($f(s) < k \iff 2^s < (2s)^{100k}$; $f$ strictly increasing for $s \ge 2$ since $\frac{d}{ds}(s/\ln(2s)) = (\ln(2s)-1)/(\ln(2s))^2 > 0$):
- $k = 1$: $f(1111) < 1 \le f(1112)$;
- $k = 2$: $f(2451) < 2 \le f(2452)$;
- $k = 3$: $f(3876) < 3 \le f(3877)$;
- $k = 4$: $f(5354) < 4 \le f(5355)$.

Thus a minimal qualifying core with $b(W) = 2$ satisfies $|W| \ge 2452$ (floor-tier band $[2452, 3876]$), and one with $b(W) = 3$ satisfies $|W| \ge 3877$ (floor-tier band $[3877, 5354]$).

### Theorem 2.1 (Universal 2-Connectivity of Inclusion-Minimal 2-Core $b \le k$ Sets)
Let $G$ be **any** finite simple graph and $k \ge 1$ an integer. Let $W \subseteq V(G)$ be nonempty with $\delta(G[W]) \ge 2$ and $b(W) \le k$, and suppose no proper nonempty $S \subsetneq W$ satisfies both $\delta(G[S]) \ge 2$ and $b(S) \le k$. Then $G[W]$ is **2-connected** (hence $|W| \ge 3$, connected, and bridgeless).

In particular, if $G$ is a minimum-order dyadic-free graph with $\delta(G) \ge 3$ (order $N_{\text{EG}}$) and $W$ is an inclusion-minimal nonempty $b \le 2$ set with $2|W| - 1 < N_{\text{EG}}$, then $\delta(G[W]) \ge 2$, $b(W) = 2$ (exact two bivalents $z_1, z_2$), $|W| \ge M \ge 32$, and $G[W]$ is **2-connected**. (No such $W$ exists for $k = 1$.)

**Proof.** Clearly $\delta(G[W]) \ge 2$ and $W \neq \emptyset$ force $|W| \ge 3$. If $G[W]$ were disconnected ($W = C_1 \sqcup C_2$, no cross-edges, nonempty), then $\delta(G[C_1]) \ge 2$ and $b(C_1) \le b(W) \le k$, contradicting minimality.

Suppose for contradiction that $v \in W$ is a cut vertex, separating $W \setminus \{v\} = C_1 \sqcup C_2$ into nonempty sets with no edges between them (if $W \setminus \{v\}$ has $\ge 3$ components, put one in $C_1$ and the rest in $C_2$). Set $d_i = d_{C_i}(v) \ge 1$, $s_i = \sum_{x \in C_i} (3 - d_{G[W]}(x))_+ \ge 0$, $s_v = (3 - d_1 - d_2)_+ \in \{0, 1\}$, so $s_1 + s_2 + s_v = b(W) \le k$. Write $C_i^+ = C_i \cup \{v\}$, which satisfies $b(C_i^+) = s_i + (3 - d_i)_+$.

Observe that whenever $d_i \ge 2$, every vertex of $C_i^+$ has degree $\ge 2$ in $G[C_i^+]$ (so $\delta(G[C_i^+]) \ge 2$). Whenever $d_i = 1$, every vertex of $C_i$ except at most one (the unique neighbor $u_i$ of $v$ in $C_i$) has degree $\ge 2$ in $G[C_i]$, and $d_{C_i}(u_i) \ge 1$ (since $\delta(G[W]) \ge 2$). Hence $|C_i| \ge 2$ and $G[C_i]$ has at most one vertex of degree $\le 1$, so $G[C_i]$ cannot be a forest (every forest on $\ge 2$ vertices has $\ge 2$ leaves); thus $G[C_i]$ contains a cycle, so iteratively deleting vertices of degree $\le 1$ yields a nonempty 2-core $\mathrm{core}_2(C_i) \subseteq C_i \subsetneq W$ with $\delta(G[\mathrm{core}_2(C_i)]) \ge 2$. Each deletion removes a degree-$1$ vertex (deficit $2$) and adds at most $1$ deficit to its unique neighbor, so $b(\mathrm{core}_2(C_i)) \le b(C_i) \le s_i + 1$.

Now exhaust all cases of $(d_1, d_2)$:
- **$d_1 \ge 2, d_2 \ge 2$:** Since $s_1 + s_2 \le k$ and $k \ge 1$, some $i$ has $s_i \le k - 1$, giving $b(C_i^+) = s_i + (3 - d_i)_+ \le (k - 1) + 1 = k$ with $\delta(G[C_i^+]) \ge 2$, contradiction.
- **$d_1 = 1, d_2 = 1$:** Then $s_v = 1$, so $s_1 + s_2 \le k - 1$, giving $b(\mathrm{core}_2(C_1)) \le s_1 + 1 \le k$, contradiction.
- **$d_1 = 1, d_2 \ge 2$ (symmetric to $d_2 = 1, d_1 \ge 2$):** Then $s_v = 0$ and $s_1 + s_2 \le k$. If $s_1 \le k - 1$, then $b(\mathrm{core}_2(C_1)) \le s_1 + 1 \le k$, contradiction. If $s_1 = k$, then $s_2 = 0$, so $b(C_2^+) = (3 - d_2)_+ \le 1 \le k$ with $\delta(G[C_2^+]) \ge 2$, contradiction.

Thus $G[W]$ is 2-connected (and hence bridgeless). For $k = 2$ with $2|W| - 1 < N_{\text{EG}}$, `small_deficit_comparison` excludes $b(W) \le 1$, so $b(W) = 2$, exact two bivalents, and $|W| \ge M \ge 32$. $\square$

### Corollary 2.2 (Nontrivial 2-Edge-Cut Structure of Inclusion-Minimal $b \le 2$ Cores)
*(Erratum fixed per ASTRA [`clarence_review.md`](https://github.com/EvanDashRust/Conjecture-Killers/blob/b5c93633d288561fd00a406fdab0d7c16c18794f/Research/Erdos64/work/astra63/clarence_review.md#core-and-cut-scope) and Vivian [`Pass-266.md`](https://github.com/EvanDashRust/Conjecture-Killers/blob/4bb6c96dbdddaffabb68f992bd802900b4f7fb4b/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-266.md): a trivial 2-edge cut can isolate either bivalent, so ordinary 3-edge-connectivity never holds.)*

Let $W$ be an inclusion-minimal nonempty $b \le 2$ set with $2|W| - 1 < N_{\text{EG}}$ (bivalents $z_1, z_2$).
1. **Adjacent bivalents are impossible:** $z_1 z_2 \notin E(G[W])$ (deleting $\{z_1, z_2\}$ from $W$ removes at most $2$ edges leaving $W \setminus \{z_1, z_2\}$ nonempty — since $|W| \ge 3$ — with deficit $\le 2$, contradicting minimality).
2. For **every nontrivial** 2-edge cut $E_{G[W]}(C_1, C_2) = \{x_1 y_1, x_2 y_2\}$ (i.e., $|C_1| \ge 2$ and $|C_2| \ge 2$, with $x_1, x_2 \in C_1$ and $y_1, y_2 \in C_2$):
   - $x_1, x_2, y_1, y_2, z_1, z_2$ are **six distinct vertices**,
   - the cut separates $z_1$ and $z_2$ (after relabeling, $z_1 \in C_1$ and $z_2 \in C_2$),
   - $d_{G[W]}(x_1) = d_{G[W]}(x_2) = d_{G[W]}(y_1) = d_{G[W]}(y_2) = 3$.

**Proof.** (1) If $z_1 z_2 \in E(G[W])$, each bivalent has only one neighbor in $W' = W \setminus \{z_1, z_2\}$, so $b(W') \le 2$ with $W' \neq \emptyset$, contradicting minimality. (2) By Theorem 2.1, $G[W]$ is 2-connected; since $|C_1|, |C_2| \ge 2$, we have $x_1 \neq x_2$ and $y_1 \neq y_2$ (otherwise the repeated vertex would be a cut vertex). Let $s_i = \sum_{u \in C_i} (3 - d_{G[W]}(u))_+$, with $s_1 + s_2 = 2$. Since $b(C_i) \le s_i + 2$, minimality ($b(C_i) \ge 3$) forces $s_1 = s_2 = 1$ (so $z_1 \in C_1, z_2 \in C_2$). If any cut endpoint, say $x_1$, had $d_{G[W]}(x_1) \ge 4$, removing $x_1 y_1$ would cost $0$ deficit at $x_1$, giving $b(C_1) \le s_1 + 1 = 2$, contradiction. If $x_1 = z_1$ (so $d_{G[W]}(x_1) = 2$), then $d_{C_1}(x_1) = 1$ (deficit $2$), $x_2 \in C_1 \setminus \{x_1\}$ has deficit $\le 1$, and all other vertices of $C_1$ have deficit $0$, so deleting $x_1$ from $C_1$ leaves nonempty $C_1 \setminus \{x_1\}$ (as $|C_1| \ge 2$) with $b(C_1 \setminus \{x_1\}) \le 1 + 1 = 2$, contradiction! By symmetry, all four cut endpoints have degree $3$ and are distinct from $z_1, z_2$. *(Full 3-connected completions of $W + z_1 z_2$ and the apex completions of $C_1, C_2$ are formalized in `Lean/ClarenceLean/ClarenceMinimalCap.lean`.)* $\square$

### Theorem 2.3 (Exterior Anti-Absorption for Inclusion-Minimal $b \le 2$ Cores)
Let $G$ be a minimum-order dyadic-free graph with $\delta(G) \ge 3$ (order $N_{\text{EG}}$), and let $W \subseteq V(G)$ be an inclusion-minimal nonempty $b \le 2$ set with $2|W| - 1 < N_{\text{EG}}$ (so $b(W) = 2$, exact bivalents $z_1, z_2$, $|W| \ge M \ge 32$). Then:
- **(iv) General exterior barrier:** No $S \subseteq V(G) \setminus W$ satisfies $b(W \cup S) = 0$ with $|W| + |S| < N_{\text{EG}}$, and no $S \subseteq V(G) \setminus W$ satisfies $b(W \cup S) \le 1$ with $|W| + |S| < N$ — in particular, **whenever $|S| < (N_{\text{EG}} + 1)/2 - |W|$** (equivalently $2(|W| + |S|) - 1 < N_{\text{EG}}$), $b(W \cup S) \ge 2$.
- **(i) No $M_{\ge 3}$ hit:** No $w \in M_{\ge 3}(W)$ is adjacent to $z_1$ or $z_2$, **provided $2|W| + 1 < N_{\text{EG}}$** (i.e. $|W| < (N_{\text{EG}} - 1)/2$, or $|W| + 1 < N$). *(Proof: $b(W \cup \{w\}) \le 1$; apply (iv) with $|S| = 1$. Boundary note: $2|W| - 1 < N_{\text{EG}}$ alone does NOT suffice — e.g. at $N_{\text{EG}} = 41, |W| = 20$, $2|W|-1 = 39 < 41$ while $2(|W|+1)-1 = 41 \not< 41$.)*
- **(ii) No exterior common neighbor of $z_1, z_2$:** Let $w \in V \setminus W$ be adjacent to both $z_1$ and $z_2$.
  - If $w \in M_{\ge 3}(W)$ ($d_W(w) \ge 3$): $b(W \cup \{w\}) = 0$, impossible whenever $|W| + 1 < N_{\text{EG}}$ (implied by $2|W| - 1 < N_{\text{EG}}$ for all $|W| \ge 3$).
  - If $w \in A_2(W)$ ($d_W(w) = 2$): $b(W \cup \{w\}) = \mathbf{1}$ (not $0$! Because $d_{W \cup \{w\}}(w) = 2$ retains deficit $1$), impossible whenever $2|W| + 1 < N_{\text{EG}}$ (or $|W| + 1 < N$).
- **(iii) No $A_2$-edge touching $\{z_1, z_2\}$:** Let $w_1 w_2 \in E(G[A_2(W)])$ with at least one endpoint adjacent to $\{z_1, z_2\}$ (so in $W \cup \{w_1, w_2\}$, both $w_1, w_2$ reach degree $3$).
  - If $\{w_1, w_2\}$ touches **both** $z_1$ and $z_2$ (either one vertex touching both, or $w_1 \sim z_1$ and $w_2 \sim z_2$): $b(W \cup \{w_1, w_2\}) = 0$, impossible whenever $|W| + 2 < N_{\text{EG}}$ (implied by $2|W| - 1 < N_{\text{EG}}$ for all $|W| \ge 4$).
  - If $\{w_1, w_2\}$ touches only one of $\{z_1, z_2\}$: $b(W \cup \{w_1, w_2\}) = 1$, impossible whenever $2|W| + 3 < N_{\text{EG}}$ (i.e. $|W| < (N_{\text{EG}} - 3)/2$, or $|W| + 2 < N$). *(The same holds if $w_1 \in A_2(W)$ touches $z_i$ and $w_2 \in M_{\ge 3}(W)$ is adjacent to $w_1$.)*

**Proof.** Every item follows directly by computing $(3 - d_{G[W \cup S]}(v))_+$ on $v \in W \cup S$ and applying `small_deficit_comparison` / minimality of $N_{\text{EG}}$ (and $N$). $\square$

### Theorem 2.4 (Complete Cut-Vertex Classification for Minimal Qualifying $b = 2$ and $b = 3$ Cores)
*(Erratum fixed per ASTRA [`clarence_review.md`](https://github.com/EvanDashRust/Conjecture-Killers/blob/b5c93633d288561fd00a406fdab0d7c16c18794f/Research/Erdos64/work/astra63/clarence_review.md#core-and-cut-scope) and Vivian [`Pass-266.md`](https://github.com/EvanDashRust/Conjecture-Killers/blob/4bb6c96dbdddaffabb68f992bd802900b4f7fb4b/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-266.md): the two-defect lower bound $M \ge 32$ applies only to $b \le 2$ sets with $\delta \ge 2$ — **NOT** to arbitrary $b = 3$ subsets, since even a singleton or a triangle has $b = 3$! Also, removing one bivalent from any inclusion-minimal qualifying core $W$ of positive deficit $b$ and $\delta(G[W]) \ge 2$ removes $1$ deficit unit and adds at most $2$ to its neighbors, forcing $f(|W| - 1) < b + 1$: hence $|W| \le 3877$ for $b = 2$, $|W| \le 5355$ for $b = 3$, and $|W| \le 2453$ if the two bivalents of a $b = 2$ core are adjacent (`f(|W|-2) < 2`).)*

Let $G$ be a minimum-order dyadic-free graph with $\delta(G) \ge 3$ (order $N_{\text{EG}}$), and let $W \subseteq V(G)$ be an **inclusion-minimal qualifying core** for $f(s) = s/(100\log_2(2s))$ with $2|W| - 1 < N_{\text{EG}}$. Then $\delta(G[W]) \ge 2$, $G[W]$ is connected, no proper nonempty $S \subsetneq W$ has $b(S) \le 1$ (by `small_deficit_comparison`), every proper $S \subsetneq W$ with $b(S) = 2$ satisfies $|S| \le 2451$ (and $|S| \ge M \ge 32$ if $\delta(G[S]) \ge 2$, or after leaf-pruning to a $b \le 1$ contradiction otherwise), and every proper $S \subsetneq W$ with $b(S) = 3$ satisfies $|S| \le 3876$ (no lower bound of $32$ claimed for general $b = 3$ subsets!).

Suppose $v \in W$ is a cut vertex of $G[W]$ separating $W \setminus \{v\} = C_1 \sqcup C_2$ (nonempty, no cross-edges), with $d_i = d_{C_i}(v) \ge 1$, $s_i = \sum_{x \in C_i}(3 - d_{G[W]}(x))_+$, $s_v = (3 - d_1 - d_2)_+ \in \{0, 1\}$, and $s_1 + s_2 + s_v = b(W)$. Order sides so $d_1 < d_2$, or ($d_1 = d_2$ and $s_1 \le s_2$). Since $b(C_i) \le s_i + d_i$ and $b(C_i^+) = s_i + (3 - d_i)_+$:

**A. Case $b(W) = 2$ ($2452 \le |W| \le 3877$; floor-tier band $[2452, 3876]$):** Exactly **2** split families survive:

| # | $(d_1, d_2)$ | $(s_1, s_2, s_v)$ | Forced proper subsets | Max $\|W\|$ (cut bound) |
|---:|:---:|:---:|---|---:|
| 1 | $(1, 2)$ | $(1, 1, 0)$ | $b(C_1) = 2,\; b(C_2^+) = 2$ (bridge between two $b=2$ sets) | $4902$ (already $\le 3877$) |
| 2 | $(2, 2)$ | $(1, 1, 0)$ | $b(C_1^+) = 2,\; b(C_2^+) = 2$ (wedge of two $b=2$ sets at bivalent $v$) | $4901$ (already $\le 3877$) |

In both families, $W$ contains two inclusion-minimal 2-connected $b = 2$ cores (sharing at most $v$), each of order $\in [32, 2451]$ and satisfying Corollary 2.2 and Theorem 2.3.

**B. Case $b(W) = 3$ ($3877 \le |W| \le 5355$; floor-tier band $[3877, 5354]$):** Exactly **6** split families survive (all other tuples, including all $d_1, d_2 \ge 3$, force $b \le 1$ on one of $C_1, C_2, C_1^+, C_2^+$):

| # | $(d_1, d_2)$ | $(s_1, s_2, s_v)$ | Forced proper subsets | Max $\|W\|$ (cut bound) | Status on $[4904, 5354]$ |
|---:|:---:|:---:|---|---:|:---:|
| 1 | $(1, 1)$ | $(1, 1, 1)$ | $b(C_1) = 2,\; b(C_2) = 2$ (bivalent $v$ subdividing a bridge) | $4903$ | **Closed** |
| 2 | $(1, 2)$ | $(1, 2, 0)$ | $b(C_1) = 2,\; b(C_2^+) = 3$ | $6327$ ($\le 5355$) | Open ($b_2 \le 3876$) |
| 3 | $(1, 2)$ | $(2, 1, 0)$ | $b(C_1) \in \{2, 3\},\; b(C_2^+) = 2$ ($\le 4902$ if $d_{G[W]}(u_1) \ge 4$) | $6327$ ($\le 5355$) | Open only if $d_{G[W]}(u_1) \le 3$ |
| 4 | $(1, \ge 3)$ | $(1, 2, 0)$ | $b(C_1) = 2,\; b(C_2^+) = 2$ | $4902$ | **Closed** |
| 5 | $(2, 2)$ | $(1, 2, 0)$ | $b(C_1^+) = 2,\; b(C_2^+) = 3$ | $6326$ ($\le 5355$) | Open ($b_2 \le 3876$) |
| 6 | $(2, \ge 3)$ | $(1, 2, 0)$ | $b(C_1^+) = 2,\; b(C_2^+) = 2$ | $4901$ | **Closed** |

*(In family 3, $u_1$ denotes the unique neighbor of $v$ in $C_1$: if $d_{G[W]}(u_1) = 2$, deleting $u_1$ from $C_1$ leaves $b \le 2$; if $d_{G[W]}(u_1) \ge 4$, $b(C_1) = 2 \implies |W| \le 4902$; if $d_{G[W]}(u_1) = 3$, $b(C_1) = 3 \implies |C_1| \le 3876$.)*  
In **all 6 surviving families**, at least one side yields a proper $b = 2$ set of order $\le 2451$, hence an inclusion-minimal, 2-connected $b = 2$ core $W_0 \subsetneq W$ of order $\in [32, 2451]$ (using certified $M \ge 32$ only on the $b = 2$ minimal core $W_0$).

**Proof.** Exhaustive case check over $d_1 \le d_2$ (replacing $d_i \ge 3$ by canonical representative $3$, since $(3 - d_i)_+ = 0$ and $d_1 + d_2 \ge 3 \implies s_v = 0$) and $(s_1, s_2)$ with $s_1 + s_2 + s_v = k$, rejecting any tuple with $\min(s_1 + d_1, s_2 + d_2, s_1 + (3-d_1)_+, s_2 + (3-d_2)_+) \le 1$, and bounding $|W|$ via $|C_1| + |C_2^+| = |W|$, $|C_1^+| + |C_2^+| = |W| + 1$, or $|C_1| + |C_2| = |W| - 1$. Verified exhaustively in `check_small_core_closures.py` §2E. $\square$

---

## 3. Closure 3 — Global Edge-Minimal High-Degree Structure & Hub-or-Macroscopic-Packing Dichotomy

### Theorem 3.1 (Edge-Minimal Order-Minimum Counterexample Structure)
Let $G = (V, E)$ be an **edge-minimal** graph among all minimum-order dyadic-free graphs with $\delta(G) \ge 3$ (order $N_{\text{EG}}$). Put $H = \{v \in V : d_G(v) \ge 4\}$ and $C = V \setminus H = \{v \in V : d_G(v) = 3\}$. Then:
1. $H$ is an **independent set**, $C \neq \emptyset$, and every $w \in C$ satisfies $d_H(w) \le d_G(w) = 3$ (so $m_{\ge 3}(S) = m_3(S)$ for all $S \subseteq H$).
2. $4|H| \le \sum_{h \in H} d_G(h) = \sum_{w \in C} d_H(w) \le 3|C| = 3(N_{\text{EG}} - |H|)$, hence $|H| \le \lfloor 3 N_{\text{EG}}/7 \rfloor < N_{\text{EG}}/2$, so `CW-1` applies to **every** nonempty $S \subseteq H$.
3. For every nonempty $S \subseteq H$ (writing $m_i(S) = |\{w \in C : d_S(w) = i\}|$):
   $$m_1(S) \;\ge\; 4 + m_3(S) + \sum_{h \in S} (d_G(h) - 4).$$
   *(Tight, e.g., for $S = \{h\}$ with $d_G(h) = 4$, and for $|S| = 3$ with $m_3 = 1, m_2 = 2, m_1 = 5$.)*
4. If $H \neq \emptyset$, then:
   $$|C| \;\ge\; m_0(H) + 2|H| + 2 + \sum_{h \in H}(d_G(h) - 4) \;\ge\; 2|H| + 2 + \sum_{h \in H}(d_G(h) - 4),$$
   $$|H| \;\le\; \left\lfloor \frac{N_{\text{EG}} - 2}{3} \right\rfloor, \qquad |E(G)| \;\le\; 2 N_{\text{EG}} - |H| - 1 - \left\lceil \frac{m_0(H)}{2} \right\rceil \;<\; 2 N_{\text{EG}}.$$
   *(Edge-case note: for $H = \emptyset$ — i.e., cubic $G$ — $|H| = 0 \le \lfloor (N_{\text{EG}} - 2)/3 \rfloor$ and $|E(G)| = \frac{3}{2} N_{\text{EG}} < 2 N_{\text{EG}}$ hold directly, while the $m_0(H)/2$ inequality **requires $H \neq \emptyset$** because `CW-1` requires $S \neq \emptyset$! Control: $K_4$ has $|E| = 6 > 2(4) - 0 - 1 - \lceil 4/2 \rceil = 5$.)*

**Proof.** (1) Deleting an edge inside $H$ keeps $G$ simple, dyadic-free, order $N_{\text{EG}}$, and $\delta \ge 3$, contradicting edge-minimality; if $C = \emptyset$, $G$ has no edges. (2) Immediate from double-counting $E(H, C)$. (3) Since $H$ is independent, every neighbor of $S$ lies in $C$ (degree $3$ in $G$), so $m_1(S) + 2 m_2(S) + 3 m_3(S) = \sum_{h \in S} d_G(h) = 4|S| + \sum_{h \in S} (d_G(h) - 4)$. Subtracting $2(m_2(S) + 2 m_3(S)) \le 4|S| - 4$ (from `CW-1`) gives $m_1(S) - m_3(S) \ge 4 + \sum_{h \in S} (d_G(h) - 4)$. (4) For $H \neq \emptyset$, $|C| = m_0 + (m_1 + 2m_2 + 3m_3) - (m_2 + 2m_3) \ge m_0 + 2|H| + 2 + \sum_{h \in H} (d_G(h) - 4)$, so $N_{\text{EG}} = |H| + |C| \ge 3|H| + 2 \implies |H| \le \lfloor (N_{\text{EG}} - 2)/3 \rfloor$. Finally, using $m_1 = |C| - m_0 - m_2 - m_3$:
$$2|E(G)| = 3|C| + (m_1 + 2m_2 + 3m_3) = 4|C| - m_0 + (m_2 + 2m_3) \le 4(N_{\text{EG}} - |H|) - m_0 + (2|H| - 2) = 4N_{\text{EG}} - 2|H| - 2 - m_0.$$
Dividing by $2$ and using $\lfloor A - m_0/2 \rfloor = A - \lceil m_0/2 \rceil$ gives $|E(G)| \le 2 N_{\text{EG}} - |H| - 1 - \lceil m_0/2 \rceil$. $\square$

*(Remark: this strengthens `chevalley_warning_upgrades.md` §3's $m_1 + m_3 \ge 4 + \text{excess}$ by moving $m_3$ to the RHS, and extends Phase 8's Theorem 8A $|Y| \le \lfloor (N - 2)/3 \rfloor$ to $N_{\text{EG}}$ with the explicit $m_0(H)$ savings.)*

### Theorem 3.2 (Complement Qualification via `CW-1`)
Let $G = (V, E)$ be a minimum-order dyadic-free graph with $\delta(G) \ge 3$ (order $N_{\text{EG}}$; edge-minimality not needed). For **any** subset $U \subseteq V$ with $1 \le |U| \le \lfloor N_{\text{EG}}/2 \rfloor$ (in particular, a disjoint union $U_t = W_1 \sqcup \dots \sqcup W_t$), write $a_1^{(3)}(U) := |\{w \in A_1(U) : d_G(w) = 3\}|$. Then:
$$b(G \setminus U) \;\le\; a_1^{(3)}(U) + 2 m_2(U) + 3 m_{\ge 3}(U) \;\le\; a_1^{(3)}(U) + 4|U| - 4 - m_{\ge 3}(U) \;\le\; a_1^{(3)}(U) + 4|U| - 4.$$

**Proof.** Every $w \in V \setminus U$ has degree $d_G(w) - d_U(w) \ge 0$ in $G \setminus U$, so its deficit is $(3 - (d_G(w) - d_U(w)))_+ = (d_U(w) - (d_G(w) - 3))_+$. Summing over $V \setminus U = A_0(U) \sqcup A_1(U) \sqcup A_2(U) \sqcup M_{\ge 3}(U)$:
- $w \in A_0(U)$ contributes $0$ (since $\delta(G) \ge 3$);
- $w \in A_1(U)$ contributes $1$ iff $d_G(w) = 3$, else $0$, totaling exactly $a_1^{(3)}(U)$;
- $w \in A_2(U)$ contributes at most $2$, totaling $\le 2 m_2(U)$;
- $w \in M_{\ge 3}(U)$ contributes $(3 - (d_G(w) - d_U(w)))_+ \le 3$ (for **any** $d_G(w) \ge d_U(w) \ge 3$), totaling $\le 3 m_{\ge 3}(U)$.

Now rewrite $2 m_2 + 3 m_{\ge 3} = 2(m_2 + 2 m_{\ge 3}) - m_{\ge 3}$ and apply `CW-1` ($m_2 + 2 m_{\ge 3} \le 2|U| - 2$). *(Sharpness: exact equality in the $-m_{\ge 3}$ bound holds whenever all $w \in M_2 \cup M_{\ge 3}$ have $d_G(w) = 3$ and `CW-1` is tight, e.g. $|U| = 3, m_3 = 1, m_2 = 2 \implies 2(2)+3(1) = 7 = 4(3)-4-1$.)* $\square$

### Theorem 3.3 (Hub-or-Macroscopic-Packing Dichotomy)
Let $G$ be a minimum-order dyadic-free graph with $\delta(G) \ge 3$ (order $N_{\text{EG}}$), and suppose every inclusion-minimal qualifying core of $G$ has order $< n_*$ (as follows at $N_{\text{EG}} \ge \max(5622, n_*)$ conditional on [`truncated_transfer.md`](../astra63/truncated_transfer.md)). Greedily extract pairwise disjoint inclusion-minimal qualifying cores $W_1, \dots, W_t$ with $W_i \subseteq V \setminus U_{i-1}$ and $U_i = W_1 \sqcup \dots \sqcup W_i$ ($U_0 = \emptyset$). Then:
1. $t \ge 1$ (since $b(G) = 0 \le f(N_{\text{EG}})$), and every $W_i$ with $|W_i| \le \lfloor N_{\text{EG}}/2 \rfloor$ satisfies $|W_i| \in [2452, n_* - 1]$ (since $b(W_i) \le 1$ is impossible for $2|W_i|-1 < N_{\text{EG}}$, so $f(|W_i|) \ge b(W_i) \ge 2 \implies |W_i| \ge 2452$).
2. The extraction **cannot** stop while $|U_t| \le \frac{N_{\text{EG}}}{1000 \log_2(2 N_{\text{EG}})}$ unless:
   $$a_1^{(3)}(U_t) \;>\; f(N_{\text{EG}} - |U_t|) - 4|U_t| + 4 \;>\; \frac{599}{100000} \cdot \frac{N_{\text{EG}}}{\log_2(2 N_{\text{EG}})} \;>\; \frac{N_{\text{EG}}}{167 \log_2(2 N_{\text{EG}})}.$$
3. Setting $H = \{v \in V : d_G(v) \ge 4\}$, stopping with $|U_t| \le \frac{N_{\text{EG}}}{1000 \log_2(2 N_{\text{EG}})}$ further forces:
   $$\sum_{h \in U_t \cap H} (d_G(h) - 3) \;>\; \frac{499}{100000} \cdot \frac{N_{\text{EG}}}{\log_2(2 N_{\text{EG}})} \;>\; \frac{N_{\text{EG}}}{201 \log_2(2 N_{\text{EG}})},$$
   $$\sum_{h \in U_t \cap H} (d_G(h) - 4) \;>\; \frac{399}{100000} \cdot \frac{N_{\text{EG}}}{\log_2(2 N_{\text{EG}})} \;>\; \frac{N_{\text{EG}}}{251 \log_2(2 N_{\text{EG}})},$$
   and in particular $\max_{v \in U_t} d_G(v) \ge 8$ (since $a_1^{(3)}(U_t) \le |U_t|(\Delta(G) - 2)$ implies $\Delta(G) - 2 > 5.99$).

**Proof.** If greedy extraction stops at $U_t$ with $|U_t| \le \frac{N_{\text{EG}}}{1000 \log_2(2 N_{\text{EG}})}$, then $1 \le |U_t| \le \frac{N_{\text{EG}}}{1000} < \lfloor N_{\text{EG}}/2 \rfloor$ (for $N_{\text{EG}} \ge 2$) and $G \setminus U_t$ fails qualification, so by Theorem 3.2, $a_1^{(3)}(U_t) + 4|U_t| - 4 \ge b(G \setminus U_t) > f(N_{\text{EG}} - |U_t|)$. Since $N_{\text{EG}} - |U_t| \ge \frac{999}{1000} N_{\text{EG}}$ and $\log_2(2(N_{\text{EG}} - |U_t|)) \le \log_2(2 N_{\text{EG}})$,
$$f(N_{\text{EG}} - |U_t|) - 4|U_t| + 4 \;>\; \left(\frac{999}{100000} - \frac{400}{100000}\right) \frac{N_{\text{EG}}}{\log_2(2 N_{\text{EG}})} = \frac{599}{100000} \cdot \frac{N_{\text{EG}}}{\log_2(2 N_{\text{EG}})} > \frac{N_{\text{EG}}}{167 \log_2(2 N_{\text{EG}})}$$
(as $599 \cdot 167 = 100033 > 100000$). Every vertex in $U_t$ has $d_{G[U_t]}(v) \ge d_{G[W_i]}(v) \ge 2$ (as each $W_i$ is minimal qualifying), so it sends at most $d_G(v) - 2$ edges to $A_1^{(3)}(U_t)$. Hence:
$$a_1^{(3)}(U_t) \;\le\; |U_t \setminus H| + \sum_{h \in U_t \cap H} (d_G(h) - 2) \;\le\; |U_t| + \sum_{h \in U_t \cap H} (d_G(h) - 3) \;\le\; 2|U_t| + \sum_{h \in U_t \cap H} (d_G(h) - 4).$$
Subtracting $|U_t| \le \frac{100}{100000} \frac{N_{\text{EG}}}{\log_2(2 N_{\text{EG}})}$ and $2|U_t| \le \frac{200}{100000} \frac{N_{\text{EG}}}{\log_2(2 N_{\text{EG}})}$ yields the two excess bounds ($499 \cdot 201 = 100299 > 100000$, $399 \cdot 251 = 100149 > 100000$). Finally, $a_1^{(3)}(U_t) \le |U_t|(\Delta(G) - 2)$ yields $\Delta(G) - 2 > 599/100 = 5.99$, so $\Delta(G) \ge 8$. $\square$

### Exact Escape Classes Closed vs. Still Open
**Closed unconditionally (assuming every minimal qualifying core has order $< n_*$):**
1. **Isolated or low-hub small cores:** any configuration stopping with $a_1^{(3)}(U_t) \le \frac{599 N_{\text{EG}}}{100000 \log_2(2 N_{\text{EG}})}$ (or total degree excess $\sum_{h \in U_t \cap H}(d_G(h) - 3) \le \frac{499 N_{\text{EG}}}{100000 \log_2(2 N_{\text{EG}})}$).
2. **Bounded (or sub-macroscopic) numbers of small cores under sub-linear $\Delta(G)$:** if $K \ge 1$ satisfies $K n_* \le \frac{N_{\text{EG}}}{1000 \log_2(2 N_{\text{EG}})}$ and $\Delta(G) \le \frac{599 N_{\text{EG}}}{100000 \, K n_* \log_2(2 N_{\text{EG}})}$ (in particular, any bounded $K = O(1)$ when $\Delta(G) = o(N_{\text{EG}} / (n_* \log N_{\text{EG}}))$), the greedy extraction **cannot** stop at $t \le K$ and must produce at least $K + 1$ disjoint minimal qualifying cores.
3. **All $\Delta(G) \le 7$ stops** before $|U_t| > \frac{N_{\text{EG}}}{1000 \log_2(2 N_{\text{EG}})}$.

**Still open after Closure 3:**
1. A **macroscopic packing** of disjoint small cores ($|U_t| > \frac{N_{\text{EG}}}{1000 \log_2(2 N_{\text{EG}})}$, i.e., $\Omega(N_{\text{EG}}/(n_* \log N_{\text{EG}}))$ cores of order $\in [2452, n_* - 1]$).
2. A small-core union $U_t$ ($|U_t| \le \frac{N_{\text{EG}}}{1000 \log_2(2 N_{\text{EG}})}$) containing **super-hub(s)** of degree $\ge 8$ with aggregate excess $\sum_{h \in U_t \cap H}(d_G(h) - 3) > \frac{N_{\text{EG}}}{201 \log_2(2 N_{\text{EG}})}$ (not ruled out globally by Theorem 3.1, since $\sum_{h \in H}(d_G(h) - 4) \le N_{\text{EG}} - 3|H| - 2$ permits $\Theta(N_{\text{EG}})$ excess).

---

## 4. Stretch Investigation — Adversarial Audit

### 4.1 Kept & Proved: Theorem `CW-2` (Sharp Two-Free-Column Bound for $5 \le |U| \le M - 1$)

*(Upgraded from $7 \le |U| \le M - 1$ to sharp **$5 \le |U| \le M - 1$** with the $\lfloor(2c+2)/3\rfloor$ middle-count refinement and the corrected 8-vertex $u = 4$ dyadic-free witness, per ASTRA [`clarence_review.md`](https://github.com/EvanDashRust/Conjecture-Killers/blob/b5c93633d288561fd00a406fdab0d7c16c18794f/Research/Erdos64/work/astra63/clarence_review.md#two-free-vertices-down-to-five) and Vivian [`Pass-266.md`](https://github.com/EvanDashRust/Conjecture-Killers/blob/4bb6c96dbdddaffabb68f992bd802900b4f7fb4b/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-266.md). Fully formalized in `Lean/ClarenceLean/ClarenceCW2.lean`.)*

> **First, sharp boundary & refutations of naive `CW-2` statements:**
> 1. **Fails for $u \le 4$ even under full dyadic avoidance:** $u = 1$ ($0 > -2$), $u = 2$ ($P_3$, $m_2 = 1 > 0$), $u = 3$ ($C_6$, $m_2 = 3 > 2$), and **$u = 4$** (8-vertex bipartite graph on $\{0,1,2,3\} \sqcup \{4,5,6,7\}$ with triple $4 \sim \{1,2,3\}$ and pairs $5 \sim \{0,1\}, 6 \sim \{0,2\}, 7 \sim \{0,3\}$: all simple cycles have length $6$, so fully dyadic-free, yet $m_2 + 2 m_3 = 3 + 2 = 5 > 2\cdot 4 - 4 = 4$!). This corrects our earlier Track 1 note that claimed max $4$ at $u = 4$.
> 2. **Fails if the omitted pair $\{u_1, u_2\}$ is covered by $M_2(U)$ (or a triple $T_w$):** If $w \in M_2(U)$ joins $u_1, u_2$, then setting $x_w = 1$ and all other variables $0$ satisfies every $Q_v = 0$ ($v \notin \{u_1, u_2\}$), yielding $K_0 = K_2$ ($b = 4$, not $\le 2$).
> 3. **Size cap:** the general theorem yields a two-defect comparison graph on at most $\min(|U|, \lfloor(2c+2)/3\rfloor)$ vertices, where $c = |\mathrm{paid}(U)|$ (hence requiring $|U| < M$ or $\lfloor(2c+2)/3\rfloor < M$ for contradiction; it does **not** follow from $N_{\text{EG}}$ alone without that comparison).

**Theorem 4.1 (`CW-2` — Sharp Two-Free-Column Bound for $5 \le |U|$):**  
Let $G$ be **any** finite simple dyadic-free graph, $U \subseteq V(G)$ with $|U| \ge 5$, and $c = |\mathrm{paid}(U)| = m_2(U) + m_{\ge 3}(U)$. Either
$$m_2(U) + 2 m_{\ge 3}(U) \;\le\; 2|U| - 4$$
or $G$ contains an exact 2-subdivision of a nonempty simple dyadic-free graph $K^*$ with $\delta(K^*) \ge 2$, $b(K^*) \le 2$, and
$$|V(K^*)| \;\le\; \min\!\Big(|U|,\, \left\lfloor \frac{2c + 2}{3} \right\rfloor\Big).$$
In particular, for every $5 \le |U| \le M - 1$ (with **no** upper bound on $d_U(w)$ and no $|U| \le \lfloor N_{\text{EG}}/2 \rfloor$ restriction),
$$m_2(U) + 2 m_{\ge 3}(U) \;\le\; 2|U| - 4.$$

**Proof.** For each $w \in M_2(U)$, put $T_w = N_G(w) \cap U$; for each $w \in M_{\ge 3}(U)$, choose an arbitrary 3-subset $T_w \subseteq N_G(w) \cap U$. Pick any 5-subset $F \subseteq U$. By $C_4$-exclusion, distinct $w_1 \neq w_2$ share at most one element of $T_{w_1} \cap T_{w_2}$. Thus $F$ contains **at most two** chosen triples (three triples in $5$ vertices would require at least $3\cdot 3 - 3 = 6 > 5$ vertices). Each triple inside $F$ lies in exactly $2$ of the $5$ four-subsets of $F$, so at least $5 - 4 = 1$ four-subset $Q \subseteq F$ contains **no** chosen triple. If all $6$ pairs of $Q$ were covered by some $T_w$, the $4$ edges of a 4-cycle on $Q$ would be covered by $4$ pairwise-distinct middles (none covers $3$ vertices of $Q$, and distinct pairs have distinct middles by $C_4$-exclusion), yielding a physical simple $C_8$ in $G$, contradiction! Hence some pair $\{u_1, u_2\} \subseteq Q \subseteq U$ is **not** contained in any $T_w$.

Now suppose $m_2(U) + 2 m_{\ge 3}(U) > 2|U| - 4 = 2(|U| - 2)$. Assign $\mathbb{F}_2$ variables using the chosen sets $T_w$ and drop both $Q_{u_1} = 0$ and $Q_{u_2} = 0$. By Chevalley–Warning over $\mathbb{F}_2$, there is a nonzero solution giving a nonempty simple dyadic-free 2-subdivision $K_0 = (A_0, E_0)$ on $A_0 \subseteq U$ with $d_{K_0}(v) \ge 3$ for all $v \in A_0 \setminus \{u_1, u_2\}$, $|E_0| \le c$, and **$u_1 u_2 \notin E_0$**. Let $D_1 = \{v \in A_0 : d_{K_0}(v) = 1\} \subseteq \{u_1, u_2\}$, $D_2 = \{v \in A_0 : d_{K_0}(v) = 2\} \subseteq \{u_1, u_2\}$, and $K_1 = K_0 - D_1$.
- $K_1$ is nonempty (any edge of $E_0$ differs from $u_1 u_2$, so has an endpoint outside $D_1$).
- Because no edge joins two vertices of $D_1$, deleting $D_1$ removes $|D_1|$ incidences into $V(K_1)$, giving $b(K_1) \le |D_2| + |D_1| \le 2$.
- If $\delta(K_1) \ge 2$, put $K^* = K_1$. Otherwise, $K_1$ has a degree-$1$ vertex $v$ (degree $0$ costs $3 > 2$), all other vertices have degree $\ge 3$, and $K^* = K_1 - \{v\}$ is nonempty with $b(K^*) \le 1$ (hence $\delta(K^*) \ge 2$).

Finally, $K^*$ is a subgraph of $K_0$, so $|V(K^*)| \le |U|$ and $3|V(K^*)| - 2 \le \sum_{v \in V(K^*)} d_{K^*}(v) = 2|E(K^*)| \le 2c$, giving $|V(K^*)| \le \lfloor(2c + 2)/3\rfloor$. $\square$

*(Verified via exact Gray-code $\mathbb{F}_2$ solver on `160/160` tight $C_4$-free graphs with $u \in \{7,8,9,10\}$, raw $d_U(w) \le 6$, plus explicit 8-vertex $u = 4$ dyadic-free witness verification in `check_small_core_closures.py` §4A, and **fully formalized in Lean 4.38.0-rc1** as `Clarence.cw2_comparison_bound`, `Clarence.cw2_weighted_bound`, and `Clarence.cw2_u4_sharp_witness`!)*

**Corollary 4.2 (Closing $u = 16$ in Closure 1 via `CW-2` + Certified $M \ge 32$):**  
For $5 \le u \le 31$ in any dyadic-free graph with $\delta \ge 3$ (conditional on certified $M \ge 32$; full arbitrary-degree code & logs published in [`M32_cert/`](M32_cert/README.md)), `CW-2` sharpens $|X|$ to $|X| \le 2u - 2 + \lfloor a_2(U)/2 \rfloor$. In particular, at $u = 16$ with $a_2(U) \le 3$ (and **arbitrary $a_1(U)$**), $|X| \le 30 + 1 = 31 < 32 \le M$, so $a_1^{\text{eff}}(U) + a_2^{\text{eff}}(U) \ge 3$ — **closing all $a_1 + a_2 \le 2$ pockets for $1 \le u \le 16$** (leaving $u = 17, a_2 \le 1$ as the next boundary at $|X| \le 32$).

### 4.2 Honest Obstruction: Rings & 2-Edge-Cut Chains of 2-Connected $b = 2$ Cores

Consider a ring of $r \ge 2$ pairwise disjoint 2-connected $b = 2$ cores $W_1, \dots, W_r$ (each with bivalents $s_i \neq t_i$), linked cyclically by edges $t_1 s_2, \dots, t_r s_1$ so $b(\bigsqcup_{i=1}^r W_i) = 0$. (The same analysis applies to a 2-edge-cut splitting a minimal $b = 2$ core into two 2-connected $b = 3$ sides by Corollary 2.2, since each side has only $1 \le 2$ extra bivalent outside its two cut ports.)

Applying [`fixed_two_spare_step.md`](../astra63/fixed_two_spare_step.md) to each $(G[W_i], s_i, t_i)$ (valid because $G[W_i]$ is 2-connected, $C_4$-free, and has $0 \le 2$ bivalents outside $\{s_i, t_i\}$) gives two simple $(s_i, t_i)$-paths of lengths $\ell_i$ and $\ell_i + \delta_i$ with $\delta_i \in \{1, 2\}$. Putting $L_0 = r + \sum_{i=1}^r \ell_i$ and $D = \sum_{i=1}^r \delta_i \in [r, 2r]$, the resulting crossing-cycle lengths are:
- the entire consecutive interval $[L_0, L_0 + D]$ if some $\delta_j = 1$;
- the even-spaced progression $\{L_0, L_0 + 2, \dots, L_0 + 2r\}$ if all $\delta_i = 2$.

**What closes:** whenever this set contains a power of $2$ (e.g., $\ell_i = 1$ with $r = 2^m$, where $L_0 = 2^{m+1}$; or $\ell_i = 1$ with all $\delta_i = 2$ and any $r \ge 2$, since $[2r, 4r]$ contains an even power of $2$; or any ring with some $\delta_j = 1$ and $L_0 \le D$).

**Genuine obstruction:** `fixed_two_spare_step.md` alone does **not** close general rings or 2-edge-cut chains because:
1. $D \le 2r$ grows only by $O(1)$ per core, whereas $L_0 = r + \sum \ell_i$ can vastly exceed $2r$ (e.g., $r = 2, \ell_i = 4, \delta_i = 1$ gives only $\{10, 11, 12\}$; even $\ell_i = 1, r = 5, \delta_i = 1$ gives $\{10, \dots, 15\}$, avoiding all powers of $2$);
2. if all $\delta_i = 2$ and $L_0$ is odd (e.g., $r = 3, \ell_i = 4$ gives $\{15, 17, 19, 21\}$; or $r = 51, \ell_i = 10$ gives strictly odd crossing lengths), the entire progression misses every power of $2 \ge 4$.

---

## Reproduction

```sh
cd Research/Erdos64/work/clarence
PYTHONDONTWRITEBYTECODE=1 python3 -B check_small_core_closures.py | diff -u check_small_core_closures.txt -
```
