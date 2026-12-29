# Pass 422 addendum — Quantitative hierarchy pressure per repeated pair

29 December 2026 UTC. Exact consequence of Pass 422, no new unconditional complexity budget or Lean result.

For any selected full-power screen bank on h labels with length cutoff s>=2, let m be its count, and let m_r count paths on pairs of multiplicity at least two. The number of represented pairs is at most A_s h, with A_s=P_s(1)+2 floor(log2 s), so m-m_r<=A_s h. For each path P in the repeated pairs let mu(P) be the maximum of three and the opened circumference maxima of the child subtrees on its slots. Recall the local price cap (4) of Pass 422, which applies because there is another private path on that pair. With

    K_s = s[(s-2)(2^139+4s-4)+s+1],

the full witnessed power 2^{a(P)} is at most K_s mu(P)^76, since mu(P)>=3. In each repeated pair j of multiplicity t_j, the positive integer witness exponents are distinct. Their sum is at least t_j(t_j+1)/2. Thus

    sum_{P repeated} log2 mu(P)
       >= (sum_j t_j^2)/(152) - (log2 K_s)m_r/76
       >= m_r^2/(152 A_s h) - (log2 K_s)m_r/76 .            (1)

For h=0 there is no bank, so the denominator is used only when h>=1. In particular, on any one pair with t paths, at least half of them require mu(P)>=2^{(t/2-log2 K_s)/76}. This is an actual descendant circumference pressure, not merely a bound on the size of witnessed powers.

Define a candidate hierarchy budget of a parent atom G by

    B_G = sum_{e in E(G)} log2(max(3,mu(e))),

where mu(e) is as in Pass 422, zero on bare slots. Each P uses distinct slots from every other selected path off the labels, since interiors are nonempty and private. Choose one slot attaining its mu(P); consequently the left side of (1) is at most B_G. Solving the quadratic inequality by the relaxed positive-root bound gives

    m_r <= 2 A_s h log2 K_s + sqrt(152 A_s h B_G),
    |Z_s| <= (s-1)[A_s h(1+2 log2 K_s)
                         +sqrt(152 A_s h B_G)] .           (2)

Indeed m_r^2 <= 2 A_s h(log2 K_s)m_r+152 A_s h B_G; a solution exceeding the stated bound would contradict it by squaring. If a future charging argument provides B_G=O(n), then (2) is o(n) for each fixed s whenever h=o(n), without needing a full-price maximum. More generally one needs h B_G=o(n^2) together with h=o(n). The old bound B_G<=O(n log M) gives precisely the known inverse-log regime; it does not remove that condition. Equation (2) is a target ledger for further hierarchy charging, not evidence that B_G is currently controlled beyond this trivial bound.

All actual order, disjointness and weak-interval hypotheses are those of Pass 422. No new computation, and no claim of physical realization for independent numerical menus.
