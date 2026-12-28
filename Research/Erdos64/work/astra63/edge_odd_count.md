# How many odd parts must appear at each edge?

Take the least unrestricted order of a dyadic-free graph with minimum degree at least three or the [one-defect minimum N](terminal_comparison.md), assuming the respective minimum exists. In any graph at that order in its class let e be any edge on a cycle. Write c for the maximum length of such a simple cycle through e, and s for the number of **distinct odd parts** of lengths of all simple cycles through e. Write \(u(l)=l/2^{\nu_2(l)}\) for the odd part of l.

**Finite written consequence.** Independently for each e,
\[
             \boxed{\ c\ \le\ 10^{95}s\log_2(2s)
                                      \log_2\log_2(4s)\ }.       \tag{1}
\]
There is no ambient degree bound, expansion or growth test. This follows from [the ordinary single spectrum](ordinary_log.md). The comparison of the unrestricted graph uses the disjoint-copy fallback in that proof. It does not assume that the unrestricted order is at most N.

Let k be the number of cycle lengths at e. Delete just e. Its ends now have longest simple connecting path length \(m=c-1\), and all path lengths shift by one to the precise desired list of cycle lengths. At most three sites have degree below three. For \(c\ge36\) equation (1) of the single-spectrum proof gives
\[
                       c\le 2\cdot10^{86} k\log_2(2c).
\]
The jth odd part in increasing order is at least j. It supplies at most \(1+\log_2(c/j)\) lengths. Thus
\[
                  k\le s(3+\log_2(c/s))
\]
using \(\sum_{j=1}^s\log_2(s/j)\le s/\log 2\), by integration with natural log in the last denominator.

Set \(L=\log_2(2s),\ T=\log_2(1+L)\), so \(1\le T\le L\). For \(r=c/s\),
\[
              r\le 2\cdot10^{86}(L+\log_2 r)(3+\log_2 r).
\]
At \(r_0=10^{95}LT\) one has \(\log_2 r_0\le318T\), so the right side is strictly less than \(r_0\). The ratio of the right side to r is decreasing from there by differentiation. This proves (1), including the trivial smaller c.

In particular if every simple cycle in such a minimum has odd part bounded by B, then one can take an edge of a longest cycle and use \(s\le\lfloor(B-1)/2\rfloor\). This gives circumference \(O(B\log(2B)\log\log(4B))\). Take the smaller applicable value with the explicit quadratic test of [Vivian 314](https://github.com/EvanDashRust/Conjecture-Killers/blob/986f22b90326543e1f1333f031c1354325009637/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-314.md), whose bound is much stronger for ordinary finite values. At bounded degree there is also the [linear conclusion](path_incidence_spectrum.md#what-is-used-and-what-is-still-missing) at N with an unevaluated coefficient.

These are lower requirements on the number of odd parts and conditional upper bounds on circumference. No universal bound on s or B is asserted. In particular an isolated cycle of unbounded odd part does not by itself contradict (1).
