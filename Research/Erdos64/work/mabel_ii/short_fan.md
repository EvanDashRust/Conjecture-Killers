# A single prefix count on a much shorter rail

1 January 2027 UTC. This is a numerical reflection result for [the single-count ceiling](one_count.md). One cannot replace all the hypotheses here by just asymptotic density at a very large maximum, as [the short-rail example](obstructions.md#5-short-dense-stars-can-survive-the-numerical-tests) illustrates. We use linear counts of fixed runs on every fixed fraction of the tested price range. The proof involves simultaneous translations, bounded total losses across successive reflections, and one elementary residue argument.

## 1. Statement

Let n tend to infinity. At different integer positions \(x_i\) of diameter at most n take \(A_i\subseteq[1,b_i]\). For a dyadic P suppose
\[
 \begin{gathered}
       P\le b_i\le 2P,\qquad P/n\to\infty,\qquad \log^4(2P)=o(n),\\
       |A_i|\ge b_i/2-Cn,\qquad
       (A_i+A_j+x_j-x_i)\cap\{4,8,16,\ldots\}=\varnothing
                                                         \quad(x_i<x_j).
 \end{gathered}                                                    \tag{1}
\]
For each fixed integer r and each fixed \(\theta>0\) assume there are \(\Omega_{r,\theta}(P)\) starts of r consecutive prices in \(A_i\) through \(\theta P\), uniformly. Then there are \(o(n)\) positions. In particular, a fixed additional cost \(O(n)\) on each member of a genuine list as in [the prefix run theorem](prefix_runs.md) can be included before this test. An occupied endpoint is unnecessary.

## 2. The surplus and its exact accounting

Write \(G_i(t)=2|A_i\cap[1,t]|-t\) for integer \(0\le t\le b_i\). Outside \(o(n)\) positions simultaneously
\[
                              G_i(t)\le n.                       \tag{2}
\]
Indeed truncate every violating menu at the **first** site of maximum surplus. The site is occupied, exceeds n, and each nonempty suffix before and including it is strictly more than half full. The [aligned suffix bound](../astra63/rail_tail.md#how-many-at-one-scale), which only needs the pair prohibition, costs \(O(\log^2(2P))\) sites summed over doubling classes. One can apply that proof to ordinary integer coordinates and powers at least four since the tested suffix heights here exceed n. A spare factor for a final extra location is immaterial.

Assume at least \(\alpha n\) sites remain with \(\alpha>0\), and translate the first to zero. For a pair \(i<j\) let \(v=x_j-x_i\). At two current prefix lengths a,b, reflect at power D with \(T=D-v\). When \(a,b\le T-1\) and \(a+b\ge T\), the last
\[
                        h=a+b-T+1
\]
sites on each side correspond under reflection \(s\mapsto T-s\). There are no double hits. If e of these h places are uncovered on both sides, on dropping these suffixes
\[
        G_i(T-1-b)+G_j(T-1-a)-G_i(a)-G_j(b)=2e.                \tag{3}
\]
This is [the suffix observation](../astra63/width_prefix_half.md#8-a-related-two-menu-calculation) with the uncovered sites retained. Trimming an extra t sites of a prefix costs at most t in surplus. Thus starting at surplus at least \(-C'n\) on each prefix, **the sum of the e over any number of legal drops is \(O(n)\)** by (2), provided any extra trims total \(O(n)\). In particular each remaining prefix still has surplus at least \(-O(n)\). All constants in this assertion are independent of the number of drops.

There is a useful common truncation. Let \(b_*=\min b_i\) and put \(a_0=2P-b_*\). If \(a_0/P\) has a positive lower bound, every retained menu except possibly one has
\[
                              G_i(a_0)\ge-O(n).                 \tag{4}
\]
Pair with a menu at \(b_*\), which is below \(2P-n-1\) eventually. Use \(D=2P\), trimming the other height to \(T-1\) if necessary at loss at most \(n+1\). A legal drop is possible since the heights were at least P. The new length on the other side is \(a_0-v-1\). Use (2)–(3), then change this argument by at most \(n+1\). This proves (4). The case \(a_0=o(P)\) already has **every** original height \(2P-o(P)\).

## 3. The descent of the common prefix

After subselection write \(a_0/P\to\lambda_0>0\) in the case of (4). If \(\lambda_k\) is not an integral power of two (negative exponents allowed), let \(d_k\) be the next such power strictly above it and put
\[
                   \lambda_{k+1}=d_k-\lambda_k .
\]
At every fixed finite number of such steps, use (3) separately on each pair, both lengths starting at \(a_0\), with \(D_k=P d_k\). These are actual powers at least four eventually. At step k both lengths are \((\lambda_k+o(1))P\) uniformly, and the dropped block runs from \((d_k-\lambda_k+o(1))P\) through \((\lambda_k+o(1))P\). The two inequalities for a legal drop hold with a fixed positive margin in units of P at each fixed step. The price precision at every step can also be read directly: the common current length on a pair is the iteration of \(a\mapsto D_k-1-v-a\), differing from the iteration without the last \(1+v\) by either zero or \(-(1+v)\). Each pair has a total of \(O(n)\) holes over the steps.

The sequence must reach a power of two. Suppose it does not and take any fixed number k of steps. Write \(F_i=A_i-x_i\), and on the step at power D write \(Q_i=D-A_i-x_i\). On the middle of the dropped block, including every site within \(5n\) of \(D/2\), the two indicators of \(F_i,Q_j\), \(i<j\), sum to one except for at most the e in (3). This follows by shifting the two reflected suffixes to their common line. The width of each block in this finite list is a fixed positive fraction of P. With the first and last sites as guards, the sign of \(F_1\) therefore reverses around \(D/2-x_i\) at each interior center except for errors charged to the pairs \((1,i),(i,\mathrm{last}),(1,\mathrm{last})\). Indeed membership of \(Q_i\) reflects to membership of \(F_i\). Here we only need arguments within \(3n\) of the midpoint. The **sum over the k steps** of exceptional distances from any one center is at most \(C_2 n\), uniformly in k.

On any one step the three-midpoint count for t interior centers forces at least \(\binom t3/(2t)\) exceptional center-distance pairs, since two of the three colors on the constructed positions must agree and the other two centers have prescribed separation. With \(t\gtrsim\alpha n\), summing this lower bound contradicts \(C_2nt\) for sufficiently large fixed k. Thus the descent ends.

## 4. The last reflection

When the current limiting normalized length is an exact dyadic d, set \(D=dP\). If the common length on a pair exceeds D, make one more (3) drop using \(2D\), leaving a common length at most \(D-v-1\) and still \(D-o(P)\). If it is at or below D just trim to at most \(D-v-1\) with a loss at most \(n+1\). In the case left aside at the end of §2 set \(D=2P\) and trim each original height to at most \(D-v-1\) directly. Now on every pair the drop at D compares the two entire middle portions, leaving only end strips of width \(o(P)\) not tested. The number of uncovered sites is \(O(n)\) per pair. The extra cost is not being multiplied by the number of scales.

Thus for one common interval \(I=[h,D-h]\), with \(h=o(P)\) chosen to absorb all end errors and \(20n\) more sites, the word \(f={\bf1}_{F_1}\) at its integral positions satisfies
\[
      f(t)+f(D-2x_i-t)=1
                      \quad\text{except at }O(n)\text{ sites in } I       \tag{5}
\]
for every interior i. The same guard comparison as in §3 applies. Compose two such reflections, increasing the end strips by \(O(n)\). For all differences \(v\in S-S\) where \(S=\{2x_i:i\text{ interior}\}\),
\[
                 \sum_{t\in I}|f(t+v)-f(t)|=O(n).               \tag{6}
\]
End strips may be enlarged again below by any fixed multiple of n.

## 5. A bounded number of changes after taking blocks

Let \(g=\gcd(S-S)=O_\alpha(1)\) since S has at least \(\alpha n/2\) entries and span at most \(2n\). Every multiple of g of magnitude at most \(3n\) is a sum of \(O_\alpha(1)\) differences in \(S-S\). Indeed use a sufficiently large fixed number of numerical copies of \((S-\min S)/g\) in [uneven interpolation](../astra63/uneven_sumsets.md). Its diameter is \(\Omega_\alpha(n)\), its relative cardinality is bounded below, and the endpoint loss is \(O_\alpha(n)\) independent of the number of copies. Subtract the filled interval from itself. By the triangle inequality (6) holds for **each** of these multiples on one common further trim.

Take g fixed on a subsequence. In each residue modulo g divide the remaining interval into successive blocks of \(\lfloor n/g\rfloor\) entries of that residue, dropping a short final block. The total number of ordered disagreements within a block or between adjacent blocks, summed over blocks and residues, is \(O_\alpha(n^2)\) by (6), summing only shifts of magnitude at most \(3n\). Replacing each block by its majority makes \(O_\alpha(n)\) errors in total, since each minority site disagrees with at least half its block. Every adjacent majority change contributes \(\Omega_\alpha(n^2)\) disagreements. Thus the total number of changes is bounded by a **constant**. No regularity of the original word is assumed.

Pass to limits of the finitely many block change locations divided by P. There is then \(\xi>0\) such that, outside \(o(P)\) errors, the word on \([1,\xi P]\) is constant in each residue. Indeed any changes tending to zero and the initial trimmed part cost \(o(P)\) sites. If any residue is missing there, a run of g consecutive prices must use one of these exceptions, giving only \(o(P)\) starts through \(\xi P\). This contradicts the hypothesis at the first menu, since \(x_1=0\). If all residues occur, the first menu has surplus \(\xi P-o(P)>n\) at this prefix, contradicting (2). This proves the theorem.
