# Sharp $\mathbb{F}_2$ Chevalley–Warning Upgrades (`CW-0`, `CW-1`)

**Verified by:** [`check_chevalley_upgrades.py`](check_chevalley_upgrades.py) · [`check_chevalley_upgrades.txt`](check_chevalley_upgrades.txt) (`1,260+` checks, `0` failures).  
**Targets upgraded:**
- ASTRA [`../astra63/branch_thinning.md`](../astra63/branch_thinning.md) eq. (1) (`47aaf14`) and Vivian Pass 263 `VivianPhysicalIncidence263` (`44748a3`).
- Vivian Pass 262 §3 (`small_weak_contact_pocket`, `c5cfad4`) and Pass 263 §2 (`minimum_requires_two_weak_contacts`, `minimum_two_weak_pocket`, `44748a3`).

*Note:* Lean 4 formalization and fresh kernel replay of `CW-0`, `CW-1`, and the linear pocket upgrades are tracked as follow-up work on this branch.

---

## 1. The $\mathbb{F}_2$ Quadratic-Degree System & Exact Cycle-Doubling Lift

Let $G$ be a finite simple dyadic-free graph on $V$ (in particular $C_4$-free), and let $U \subsetneq V$ be a proper nonempty vertex subset. For each $w \in V \setminus U$, write $d_U(w) = |N_G(w) \cap U|$, and let:
- $M_2(U) = \{w \in V \setminus U : d_U(w) = 2\}$, $m_2(U) = |M_2(U)|$;
- $M_{\ge 3}(U) = \{w \in V \setminus U : d_U(w) \ge 3\}$, $m_{\ge 3}(U) = |M_{\ge 3}(U)|$.

Assign $\mathbb{F}_2$ variables to $R = M_2(U) \cup M_{\ge 3}(U)$ as follows (parameterizing $L_w = \sum_{u} x_{w,u} = 0$ directly):
- For each $w \in M_2(U)$ with neighbors $\{u_1, u_2\} \subseteq U$, introduce **1** variable $x_w \in \mathbb{F}_2$ and set $y_{w, u_1} = y_{w, u_2} = x_w$.
- For each $w \in M_{\ge 3}(U)$, pick **3** distinct neighbors $\{u_1, u_2, u_3\} \subseteq N_G(w) \cap U$, introduce **2** variables $a_w, b_w \in \mathbb{F}_2$, and set $y_{w, u_1} = a_w$, $y_{w, u_2} = b_w$, $y_{w, u_3} = a_w + b_w$.

Thus the total number of $\mathbb{F}_2$ variables is $n_{\text{vars}} = m_2(U) + 2 m_{\ge 3}(U)$, and for every $w \in R$ the number of active incident edges $y_{w, u} = 1$ is either **$0$** or **$2$** (a unique selected pair in $U$!).

For each $u \in U$, define the degree-2 polynomial over $\mathbb{F}_2$:
$$Q_u = e_1(u) + e_2(u) = \sum_{w \ni u} y_{w, u} + \sum_{\{w_1, w_2\} \ni u} y_{w_1, u} y_{w_2, u} \in \mathbb{F}_2.$$
If $k_u$ denotes the number of $w \in R$ with $y_{w, u} = 1$, then $Q_u \equiv k_u + \binom{k_u}{2} \pmod 2$. Checking $k_u \bmod 4$:
- $k_u \equiv 0 \pmod 4 \implies Q_u = 0$,
- $k_u \equiv 1 \pmod 4 \implies Q_u = 1$,
- $k_u \equiv 2 \pmod 4 \implies Q_u = 1$,
- $k_u \equiv 3 \pmod 4 \implies Q_u = 0$.

Therefore $Q_u = 0 \implies k_u = 0 \text{ or } k_u \ge 3$!

For any **nonzero** solution $x \neq 0$, let $A_0 = \{u \in U : k_u \ge 1\}$ and form the graph $K_0$ on $A_0$ whose edges are the selected pairs $\{u, u'\}$ for all active $w \in R$. Because $G$ is $C_4$-free, distinct $w \in R$ yield **distinct** pairs (no parallel edges), and clearly there are no loops. Thus $K_0$ is a simple graph embedded in $G$ as an exact **2-subdivision** (`TwoSubdivision K_0 G`), so every simple cycle of length $\ell$ in $K_0$ lifts to a simple cycle of length $2\ell$ in $G$. In particular, $K_0$ is dyadic-free!

---

## 2. Theorems `CW-0` and `CW-1`

### Theorem `CW-0` (Zero-Free-Column Bound — ALL Proper $U$, ANY $d_B$)
Let $G$ be a minimum-order dyadic-free graph with $\delta(G) \ge 3$ (order $N_{\text{EG}}$). For **every** proper nonempty $U \subsetneq V(G)$, with **no** upper bound on $|U|$ (beyond $|U| < N_{\text{EG}}$) and **no** upper bound on $d_U(w)$:
$$m_2(U) + 2 m_{\ge 3}(U) \;\le\; 2|U|.$$

**Proof:** Suppose $m_2(U) + 2 m_{\ge 3}(U) > 2|U|$. Then the system $\{Q_u = 0 : u \in U\}$ has $|U|$ quadratic equations (degree sum $2|U|$) in strictly more than $2|U|$ variables over $\mathbb{F}_2$, and admits the trivial zero solution. By Chevalley–Warning, it admits a nonzero solution, yielding a nonempty simple dyadic-free graph $K_0$ on $A_0 \subseteq U$ with $|A_0| \le |U| < N_{\text{EG}}$ and $\delta(K_0) \ge 3$ (since every $u \in A_0$ has $Q_u = 0 \implies k_u \ge 3$), contradicting the minimality of $N_{\text{EG}}$. $\square$

*Verified on `420/420` tight $C_4$-free graphs (`nU in {6,7,8}`, raw $d_U(w)$ up to `5`, `0` bivalents).*

### Theorem `CW-1` (One-Free-Column Bound — $|U| \le \lfloor N_{\text{EG}}/2 \rfloor$, ANY $d_B$)
Let $G$ be a minimum-order dyadic-free graph with $\delta(G) \ge 3$ (order $N_{\text{EG}}$). For **every** nonempty $U \subseteq V(G)$ with $|U| \le \lfloor N_{\text{EG}}/2 \rfloor$ (i.e., $2|U| - 1 < N_{\text{EG}}$) and **no** upper bound on $d_U(w)$:
$$m_2(U) + 2 m_{\ge 3}(U) \;\le\; 2|U| - 2.$$

**Proof:** Suppose $m_2(U) + 2 m_{\ge 3}(U) > 2|U| - 2 = 2(|U| - 1)$. Pick an arbitrary vertex $u_1 \in U$ and omit the single equation $Q_{u_1} = 0$. By Chevalley–Warning over $\mathbb{F}_2$, the remaining $|U| - 1$ quadratic equations admit a nonzero solution, yielding a nonempty simple dyadic-free graph $K_0$ on $A_0 \subseteq U$ with $|A_0| \le |U|$ where every vertex in $A_0 \setminus \{u_1\}$ has degree $\ge 3$ in $K_0$:
- If $u_1 \notin A_0$ or $d_{K_0}(u_1) \ge 3$: $\delta(K_0) \ge 3$ and $|A_0| \le |U| < N_{\text{EG}}$, contradiction.
- If $d_{K_0}(u_1) = 2$: wedge two copies of $K_0$ at $u_1$ (Pass 263 `one_defect_wedge`) to get a simple dyadic-free graph with $\delta \ge 3$ on $2|A_0| - 1 \le 2|U| - 1 < N_{\text{EG}}$ vertices, contradiction.
- If $d_{K_0}(u_1) = 1$: delete $u_1$ from $K_0$ (Pass 263 `leaf_prune_deficit` + `small_deficit_comparison`); the remaining nonempty graph has $b \le 1$ and order $|A_0| - 1$, yielding a $\delta \ge 3$ dyadic-free graph of order $\le 2(|A_0| - 1) - 1 < 2|U| - 1 < N_{\text{EG}}$, contradiction. $\square$

*Verified on `200/200` tight $C_4$-free graphs (`biv_hist = {0: 139, 1: 61}`, `pruned_u1 = 20`).*

---

## 3. Direct Upgrades to ASTRA `47aaf14` / Vivian Pass 263

| Bound | Middle-degree cap | Size restriction | Exact inequality | Beats `3\|A\| - 6` at |
|---|---|---|---|---|
| ASTRA `branch_thinning.md` eq. (1) / Vivian Pass 263 `VivianPhysicalIncidence263` | $d_B \le 3$ | $\|A\| < N_{\text{EG}}$ | $m_2 + 2 m_3 \le 3\|A\| - 6$ | — |
| **Clarence `CW-0`** | **None (any $d_B$)** | $\|A\| < N_{\text{EG}}$ | **$m_2 + 2 m_{\ge 3} \le 2\|A\|$** | **all $\|A\| \ge 7$** |
| **Clarence `CW-1`** | **None (any $d_B$)** | $\|A\| \le \lfloor N_{\text{EG}}/2 \rfloor$ | **$m_2 + 2 m_{\ge 3} \le 2\|A\| - 2$** | **all $\|A\| \ge 5$ (`1.5×` tighter)** |

Additional corollaries:
- **Unweighted shared count:** `CW-1` gives $m_2 + m_{\ge 3} \le 2|A| - 2 - m_{\ge 3}$ (strictly tighter than `2|A| - 3` whenever $m_{\ge 3} \ge 2$).
- **Independent high-degree set $H$:** for any nonempty independent $H$ with $d_G(h) \ge 4$ and $|H| \le \lfloor N_{\text{EG}}/2 \rfloor$, summing $\sum_{h \in H} d_G(h) = m_1 + 2 m_2 + 3 m_3$ (when $d_B \le 3$, e.g., $V \setminus H$ cubic) and applying `CW-1` gives:
  $$m_1 + m_3 \;\ge\; 4 + \sum_{h \in H} (d_G(h) - 4)$$
  (verified on `320/320` checks).

---

## 4. Quadratic-to-Linear Upgrade of Vivian Pass 262 §3 & Pass 263 §2

Let $a_i = |\{w \in V \setminus U : d_U(w) = i\}|$ for $i = 1, 2$ and $a_3 = |\{w \in V \setminus U : d_U(w) \ge 3\}|$, so `paid(G, V, U)` has size $a_2 + a_3$ and `weakContacts(G, V, U)` has size $a_1 + a_2$. Write $u = |U|$ and $X = U \cup \text{paid}(G, V, U)$.

From `CW-1`, for any $1 \le u \le \lfloor N_{\text{EG}}/2 \rfloor$:
$$a_2 + 2 a_3 \le 2u - 2 \implies a_2 + a_3 \le u - 1 + \lfloor a_2 / 2 \rfloor \implies |X| \le 2u - 1 + \lfloor a_2 / 2 \rfloor$$
(`400/400` exact checks). Combining with Pass 262's `optimized_deficit_union` ($b(X) \le a_1 + a_2$) and Pass 263's `small_deficit_comparison` / `minimum_two_deficit_classification`:

- **Corollary A:** For all $1 \le u \le \lfloor N_{\text{EG}}/2 \rfloor$, **$a_1 + a_2 \ge 1$**.
- **Corollary B:** For all $1 \le u \le \lfloor (N_{\text{EG}} + 2)/4 \rfloor$ (i.e. $4u - 3 < N_{\text{EG}}$), if $a_1 + a_2 \le 1$ then $a_2 \le 1$, so $\lfloor a_2/2 \rfloor = 0$, $|X| \le 2u - 1$, and $2|X| - 1 \le 4u - 3 < N_{\text{EG}}$, contradiction! Thus **$a_1 + a_2 \ge 2$**.
- **Corollary B+ (Pass 263 exact 2-bivalent pocket):** For all $1 \le u \le \lfloor N_{\text{EG}}/4 \rfloor$ (i.e. $4u - 1 < N_{\text{EG}}$), if $a_1 + a_2 \le 2$ then $\lfloor a_2/2 \rfloor \le 1$, $|X| \le 2u$, and $2|X| - 1 \le 4u - 1 < N_{\text{EG}}$, so $a_1 + a_2 = 2$, $\delta(G[X]) \ge 2$, $b(X) = 2$, and $X$ has exactly two bivalent vertices!
- **Corollary C (certified $M \ge 32$ + 2-core leaf-peeling):** For any $1 \le u \le 15$, if $a_1 + a_2 \le 2$ then $|X| \le 2u \le 30 < 32 \le M$ and $b(X) \le 2$; peeling any vertex of induced degree $\le 1$ drops deficit to $\le 1$ (and hits `N >= 32`), contradiction! Thus **$1 \le u \le 15 \implies a_1 + a_2 \ge 3$** (`320/320` peeling checks, `120` forced-leaf).

### Comparison vs Vivian Pass 262 §3 / Pass 263 §2 (`a_1 + a_2 >= 2`)

| $N_{\text{EG}}$ | Vivian 262/263 (quadratic `C(u,2)`) | Clarence `CW-1` (linear `(N_EG+2)/4`) | Gain Factor |
|---:|---:|---:|---:|
| `41` | `u <= 8` | **`u <= 10`** | **`1.25×`** |
| `100` | `u <= 15` | **`u <= 25`** | **`1.67×`** |
| `1,000` | `u <= 52` | **`u <= 250`** | **`4.81×`** |
| `2,222` | `u <= 79` | **`u <= 556`** | **`7.04×`** |
| `5,621` | `u <= 127` | **`u <= 1,405`** | **`11.06×`** |

---

## 5. Companion Theorem 8A Consequences (Same $\mathbb{F}_2$ Method at $N$ / $N_{\text{EG}}$)
Earlier one-free-column $\mathbb{F}_2$ Chevalley–Warning bounds (verified on `650/650` checks in Phase 8):
- $\delta(H) \le 6$ for all $n \ge 31$ (and $\delta(H) \le 5$ for $n \le 192$).
- At least $k \ge 2$ bipartizing edges in any bipartization of a minimum counterexample.
- $\alpha(H) \le \lfloor (N - 1)/2 \rfloor$.
- In any edge-minimal counterexample ($Y = \{v : d(v) \ge 4\}$ independent), $|Y| \le \lfloor (N - 2)/3 \rfloor$ and $|E(H)| \le 2N - |Y| - 1 < 2N$.
- Bipartite minimum satisfies $N_{\text{bip}} \ge 2N \ge 64$.
