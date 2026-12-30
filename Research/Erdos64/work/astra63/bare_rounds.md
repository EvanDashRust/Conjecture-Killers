# A bare core at a sparse cut is impossible even if cycles through the cut are unrestricted

30 December 2026 UTC. This is a replacement for the **last phase** of [the absolute polynomial band](absolute_polynomial_band.md#6-bare-core-and-exhaustion-of-the-rounds), useful when there are no original short classes for cycles that visit the cut. Its price input is [pendant restoration](pendant_unit.md), and its entropy input is [the shifted mark theorem](power_mark_entropy.md).

## Statement

Let G be 2-connected, dyadic-free of order \(n\le N\), and take a nonempty set H containing its bivalents. Work in \(G-H\) with no cycle of length in \([L,K]\), where \(K\ge C L^a\) and C,a are sufficiently large absolute constants. Suppose that the real core Y of [§2 of the band proof](absolute_polynomial_band.md#2-the-physical-core-and-its-monotonicity) has only bare edges. This permits arbitrarily many nontrivial classes in the parts hanging off the core. Then
\[
                         n\le 2^{C L^a}|H|.                    \tag{1}
\]
The graph G may have cycles in the entire band through H, with no bound on the number of neighbors of H. No conclusion is made here if the core has nonsingleton centers. For bounded L one may enlarge the constants in the inequalities below, keeping the same original L when defining the core.

## 1. A density test for the current cut

Allow H to grow. By [core ancestry](core_ancestry.md), all later Y are subgraphs of the initial Y. Thus they have girth above K. If nonempty they have minimum degree at least two. Put \(u=|Y|\), \(h=|H|\) and let d bound the current maximum degree **in Y**. For some fixed polynomial W in L, the simultaneous inequalities
\[
           d h\le u/W,\qquad K\ge W+2048\log_2(2d)            \tag{2}
\]
are impossible for nonempty Y. This does not require control of the incidences at an omitted component.

Mark every site bivalent in Y. Give it a direct unit arm if present. Otherwise use the one-joint fold of a nonempty pendant from that base to H. All these arms are private from Y and one another except at the named tips and H. The fold failure count is \(O(h\log(2L))\) from [the three-color proof](pendant_unit.md#failure-count-including-openings-through-the-base). The order licenses use G itself. In particular the local region of the fold was separated by deleting H and a further set, so no cycle through H was counted as a short class.

At a successful fold without a direct unit, choose an actual power arm as in [the entropy proof](power_mark_entropy.md#omitting-very-long-private-arms). Its size is not initially bounded. With \(s=4096\), an offered power above a sufficiently large \(P_0=O(s+L\log(2L))\) yields at that same physical label an interval of excess at least \(2s\), by [terminal omission](terminal_omission.md). By (6) in the entropy proof these long marks number at most
\[
                        u/2049+(8195)h .
\]
Indeed the girth of Y is larger than s and it has no leaves or isolated vertices. The comparison uses only the open interiors of the restorations, whose circumference is below L.

Leave both the long marks and the failures unmarked. There are fewer than \(u/256\) of them under (2), by choosing W large enough. Apply the stationary estimate with k=32 and \(R\le 2^{33}P_0\). The taboo set from the power tests has order at most \(4Rh\), hence its degree mass divided by the total degree in Y is at most \(2Rdh/u\). Since \(W\) can dominate \(1024(1+\log_2 P_0)R(R+1)\), the quantity q of that test is at most \(1/512\). Also \(2|E(Y)|\le 4u\) since Y is strictly below N, and \(2|E(Y)|\ge2u\). Consequently the total degree deficit is below \(0.054u\).

Use [the scale deletions and tree costs](explicit_girth.md#deleting-cycles-by-scale) starting at the largest power t not exceeding K, with the degree bound d on Y. The proof after its initial entropy test requires only this deficit estimate, maximum degree, girth and dyadic avoidance. Increase W to ensure \(t\ge2^{48}\). Its final error sum starts with \(6(2dt+1)2^{-t/256}\). Since \(\log_2(2d)\le t/1024\), the term at t and every later dyadic is at most \(2^{-t/512}\) at the respective scale. Thus the same contradiction holds. This proves the test.

## 2. Achieving a small degree mass

Set \(B=C_1 L^{C_1}9^L\) from the [cut order theorem](polynomial_cut.md#6-from-priced-components-to-arbitrary-path-families). At every stage
\[
                        u\ge n/B-h                             \tag{3}
\]
since \(H\cup V(Y)\) hits every cycle of length at least L. Take \(t_0=\lceil\log_2(4B)\rceil\). We need at most \(t_0\) further cuts.

Let \(m=\lceil128 W\rceil\) and \(g=\lceil\log_2(512 BW)\rceil\). Use \(t_0\) successive blocks of m exponents in decreasing order, all at least g and with at least g between successive blocks. The largest exponent F need be only \(t_0(m+g)\), a polynomial in L. Take \(K\ge W+2048(F+2)\), and assume \(h_0<n2^{-F-g}\). Otherwise (1) already follows.

At a current u, for each exponent j in the next block let \(X_j\) be the sites of Y with Y-degree above \(2^j\). Summing the geometric series at each vertex gives
\[
                           \sum_j 2^j |X_j|\le8u .
\]
Choose j with \(d|X_j|\le u/(16W)\), \(d=2^j\). Add \(X_j\) to H and **recompute** Y, obtaining \(h',u'\) with maximum degree at most d. In particular no newly exposed leaf is retained. All removed sites up to this time, including the present step, have total count at most \(n2^{-F-g}+2n2^{-g}\le n/(4B)\) by the decreasing blocks. Similarly all previous additions have count at most \(2n/(d\,2^g)\). Thus \(dh\le3n/2^g\le u/(16W)\) by (3). If \(u'\ge u/2\) we have \(dh'\le u'/(4W)\) and the test (2) applies to this new core, impossible.

Hence each stage more than halves the core order. After \(t_0\) stages this contradicts (3) and the total deletion bound. This proves (1). The proof recomputes the core **before** assigning any arm in the density test, avoiding any assertion about prices through an old pendant after it loses a neighbor.

[Checks](check_bare_rounds.py) and [receipt](check_bare_rounds.txt) verify the cutoff bookkeeping on finite data only.
