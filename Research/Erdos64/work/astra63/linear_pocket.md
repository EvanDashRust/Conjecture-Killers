# A linear-size two-contact test at the actual order minimum

**Lean-checked graph and incidence results, 27 December 2026 UTC.** Let G be finite and simple, with no power-of-two cycle, and suppose no smaller graph of minimum degree at least three avoids those cycles. Put \(m=|V(G)|\). We need \(\delta(G)\ge3\) for the pocket conclusion only. These hypotheses hold at an unrestricted order minimum if one exists. No asymptotic threshold, girth assumption, degree cap or comparison in another minimizing class is required.

This uses [the earlier binary capacity idea](terminal_comparison.md#a-capacity-bound-for-arbitrary-degrees), [Vivian's physical two-subdivision](https://github.com/EvanDashRust/Conjecture-Killers/blob/008f7e3564681ba7a68a0846868b0821b83eb0ec/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-261.md), the [optimized charge of Pass 262](https://github.com/EvanDashRust/Conjecture-Killers/blob/c5cfad475a7b90d1e4f661f074c6eff17165cab9/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-262.md) and [the graph wedge and defect classification in Pass 263](https://github.com/EvanDashRust/Conjecture-Killers/blob/44748a3f513f69bc74d1970479f7d0352e53efd3/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-263.md). The order comparison for the polynomial argument is checked *after* testing its degree. This supplies the necessary license without assuming that a one-defect minimum equals m.

## Weighted incidence theorem

Take disjoint vertex families A,B and chosen edges between them. Let \(m_j\) count middles in B with exactly j contacts in A, and \(m_{\ge j}\) those with at least j. Then for \(a=|A|\ge1\),
\[
                  m_2+2m_{\ge3}\ \le\ 2a-2 .                   \tag{1}
\]
This works for every choice of the two sides and every subset of the incidences, even with degrees above three on both sides.

Discard middles with no contacts, then keep just three contacts at any middle with more than three. With c remaining middles and e incidences, the left side is \(e-c\). Suppose \(e>c+2(a-1)\). Since \(e\le3c\), this implies \(c\ge a\). **Thus \(2a\le m\)** by disjointness. The subsequent comparison will have at most \(2a-1\) sites.

Choose one branch p freely. Use one binary variable for every retained incidence. Require even parity at each middle. For every branch except p impose the quadratic equation
\[
                  \sum x_i+\sum_{i<j}x_ix_j=0
\]
on its incident variables. At a selection of weight k this is \(k+\binom k2\bmod2\), excluding weights one and two. The total of the equation degrees is at most \(c+2(a-1)<e\). By Chevalley–Warning the number of simultaneous solutions is even. The zero solution therefore has a nonzero companion. This is a statement about finite combinatorial incidence selections.

Each active middle now has exactly two selected contacts. Connect their branch ends, using each middle just once. There are no loops. Repeated pairs would make a physical square. Every simple dyadic in the resulting simple graph would lift to a simple cycle of twice its length in G. Restrict to branches incident with a chosen edge. The result is nonempty and dyadic-free, with every degree at least three except possibly at p. If p has degree one, delete it. A neighbor remains, now of degree at least two, and this is the only possible bivalent. If there is no bivalent the resulting graph itself is a smaller unrestricted witness. Otherwise identify the unique bivalent in two disjoint copies. All degrees are at least three, simplicity is preserved, and every simple cycle stays in a single copy with its original length. The order bound \(2a-1<m\) proves (1).

For example, if all selected branch degrees are at least four and every middle is shared, then \(e-c\ge e/2\ge2a\) for middle degrees two or three. This already rules out that relation. The [branch restriction proof](branch_thinning.md) is a separate direct method retaining **every** middle and requiring no polynomial.

## Weak exterior labels

Assume \(\delta(G)\ge3\). For a nonempty U of size u call an outside vertex weak when it meets U in exactly one or two neighbors. Write w for the number of weak vertices, L for those with at least two neighbors in U, and \(X=U\cup L\). The two thresholds are

* If \(4u-3<m\), then \(w\ge2\).
* If \(4u\le m\) and \(w\le2\), then \(w=2\), \(|X|\le2u\), and the induced graph on X has minimum degree at least two with **exactly two distinct bivalents**. Every other degree is at least three.

Indeed, apply (1) with branches U to get
\[
             2|L|\le 2(u-1)+m_2\le 2(u-1)+w .
\]
Adding a vertex with two contacts costs at most one in truncated deficit. A vertex with at least three costs nothing, and omitting a neighbor with just one contact loses just one edge. Thus \(b(X)\le w\). If \(w\le1\), then \(|X|\le2u-1\). The deficit-one comparison has order at most \(2|X|-1\le4u-3\), contradicting minimality in the first case.

For the second case, \(|X|\le2u\) and \(2|X|-1<m\). Deficit at most one is impossible as before. A leaf also fails, since its removal leaves at most one unit of deficit, while an isolated vertex would cost three. This gives the asserted physical classification. It sharpens the size hypothesis of Pass 263, retaining its exact classification. For very small u one may still take the better of its square-based bound and the linear bound here.

A further written consequence is useful. At an edge-minimized unrestricted order minimum the high sites (degree at least four) are independent. For any nonempty family A of these sites, all their outside contacts are cubic. Put \(D=\sum_{x\in A}d_G(x)\). With the same neighbor counts,
\[
                m_1=D-2m_2-3m_3\ \ge\ D-4a+4+m_3 .            \tag{2}
\]
Every triple contact therefore costs an additional private contact, even before high-degree excess over four is counted. Here private is relative to A. No assertion is made that enough of these contacts can be linked independently in one length prescription.

## Verification

[Polynomial](AstraBinary.lean) · [incidence selection](AstraSelectPairs.lean) · [physical comparison](AstraCapacity.lean) · [linear pocket and two-defect classification](AstraLinearPocket.lean). The combined fresh Lean replay checked [29,387 declarations](capacity_kernel.txt) using only propext, Classical.choice and Quot.sound. See [build and reproduction](IncidenceReplay.md) with the capacity option. The formal physicalCapacity statement counts chosen actual neighbors after omitting zeros. Its more general capacity statement allows arbitrary incidence choices trimmed to at most three. The notation in (1) and the elementary bookkeeping consequence (2) are written translations.

An upper bound on the size of a region **if it has few weak labels** is not an existence theorem for such a region. No unrestricted contradiction is claimed.
