#!/usr/bin/env python3
"""Phase 11 Step 3B (Revised):
  Certified General Girth-g Harmonic-Polynomial Nonbacktracking Spectral Theorem
  using exact Fraction Chebyshev + Taylor branch-and-bound certification
  (ZERO floating-point trust in the final bounds!).

  Covers:
    1) Girth >= 10 subcubic bipartite (d2 = 0, 4, 6, 8) -> forces C16
    2) Girth >= 9  subcubic general   (d2 = 0, 2, 4)    -> forces C16 (single Perron root +rho!)
    3) Higher dyadic scales with Q(z) = z^{2^k}:
         g >= 17 (C32): d2 = 0 general & bipartite
         g >= 33 (C64): d2 = 0 general & bipartite
    4) Arbitrary-girth diagnostic summary + 7/7 real-graph sanity check from nb16_meta.json.
"""

from fractions import Fraction
import heapq
import json
import os
import math
import sys
import time

sys.dont_write_bytecode = True


def chebyshev_T(deg):
    if deg == 0:
        return [1]
    if deg == 1:
        return [0, 1]
    t0, t1 = [1], [0, 1]
    for _ in range(2, deg + 1):
        t2 = [0] * (len(t1) + 1)
        for i, c in enumerate(t1):
            t2[i + 1] += 2 * c
        for i, c in enumerate(t0):
            t2[i] -= c
        t0, t1 = t1, t2
    return t1


CHEB = {2 * m: chebyshev_T(2 * m) for m in range(9)}


def poly_eval_frac(coeffs, x):
    acc = Fraction(0)
    for c in reversed(coeffs):
        acc = acc * x + c
    return acc


def poly_deriv_frac(coeffs):
    return [coeffs[i] * i for i in range(1, len(coeffs))]


def poly_min_certified_frac(coeffs, a, b, tol=Fraction(1, 200)):
    """Rigorous lower bound on min_{x in [a, b]} P(x) via exact Fraction degree-3 Taylor
    branch-and-bound."""
    dp = poly_deriv_frac(coeffs)
    d2p = poly_deriv_frac(dp)
    d3p = poly_deriv_frac(d2p)
    max_abs = max(abs(a), abs(b))

    M3_glob = Fraction(0)
    pw = Fraction(1)
    for c in d3p:
        M3_glob += abs(c) * pw
        pw *= max_abs

    best_ub = min(poly_eval_frac(coeffs, a), poly_eval_frac(coeffs, b))
    for i in range(1, 64):
        val = poly_eval_frac(coeffs, a + (b - a) * Fraction(i, 64))
        if val < best_ub:
            best_ub = val

    def lb_interval(lo, hi):
        mid = (lo + hi) / 2
        r = (hi - lo) / 2
        vm = poly_eval_frac(coeffs, mid)
        v1 = poly_eval_frac(dp, mid)
        v2 = poly_eval_frac(d2p, mid)
        q_min = min(vm - v1 * r + v2 * r * r / 2, vm + v1 * r + v2 * r * r / 2)
        if v2 > 0:
            t_star = -v1 / v2
            if -r < t_star < r:
                q_star = vm - (v1 * v1) / (2 * v2)
                if q_star < q_min:
                    q_min = q_star
        return vm, q_min - M3_glob * r * r * r / 6

    vm0, lb0 = lb_interval(a, b)
    if vm0 < best_ub:
        best_ub = vm0
    pq = [(float(lb0), 0, a, b, lb0)]
    counter = 1
    certified_lb = lb0
    pops = 0
    while pq:
        _, _, lo, hi, lb = heapq.heappop(pq)
        if lb >= best_ub - tol:
            certified_lb = min(lb, best_ub)
            break
        if hi - lo < Fraction(1, 10**9) or pops > 50000:
            certified_lb = lb
            break
        pops += 1
        mid = (lo + hi) / 2
        vm1, lb1 = lb_interval(lo, mid)
        if vm1 < best_ub:
            best_ub = vm1
        vm2, lb2 = lb_interval(mid, hi)
        if vm2 < best_ub:
            best_ub = vm2
        heapq.heappush(pq, (float(lb1), counter, lo, mid, lb1)); counter += 1
        heapq.heappush(pq, (float(lb2), counter, mid, hi, lb2)); counter += 1
    return certified_lb, best_ub, pops


def build_Q_frac(c2, c4, c6, c8):
    coeffs = [Fraction(0)] * 17
    coeffs[16] = Fraction(1)
    coeffs[8] = c8
    coeffs[6] = c6
    coeffs[4] = c4
    coeffs[2] = c2
    return coeffs


def build_circle_poly_frac(c2, c4, c6, c8):
    res = [Fraction(0)] * 17
    for deg, coef in [(16, Fraction(1)), (8, c8), (6, c6), (4, c4), (2, c2)]:
        scale = coef * (1 << (deg // 2))
        for i, tc in enumerate(CHEB[deg]):
            res[i] += scale * tc
    return res


def certify_girth_c16(c2, c4, c6, c8, d2, is_bip, tol=Fraction(1, 100)):
    """Exact Fraction certificate for C16-forcing (tr(P^2)=tr(P^4)=tr(P^6)=tr(P^8)=tr(P^16)=0).
    Bipartite (g>=10): 2 * min_{rho in [2-d2/n, 2]} Q(rho) + (n - d2)*Q(1) - 2*(n - 1)*M(Q) > 0
    General   (g>=9):  1 * min_{rho in [2-d2/n, 2]} Q(rho) + (n - d2)*Q(1) - (2n - 1)*M(Q) > 0
    """
    Q = build_Q_frac(c2, c4, c6, c8)
    G = build_circle_poly_frac(c2, c4, c6, c8)
    q1 = poly_eval_frac(Q, Fraction(1))
    q2 = poly_eval_frac(Q, Fraction(2))

    # [7/5, 2] strictly contains [sqrt(2), 2] since 1.4 < 1.41421356...
    lb_circ, _, p1 = poly_min_certified_frac(G, Fraction(0), Fraction(1), tol=tol)
    lb_real, _, p2 = poly_min_certified_frac(Q, Fraction(7, 5), Fraction(2), tol=tol)
    M_ub = -min(lb_circ, lb_real)

    p_mult = 2 if is_bip else 1
    r_sub = 2 if is_bip else 1  # number of non-Perron Ihara-Bass roots is 2n - r_sub
    slope = q1 - 2 * M_ub
    assert slope < 0

    if d2 == 0:
        # p_mult * Q(2) + n*q1 - (2n - r_sub)*M_ub > 0  <=>  n * (-slope) < p_mult*Q(2) + r_sub*M_ub
        n_lim = (p_mult * q2 + r_sub * M_ub) / (-slope)
        n_max = int(n_lim)
        while p_mult * q2 + n_max * q1 - (2 * n_max - r_sub) * M_ub <= 0:
            n_max -= 1
        if is_bip and (n_max % 2 == 1):
            n_max -= 1
        if not is_bip and (n_max % 2 == 1):
            n_max -= 1  # 3n even => n even
        assert p_mult * q2 + n_max * q1 - (2 * n_max - r_sub) * M_ub > 0
        # Check n_max + 2 just to see tightness
        n_next_lhs = p_mult * q2 + (n_max + 2) * q1 - (2 * (n_max + 2) - r_sub) * M_ub
        return n_max, n_max, M_ub, q1, q2, q2, (lb_circ, lb_real), (p1, p2), n_next_lhs

    # For d2 > 0: since rho_0 = 2 - d2/n increases with n, test all valid n (3n - d2 even)
    # Note: for small n, Moore bound already excludes tiny graphs; still report exact [n_lo, n_hi]
    # where the spectral inequality holds!
    step = 2
    n_start = d2 + 2 if ((3 * (d2 + 2) - d2) % 2 == 0) else d2 + 1
    valid_n = []
    # Find upper bound assuming rho = 2 first
    n_upper_est = int((p_mult * q2 - d2 * q1 + r_sub * M_ub) / (-slope)) + 4
    # First check from n_upper_est downward to find n_max fast!
    n_hi = None
    lb_rho_hi = None
    for n in range(n_upper_est if (n_upper_est % 2 == d2 % 2) else n_upper_est - 1, max(n_start, 2) - 1, -2):
        rho0 = Fraction(2 * n - d2, n)
        lb_rho, _, _ = poly_min_certified_frac(Q, rho0, Fraction(2), tol=tol)
        lhs = p_mult * lb_rho + (n - d2) * q1 - (2 * n - r_sub) * M_ub
        if lhs > 0:
            n_hi = n
            lb_rho_hi = lb_rho
            break
    assert n_hi is not None
    # Verify ALL valid n from Moore-safe start (even down to n=10, and check exact n_lo!)
    n_lo = n_hi
    for n in range(n_hi, max(n_start, 4) - 1, -2):
        rho0 = Fraction(2 * n - d2, n)
        lb_rho, _, _ = poly_min_certified_frac(Q, rho0, Fraction(2), tol=tol)
        lhs = p_mult * lb_rho + (n - d2) * q1 - (2 * n - r_sub) * M_ub
        if lhs > 0:
            n_lo = n
        else:
            break
    # Check n_hi + 2
    rho_nxt = Fraction(2 * (n_hi + 2) - d2, n_hi + 2)
    lb_nxt, _, _ = poly_min_certified_frac(Q, rho_nxt, Fraction(2), tol=tol)
    n_next_lhs = p_mult * lb_nxt + (n_hi + 2 - d2) * q1 - (2 * (n_hi + 2) - r_sub) * M_ub
    return (n_lo, n_hi), n_hi, M_ub, q1, q2, lb_rho_hi, (lb_circ, lb_real), (p1, p2), n_next_lhs


def eval_float_girth(c2, c4, c6, c8, d2, is_bip, n_probe):
    c_min = 1e300
    for i in range(201):
        th = (math.pi * 0.5) * i / 200.0
        val = (256.0 * math.cos(16 * th)
               + c8 * 16.0 * math.cos(8 * th)
               + c6 * 8.0 * math.cos(6 * th)
               + c4 * 4.0 * math.cos(4 * th)
               + c2 * 2.0 * math.cos(2 * th))
        if val < c_min:
            c_min = val
    sq2 = math.sqrt(2.0)
    for i in range(81):
        x = sq2 + (2.0 - sq2) * i / 80.0
        x2 = x * x
        val = (x2**8) + c8 * (x2**4) + c6 * (x2**3) + c4 * (x2**2) + c2 * x2
        if val < c_min:
            c_min = val
    M = -c_min
    q1 = 1.0 + c8 + c6 + c4 + c2
    p_mult = 2.0 if is_bip else 1.0
    r_sub = 2.0 if is_bip else 1.0
    if d2 == 0:
        q_rho = 65536.0 + 256.0 * c8 + 64.0 * c6 + 16.0 * c4 + 4.0 * c2
    else:
        rho0 = 2.0 - d2 / n_probe
        q_rho = 1e300
        for i in range(41):
            x = rho0 + (2.0 - rho0) * i / 40.0
            x2 = x * x
            val = (x2**8) + c8 * (x2**4) + c6 * (x2**3) + c4 * (x2**2) + c2 * x2
            if val < q_rho:
                q_rho = val
    slope = q1 - 2.0 * M
    if slope >= 0:
        return 1e12
    return (p_mult * q_rho - d2 * q1 + r_sub * M) / (-slope)


def optimize_girth(d2, is_bip, n_probe):
    starts = [
        (0.0, 0.0, 0.0, 0.0),
        (0.0, 0.0, 0.0, 6.0),
        (20.0, 10.0, 0.0, 6.0),
        (-10.0, 15.0, -5.0, 6.0),
        (0.0, -20.0, 10.0, 8.0),
        (40.0, 0.0, 10.0, 4.0),
    ]
    best_sc = -1e18
    best = starts[0]
    for st in starts:
        c2, c4, c6, c8 = st
        sc = eval_float_girth(c2, c4, c6, c8, d2, is_bip, n_probe)
        for step in (32.0, 16.0, 8.0, 4.0, 2.0, 1.0, 0.5, 0.25):
            improved = True
            it = 0
            while improved and it < 40:
                improved = False; it += 1
                for idx in range(4):
                    for sgn in (1.0, -1.0):
                        v = [c2, c4, c6, c8]
                        v[idx] += sgn * step * (1.0 if idx < 2 else (0.5 if idx == 2 else 0.25))
                        ns = eval_float_girth(v[0], v[1], v[2], v[3], d2, is_bip, n_probe)
                        if ns > sc + 1e-6:
                            c2, c4, c6, c8 = v
                            sc = ns
                            improved = True
                            break
        if sc > best_sc:
            best_sc = sc
            best = (c2, c4, c6, c8)
    nice = lambda x: Fraction(round(x * 4), 4)
    return nice(best[0]), nice(best[1]), nice(best[2]), nice(best[3]), best_sc


def main():
    t0 = time.time()
    lines = []
    def log(msg):
        print(msg, flush=True)
        lines.append(msg)

    log("=== PHASE 11 STEP 3B (REVISED): CERTIFIED GENERAL GIRTH-g NONBACKTRACKING SPECTRAL THEOREM ===")
    log("Elementary Lemma (3 lines): In any simple graph of girth g, every closed NB walk of")
    log("  length L < 2g is a simple cycle. (Cutting at a repeated vertex splits W into two")
    log("  internally NB closed walks, one of length < g spanning a tree -> internal backtrack.)")
    log("Eigenvalue bounds (connected subcubic delta>=2, |V|=n, d2 deg-2 vertices, d2 < n):")
    log("  - Trivial eigenvalues: (n-d2)/2 of +1 and (n-d2)/2 of -1.")
    log("  - Perron root rho in [2 - d2/n, 2] (since 1^T(mu^2 I - mu A + D - I)1 = n(mu-1)(mu-(2-d2/n)));")
    log("    bipartite also has -rho.")
    log("  - All remaining 2(n-1) [bip] or 2n-1 [gen] Ihara-Bass roots lie in {|z|<=sqrt(2)} U [-2,-sqrt(2)] U [sqrt(2),2].")
    log("  - Certified by exact Fraction Chebyshev T_{2m}(cos theta) + degree-3 Taylor branch-and-bound.\n")

    configs = [
        ("Girth>=10 bip 3-reg (d2=0)",   0, True,  260),
        ("Girth>=10 bip k2_1_1 (d2=4)",  4, True,  210),
        ("Girth>=10 bip k3 (d2=6)",      6, True,  190),
        ("Girth>=10 bip apex44 (d2=8)",  8, True,  170),
        ("Girth>=9  gen 3-reg (d2=0)",   0, False, 130),
        ("Girth>=9  gen 2-def (d2=2)",   2, False, 110),
        ("Girth>=9  gen d2=4",           4, False,  95),
    ]

    log("=== 1. CERTIFIED C16-FORCING BOUNDS (exact Fraction) ===")
    for label, d2, is_bip, np_g in configs:
        b_res = certify_girth_c16(Fraction(0), Fraction(0), Fraction(0), Fraction(0), d2, is_bip, tol=Fraction(1, 50))
        c2, c4, c6, c8, fsc = optimize_girth(d2, is_bip, np_g)
        o_res = certify_girth_c16(c2, c4, c6, c8, d2, is_bip, tol=Fraction(1, 100))
        log(f"\n[{label}]")
        log(f"  Baseline Q(z)=z^16:             range={b_res[0]}, M_ub={float(b_res[2]):.4f}, Q(1)={float(b_res[3]):.2f}, lb_rho={float(b_res[5]):.2f}")
        log(f"  Optimized Q=z^16+({c8})z^8+({c6})z^6+({c4})z^4+({c2})z^2:")
        log(f"    CERTIFIED valid range={o_res[0]} (float est={fsc:.2f}), M_ub={float(o_res[2]):.4f}, Q(1)={float(o_res[3]):.4f}, Q(2)={float(o_res[4]):.2f}, lb_rho={float(o_res[5]):.2f}")
        log(f"    lb_circ={float(o_res[6][0]):.4f}, lb_real={float(o_res[6][1]):.4f}, subdiv_pops={o_res[7]}, LHS(n_max+2)={float(o_res[8]):.2f}")

    log("\n=== 2. HIGHER DYADIC SCALES: EXACT Q(z) = z^{2^k} (d2 = 0, ZERO non-simple NB walks for g >= 2^{k-1}+1) ===")
    for k, L, g_req in [(4, 16, 9), (5, 32, 17), (6, 64, 33)]:
        Q2 = 1 << L           # 2^{2^k}
        M = 1 << (L // 2)     # 2^{2^{k-1}}
        # General: Q2 + n - (2n - 1)*M > 0  <=>  n*(2M - 1) < Q2 + M
        n_gen_exact = Fraction(Q2 + M, 2 * M - 1)
        n_gen_max = (Q2 + M - 1) // (2 * M - 1)
        if n_gen_max % 2 == 1:
            n_gen_max -= 1
        assert Q2 + n_gen_max - (2 * n_gen_max - 1) * M > 0
        # Bipartite (g >= g_req + 1 if g_req odd): 2*Q2 + n - 2(n - 1)*M > 0  <=>  n*(2M - 1) < 2*Q2 + 2*M
        g_bip = g_req + (g_req & 1)
        n_bip_exact = Fraction(2 * Q2 + 2 * M, 2 * M - 1)
        n_bip_max = (2 * Q2 + 2 * M - 1) // (2 * M - 1)
        if n_bip_max % 2 == 1:
            n_bip_max -= 1
        assert 2 * Q2 + n_bip_max - 2 * (n_bip_max - 1) * M > 0
        log(f"  C_{L:2d}: gen (g>={g_req:2d}) N_max = {n_gen_max:>12d} (lim={float(n_gen_exact):.4f}) | "
            f"bip (g>={g_bip:2d}) N_max = {n_bip_max:>12d} (lim={float(n_bip_exact):.4f})")

    log("\n=== 3. ARBITRARY-GIRTH (>=6) REAL-GRAPH CHECK & OBSTRUCTION NOTE ===")
    meta = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "nb16_meta.json")))
    log(f"  Loaded {len(meta['graph_stats'])} real {{C4,C8}}-free cubic bip graphs from nb16_meta.json.")
    # Verify exact Q_opt(g>=10) = z^16 + 6 z^8 satisfies tr(Q(P)) >= 2*Q(2) + n*Q(1) - 2(n-1)*M_ub on ALL 7 graphs!
    c8_g = Fraction(6)
    Q_g = build_Q_frac(Fraction(0), Fraction(0), Fraction(0), c8_g)
    G_g = build_circle_poly_frac(Fraction(0), Fraction(0), Fraction(0), c8_g)
    lb_c, _, _ = poly_min_certified_frac(G_g, Fraction(0), Fraction(1), tol=Fraction(1, 100))
    lb_r, _, _ = poly_min_certified_frac(Q_g, Fraction(7, 5), Fraction(2), tol=Fraction(1, 100))
    M_g = -min(lb_c, lb_r)
    q1_g = poly_eval_frac(Q_g, Fraction(1))
    q2_g = poly_eval_frac(Q_g, Fraction(2))
    for gs in meta["graph_stats"]:
        n = gs["n"]
        tr16 = gs["tr16"]
        # Since tr(P^8) == 0, tr(Q_g(P)) == tr16 EXACTLY!
        lb = 2 * q2_g + n * q1_g - 2 * (n - 1) * M_g
        assert tr16 >= lb, f"VIOLATION on {gs['name']}: tr16={tr16} < lb={float(lb)}"
        rhs_cap = 2 * float(q2_g) / (gs["ns"] / n + float(2 * M_g - q1_g))
        log(f"  OK {gs['name']:18s}: n={n:2d} #C6={gs['nc6']:2d} tr16={tr16:6d} >= lb={float(lb):9.1f} | ns/n={gs['ns']/n:7.1f} (2Q(2)/(ns/n+2M-Q1)={rhs_cap:5.1f})")

    log("\nALL ASSERTIONS PASSED!")


if __name__ == "__main__":
    main()
