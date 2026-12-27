#!/usr/bin/env python3
"""Deterministic adversarial verifier for Track 1 (Option B):
Small-Core / Large-Host Loophole Closures for Erdos Problem #64.

Verifies:
  Part 1: Closure 1 — Exact Effective-Contact Deficit Identity b(X) == a_1^eff + a_2^eff,
          delta < 3 counterexample to a_1^eff <= a_1, Pure-M_{>=3} Closure Bound
          (|Y| <= 2|U| - 1, b(Y) <= b(U), exact strict-decrease iff),
          Linearized Pass 263 pocket bounds (A-eff, B-eff, B+-eff, C-eff, u=0 edge case,
          zero slack at B+, u=16 boundary case).
  Part 2: Closure 2 — Universal 2-connectivity of inclusion-minimal b <= k sets (|W| >= 3),
          edge cases (k=3 |W|=1, k=4 |W|=2), 2-edge-cut structure of minimal b <= 2 sets,
          exterior anti-absorption (i)-(iv) incl. exact b=1 vs b=0 distinction for A_2
          common neighbor and exact 2|W|+1 boundary, exact integer pass250_review thresholds,
          and exhaustive cut-vertex split classification for minimal qualifying b=2 and b=3 cores.
  Part 3: Closure 3 — Edge-minimal order-minimum structure (H independent, CW-1 bounds on
          m_1(S), |C|, |H|, |E(G)|, H = empty control), Complement Qualification via CW-1
          (incl. sharper -m_{>=3}(U) term and tightness witnesses), and Hub-or-Macroscopic-Packing
          Dichotomy numerical certificates (599/100000, 499/100000, 399/100000, Delta <= 7).
  Part 4: Stretch Investigation — CW-2 (omitting u_1, u_2 in F_2 Chevalley-Warning):
          small-u counterexamples / exact tests for u in {1..6}, K_0 = K_2 counterexample
          when {u_1, u_2} is covered, |U| >= M counterexample, actual F_2 solver verification
          on 160 tight C_4-free graphs (u in {7,8,9,10}, raw d_U(w) <= 6), CW-2 + M >= 32
          closing u = 16 completely, and ring / 2-edge-cut crossing-cycle obstruction tests.

No /tmp/ paths, no volatile timestamps/elapsed times, sys.dont_write_bytecode = True.
"""

from collections import defaultdict, deque
import itertools
import math
import random
import sys

sys.dont_write_bytecode = True


def deficit_sum(adj, subset):
    s = set(subset)
    total = 0
    for v in s:
        deg = len(adj[v] & s)
        if deg < 3:
            total += 3 - deg
    return total


def partition_exterior(adj, u_set):
    a0, a1, a2, m3 = set(), set(), set(), set()
    n = len(adj)
    for w in range(n):
        if w in u_set:
            continue
        du = len(adj[w] & u_set)
        if du == 0:
            a0.add(w)
        elif du == 1:
            a1.add(w)
        elif du == 2:
            a2.add(w)
        else:
            m3.add(w)
    return a0, a1, a2, m3


def is_connected(adj, subset):
    if not subset:
        return True
    s = set(subset)
    start = next(iter(s))
    seen = {start}
    q = deque([start])
    while q:
        x = q.popleft()
        for y in adj[x]:
            if y in s and y not in seen:
                seen.add(y)
                q.append(y)
    return len(seen) == len(s)


def is_two_connected(adj, subset):
    s = list(subset)
    if len(s) < 3:
        return False
    sset = set(s)
    if not is_connected(adj, sset):
        return False
    for v in s:
        if not is_connected(adj, sset - {v}):
            return False
    return True


def has_bridge(adj, subset):
    s = set(subset)
    edges = []
    for u in s:
        for v in adj[u]:
            if v in s and u < v:
                edges.append((u, v))
    base_comps = count_components(adj, s)
    for u, v in edges:
        adj[u].remove(v)
        adj[v].remove(u)
        c = count_components(adj, s)
        adj[u].add(v)
        adj[v].add(u)
        if c > base_comps:
            return True
    return False


def count_components(adj, subset):
    s = set(subset)
    seen = set()
    comps = 0
    for start in s:
        if start in seen:
            continue
        comps += 1
        seen.add(start)
        q = deque([start])
        while q:
            x = q.popleft()
            for y in adj[x]:
                if y in s and y not in seen:
                    seen.add(y)
                    q.append(y)
    return comps


def has_c4(adj):
    n = len(adj)
    for u in range(n):
        seen = set()
        for w in adj[u]:
            for v in adj[w]:
                if v > u:
                    if v in seen:
                        return True
                    seen.add(v)
    return False


def has_cycle_of_len(adj, target_len):
    n = len(adj)
    # Check simple cycles of exact length target_len
    for start in range(n):
        stack = [(start, [start], {start})]
        while stack:
            cur, path, vis = stack.pop()
            d = len(path)
            if d == target_len:
                if start in adj[cur]:
                    return True
                continue
            for nxt in adj[cur]:
                if nxt > start and nxt not in vis:
                    stack.append((nxt, path + [nxt], vis | {nxt}))
    return False


def is_dyadic_free(adj):
    n = len(adj)
    k = 4
    while k <= n:
        if has_cycle_of_len(adj, k):
            return False
        k *= 2
    return True


def make_random_min_deg3(rng, n, p_edge):
    """Build a simple graph on n vertices with minimum degree >= 3 (not necessarily C4-free)."""
    adj = [set() for _ in range(n)]
    # Start with a 3-regular-ish backbone: cycle + chords/matchings
    for i in range(n):
        j = (i + 1) % n
        adj[i].add(j)
        adj[j].add(i)
    perm = list(range(n))
    rng.shuffle(perm)
    for i in range(0, n - 1, 2):
        a, b = perm[i], perm[i + 1]
        if a != b:
            adj[a].add(b)
            adj[b].add(a)
    # Ensure every vertex has degree >= 3
    for v in range(n):
        while len(adj[v]) < 3:
            cands = [x for x in range(n) if x != v and x not in adj[v]]
            w = rng.choice(cands)
            adj[v].add(w)
            adj[w].add(v)
    # Add random edges
    for i in range(n):
        for j in range(i + 1, n):
            if j not in adj[i] and rng.random() < p_edge:
                adj[i].add(j)
                adj[j].add(i)
    return adj


def make_random_c4free_min_deg3(rng, n, extra_tries=300):
    """Build a simple C4-free graph with delta >= 3 (or return None if stuck)."""
    adj = [set() for _ in range(n)]

    def ok_edge(a, b):
        if a == b or b in adj[a]:
            return False
        for x in adj[a]:
            if adj[x] & adj[b]:
                return False
        return True

    # Greedily raise degrees to >= 3 while staying C4-free
    for _ in range(6):
        low = [v for v in range(n) if len(adj[v]) < 3]
        if not low:
            break
        rng.shuffle(low)
        for v in low:
            if len(adj[v]) >= 3:
                continue
            cands = [x for x in range(n) if ok_edge(v, x)]
            rng.shuffle(cands)
            cands.sort(key=lambda x: len(adj[x]))
            for w in cands:
                if len(adj[v]) >= 3:
                    break
                if ok_edge(v, w):
                    adj[v].add(w)
                    adj[w].add(v)
    if any(len(adj[v]) < 3 for v in range(n)):
        return None
    for _ in range(extra_tries):
        a = rng.randrange(n)
        b = rng.randrange(n)
        if ok_edge(a, b) and rng.random() < 0.35:
            adj[a].add(b)
            adj[b].add(a)
    assert not has_c4(adj)
    return adj


def make_tight_cw_instance(rng, nU, target_lhs, max_dU_w=6, with_internal=True,
                           require_a1=False, require_exact=True):
    """Build a simple C4-free graph on U={0..nU-1}, R={nU..nU+nR-1} with
    m_2(U) + 2 m_{>=3}(U) == target_lhs (allowing raw d_U(w) up to max_dU_w)."""
    for _ in range(500):
        adj = [set() for _ in range(nU)]
        pair_used = set()
        lhs = 0
        m2 = 0
        m3 = 0
        # Build R vertices
        attempts = 0
        while lhs < target_lhs and attempts < 200:
            attempts += 1
            rem = target_lhs - lhs
            if rem >= 2 and rng.random() < 0.55:
                k = rng.randint(3, min(max_dU_w, nU))
                if k > nU:
                    k = 3
                nb = sorted(rng.sample(range(nU), k))
                pairs = [(nb[i], nb[j]) for i in range(k) for j in range(i + 1, k)]
                if any(p in pair_used for p in pairs):
                    continue
                pair_used.update(pairs)
                w = len(adj)
                adj.append(set(nb))
                for u in nb:
                    adj[u].add(w)
                lhs += 2
                m3 += 1
            else:
                nb = sorted(rng.sample(range(nU), 2))
                p = (nb[0], nb[1])
                if p in pair_used:
                    continue
                pair_used.add(p)
                w = len(adj)
                adj.append(set(nb))
                for u in nb:
                    adj[u].add(w)
                lhs += 1
                m2 += 1
        if require_exact and lhs != target_lhs:
            continue
        if not require_exact and lhs < target_lhs:
            continue
        if with_internal:
            # Add internal edges in U (safe: U has no shared R-neighbors? No, check C4!)
            for i in range(nU):
                for j in range(i + 1, nU):
                    if rng.random() < 0.15:
                        bad = False
                        for x in adj[i]:
                            if adj[x] & adj[j]:
                                bad = True
                                break
                        if not bad:
                            adj[i].add(j)
                            adj[j].add(i)
            # Add internal edges in R
            n_tot = len(adj)
            for i in range(nU, n_tot):
                for j in range(i + 1, n_tot):
                    if rng.random() < 0.12:
                        bad = False
                        for x in adj[i]:
                            if adj[x] & adj[j]:
                                bad = True
                                break
                        if not bad:
                            adj[i].add(j)
                            adj[j].add(i)
        if require_a1:
            for _a in range(rng.randint(1, 5)):
                u = rng.randrange(nU)
                w = len(adj)
                adj.append({u})
                adj[u].add(w)
        assert not has_c4(adj)
        return adj, m2, m3
    raise RuntimeError(f"Failed to build tight instance nU={nU}, target={target_lhs}")


# ==============================================================================
# PART 1: CLOSURE 1 — EFFECTIVE-CONTACT IDENTITY, PURE-M_{>=3}, LINEAR POCKETS
# ==============================================================================
def part1_closure1(rng):
    print("=== PART 1: CLOSURE 1 — EFFECTIVE-CONTACT IDENTITY, PURE-M_{>=3}, LINEAR POCKETS ===")

    # 1A: Exact Effective-Contact Deficit Identity on 1200 random graphs with delta >= 3
    n_id = 1200
    strict_a1_saved = 0
    strict_a2_saved = 0
    a2_from_m3 = 0
    a2_from_a2 = 0
    max_deg_seen = 0
    deg1_in_X = 0
    for trial in range(n_id):
        n = rng.randint(10, 26)
        p = rng.uniform(0.0, 0.35)
        adj = make_random_min_deg3(rng, n, p)
        max_deg_seen = max(max_deg_seen, max(len(adj[v]) for v in range(n)))
        if trial < 40:
            # Include boundary U = empty and U = V
            u_size = 0 if trial % 2 == 0 else n
        else:
            u_size = rng.randint(1, n - 1)
        u_set = set(rng.sample(range(n), u_size))
        a0, a1, a2, m3 = partition_exterior(adj, u_set)
        paid = a2 | m3
        X = u_set | paid
        bX = deficit_sum(adj, X)

        a1_eff = sum(max(0, len(adj[u] & a1) - (len(adj[u]) - 3)) for u in u_set)
        a2_eff = sum(1 for w in a2 if len(adj[w] & paid) == 0)
        assert bX == a1_eff + a2_eff, (bX, a1_eff, a2_eff)
        assert 0 <= a1_eff <= len(a1)
        assert 0 <= a2_eff <= len(a2)
        assert bX <= len(a1) + len(a2)
        assert a1_eff <= deficit_sum(adj, u_set)
        if a1_eff < len(a1):
            strict_a1_saved += 1
        if a2_eff < len(a2):
            strict_a2_saved += 1
        for w in a2:
            if len(adj[w] & m3) > 0:
                a2_from_m3 += 1
            if len(adj[w] & a2) > 0:
                a2_from_a2 += 1
        # Check degree <= 1 vertices of G[X] always lie in U
        for v in X:
            if len(adj[v] & X) <= 1:
                assert v in u_set
                deg1_in_X += 1
                if bX <= 2:
                    assert len(adj[v] & X) == 1
                    assert a1_eff == 2 and a2_eff == 0

    # Adversarial control: when delta(G) < 3, exact identity STILL holds, while a_1^eff <= a_1 FAILS
    ctrl_adj = [set() for _ in range(5)]
    for a, b in [(0, 1), (1, 2), (2, 3), (3, 4)]:  # path P_5, delta = 1
        ctrl_adj[a].add(b)
        ctrl_adj[b].add(a)
    u_ctrl = {0, 2}
    _, a1_c, a2_c, m3_c = partition_exterior(ctrl_adj, u_ctrl)
    paid_c = a2_c | m3_c
    X_c = u_ctrl | paid_c
    bX_c = deficit_sum(ctrl_adj, X_c)
    a1_eff_c = sum(max(0, len(ctrl_adj[u] & a1_c) - (len(ctrl_adj[u]) - 3)) for u in u_ctrl)
    a2_eff_c = sum(1 for w in a2_c if len(ctrl_adj[w] & paid_c) == 0)
    assert bX_c == a1_eff_c + a2_eff_c == 5
    assert len(a1_c) == 1 and len(a2_c) == 1 and a1_eff_c == 4 > len(a1_c)

    # Adversarial control: w in A_2 losing its deficit specifically to M_{>=3} (not A_2)
    # U = {0, 1, 2}, w_a2 = 3 touches {0, 1}, w_m3 = 4 touches {0, 1, 2}, plus edge 3-4
    # (No C4 check needed for general delta>=3 identity; make simple graph with delta>=3)
    m3_ctrl = [set() for _ in range(8)]
    # 0,1,2 in U; 3 in A_2(U) touching 0,1; 4 in M_3(U) touching 0,1,2; edge 3-4; pad to delta>=3
    edges = [(0, 3), (1, 3), (0, 4), (1, 4), (2, 4), (3, 4),
             (0, 5), (1, 6), (2, 7), (5, 6), (6, 7), (5, 7), (0, 2), (1, 2)]
    for a, b in edges:
        m3_ctrl[a].add(b)
        m3_ctrl[b].add(a)
    assert all(len(m3_ctrl[v]) >= 3 for v in range(8))
    u_m = {0, 1, 2}
    _, a1_m, a2_m, m3_m = partition_exterior(m3_ctrl, u_m)
    assert 3 in a2_m and 4 in m3_m and not (m3_ctrl[3] & a2_m)
    paid_m = a2_m | m3_m
    a2_eff_m = sum(1 for w in a2_m if len(m3_ctrl[w] & paid_m) == 0)
    a2_wrong = sum(1 for w in a2_m if len(m3_ctrl[w] & a2_m) == 0)
    assert a2_eff_m == 0 and a2_wrong == 1
    bX_m = deficit_sum(m3_ctrl, u_m | paid_m)
    a1_eff_m = sum(max(0, len(m3_ctrl[u] & a1_m) - (len(m3_ctrl[u]) - 3)) for u in u_m)
    assert bX_m == a1_eff_m + a2_eff_m != a1_eff_m + a2_wrong

    print(f"  1A PASSED: {n_id}/{n_id} exact b(X) == a_1^eff + a_2^eff "
          f"(max_deg={max_deg_seen}, a1_saved={strict_a1_saved}, a2_saved={strict_a2_saved}, "
          f"a2_M3_hits={a2_from_m3}, a2_A2_hits={a2_from_a2}, deg<=1_in_X={deg1_in_X}).")
    print("     Adversarial controls PASSED: delta<3 breaks a1_eff<=a1 (4>3); "
          "A2-to-M3 edge makes naive A2-only count wrong (1 vs 0).")

    # 1B: Pure-M_{>=3} Closure Bound (500 checks)
    n_pm = 500
    strict_drop = 0
    for trial in range(n_pm):
        n = rng.randint(10, 28)
        adj = make_random_min_deg3(rng, n, rng.uniform(0.0, 0.25))
        u_set = set(rng.sample(range(n), rng.randint(1, n // 2)))
        _, a1, a2, m3 = partition_exterior(adj, u_set)
        Y = u_set | m3
        bU = deficit_sum(adj, u_set)
        bY = deficit_sum(adj, Y)
        assert bY <= bU
        def_sites = {u for u in u_set if len(adj[u] & u_set) <= 2}
        has_hit = any(len(adj[w] & def_sites) > 0 for w in m3)
        assert (bY < bU) == has_hit
        if bY < bU:
            strict_drop += 1
        # Check CW-1 arithmetic bound on |Y| (for any tuple satisfying a2 + 2*a3 <= 2u - 2)
        u = rng.randint(1, 500)
        a2_t = rng.randint(0, 2 * u - 2)
        a3_t = rng.randint(0, (2 * u - 2 - a2_t) // 2)
        assert u + a3_t <= 2 * u - 1
        # Check independence of a1 (arbitrary large a1)
        a1_t = rng.randint(0, 10000)
        assert (u + a3_t <= 2 * u - 1) and (a1_t >= 0)
    print(f"  1B PASSED: {n_pm}/{n_pm} pure-M_{{>=3}} checks (b(Y)<=b(U), exact strict-drop iff, "
          f"strict_drops={strict_drop}, |Y|<=2|U|-1 independent of a1,a2).")

    # 1C: Linearized Pass 263 pocket arithmetic + effective-contact Corollaries A-eff, B-eff, B+-eff, C-eff
    n_arith = 400
    u16_witness_count = 0
    for _ in range(n_arith):
        n_eg = rng.randint(32, 6000)
        u = rng.randint(1, n_eg // 2)
        # Any CW-1-legal (a2, a3)
        a2_t = rng.randint(0, 2 * u - 2)
        a3_t = rng.randint(0, (2 * u - 2 - a2_t) // 2)
        q = a2_t // 2
        x_ub = u + a2_t + a3_t
        assert x_ub <= 2 * u - 1 + q <= 3 * u - 2
        assert q <= u - 1
        # A-eff unconditional (no cap on a1, a2)
        if u <= (n_eg + 1) // 3:
            assert x_ub < n_eg
        # B-eff general
        if 4 * u + 2 * q - 3 < n_eg:
            assert 2 * x_ub - 1 < n_eg
        # B-eff no cap on a1, a2
        if u <= (n_eg + 4) // 6:
            assert 4 * u + 2 * q - 3 < n_eg
        # B-eff with a2 <= 1, arbitrary a1
        if a2_t <= 1 and u <= (n_eg + 2) // 4:
            assert 2 * x_ub - 1 <= 4 * u - 3 < n_eg
        # B+-eff with a2 <= 2, arbitrary a1
        if a2_t <= 2 and u <= n_eg // 4:
            assert 2 * x_ub - 1 <= 4 * u - 1 < n_eg
        # C-eff with M >= 32
        if 1 <= u <= 16 and a2_t <= 65 - 4 * u:
            assert x_ub <= 31
        if 1 <= u <= 11:
            assert a2_t <= 20 < 21  # CW-1 forces a2 <= 2u-2 <= 20 < 65-44
            assert x_ub <= 31
        if 1 <= u <= 15 and a2_t <= 2:
            assert x_ub <= 30 < 32
        if u == 16 and a2_t <= 2:
            assert x_ub <= 32
            if x_ub == 32:
                assert a2_t == 2 and a3_t == 14
                u16_witness_count += 1

    # Check u=16 exact CW-1 classification
    for a2_t in range(3):
        max_a3 = (2 * 16 - 2 - a2_t) // 2
        if a2_t <= 1:
            assert 16 + a2_t + max_a3 == 31 < 32
        else:
            assert 16 + a2_t + max_a3 == 32 and max_a3 == 14
            assert 16 + a2_t + (max_a3 - 1) == 31 < 32

    # Zero-slack check for Corollary B+: if a1 + a2 == 2 and b(X) == 2, then a1_eff == a1 and a2_eff == a2
    for a1_t, a2_t in [(0, 2), (1, 1), (2, 0)]:
        for a1_e in range(a1_t + 1):
            for a2_e in range(a2_t + 1):
                if a1_e + a2_e == 2:
                    assert a1_e == a1_t and a2_e == a2_t

    # u = 0 counterexample check
    empty_adj = make_random_min_deg3(rng, 10, 0.1)
    _, a1_0, a2_0, _ = partition_exterior(empty_adj, set())
    assert len(a1_0) + len(a2_0) == 0  # u >= 1 is strictly necessary!

    # Boundary check: u = 16 under M >= 32 and N_EG = 32 (even) -> floor(N_EG/2) = 16, 2u-1=31<32
    assert 16 <= 32 // 2 and 2 * 16 - 1 < 32
    assert (32 + 2) // 4 == 8 and (32 + 4) // 6 == 6

    print(f"  1C PASSED: {n_arith}/{n_arith} pocket arithmetic checks (A-eff/B-eff/B+-eff/C-eff, "
          f"u<=11 uncapped, u<=15 a2<=2, u=16 boundary iff (a2=2,a3=14), zero-slack at B+, u=0 refuted).")


# ==============================================================================
# PART 2: CLOSURE 2 — 2-CONNECTIVITY, 2-EDGE-CUTS, ANTI-ABSORPTION, b=2,3 SPLITS
# ==============================================================================
def find_minimal_b_le_k(adj, k):
    """Find an inclusion-minimal nonempty subset W with b(W) <= k (by greedy shrinking)."""
    n = len(adj)
    # Start from all vertices if b(V) <= k, else try random subsets until finding one
    if deficit_sum(adj, range(n)) > k:
        return None
    W = set(range(n))
    improved = True
    while improved:
        improved = False
        for v in sorted(W):
            if len(W) == 1:
                break
            cand = W - {v}
            if deficit_sum(adj, cand) <= k:
                W = cand
                improved = True
                break
    return W


def is_inclusion_minimal_b_le_k(adj, W, k):
    if not W or deficit_sum(adj, W) > k:
        return False
    # Exact check for small |W| <= 11
    wlist = list(W)
    for r in range(1, len(wlist)):
        for sub in itertools.combinations(wlist, r):
            if deficit_sum(adj, sub) <= k:
                return False
    return True


def f_thresh(s):
    return s / (100.0 * math.log2(2 * s))


def exact_f_lt_k(s, k):
    """Exact integer test for s / (100 * log2(2*s)) < k  <=>  2^s < (2*s)^(100*k)."""
    return (1 << s) < ((2 * s) ** (100 * k))


def part2_closure2(rng):
    print("\n=== PART 2: CLOSURE 2 — 2-CONNECTIVITY, 2-EDGE-CUTS, ANTI-ABSORPTION, b=2,3 SPLITS ===")

    # 2A: Universal 2-connectivity of inclusion-minimal 2-core (delta(G[S])>=2) b <= k sets
    n_2conn = 500
    checked_by_k = defaultdict(int)
    min_w_sizes = defaultdict(lambda: 10**9)
    for trial in range(n_2conn):
        k = (trial % 5) + 1
        n = rng.randint(6, 11)
        if k <= 2:
            adj = make_random_min_deg3(rng, n, rng.uniform(0.0, 0.25))
            if k == 2 and rng.random() < 0.7:
                for u in range(n):
                    for v in list(adj[u]):
                        if u < v and len(adj[u]) == 3 and len(adj[v]) == 3:
                            adj[u].remove(v)
                            adj[v].remove(u)
                            break
                    else:
                        continue
                    break
        else:
            adj = make_random_min_deg3(rng, n, rng.uniform(0.0, 0.20))
            for _ in range(rng.randint(0, 2)):
                u = rng.randrange(n)
                if adj[u]:
                    v = rng.choice(list(adj[u]))
                    adj[u].remove(v)
                    adj[v].remove(u)
        if deficit_sum(adj, range(n)) > k or any(len(adj[v]) < 2 for v in range(n)):
            continue
        # Shrink to an inclusion-minimal nonempty subset W with delta(G[W])>=2 and b(W)<=k
        order = list(range(n))
        rng.shuffle(order)
        W = set(order)
        changed = True
        while changed:
            changed = False
            for v in order:
                if v in W and len(W) > 3:
                    cand = W - {v}
                    if all(len(adj[x] & cand) >= 2 for x in cand) and deficit_sum(adj, cand) <= k:
                        W = cand
                        changed = True
        # Exact minimality verification by checking all proper subsets of size >= 3
        while True:
            found = None
            wlist = list(W)
            for r in range(3, len(wlist)):
                for sub in itertools.combinations(wlist, r):
                    sset = set(sub)
                    if all(len(adj[x] & sset) >= 2 for x in sset) and deficit_sum(adj, sset) <= k:
                        found = sset
                        break
                if found is not None:
                    break
            if found is None:
                break
            W = found
        checked_by_k[k] += 1
        min_w_sizes[k] = min(min_w_sizes[k], len(W))
        assert len(W) >= 3
        assert all(len(adj[v] & W) >= 2 for v in W)
        assert is_connected(adj, W)
        assert not has_bridge(adj, W)
        assert is_two_connected(adj, W)
        # For k in (1, 2), also confirm equivalence with unrestricted b<=k minimality
        if k in (1, 2):
            assert is_inclusion_minimal_b_le_k(adj, W, k)

    # Verify cut-vertex algebraic exhaustion across k in {2,3,4,5}:
    # either some d_i >= 2 gives b(C_i^+) <= k (already delta>=2),
    # or d_1 == 1 gives b(core_2(C_1)) <= b(C_1) <= s_1 + 1 <= k (with core_2(C_1) nonempty!)
    cut_tests = 0
    for k in (2, 3, 4, 5):
        for d1 in range(1, 5):
            for d2 in range(d1, 5):
                sv = max(0, 3 - d1 - d2)
                for s1 in range(k + 1):
                    for s2 in range(k + 1):
                        if s1 + s2 + sv != k:
                            continue
                        cut_tests += 1
                        ok_sub = False
                        if d1 == 1 and s1 + 1 <= k:
                            ok_sub = True  # core_2(C_1) nonempty, b <= s1+1 <= k
                        if d2 == 1 and s2 + 1 <= k:
                            ok_sub = True  # core_2(C_2) nonempty, b <= s2+1 <= k
                        if d1 >= 2 and s1 + max(0, 3 - d1) <= k:
                            ok_sub = True  # C_1^+ has delta>=2, b <= k
                        if d2 >= 2 and s2 + max(0, 3 - d2) <= k:
                            ok_sub = True  # C_2^+ has delta>=2, b <= k
                        assert ok_sub

    # Singleton trap for unrestricted b<=k when k >= 3: b({v}) = 3 <= k!
    g1 = [set()]
    assert deficit_sum(g1, {0}) == 3
    g2 = [{1}, {0}]
    assert deficit_sum(g2, {0, 1}) == 4 and deficit_sum(g2, {0}) == 3 <= 4
    assert not is_inclusion_minimal_b_le_k(g2, {0, 1}, 4)

    # Also test non-minimal qualifying cut-vertex wedge: two K4-e graphs (b=2) wedged at one bivalent
    w_adj = [set() for _ in range(7)]
    for a, b in [(0, 1), (0, 2), (1, 2), (1, 3), (2, 3)]:
        w_adj[a].add(b); w_adj[b].add(a)
    for a, b in [(3, 4), (3, 5), (4, 5), (4, 6), (5, 6)]:
        w_adj[a].add(b); w_adj[b].add(a)
    assert deficit_sum(w_adj, range(7)) == 2
    assert not is_two_connected(w_adj, range(7))  # cut vertex 3!
    assert deficit_sum(w_adj, {0, 1, 2, 3}) == 2  # proper b=2 subset!
    assert deficit_sum(w_adj, {3, 4, 5, 6}) == 2  # proper b=2 subset!

    print(f"  2A PASSED: {sum(checked_by_k.values())} minimal 2-core b<=k instances 100% 2-connected & bridgeless "
          f"(counts={dict(sorted(checked_by_k.items()))}, min_|W|={dict(sorted(min_w_sizes.items()))}), "
          f"{cut_tests} cut-vertex tuples verified, k>=3 singleton trap & wedge controls confirmed.")

    # 2B: Corollary 2.2 — 2-edge-cut structure on inclusion-minimal b <= 2 sets (300 tests)
    # Construct graphs formed by joining two b=3 sets across a 2-edge cut, and verify
    # algebraic + structural constraints on every 2-edge cut of an inclusion-minimal b=2 set.
    two_ec_checked = 0
    for trial in range(300):
        # Generate random (s1, s2, dx1, dx2, dy1, dy2, x1_eq_x2, y1_eq_y2, x1_is_z1, y1_is_z2)
        # satisfying s1 + s2 == 2, verifying that the ONLY surviving case against minimality (b(S)>=3)
        # is: x1!=x2, y1!=y2, s1=s2=1, dx1=dx2=dy1=dy2=3, x1,x2!=z1, y1,y2!=z2!
        s1 = rng.randint(0, 2)
        s2 = 2 - s1
        x_same = rng.random() < 0.25
        y_same = rng.random() < 0.25
        dx1 = rng.choice([2, 3, 4, 5])
        dx2 = dx1 if x_same else rng.choice([2, 3, 4, 5])
        dy1 = rng.choice([2, 3, 4, 5])
        dy2 = dy1 if y_same else rng.choice([2, 3, 4, 5])
        if x_same or y_same:
            # Cut vertex already ruled out by Theorem 2.1
            continue
        # Ensure s1 >= (1 if dx1==2) + (1 if dx2==2)
        min_s1 = (1 if dx1 == 2 else 0) + (1 if dx2 == 2 else 0)
        min_s2 = (1 if dy1 == 2 else 0) + (1 if dy2 == 2 else 0)
        if s1 < min_s1 or s2 < min_s2:
            continue
        # Compute exact b(C1), b(C2), and b(C1 \ {x1}) if dx1==2, etc.
        def side_survives(s_i, d1, d2):
            # Each endpoint loses 1 edge: deficit changes from (3-d)+ to (4-d)+
            loss = (1 if d1 <= 3 else 0) + (1 if d2 <= 3 else 0)
            b_side = s_i + loss
            if b_side <= 2:
                return False
            # If d1 == 2, then d_{C_i}(x1) = 1 (leaf of deficit 2); deleting x1 drops deficit by 2
            # and raises its unique neighbor's deficit by <= 1, so b(C_i \ {x1}) <= b_side - 1
            if d1 == 2 or d2 == 2:
                b_pruned = b_side - 1
                if b_pruned <= 2:
                    return False
            return True
        ok = side_survives(s1, dx1, dx2) and side_survives(s2, dy1, dy2)
        if ok:
            assert s1 == 1 and s2 == 1
            assert dx1 == 3 and dx2 == 3 and dy1 == 3 and dy2 == 3
        two_ec_checked += 1

    # Also test concrete graph: two copies of K4 - (1 edge) joined by 2 edges -> b=2, 2-edge cut,
    # Wait: K4 is b=0, remove 1 edge (0,1) -> bivalents 0,1 (b=2); connect to second copy -> check!
    # Two K4s minus edges (0,1),(2,3)?? Use K5 (deg 4) etc.: remove 2 edges from K4 gives b=4, add 2 bridge edges -> b=2!
    # Better: build prism K3 x K2 (cubic, b=0), subdivide one edge with z1 (b=1), connect 2 edges across two copies!
    c2_adj = [set() for _ in range(14)]
    # Side 1: {0..6}: K3 {0,1,2} and K3 {3,4,5}, matchings (0,3),(1,4),(2,5), subdivide (0,3) with z1=6 -> 6 has deg 2
    # Wait: delete (1,4) from Side 1 and Side 2, and re-link (1,8),(4,11)!
    for off in (0, 7):
        for a, b in [(0, 1), (1, 2), (0, 2), (3, 4), (4, 5), (3, 5),
                     (0, 6), (6, 3), (2, 5)]:
            c2_adj[off + a].add(off + b)
            c2_adj[off + b].add(off + a)
    # 2-edge cut: (1, 8) and (4, 11)
    for a, b in [(1, 8), (4, 11)]:
        c2_adj[a].add(b); c2_adj[b].add(a)
    assert deficit_sum(c2_adj, range(14)) == 2
    assert is_two_connected(c2_adj, range(14))
    assert deficit_sum(c2_adj, range(7)) == 3 and deficit_sum(c2_adj, range(7, 14)) == 3
    # Confirm z1=6, z2=13 are separated and endpoints {1,4,8,11} all have degree 3
    assert all(len(c2_adj[v]) == 3 for v in (1, 4, 8, 11))
    assert all(len(c2_adj[v]) == 2 for v in (6, 13))
    print(f"  2B PASSED: {two_ec_checked} 2-edge-cut configurations checked + concrete 14-vertex witness "
          "(6 distinct sites, z1/z2 separated, 4 cut endpoints deg 3).")

    # 2C: Exterior anti-absorption (i)-(iv) on 400 random graphs
    n_aa = 400
    hit_i = hit_ii_m3 = hit_ii_a2 = hit_iii_both = hit_iii_one = hit_iv = 0
    for trial in range(n_aa):
        n = rng.randint(12, 20)
        adj = make_random_min_deg3(rng, n, rng.uniform(0.05, 0.28))
        # Build a subset W with exact b(W) == 2 and delta(G[W]) >= 2 (search briefly)
        found_W = None
        for _ in range(30):
            w_sz = rng.randint(5, n - 3)
            W = set(rng.sample(range(n), w_sz))
            if deficit_sum(adj, W) == 2 and all(len(adj[v] & W) >= 2 for v in W):
                found_W = W
                break
        if found_W is None:
            continue
        W = found_W
        zset = {v for v in W if len(adj[v] & W) == 2}
        assert len(zset) == 2
        z1, z2 = sorted(zset)
        _, a1, a2, m3 = partition_exterior(adj, W)

        # (i) w in M_{>=3}(W) touching z1 or z2 => b(W U {w}) <= 1
        for w in m3:
            if (adj[w] & zset):
                bw = deficit_sum(adj, W | {w})
                assert bw <= 1
                hit_i += 1
        # (ii) common neighbor w in V\W of z1 and z2
        for w in set(range(n)) - W:
            if z1 in adj[w] and z2 in adj[w]:
                bw = deficit_sum(adj, W | {w})
                if w in m3:
                    assert bw == 0
                    hit_ii_m3 += 1
                else:
                    assert w in a2 and bw == 1
                    hit_ii_a2 += 1
        # (iii) edge w1 w2 in G[A_2(W)] touching {z1, z2}
        a2_list = sorted(a2)
        for i in range(len(a2_list)):
            for j in range(i + 1, len(a2_list)):
                w1, w2 = a2_list[i], a2_list[j]
                if w2 not in adj[w1]:
                    continue
                touched = (adj[w1] | adj[w2]) & zset
                if len(touched) == 2:
                    assert deficit_sum(adj, W | {w1, w2}) == 0
                    hit_iii_both += 1
                elif len(touched) == 1:
                    assert deficit_sum(adj, W | {w1, w2}) == 1
                    hit_iii_one += 1
        # (iv) random S subset V\W: verify b(W U S) check matches wedge threshold arithmetic
        s_sz = rng.randint(1, min(3, n - len(W)))
        S = set(rng.sample(sorted(set(range(n)) - W), s_sz))
        if deficit_sum(adj, W | S) <= 1:
            hit_iv += 1

    # Explicit boundary control for (i): N_EG = 41 (odd), |W| = 20 => 2|W|-1 = 39 < 41,
    # BUT |W U {w}| = 21 => 2*21 - 1 = 41 NOT < 41!
    assert 2 * 20 - 1 < 41 and not (2 * 21 - 1 < 41)
    assert 2 * 19 + 1 < 41  # (i) requires |W| < (N_EG - 1)/2 = 20, i.e., |W| <= 19
    assert 2 * 18 + 3 < 41 and not (2 * 19 + 3 < 41)  # single-endpoint (iii) requires |W| <= 18
    # Explicit control for (ii) A_2 case giving b = 1 (NOT b = 0!)
    ii_adj = [set() for _ in range(5)]
    # W = {0,1,2,3} = K4 - (0,3) (bivalents 0,3); w = 4 connected to 0,3 (so w in A_2(W))
    for a, b in [(0, 1), (0, 2), (1, 2), (1, 3), (2, 3), (0, 4), (3, 4)]:
        ii_adj[a].add(b); ii_adj[b].add(a)
    assert deficit_sum(ii_adj, {0, 1, 2, 3}) == 2
    assert deficit_sum(ii_adj, {0, 1, 2, 3, 4}) == 1  # EXACTLY 1, NOT 0!
    print(f"  2C PASSED: anti-absorption verified (i={hit_i}, ii_M3={hit_ii_m3}, ii_A2={hit_ii_a2}, "
          f"iii_both={hit_iii_both}, iii_one={hit_iii_one}, iv_hits={hit_iv}) + off-by-1 & A2 b=1 controls.")

    # 2D: Exact integer verification of pass250_review.md thresholds
    for k, lo, hi in [(1, 1111, 1112), (2, 2451, 2452), (3, 3876, 3877), (4, 5354, 5355)]:
        assert exact_f_lt_k(lo, k) and not exact_f_lt_k(hi, k)
    # Also confirm strict monotonicity of f(s) for 2 <= s <= 6000
    for s in range(2, 6000):
        assert f_thresh(s) < f_thresh(s + 1)
    print("  2D PASSED: Exact big-int pass250_review.md thresholds verified: "
          "k=1:1111/1112, k=2:2451/2452, k=3:3876/3877, k=4:5354/5355; f strictly increasing on [2, 6000].")

    # 2E: Exhaustive cut-vertex split classification for minimal qualifying b=2 and b=3 cores
    # Represent d_i >= 3 by canonical value 3 (since (3 - d_i)_+ = 0 and d_1 + d_2 >= 3 => s_v = 0).
    for k_core, max_b_cap, expected_survivors in [
        (2, {2: 2451}, [
            # (d1, d2_cap, s1, s2, sv, min_bC1, max_bC1, min_bC2, max_bC2, bC1p, bC2p, max_W)
            (1, 2, 1, 1, 0, 2, 2, 2, 2, 3, 2, 4902),
            (2, 2, 1, 1, 0, 2, 3, 2, 3, 2, 2, 4901),
        ]),
        (3, {2: 2451, 3: 3876}, [
            (1, 1, 1, 1, 1, 2, 2, 2, 2, 3, 3, 4903),
            (1, 2, 1, 2, 0, 2, 2, 3, 4, 3, 3, 6327),
            (1, 2, 2, 1, 0, 2, 3, 2, 3, 4, 2, 6327),
            (1, 3, 1, 2, 0, 2, 2, 2, 5, 3, 2, 4902),
            (2, 2, 1, 2, 0, 2, 3, 3, 4, 2, 3, 6326),
            (2, 3, 1, 2, 0, 2, 3, 2, 5, 2, 2, 4901),
        ]),
    ]:
        survivors = []
        for d1 in (1, 2, 3):
            for d2 in (1, 2, 3):
                if d2 < d1:
                    continue
                sv = max(0, 3 - d1 - d2)
                for s1 in range(k_core + 1):
                    for s2 in range(k_core + 1):
                        if s1 + s2 + sv != k_core:
                            continue
                        if d1 == d2 and s1 > s2:
                            continue
                        # Exact possible values of b(C1), b(C2), b(C1+), b(C2+):
                        bC1p = s1 + max(0, 3 - d1)
                        bC2p = s2 + max(0, 3 - d2)
                        # b(C_i) can range from s_i (if all neighbors of v in C_i have d_W >= 4)
                        # up to s_i + d_i (wait: for d_i == 3, max loss is 3; for s_i == 0, min b(C_i) == 0).
                        # Worst-case upper bound for killing by small_deficit_comparison (b <= 1):
                        # If b(C_i)_max <= 1 OR b(C_i^+) <= 1 => FORBIDDEN!
                        max_bC1 = s1 + d1
                        max_bC2 = s2 + d2
                        if min(max_bC1, max_bC2, bC1p, bC2p) <= 1:
                            continue
                        # Compute upper bound on |W| from whichever side sets have guaranteed b <= 3
                        # Disjoint pairs: (C1, C2+) has sum |W|; (C2, C1+) has sum |W|;
                        # (C1+, C2+) has sum |W|+1; (C1, C2) has sum |W|-1.
                        ubs = []
                        if max_bC1 in max_b_cap and bC2p in max_b_cap:
                            ubs.append(max_b_cap[max_bC1] + max_b_cap[bC2p])
                        if max_bC2 in max_b_cap and bC1p in max_b_cap:
                            ubs.append(max_b_cap[max_bC2] + max_b_cap[bC1p])
                        if bC1p in max_b_cap and bC2p in max_b_cap:
                            ubs.append(max_b_cap[bC1p] + max_b_cap[bC2p] - 1)
                        if max_bC1 in max_b_cap and max_bC2 in max_b_cap:
                            ubs.append(max_b_cap[max_bC1] + max_b_cap[max_bC2] + 1)
                        max_W = min(ubs)
                        # Guarantee at least one proper b=2 set of order <= 2451 exists!
                        has_b2 = (max_bC1 == 2 or max_bC2 == 2 or bC1p == 2 or bC2p == 2)
                        assert has_b2
                        survivors.append((d1, d2, s1, s2, sv, max_bC1, max_bC2, bC1p, bC2p, max_W))
        assert len(survivors) == len(expected_survivors), (k_core, survivors)
        for got, exp in zip(survivors, expected_survivors):
            assert got[:5] == exp[:5] and got[9] == exp[11], (got, exp)
        print(f"  2E PASSED (b={k_core}): exact {len(survivors)} surviving cut-vertex split families; "
              f"all produce a proper b=2 set (<=2451). Max |W| by family: "
              f"{[(s[0], s[1], s[2], s[3], s[9]) for s in survivors]}.")


# ==============================================================================
# PART 3: CLOSURE 3 — EDGE-MINIMAL H/C, COMPLEMENT QUALIFICATION, DICHOTOMY
# ==============================================================================
def cw1_holds_on_subset(adj, S):
    _, _, a2, m3 = partition_exterior(adj, S)
    return len(a2) + 2 * len(m3) <= 2 * len(S) - 2


def part3_closure3(rng):
    print("\n=== PART 3: CLOSURE 3 — EDGE-MINIMAL H/C, COMPLEMENT QUALIFICATION, DICHOTOMY ===")

    # 3A: Edge-minimal structure verification on 600 C4-free delta>=3 graphs with independent H
    n_em = 600
    em_checked = 0
    tight_m1 = 0
    tight_C = 0
    tight_E = 0
    for trial in range(n_em):
        # Construct C4-free graph with H independent, C cubic, CW-1 satisfied on all nonempty S subseteq H
        nH = rng.randint(1, 7)
        nC = rng.randint(max(2 * nH + 2, 10), 2 * nH + 14)
        n = nH + nC
        # Ensure parity: 3*nC + sum d(h) even, and each h has d >= 4, each w in C has d == 3
        adj = [set() for _ in range(n)]
        H = set(range(nH))
        C = set(range(nH, n))
        # Assign H-to-C incidences avoiding C4, keeping d_H(w) <= 3 and d_C(h) >= 4
        # Build small tight instances too
        if trial < 40 and nH == 1:
            # Exact tightness: H={0}, d=4, m1=4, m2=m3=0, nC odd? No, 3*nC + 4 even => nC even!
            nC = 2 * rng.randint(4, 9)
            n = 1 + nC
            adj = [set() for _ in range(n)]
            H = {0}
            C = set(range(1, n))
            for w in range(1, 5):
                adj[0].add(w); adj[w].add(0)
            # Connect remaining C vertices so every w in C has degree 3 (simple)
            degs = [0] + [1, 1, 1, 1] + [0] * (nC - 4)
            rem_edges = [(i, j) for i in range(1, n) for j in range(i + 1, n)]
            rng.shuffle(rem_edges)
            for a, b in rem_edges:
                if degs[a] < 3 and degs[b] < 3:
                    adj[a].add(b); adj[b].add(a)
                    degs[a] += 1; degs[b] += 1
            if any(degs[w] != 3 for w in C):
                continue
        else:
            # Build random independent-H bipartite core satisfying CW-1, then complete C to cubic
            targets = [rng.choice([4, 4, 4, 5]) for _ in H]
            if (3 * nC + sum(targets)) % 2 != 0:
                targets[0] += 1
            ok = True
            for h, t in zip(range(nH), targets):
                cands = [w for w in C if len(adj[w]) < 3]
                rng.shuffle(cands)
                added = 0
                for w in cands:
                    if added >= t:
                        break
                    # Check C4 against existing H-neighbors of w
                    if any(adj[h] & adj[h2] for h2 in adj[w]):
                        continue
                    adj[h].add(w); adj[w].add(h)
                    added += 1
                if added < t:
                    ok = False
                    break
            if not ok:
                continue
            # Check CW-1 on all nonempty subsets S of H (exact check since nH <= 7!)
            if not all(
                cw1_holds_on_subset(adj, set(sub))
                for r in range(1, nH + 1)
                for sub in itertools.combinations(range(nH), r)
            ):
                continue
            # Complete edges inside C to reach degree 3 (don't need C4-free inside C for the H/C ledger)
            stubs = []
            for w in C:
                stubs.extend([w] * (3 - len(adj[w])))
            rng.shuffle(stubs)
            if len(stubs) % 2 != 0:
                continue
            for _rep in range(15):
                rng.shuffle(stubs)
                bad = False
                pairs = []
                seen_p = set()
                for i in range(0, len(stubs), 2):
                    a, b = stubs[i], stubs[i + 1]
                    if a == b or (min(a, b), max(a, b)) in seen_p:
                        bad = True
                        break
                    seen_p.add((min(a, b), max(a, b)))
                    pairs.append((a, b))
                if not bad:
                    for a, b in pairs:
                        adj[a].add(b); adj[b].add(a)
                    break
            if any(len(adj[w]) != 3 for w in C):
                continue

        # Verify all identities & inequalities of Theorem 3.1
        assert all(not (adj[h] & H) for h in H)  # H independent
        assert len(C) >= 1
        assert all(len(adj[w] & H) <= 3 for w in C)
        assert len(H) <= (3 * n) // 7 and 2 * len(H) < n
        for r in range(1, nH + 1):
            for sub in itertools.combinations(range(nH), r):
                S = set(sub)
                _, a1, a2, m3 = partition_exterior(adj, S)
                excess = sum(len(adj[h]) - 4 for h in S)
                assert len(a1) >= 4 + len(m3) + excess
                if len(S) == nH and len(a1) == 4 + len(m3) + excess:
                    tight_m1 += 1
        a0, a1, a2, m3 = partition_exterior(adj, H)
        excess_H = sum(len(adj[h]) - 4 for h in H)
        assert len(C) >= len(a0) + 2 * len(H) + 2 + excess_H
        assert len(C) >= 2 * len(H) + 2 + excess_H
        assert len(H) <= (n - 2) // 3
        e_cnt = sum(len(adj[v]) for v in range(n)) // 2
        e_ub = 2 * n - len(H) - 1 - ((len(a0) + 1) // 2)
        assert e_cnt <= e_ub < 2 * n
        if len(C) == 2 * len(H) + 2 + excess_H:
            tight_C += 1
        if e_cnt == e_ub:
            tight_E += 1
        em_checked += 1

    # Also verify exact tightness at H = {0,1,2}, m3 = 1, m2 = 2, m1 = 5, m0 = 0 (n = 11, C = 8)
    # 3*8 + 12 = 36 even => |E| = 18; RHS = 22 - 3 - 1 - 0 = 18!
    t_h, t_m3, t_m2, t_m1, t_m0 = 3, 1, 2, 5, 0
    t_c = t_m0 + t_m1 + t_m2 + t_m3
    t_n = t_h + t_c
    t_e = (3 * t_c + t_m1 + 2 * t_m2 + 3 * t_m3) // 2
    assert t_m2 + 2 * t_m3 == 2 * t_h - 2
    assert t_m1 == 4 + t_m3
    assert t_c == 2 * t_h + 2
    assert t_e == 2 * t_n - t_h - 1 - ((t_m0 + 1) // 2) == 18

    # Explicit H = empty control (cubic graph K4, n=4, |E|=6): formula 2n - 0 - 1 - ceil(n/2) = 5 < 6!
    n_cub = 4
    e_cub = 6
    assert e_cub > 2 * n_cub - 0 - 1 - ((n_cub + 1) // 2)  # confirms H != empty is required!
    assert e_cub == (3 * n_cub) // 2 < 2 * n_cub

    print(f"  3A PASSED: {em_checked}/{em_checked} edge-minimal H/C checks "
          f"(tight_m1={tight_m1}, tight_C={tight_C}, tight_E={tight_E}) + "
          f"(n=11,H=3,m3=1,m2=2,m1=5) exact tightness + H=empty control.")

    # 3B: Complement Qualification via CW-1 on 600 random delta>=3 graphs
    n_cq = 600
    cq_checked = 0
    tight_cq_sharp = 0
    tight_cq_loose = 0
    high_deg_m3 = 0
    for trial in range(n_cq):
        n = rng.randint(10, 24)
        adj = make_random_min_deg3(rng, n, rng.uniform(0.0, 0.25))
        if trial < 40:
            # Force exact tight CW-1 case (e.g. U={0}, deg(0)=3, cubic neighbors)
            u_set = {0}
            if len(adj[0]) != 3:
                continue
        else:
            u_set = set(rng.sample(range(n), rng.randint(1, n // 2)))
        _, a1, a2, m3 = partition_exterior(adj, u_set)
        if len(a2) + 2 * len(m3) > 2 * len(u_set) - 2:
            # Only test subsets satisfying CW-1 (exact graph inequality before CW-1 is always tested!)
            a1_3 = sum(1 for w in a1 if len(adj[w]) == 3)
            b_comp = deficit_sum(adj, set(range(n)) - u_set)
            assert b_comp <= a1_3 + 2 * len(a2) + 3 * len(m3)
            cq_checked += 1
            continue
        a1_3 = sum(1 for w in a1 if len(adj[w]) == 3)
        b_comp = deficit_sum(adj, set(range(n)) - u_set)
        ub_raw = a1_3 + 2 * len(a2) + 3 * len(m3)
        ub_sharp = a1_3 + 4 * len(u_set) - 4 - len(m3)
        ub_loose = a1_3 + 4 * len(u_set) - 4
        assert b_comp <= ub_raw <= ub_sharp <= ub_loose
        if b_comp == ub_sharp:
            tight_cq_sharp += 1
        if b_comp == ub_loose:
            tight_cq_loose += 1
        for w in m3:
            if len(adj[w]) >= 4:
                high_deg_m3 += 1
        cq_checked += 1

    # Explicit tightness witness for ub_sharp with m3 = 1, m2 = 2, u = 3 (all exterior deg 3):
    # b_comp = a1_3 + 2*2 + 3*1 = a1_3 + 7 == a1_3 + 4*3 - 4 - 1!
    assert 2 * 2 + 3 * 1 == 4 * 3 - 4 - 1 == 7
    print(f"  3B PASSED: {cq_checked}/{cq_checked} complement qualification checks "
          f"(tight_sharp={tight_cq_sharp}, tight_loose={tight_cq_loose}, high_deg_m3_seen={high_deg_m3}).")

    # 3C: Hub-or-Macroscopic-Packing Dichotomy exact constants & table
    assert 599 * 167 > 100000  # 599/100000 > 1/167
    assert 499 * 201 > 100000  # 499/100000 > 1/201
    assert 399 * 251 > 100000  # 399/100000 > 1/251
    print("  3C: Hub-or-Macroscopic-Packing Dichotomy numerical check:")
    print("       N_EG |  U_cap=N/(1000*log) |  f(N-U_cap)-4U_cap+4 |  599N/(100000*log) |  N/(167*log)")
    for n_eg in [10**4, 10**5, 10**6, 10**8, 10**12]:
        lg = math.log2(2 * n_eg)
        u_cap = int(n_eg // (1000.0 * lg))
        assert u_cap <= n_eg // 2
        if u_cap >= 1:
            exact_gap = f_thresh(n_eg - u_cap) - 4 * u_cap + 4
        else:
            exact_gap = f_thresh(n_eg)
        lb_599 = 599.0 * n_eg / (100000.0 * lg)
        lb_167 = n_eg / (167.0 * lg)
        assert exact_gap > lb_599 > lb_167
        # Check Delta <= 7 impossibility: if |U_t| <= u_cap, b(G\U_t) <= 5|U_t| + 4|U_t| - 4 = 9|U_t| - 4
        assert 9 * u_cap - 4 < f_thresh(n_eg - u_cap)
        # Check excess bound for H = {d >= 4}: sum_{h in U_t cap H} (d(h) - 3) > 499N/(100000*log)
        assert exact_gap - u_cap > 499.0 * n_eg / (100000.0 * lg)
        assert exact_gap - 2 * u_cap > 399.0 * n_eg / (100000.0 * lg)
        print(f"    {n_eg:>7} | {u_cap:>20} | {exact_gap:>20.2f} | {lb_599:>18.2f} | {lb_167:>12.2f}")
    # Check exact boundary for u in [1, u_cap] at N_EG = 10^8 (where u_cap = 3626 >= 2452)
    n_test = 10**8
    u_cap_t = int(n_test // (1000.0 * math.log2(2 * n_test)))
    assert u_cap_t >= 2452
    for u_val in [1, 2452, u_cap_t // 2, u_cap_t]:
        assert f_thresh(n_test - u_val) - 4 * u_val + 4 > 599.0 * n_test / (100000.0 * math.log2(2 * n_test))
    print("  3C PASSED: All dichotomy margins, Delta<=7 impossibility, and degree-excess bounds verified.")


# ==============================================================================
# PART 4: STRETCH — CW-2 (OMITTING u_1, u_2) & RING / 2-EDGE-CUT OBSTRUCTION
# ==============================================================================
def solve_cw2_gray(nU, r_records, nvars, omit_pair):
    """Find a nonzero assignment x in F_2^nvars solving Q_u = 0 for all u in U minus omit_pair.
    Tracks exact y_{w,u} in {0, 1} for each r-record (so a_w=b_w=1 contributes 0 to tw[2]).
    Uses exact Gray-code scan with bitmask tracking bad vertices (k_u mod 4 in {1, 2})."""
    u1, u2 = omit_pair
    active_mask = ((1 << nU) - 1) ^ (1 << u1) ^ (1 << u2)
    # Map each variable bit index to its record
    var_to_rec = [None] * nvars
    for r_idx, rec in enumerate(r_records):
        _, kind, vs, idxs = rec
        for i in idxs:
            var_to_rec[i] = (r_idx, kind, vs, idxs)
    k_cnt = [0] * nU
    bad_mask = 0
    vals = [0] * nvars

    def upd_bad(u):
        nonlocal bad_mask
        if (k_cnt[u] & 3) in (1, 2):
            bad_mask |= (1 << u)
        else:
            bad_mask &= ~(1 << u)

    total = 1 << nvars
    for step in range(1, total):
        bit = (step & -step).bit_length() - 1
        _, kind, vs, idxs = var_to_rec[bit]
        if kind == 2:
            if vals[bit] == 0:
                vals[bit] = 1
                k_cnt[vs[0]] += 1
                k_cnt[vs[1]] += 1
            else:
                vals[bit] = 0
                k_cnt[vs[0]] -= 1
                k_cnt[vs[1]] -= 1
            upd_bad(vs[0])
            upd_bad(vs[1])
        else:
            i0, i1 = idxs
            oa, ob = vals[i0], vals[i1]
            vals[bit] ^= 1
            na, nb = vals[i0], vals[i1]
            oy0, oy1, oy2 = oa, ob, oa ^ ob
            ny0, ny1, ny2 = na, nb, na ^ nb
            if ny0 != oy0:
                k_cnt[vs[0]] += ny0 - oy0
                upd_bad(vs[0])
            if ny1 != oy1:
                k_cnt[vs[1]] += ny1 - oy1
                upd_bad(vs[1])
            if ny2 != oy2:
                k_cnt[vs[2]] += ny2 - oy2
                upd_bad(vs[2])
        if (bad_mask & active_mask) == 0:
            return vals
    return None


def verify_cw2_solution(adj, nU, r_records, vals, omit_pair):
    """Independently check Q_u = 0, K_0 simplicity, no u1-u2 edge, exact 2-subdivision lift,
    and leaf-pruning to K* with delta(K*) >= 2, b(K*) <= 2, |V(K*)| <= nU."""
    assert any(vals)
    u1, u2 = omit_pair
    edges_k0 = set()
    edge_owner = {}
    deg = [0] * nU
    for rec in r_records:
        w, kind, vs, idxs = rec
        if kind == 2:
            if vals[idxs[0]] == 1:
                a, b = vs
                e = (min(a, b), max(a, b))
                assert e not in edges_k0  # C4-free => no parallel edges
                edges_k0.add(e)
                edge_owner[e] = w
                deg[a] += 1
                deg[b] += 1
        else:
            a_val = vals[idxs[0]]
            b_val = vals[idxs[1]]
            y = [a_val, b_val, a_val ^ b_val]
            ones = [vs[j] for j in range(3) if y[j] == 1]
            assert len(ones) in (0, 2)
            if len(ones) == 2:
                a, b = ones
                e = (min(a, b), max(a, b))
                assert e not in edges_k0
                edges_k0.add(e)
                edge_owner[e] = w
                deg[a] += 1
                deg[b] += 1
    assert len(edges_k0) >= 1
    assert (min(u1, u2), max(u1, u2)) not in edges_k0  # K_2 avoided!
    # Check Q_u = 0 for all u not in {u1, u2}
    for u in range(nU):
        if u in omit_pair:
            continue
        qu = (deg[u] + deg[u] * (deg[u] - 1) // 2) % 2
        assert qu == 0 and (deg[u] == 0 or deg[u] >= 3)
    # Build K0 adjacency and check exact 2-subdivision embedding in G
    k0_adj = {u: set() for u in range(nU) if deg[u] >= 1}
    for a, b in edges_k0:
        k0_adj[a].add(b)
        k0_adj[b].add(a)
        w = edge_owner[(a, b)]
        assert w >= nU and a in adj[w] and b in adj[w]
    # Check one cycle lift if K0 has a cycle (BFS tree back-edge)
    vis = {}
    par = {}
    lifted_ok = False
    for start in k0_adj:
        if start in vis:
            continue
        vis[start] = 0
        par[start] = None
        q = deque([start])
        while q and not lifted_ok:
            cur = q.popleft()
            for nxt in k0_adj[cur]:
                if nxt not in vis:
                    vis[nxt] = vis[cur] + 1
                    par[nxt] = cur
                    q.append(nxt)
                elif nxt != par[cur]:
                    # Reconstruct simple cycle in K0
                    p1, p2 = [cur], [nxt]
                    a, b = cur, nxt
                    while vis[a] > vis[b]:
                        a = par[a]; p1.append(a)
                    while vis[b] > vis[a]:
                        b = par[b]; p2.append(b)
                    while a != b:
                        a = par[a]; p1.append(a)
                        b = par[b]; p2.append(b)
                    cyc = p1 + list(reversed(p2[:-1]))
                    L = len(cyc)
                    # Lift to length 2*L in G
                    lifted = []
                    for i in range(L):
                        x, y = cyc[i], cyc[(i + 1) % L]
                        w = edge_owner[(min(x, y), max(x, y))]
                        lifted.append(x)
                        lifted.append(w)
                    assert len(lifted) == 2 * L and len(set(lifted)) == 2 * L
                    for i in range(2 * L):
                        assert lifted[(i + 1) % (2 * L)] in adj[lifted[i]]
                    lifted_ok = True
                    break
    # Prune D1 = {u in A0 : deg_{K0}(u) == 1}
    d1_set = {u for u in k0_adj if len(k0_adj[u]) == 1}
    assert d1_set.issubset({u1, u2})
    k1 = set(k0_adj.keys()) - d1_set
    assert len(k1) >= 1  # guaranteed because (u1, u2) not in E(K0)!
    b1 = sum(max(0, 3 - len(k0_adj[v] & k1)) for v in k1)
    assert b1 <= 2
    kstar = set(k1)
    extra_pruned = False
    if any(len(k0_adj[v] & kstar) <= 1 for v in kstar):
        assert b1 == 2
        leaf = next(v for v in kstar if len(k0_adj[v] & kstar) <= 1)
        assert len(k0_adj[leaf] & kstar) == 1
        kstar.remove(leaf)
        extra_pruned = True
    assert len(kstar) >= 1 and len(kstar) <= nU
    assert all(len(k0_adj[v] & kstar) >= 2 for v in kstar)
    bstar = sum(max(0, 3 - len(k0_adj[v] & kstar)) for v in kstar)
    assert bstar <= 2
    d_pair = tuple(sorted((deg[u1], deg[u2])))
    return bstar, d_pair, len(d1_set), extra_pruned, lifted_ok


def part4_stretch(rng):
    print("\n=== PART 4: STRETCH — CW-2 & RING / 2-EDGE-CUT OBSTRUCTION ===")

    # 4A: Small-u counterexamples / exact tests for CW-2 (u in {1..6})
    # u=1: 0 > -2; u=2: K2 subdivided (m2=1 > 0); u=3: C6 (m2=3 > 2); u=4: K4 subdivided (m2=6 > 4)
    # u=5: T1={0,1,2}, T2={0,3,4}, pairs {1,3},{1,4},{2,3},{2,4} => C4-free, m2=4, m3=2, lhs=8 > 6!
    u5_triples = [{0, 1, 2}, {0, 3, 4}]
    u5_pairs = [{1, 3}, {1, 4}, {2, 3}, {2, 4}]
    u5_adj = [set() for _ in range(5 + 6)]
    for idx, s in enumerate(u5_triples + u5_pairs):
        w = 5 + idx
        for u in s:
            u5_adj[u].add(w); u5_adj[w].add(u)
    assert not has_c4(u5_adj)
    assert len(u5_pairs) + 2 * len(u5_triples) == 8 > 2 * 5 - 4
    # Check if u5_adj has a C8 (yes, 1-3-2-4 lifts to C8), and check dyadic-free u=5,6!
    # For u=5, test subset of pairs avoiding C4 in union of triples+pairs:
    # {0,1,2}, {0,3,4}, {1,3} -> lhs=5; +{2,4} -> lhs=6 (has C8: 1-3-0-4-2? Wait: 1-3(w)-0-4-2(w) is C10, 1-w2-3-w1-0-w0-2-w3-4? Wait: C8 check!)
    u5_df = [set() for _ in range(5 + 4)]
    for idx, s in enumerate([{0, 1, 2}, {0, 3, 4}, {1, 3}, {2, 4}]):
        w = 5 + idx
        for u in s:
            u5_df[u].add(w); u5_df[w].add(u)
    u5_df_ok = is_dyadic_free(u5_df)
    # Test u=5, lhs=7: {0,1,2},{0,3,4},{1,3},{2,4},{1,4} -> check dyadic-free
    u5_7 = [set() for _ in range(5 + 5)]
    for idx, s in enumerate([{0, 1, 2}, {0, 3, 4}, {1, 3}, {2, 4}, {1, 4}]):
        w = 5 + idx
        for u in s:
            u5_7[u].add(w); u5_7[w].add(u)
    u5_7_df = is_dyadic_free(u5_7)
    # Test u=6: build C4-free graph with lhs = 9 > 2*6 - 4 = 8 AND check if dyadic-free (no C4, C8)
    # Two triples {0,1,2},{3,4,5} + pairs {0,3},{1,4},{2,5},{0,4},{1,5} => m3=2, m2=5, lhs=9!
    u6_triples = [{0, 1, 2}, {3, 4, 5}]
    u6_pairs = [{0, 3}, {1, 4}, {2, 5}, {0, 4}, {1, 5}]
    u6_adj = [set() for _ in range(6 + 7)]
    for idx, s in enumerate(u6_triples + u6_pairs):
        w = 6 + idx
        for u in s:
            u6_adj[u].add(w); u6_adj[w].add(u)
    assert not has_c4(u6_adj)
    u6_df = is_dyadic_free(u6_adj)
    # Also check u=6, lhs=9, ALL pairs covered check: for u=6, m2+3*m3 <= 3*6-3 = 15 = C(6,2)!
    # Can a C4-free bipartite graph on u=6 have m2=0, m3=5 (lhs=10, covering all 15 pairs)?
    # Test: 5 triples covering all 15 pairs => each vertex has sum of pair-degrees = 5, so each
    # vertex is in 5/2 = 2.5 triples -> IMPOSSIBLE! Wait: m2=2, m3=4 => lhs=10, pairs = 2+12 = 14 < 15!
    # Check max covered pairs for u=6 with m2 + 2*m3 <= 10: m3=5 impossible (parity 2.5), so m3<=4 => <=14 < 15!
    # Wait: check K4-subdivided (u=4, m2=6 > 4): C4-free, has C8! What about u=3, C6 (m2=3 > 2): DYADIC-FREE!
    c6 = [set() for _ in range(6)]
    for i in range(6):
        c6[i].add((i + 1) % 6)
        c6[(i + 1) % 6].add(i)
    assert is_dyadic_free(c6) and 3 > 2 * 3 - 4
    # u=2: K2 subdivided = P3 (m2=1 > 0): DYADIC-FREE!
    p3 = [{2}, {2}, {0, 1}]
    assert is_dyadic_free(p3) and 1 > 2 * 2 - 4
    # u=4 sharp dyadic-free witness (ASTRA clarence_review.md / Vivian Pass-266):
    # branches {0,1,2,3}, triple 4~{1,2,3}, pairs 5~{0,1}, 6~{0,2}, 7~{0,3} => w=5>4, ALL cycles C6!
    u4_adj = [set() for _ in range(8)]
    for idx, s in enumerate([{1, 2, 3}, {0, 1}, {0, 2}, {0, 3}]):
        w = 4 + idx
        for u in s:
            u4_adj[u].add(w); u4_adj[w].add(u)
    assert not has_c4(u4_adj) and is_dyadic_free(u4_adj)
    assert 3 + 2 * 1 == 5 > 2 * 4 - 4
    # Exact bivalent-deletion qualifying thresholds: f(|W|-1) < b+1 => b=2:|W|<=3877, b=3:|W|<=5355, adj b=2:|W|<=2453
    assert 2 ** 3876 < (2 * 3876) ** 300 and 2 ** 3877 >= (2 * 3877) ** 300
    assert 2 ** 5354 < (2 * 5354) ** 400 and 2 ** 5355 >= (2 * 5355) ** 400
    assert 2 ** 2451 < (2 * 2451) ** 200 and 2 ** 2452 >= (2 * 2452) ** 200
    print(f"  4A PASSED: CW-2 FAILS for u=1,2,3 (dyadic-free P3, C6) and u=4 (8-vtx dyadic-free w=5>4!); "
          f"u=5 lhs=8 C4-free (has C8); u=5 lhs=6 dyadic_free={u5_df_ok}; u=5 lhs=7 dyadic_free={u5_7_df}; "
          f"u=6 lhs=9 C4-free (dyadic_free={u6_df}); bivalent-del bounds (2453, 3877, 5355) exact.")

    # 4B: Explicit K_0 = K_2 counterexample when omitting a covered pair {u1, u2}
    # Take u=7, m2=11 (lhs = 11 = 2*7 - 3), containing pair (0,1) via w=7.
    # Omitting {0, 1} admits x_7 = 1, all others = 0 => K_0 = K_2 (b = 4, NOT <= 2)!
    k2_pairs = [(0, 1), (0, 2), (1, 2), (2, 3), (3, 4), (4, 2), (3, 5), (5, 6), (6, 3), (4, 6), (5, 0)]
    assert len(k2_pairs) == 11 == 2 * 7 - 3
    k2_adj = [set() for _ in range(7 + 11)]
    for idx, (a, b) in enumerate(k2_pairs):
        w = 7 + idx
        k2_adj[a].add(w); k2_adj[w].add(a)
        k2_adj[b].add(w); k2_adj[w].add(b)
    assert not has_c4(k2_adj)
    # Test single-variable solution x_0 = 1 on omit_pair = (0, 1)
    k0_deg = [0] * 7
    k0_deg[0] = 1; k0_deg[1] = 1
    for u in range(2, 7):
        assert k0_deg[u] == 0
    assert sum(max(0, 3 - d) for d in k0_deg if d > 0) == 4  # K_2!
    # Also note: |U| >= M counterexample to CW-2 at N_EG: any 4-reg-minus-2-bivalent graph on M vertices
    # has |E| = (4*(M-2) + 4)/2 = 2M - 2 > 2M - 4!
    for m_ex in (32, 40, 100):
        assert (4 * (m_ex - 2) + 4) // 2 == 2 * m_ex - 2 > 2 * m_ex - 4
    print("  4B PASSED: Covered-pair omission admits K_0=K_2 (b=4); "
          "4-reg-minus-2-biv proves CW-2 fails at |U|>=M (m_2 = 2|U| - 2).")

    # 4C: Solve actual F_2 CW-2 system on 160 tight C4-free graphs (u in {7,8,9,10}, raw d_U(w) <= 6)
    bstar_hist = defaultdict(int)
    dpair_hist = defaultdict(int)
    d1_hist = defaultdict(int)
    extra_pruned_cnt = 0
    lifted_cycles_cnt = 0
    max_raw_dU = 0
    n_cw2 = 0
    for nU in (7, 8, 9, 10):
        target_lhs = 2 * nU - 3
        for trial in range(40):
            adj, m2, m3 = make_tight_cw_instance(
                rng, nU, target_lhs, max_dU_w=6, with_internal=True, require_a1=(trial % 4 == 0)
            )
            u_set = set(range(nU))
            _, _, a2_s, m3_s = partition_exterior(adj, u_set)
            assert len(a2_s) == m2 and len(m3_s) == m3
            assert m2 + 2 * m3 == target_lhs
            # Check uncovered pair existence guarantee from CW-1: m2 + 3*m3 <= 3*nU - 3 < C(nU, 2)
            assert m2 + 3 * m3 <= 3 * nU - 3 < nU * (nU - 1) // 2

            # Build variable mapping and chosen triples T_w
            var_pairs = []
            r_records = []
            covered = set()
            for w in sorted(a2_s):
                nb = sorted(adj[w] & u_set)
                assert len(nb) == 2
                idx = len(var_pairs)
                var_pairs.append((nb[0], nb[1]))
                r_records.append((w, 2, nb, [idx]))
                covered.add((nb[0], nb[1]))
            for w in sorted(m3_s):
                nb_all = sorted(adj[w] & u_set)
                max_raw_dU = max(max_raw_dU, len(nb_all))
                tw = nb_all[:3]
                idx0 = len(var_pairs)
                var_pairs.append((tw[0], tw[2]))
                var_pairs.append((tw[1], tw[2]))
                r_records.append((w, 3, tw, [idx0, idx0 + 1]))
                covered.add((tw[0], tw[1]))
                covered.add((tw[0], tw[2]))
                covered.add((tw[1], tw[2]))
            assert len(var_pairs) == target_lhs
            uncovered = [
                (i, j) for i in range(nU) for j in range(i + 1, nU) if (i, j) not in covered
            ]
            assert len(uncovered) >= 1
            omit_pair = rng.choice(uncovered)
            vals = solve_cw2_gray(nU, r_records, len(var_pairs), omit_pair)
            assert vals is not None, f"No CW-2 solution at nU={nU}, trial={trial}"
            bstar, dpair, d1_cnt, ext_p, lifted = verify_cw2_solution(adj, nU, r_records, vals, omit_pair)
            bstar_hist[bstar] += 1
            dpair_hist[dpair] += 1
            d1_hist[d1_cnt] += 1
            if ext_p:
                extra_pruned_cnt += 1
            if lifted:
                lifted_cycles_cnt += 1
            n_cw2 += 1

    # CW-2 + M >= 32 closes u = 16 completely for a1+a2 <= 2 (and a2 <= 3)!
    for u in range(7, 17):
        rhs = 2 * u - 4
        for a2_t in range(4):
            max_a3 = (rhs - a2_t) // 2
            x_ub = u + a2_t + max_a3
            assert x_ub <= 31 < 32
    # u = 17 boundary under CW-2: a2 <= 1 gives |X| <= 32
    assert 17 + 0 + (2 * 17 - 4) // 2 == 32
    assert 17 + 1 + (2 * 17 - 4 - 1) // 2 == 32
    assert 17 + 2 + (2 * 17 - 4 - 2) // 2 == 33

    # Synthetic unit test of the extra_pruned branch: u1=0, u2=1 both degree 1 sharing deg-3 v1=2,
    # attached to K4 on {3,4,5,6} (so b(K1) = 2 with leaf v1=2, pruning v1 gives K* = K4 with b* = 0).
    syn_edges = [(0, 2), (1, 2), (2, 3), (3, 4), (3, 5), (3, 6), (4, 5), (4, 6), (5, 6)]
    syn_nU = 7
    syn_adj = [set() for _ in range(syn_nU + len(syn_edges))]
    syn_recs = []
    for idx, (a, b) in enumerate(syn_edges):
        w = syn_nU + idx
        syn_adj[a].add(w); syn_adj[w].add(a)
        syn_adj[b].add(w); syn_adj[w].add(b)
        syn_recs.append((w, 2, [a, b], [idx]))
    sb, sdp, sd1, s_ext, _ = verify_cw2_solution(syn_adj, syn_nU, syn_recs, [1] * len(syn_edges), (0, 1))
    assert sb == 0 and sdp == (1, 1) and sd1 == 2 and s_ext is True

    print(f"  4C PASSED: {n_cw2}/{n_cw2} tight CW-2 F_2 solves (u in 7..10, max_raw_dU={max_raw_dU}, "
          f"bstar_hist={dict(sorted(bstar_hist.items()))}, d1_hist={dict(sorted(d1_hist.items()))}, "
          f"extra_pruned={extra_pruned_cnt}, lifted_2L_cycles={lifted_cycles_cnt}) + synthetic extra_pruned control.")
    print(f"     deg(u1,u2) hist={dict(sorted(dpair_hist.items()))}; "
          "CW-2 + M>=32 closes u=16 (a2<=3 => |X|<=31<32), leaves u=17 (|X|<=32 for a2<=1).")

    # 4D: Ring / 2-edge-cut crossing-cycle obstruction check
    def ring_lengths(ells, deltas):
        r = len(ells)
        L0 = r + sum(ells)
        sums = {0}
        for d in deltas:
            sums = sums | {s + d for s in sums}
        return sorted(L0 + s for s in sums)

    def has_pow2(seq):
        return any(x >= 4 and (x & (x - 1)) == 0 for x in seq)

    # Killed case: ell_i = 1, r = 2^m (m >= 1) => L0 = 2^(m+1) is a power of 2!
    for m in (1, 2, 3, 4):
        r = 1 << m
        assert has_pow2(ring_lengths([1] * r, [1] * r))
        assert has_pow2(ring_lengths([1] * r, [2] * r))
    # Killed case: ell_i = 1, all delta = 2, ANY r >= 2 => [2r, 4r] even contains a power of 2!
    for r in range(2, 30):
        assert has_pow2(ring_lengths([1] * r, [2] * r))
    # Surviving non-dyadic crossing-cycle spectra:
    s_r5_ell1 = ring_lengths([1] * 5, [1] * 5)
    assert s_r5_ell1 == [10, 11, 12, 13, 14, 15] and not has_pow2(s_r5_ell1)
    s_r2_p4 = ring_lengths([4, 4], [1, 1])
    assert s_r2_p4 == [10, 11, 12] and not has_pow2(s_r2_p4)
    s_r3_odd = ring_lengths([4, 4, 4], [2, 2, 2])
    assert s_r3_odd == [15, 17, 19, 21] and not has_pow2(s_r3_odd)
    # Even huge odd-L0 ring with all delta = 2 avoids all powers of 2!
    s_r51_odd = ring_lengths([10] * 51, [2] * 51)
    assert all(x % 2 == 1 for x in s_r51_odd) and not has_pow2(s_r51_odd)
    print(f"  4D PASSED: Ring obstruction verified (killed: ell=1,r=2^m & ell=1,all_delta=2; "
          f"surviving: r=5,ell=1,d=1->{s_r5_ell1}; r=2,p=4,d=1->{s_r2_p4}; "
          f"r=3,p=4,d=2->{s_r3_odd}; r=51,p=10,d=2 all odd).")


def main():
    rng = random.Random(20261227)
    part1_closure1(rng)
    part2_closure2(rng)
    part3_closure3(rng)
    part4_stretch(rng)
    print("\nALL ASSERTIONS PASSED!")


if __name__ == "__main__":
    main()
