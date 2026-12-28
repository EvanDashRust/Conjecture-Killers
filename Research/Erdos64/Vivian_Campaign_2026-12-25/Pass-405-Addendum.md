# Pass 405 addendum — residue-only contact peeling

28 December 2026 UTC. This independently checked refinement of [Pass 405, Sections 4–5](Pass-405.md#4-modulo-a-dyadic-actual-girth-of-the-rail-label-incidence-graph) removes the index-parity coordinate from the incidence coloring. It does not change the separate eight-common-label argument of Section 3 or establish an unrestricted ceiling.

Use the same actual clean terminal runs, genuine private slot intervals, and arbitrary high-label subset S of size s>=1. Let t be least positive with 2^(2t)>=s+1 and p the least dyadic >=4t. Color a terminal only by **F_i mod p**, where F_i is its cumulative chosen rail-lower coordinate. There are p colors. Every label occurs at most once in a particular color on a given run: by Pass 405 Section 2 the two occurrences of a repeated label have F_c-F_a=D_x-1, odd even for the bare-triangle case D_x=2, whereas p is even. The color incidence graph on S and runs is simple.

Consider a simple incidence circuit of length 2k<=p, k>=2. Its k distinct runs and k distinct labels give a physical simple cycle using the two selected contacts on each run and their bare high spokes. The rail segment now need not have even logical length. Its signed cost is at most +1 by alternating bare and active slots, hence every two-spoke passage has signed cost at most three. Each lower price has residue 2 modulo p and is >=p+2 because the two rail coordinates differ by a nonzero multiple of p. The full physical cycle interval has lower L>=k(p+2), upper >=2L-3k, and L==2k mod p. If it avoids all dyadics, its preceding power D is divisible by p and its offset satisfies

    1 <= L-D <= floor((3k-1)/2).

For k<p/2, the required positive residue 2k exceeds this upper bound, which is itself <p. At k=p/2 the residue is zero, also forbidden. Therefore each color has girth >p. The breadth-first label-side argument of Pass 405 remains valid, so each color is 2-degenerate. Orient by peeling and charge each contact to the tail of its incidence. With only p colors, each run and each high label has load at most 2p. Precisely,

    sum_R max(0,T_R(S)-2p) <= 2p*s,
    sum_R T_R(S) <= 2p(s+#runs).

Any bank of labels with at least 2p(k+1) retained contacts per label now admits k distinct private low runs per label, all runs distinct between labels, by the same Hall argument (at least 2pk charges to runs per label, each run takes at most 2p). The support is the actual chosen bare spoke to that private run; complete return routing still needs a separate construction.

In the original full high set of size h>=2, keep B, E<47h and r<=3B/2+E as in Pass 405. Then T<=3B+E+2p(h+r), and

    n=h+B+T <= (3p+4) B +(96p+48)h
             <= (114p+72)h + (6p+8)mu + 18p+24,

using B<=6h+2mu+6. Keep the minimum with the older [Pass 366, Eq. (7)](Pass-366.md#4-a-low-chain-order-bound-at-every-opened-irreducible-atom), whose coefficient on low rank is constant. This halves the explicit logarithmic burden without changing the asymptotic order or the unresolved h and mu alternatives.

The attached control independently tests the residue obstruction for every k and every possible offset through p=4096, includes signed-cost-three examples with unequal physical prices and non-even rail lengths, and tests the resulting ledger coefficients. These are finite arithmetic checks, not Lean certification or a census of actual first failures.
