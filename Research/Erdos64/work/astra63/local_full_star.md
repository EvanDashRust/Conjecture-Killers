# Actual-star pieces with a local cutoff and logarithmic mark loss

31 December 2026 UTC. This is a version of [full star fragments](full_star_fragments.md) retaining its actual induced subgraphs. We modify only the treatments of large sides, the power projections and the potential.

## 1. Cover

Take a finite simple dyadic-free graph G on n sites, initial marks Z of size z covering all sites below degree three, and the least one-defect order N including infinity. For each integer \(2\le R\le n\) we can cover the vertices by actual induced pieces of order at most R, each with a set of marks as in [the original statement](full_star_fragments.md#1-statement). Thus every repeated vertex and every initial mark is marked in every occurrence. Every unmarked site retains its **entire original G star** in its piece. The total number of marks satisfies
\[
             \sum_i |E_i|
                  \ll (z+n/N)(1+\log n/\log R)^A
                            +n/R^{1/2000}                       \tag{1}
\]
for an absolute \(A>0\). If \(N=\infty\) use \(n/N=0\). No assertion here eliminates the logarithmic dependence on the ratio of the scales.

For bounded n, R or N use marked singletons with an adjusted absolute coefficient. Use the same two types of split thereafter, stopping at order at most R. At order m with e marks the [sparse split](full_star_fragments.md#2-the-recursive-step) is unchanged. At the expanding split keep \(t=m^{1/1000}\), however large. Use the absolute \(O(|V|)\) edge bound for every simple dyadic-free projection, as in [the chorded-cycle proof](absolute_chord_quota.md#2-setup-of-the-contradiction). In particular the set Q covering bad simultaneous folds into the small deleted set K still has order \(O(m^{.184})\). The expander input and maximal side rules at this step are order-free.

## 2. The modified dirty list

In addition to each side carrying an open mark, call every side W with \(|W|\ge N-4\) dirty. These sites are counted before restoring its poles and one folded vertex. The resulting number of dirty sides is at most \(e+O(m/N)\), by disjointness. A clean side and all of its local tests with the two poles and one auxiliary vertex have order strictly below N. The short-chain argument of [full star fragments §3](full_star_fragments.md#3-a-shallow-part-in-the-expanding-step) continues to apply.

To check the price parameter in that argument, take
\[
                B=\min(\lceil4t\rceil+3,\,N-1)
\]
with the second term omitted when N is infinite. Every clean slot with its selected decorations has order at most B. If any required comparison fails for lack of a qualifying bivalent or decoration, the one-defect test in the single side or the fixed two-spare test already excludes it. A path in the cleaned remainder still has its robust-to-robust steps through successive private slots. The [decorated-chain theorem](polynomial_nonbare_chains.md#1-statement) needs \(B<N\) on those individual slots, but **no** order comparison on their union. Simultaneous dyadic avoidance on the first potential violating list follows from the same fold on at most \(O(B^{91})=o(m^{1/10})\) sites, including its decorations. This gives the same \(m^{1/10}\) depth bound.

The actual children are [those of §4](full_star_fragments.md#4-the-actual-children). Positions within a large dirty side keep all their eventual incidences by the same two-pole addition and common real boundary list. The pole charge had depended only on the number of dirty sides, not their total order. Thus for some absolute \(C_0\ge1\) and all sufficiently large R we have
\[
       \max_i m_i\le m^{.8},\qquad
       \sum_i m_i\le m+C_0(e+m/N+m^{.7}),\qquad
       \sum_i e_i\le C_0(e+m/N+m^{.7}).                         \tag{2}
\]
No bound on e is needed in the maximum child bound since each single batch adds at most twice its initial order in poles, besides the common set of order \(O(m^{.35})\).

## 3. Potential

For an integer \(A>0\) chosen below use
\[
                f(x)=(1+\log x/\log R)^A,\qquad
                    \Phi(m,e)=m+f(m)e .
\]
For \(m\ge R\), \(f(m^{.8})\le .9^A f(m)\). Fix A so \(C_0(.9)^A\le1/4\) and \(2^A\ge4C_0\). Then (2) gives
\[
          \sum_i\Phi(m_i,e_i)-\Phi(m,e)
                      \le C_1 f(m)(m/N+m^{.7}).
\]
Indeed the terms involving e alone have nonpositive combined coefficient. At a sparse split with boundary of size h and smaller side of order s, the increase is at most \((1+2f(m))h\le 3s f(m)m^{-.001}\).

As in the original proof send each token representing one occurrence to one child, creating a new token at each duplication, and let \(n'\) be the summed order of the leaves. For sparse splits charge the s smaller-side tokens, all passing to orders at most \(3m/4\). For expanding splits charge all present tokens. On every token the total cost of the terms \(O(f(m)m^{-.001})\) and \(O(f(m)m^{-.3})\) is \(O(R^{-1/2000})\) by the geometric decrease at each paid step. For example \(f(m)=O_A(m^{1/2000})\) uniformly on \(R\ge2\). At consecutive expanding steps the f values decrease by at least a factor of \(.9^A\), so the \(O(f(m)/N)\) total on each token is \(O(f(n)/N)\).

The final potential is at least \(n'+\sum_i|E_i|\) and at most
\[
                      n+f(n)z+C_2 n'(R^{-1/2000}+f(n)/N).
\]
If the last coefficient on \(n'\) is at least \(1/2\), (1) follows from the marked singleton cover. Otherwise pay for all \(n'-n\) extra tokens and use \(n'\ge n\) to obtain (1).

## 4. Consequence for marks of polynomially bounded scale

For example let \(2\le T\le \min(n,N)\) and \(z\le n/T\). For any fixed \(b>0\), take \(R=\lfloor T^b\rfloor\) if this is below n and otherwise use one piece. In the former case
\[
     \sum_i |E_i|
             \ll_b n\left[(1+\log n/\log T)^A/T+T^{-b/2000}\right].
\]
Thus the mark charge saves a fixed power of T whenever \(\log n\le T^{1/(2A)}\). Even when n is much larger than N the individual through-path input was always on a clean slot below N. There was no invocation of a hypothesis that the entire ambient graph was below N.

[Finite controls](check_local_full_star.py) and the [receipt](check_local_full_star.txt) check the logarithmic potential, geometric charges, order cutoff and actual stars of the retained vertices on synthetic dirty-side batches. They do not verify the expander or decorated-chain inputs.
