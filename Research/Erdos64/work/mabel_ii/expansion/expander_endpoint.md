# Logarithmic loss at the endpoint power

1 January 2027 UTC. One may use the exponent \(1/(3-2\delta)\) itself with a fixed logarithmic cost in the [two-cost proof](expander_multiscale.md). Here \(\delta\) is the same all-scale exponent, decreased to at most \(1/10\).

## 1. Endpoint

Write
\[
 p=3-2\delta,\qquad a_*=1/p,\qquad L(u)=\lceil\log_2(2u)\rceil,
 \qquad F(u)=u^{-a_*} L(u)^{29a_*}.
\]
Every simple dyadic-free X of order \(2\le u\le2N\) with d low sites satisfies
\[
                    \operatorname{exp}(X)\le C(d/u+F(u)).          \tag{1}
\]
On growing sequences with \(d=o(u)\), containing a 2-connected block of order \(\Omega(u)\), vertex expansion \(\ge\alpha\ge cF(u)\) for any fixed \(c>0\) implies
\[
                              d/(\alpha u)\to\infty.              \tag{2}
\]
In particular this applies to the graph itself when 2-connected. The logarithmic exponent is a sufficient choice. We have not optimized it.

## 2. Scale check for the same proof

For the structural assertion use \(u^{1/4}\le t\le C_0/F(u)\), \(d=O(u/t)\), L as above, and replace the scales throughout [the proof](expander_multiscale.md) and its two network lemmas by
\[
 r=\lceil t^{1-\delta}L^{10}\rceil,\quad
 f=\lceil u/(tL^8)\rceil,\quad
 m=\lceil u/(tL^4)\rceil,\quad q_0=\lceil u/(tL^6)\rceil .
\]
Here m and \(q_0\) are the [fan sample and robustness threshold](expander_short_fans.md#4-a-sparse-terminal-sample-robust-under-all-subsequent-cuts). We have \(u\gtrsim t^p L^{29}\) and \(L=O(\log t)\). All uses of positive margins in the power exponents are replaced as follows.

* At most \(O(u/(tL^{10}))\) disjoint paths of order at least \(r/2\) are possible. Test \(\lceil u/t\rceil\) first, then divide by \(r/2\). The mean length in mixing is \(O(t^{1-\delta}L^3)=O(r/L^7)\), giving the same individual starts and bulk ball.
* At window \(b=\lceil trL^6\rceil\) the connected tree uses \(O(b t^{-\delta}+r)=O(r^2/L^4+r)=o(r^2)\) sites including ancestors. Its weight is \(O(t r^2 L^6/u)=O(L^{-3})\). The visit probability \(1/(rL^2)\), conditioning, and the individual law estimates are unchanged.
* For the sparse terminal test a single sample hits a prescribed exceptional list of \(O(tL^3)\) starts with probability \(O(1/L)\). Also \(q_0L=o(m)\), \(m\gg t\), \(tq_0=o(u)\) and \(fL=o(q_0)\). All L grouped deletions together cost \(O(u/(tL^9))=o(f)\) by the same disjoint path test. The subsequent ball cut and long-link charges cost \(O(u/(tL^{10}))\). In the rich-group count discarding the groups supporting a path of order at least \(r/2\) costs only \(O(u/L^{10})\).
* We have \(t^{3/2}L=o(r^2)\), \(r^2=O(f/L)\), \(fL^2=o(u/t)\), \(t^2L^4=o(u)\), and \(tL=o(r^2)\). Thus every optional visit, the ordinary switch count, the long-linkage protection, the stabilization count and the endpoint budgets have the same slack requirements as before. The ratio of the ends of the return range tends to infinity since \(u/(tr^2)\gtrsim L^9\).

The charges, integer and actual cycle tests are otherwise unchanged. This proves (1) by the same block reduction, since \(F(\beta u)=\Theta_\beta(F(u))\) for every fixed \(\beta>0\). Using [the deficit argument](expander_escape.md) with these costs proves (2).

## 3. Endpoint full-star bound

At every fixed \(0<\epsilon<a_*\), the [partition proof](expander_steeper_partition.md) similarly gives
\[
                   |Y|+\sum_i|A_i|\le
                  C_\epsilon\big(nF(s)+d(n/s)^\epsilon\big).
\]
Use \(t=\lceil\min(1/F(m),Jm/b)\rceil\) at a node of order m with b marks below \(m^{3/4}\). Its weak split satisfies \(y<xF(m)+bx/(Jm)\). In the potential take
\[
               g(x)=x^{-(a_*-\epsilon)}(\log_2(2x))^{29a_*}.
\]
For x sufficiently large the derivative of \(-g\) is between \((a_*-\epsilon)g(x)/(2x)\) and \((a_*-\epsilon)g(x)/x\). The saving is therefore at least \(cKx(m/s)^\epsilon F(m)\) on a weak split, using the final interval from \(s+m/2\) to \(s+m\), all between \(m/2\) and \(2m\). The extra y costs at most \(2K F(s)y\) in the potential, and the possible high-fanout increase is at most \(K F(s)D_R b\). These are absorbed as before, and the mark saving is unchanged. The older coarse partition uses only \(\epsilon/2<1/3\). Thus at either order minimum a balanced separator costs \(O(n^{1-a_*}L(n)^{29a_*})\). Inverting the sufficient size condition for relative exposure at most \(1/b\) at an ordinary minimum gives \(O(b^p\log^{29}(2b))\).

The fixed coefficient and exponent of the [explicit one-third bound](expander_finite.md) remain useful when one needs to avoid all unevaluated path constants.

## 4. Vanishing coefficient

On 2-connected hosts with \(d=o(u)\), or hosts with a block of order \(\Omega(u)\), (2) gives the equivalent consequence
\[
                    \operatorname{exp}(X)=o(F(u)+d/u)
\]
under the same sublinear-damage assumption. A positive lower ratio on a subsequence would satisfy both \(\alpha\ge c F(u)\) and \(d=O(\alpha u)\), impossible. The upper estimate is also little-o for the ordinary minimum directly by its zero damage and the block reduction on any hypothetical subsequence with \(\alpha\ge c F(u)\).

In the endpoint partition one can require, for each fixed \(\tau>0\) at all sufficiently large s depending on \(\tau\),
\[
                       |Y|+\sum_i |A_i|
                        \le \tau nF(s)+ C_\epsilon d(n/s)^\epsilon .
\]
Keep J and R fixed, replace the first term of the minimum defining t by \(A/F(m)\), A an arbitrarily large fixed constant. Escape still applies at coefficient \(1/(2A)\). The weak split now has \(y<xF(m)/A+bx/(Jm)\). Thus the potential coefficient K in §3 can be taken \(K_0/A\), with \(K_0\) sufficiently large independent of A, since the old-mark weight still pays the second term. All changes in the block threshold are absorbed by raising the minimum s. The child weight \(8D_R(m/s)^\epsilon\) is independent of A. Choose A large enough to absorb the final factor of two when counting all repeated labels. This gives the displayed improvement. In particular a balanced separator at either minimum has size \(o(n F(n))\) as \(n\to\infty\) under the order guard. All these implications also work with [the direct block input](expander_block_input.md).
