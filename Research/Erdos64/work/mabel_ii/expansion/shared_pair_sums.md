# A simultaneous count of arbitrary independent shortenings with no logarithmic loss

2 January 2027 UTC. This is a direct finite count at one chosen scale. It improves the positive-density consequences of [the multiset argument](shared_saving_density.md), without any subset-sum theorem. The scale can depend on m. We do not need actual prices from **two** subsets of the same list on one cycle.

## 1. A budget over the stations

Let \(S\subseteq\{0,\dots,m\}\) consist of distinct positions. At each i let \(Z_i\subseteq[1,m]\) consist of offsets that do not occur as \(j-i\) at any later station j. Put
\[
                r_i(d)=\max\{r\ge0:\ d,2d,\ldots,rd\in Z_i\},
                           \qquad B_i(T)=\sum_{1\le d\le2T} r_i(d).
\]
Then at every integer \(T\ge1\),
\[
                               \sum_{i\in S} B_i(T)\le 4m T .           \tag{1}
\]
Indeed for a fixed d the occupied points \(i+kd\), \(1\le k\le r_i(d)\), are distinct over all i and k. At a coincidence the later station would occur on the earlier forbidden progression. They lie between one and \(2m\).

At one station take any multiset X of n positive integers at most T such that every positive subset sum lies in \(Z_i\). Write \(\mu(x)\) for the multiplicity at x, M for the maximum multiplicity at nonempty X, and \(s_j=|\{x:\mu(x)\ge j\}|\). Then
\[
 \boxed{\displaystyle
                 \sum_{j\ge1}s_j^2\ \le\ 3B_i(T),\qquad
          n\le B_i(T),\qquad n^2\le 3M B_i(T).}                 \tag{2}
\]
The first n-cost is immediate by repeating x for each x separately. For each d and each \(x<y\) with \(x+y=d\), assign \(\min(\mu(x),\mu(y))\) disjoint pairs from X. For this **one** d all chosen pairs are disjoint because complementing at d is an involution. Hence all initial multiples of d through the number of pairs are available as subset sums, and
\[
 \sum_{j\ge1}\binom{s_j}{2}
     =\sum_{x<y}\min(\mu(x),\mu(y))
     \le\sum_{d\le2T} r_i(d)=B_i(T).
\]
Together with \(\sum_j s_j=n\) this proves the square bound. Cauchy–Schwarz on the at most M nonzero terms gives the final assertion. The assignments used to estimate different d need not be disjoint.

In particular at \(|S|\ge c m\), at most \(\epsilon m\) stations have \(B_i(T)>4T/\epsilon\). At all remaining stations **every** eligible list at this T simultaneously has
\[
               n=O_\epsilon(T),\quad s_1=O_\epsilon(\sqrt T),
          \qquad n=\Omega(T)\ \Longrightarrow\ M=\Omega(T).     \tag{3}
\]
One can retain any fixed positive fraction of the original list by choosing \(\epsilon\) small enough. The same holds at any prescribed finite number of scales, with the loss paid for each one. The uniform-in-d statement (1) is an aggregate over the original stations. It makes no claim that one station obeys \(B_i(T)=O(T)\) for all T.

## 2. Consequences at a common powered hub

Take the actual [independent arms](shared_fair_poles.md#4-selecting-a-common-large-power) to one true q at one common power \(P_*\). The complete price menu to this q at station i can be used for
\[
                        Z_i=\{P_*-b:\ b<P_*
                                    \text{ available there at q}\}.
\]
If a later station j at an indicated offset used \(P_*\) and i used b, their simultaneous paths and the intervening rail would close to a forbidden simple cycle of price \(2P_*\). Thus (1) applies. Every list of independent shortenings from that actual power path, with all replacements preserving q and the given support, meets (2).

For example, on a positive-density list of exact unused branches of through maximum \(l\le C\sqrt m\), take \(T=\lceil2C\sqrt m\rceil\). The disjoint consecutive reversal pairs on the [actual prefix](shared_same_power.md#4-undoing-reversals-on-the-path-of-price-p) give different shortenings through T. Thus their number is \(O(m^{1/4})\) on a positive-density sublist and the physical prefix there is \(O(m^{3/4})\), with no logarithmic factor.

At another prescribed scale \(T=o(\sqrt m)\), the total of **any** list of shortenings through T is at most \(T B_i(T)=o(m)\) on the retained list. The [maximal shortcut argument](shared_saving_density.md#3-many-locally-shortest-portions-of-every-chosen-power-path) thus leaves all but \(o(m)\) sites covered by its locally geodesic T-site portions at every one of these stations. In fact (1) gives \(o(m^2)\) aggregate loss over the full list by charging \(O(T B_i(T)+T)\) sites per station. At a sufficiently small fixed multiple of \(\sqrt m\), any prescribed small positive fraction of \(m^2\) can be used in this last bound for all large m.

The same improvement works in [the bounded-tile test](expander_arm_plateau.md#5-a-linear-payment-on-every-genuine-tiling) and [the disjoint coarse shortcuts](shared_arm_core.md#3-many-savings-through-one-coarse-scale), at one prescribed sufficiently small multiple of \(\sqrt m\) on a positive-density sublist. No shortening of a partial quotient circuit is used.

[Finite controls](shared_fair_check.py) and [receipt](shared_fair_check.txt) cover 2,406 actual vines, 18,550 simultaneous substitutions, 1,386 nested zigzags and 1,767 power openings in folded tests. These check selected finite operations independently of the asymptotic graph inputs.
